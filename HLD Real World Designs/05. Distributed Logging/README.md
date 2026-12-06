# Distributed Logging System Design

[← 04. Multi-Channel Notification System](../04.%20Multi-Channel%20Notification%20System/README.md) · [🏠 Index](../README.md) · [06. Instagram News Feed →](../06.%20Instagram%20News%20Feed/README.md)

<p align="center"><img src="./images/00-cover.jpg" alt="Distributed Logging System Design" width="320"></p>

> **Category:** Core Building Blocks  
> **Source:** [Sweet Codey — Distributed Logging System Design](https://sweetcodey.com/free-resources/system-design/distributed-logging/)

## 📑 Table of Contents

- [Introduction](#introduction)
- [System Requirements](#system-requirements)
- [High Level Design](#high-level-design)
- [Client request and correlation ID](#client-request-and-correlation-id)
- [Collecting logs on each service](#collecting-logs-on-each-service)
- [Kafka for buffering](#kafka-for-buffering)
- [Processing with Flink](#processing-with-flink)
- [Storage backends](#storage-backends)
- [Query and dashboards](#query-and-dashboards)
- [Deep Dive Insights](#deep-dive-insights)
  - [Protobuf/Avro Serialization](#protobufavro-serialization)
  - [Flink Beginner’s Guide](#flink-beginners-guide)

---

## Introduction

Modern software applications often consist of microservices distributed across many servers or containers. Each service generates its own log files, making troubleshooting very challenging when an issue spans multiple services. For example, if a single user request flows through several microservices, the relevant log entries will be scattered across different servers.

![Introduction to Distributed Logging System](./images/01-introduction-to-distributed-logging-system.webp)

Without a centralized approach to logging, teams face several difficulties:

- **Slow Debugging:** Engineers must manually access and comb through logs on numerous machines, a time-consuming and error-prone process.
- **Lack of Visibility:** It is hard to get a holistic view of system health and performance without aggregating logs; important patterns or errors might go unnoticed when logs are siloed.
- **Inconsistent Logging:** Each service might use different log formats or levels, hindering the ability to correlate events end-to-end. Example: Service A logs an error as `{\"error\": \"Timeout\", \"code\": 504}`, while Service B logs the same issue as `504 Gateway Timeout occurred`. When searching, it’s hard to match these two events together since the format and wording are inconsistent.

To address these challenges, we design a **distributed logging system** that **centralizes log data** from all services. This allows for unified monitoring, faster debugging, and the ability to trace events across the entire application. Such a system forms a critical part of observability, complementing metrics and distributed tracing by providing the raw event history needed to diagnose complex issues.

![Distributed Logging System Overview](./images/02-distributed-logging-system-overview.webp)

## System Requirements

***Functional Requirements*:**

- **Unified Log Collection:** The system should collect logs from all application services and environments into a central repository, instead of leaving logs isolated on individual hosts.
- **Efficient Search & Retrieval:** Users must be able to query logs quickly (by keywords, timestamps, service, etc.) to pinpoint specific events. The system should support searching across all logs and even tracing an event’s path through multiple services (end-to-end request trace).
- **Distributed Storage:** Log data should be stored reliably in a distributed storage system. The storage solution must handle large volumes of log data and provide redundancy so that logs are durably preserved.
- **Centralized Visualization & Monitoring:** Provide a unified interface (dashboard or UI) where developers can view logs from all services in one place. This includes the ability to set up alerts/notifications when certain log patterns occur (e.g. a high rate of errors) for rapid issue detection.
- **Log Retention**: The system should retain logs. Logs might need to be retained for a certain period (for debugging or compliance) and then purged or archived to comply with regulations and save storage.

***Non-Functional Requirements*:**

- **Minimally intrusive and low latency:** Logging should not slow down the app. Ingestion is asynchronous so request handling is not blocked. *Target latencies*: ingest (agent → Kafka) p95 ≤ 25 ms; search p95 ≤ 100 ms.
- **High Scalability:** The system scales horizontally and handles spikes without data loss. *Scale targets*: ingest rate ≈ 300k logs/sec, hot storage ≈ 5 TB/day, search load ≈ 200 QPS.
- **High Availability and Reliability:** The pipeline keeps accepting and storing logs during failures, with no single point of failure and durable storage. *Availability target*: end-to-end ≥ 99.9%.
- **Security:** Ensure proper access control and data handling for logs. Logs often contain sensitive information, so the system should restrict access to authorized users and avoid logging sensitive data (like passwords or personal info) in the first place.

## High Level Design

## Client request and correlation ID

![Client Request and Correlation ID](./images/03-client-request-and-correlation-id.webp)

1. A client makes a request to the system.
2. The API Gateway creates a **Correlation ID**. This is a unique tag added to the request so all related logs can be linked. The request then flows to one of the microservices.

**Why Correlation ID?**

- Helps developers trace a single request across multiple services.

## Collecting logs on each service

![Collecting Logs on Each Service](./images/04-collecting-logs-on-each-service.webp)

1. Each microservice writes logs (errors, info, debug) to its local files. A **DaemonSet log agent** runs on every service machine (at a node level). It continuously reads new log lines from the services, adds details like service name, time, etc and then forwards them. It also masks sensitive fields like passwords or personal info.

**Technology chosen**

- **Log Agent (Filebeat/Fluent Bit)**: lightweight, efficient, and designed for collecting logs from many machines.

***Note***: In the above diagram we never showed relation between these microservices but they might communicate with each other and produce their own logs as shown below.

![Microservices Relation](./images/05-microservices-relation.webp)

## Kafka for buffering

![Kafka for Buffering](./images/06-kafka-for-buffering.webp)

1. Kafka stores incoming logs safely.
   1. Logs are split into **topics** (like folders) and **partitions** (sub‑divisions) to handle high volume.
   2. Each log record usually contains fields like timestamp, service name, correlation ID, log level, and message. Each new log is appended to the end with an **offset** number. This makes replaying the message and recovery easy.
   3. Consumers (like Flink) read logs at their own pace by keeping track of offsets.

**Technology chosen**

- **Kafka**: a distributed message queue.
  - Provides durability by replicating logs across multiple servers.
  - Decouples producers (log agents) from consumers (Flink, storage).
  - Handles spikes smoothly because logs can wait in partitions until consumed.

## Processing with Flink

![Processing with Flink](./images/07-processing-with-flink.webp)

1. Flink grabs the logs from Kafka and does the following:
   - **Parsing/validation**: If logs are raw text, Flink parses them into structured form. If already JSON/Protobuf, it validates against a schema.
   - **Enrichment**: Add metadata like region, k8s pod labels, build version, etc.
   - **Filtering**: Drop noisy logs (like DEBUG in prod) or sample them (keep 1% of very frequent INFO logs).
   - **Aggregation**: Use windowing (sliding, tumbling, hopping windows) to compute metrics like error rate per minute, average latency, or top N error codes. We will discuss about windowing later.
   - **Routing**: Split the stream into multiple outputs. We will learn about them in detail next.
     - Full, enriched events → `logs.enriched` which are sent to OpenSearch.
     - Aggregated metrics → `logs.metrics` which are sent to TSDB.
     - Batches for archival → hourly Parquet file which are sent to S3.

**Technology chosen**

- **Flink**: a stream processing engine. In simple words, it is a system that reads data as it arrives and processes it in real‑time. Great for transformations, filtering, and aggregations on streams of logs.

## Storage backends

![Storage Backend](./images/08-storage-backend.webp)

1. **ElasticSearch:** Takes enriched logs from Flink and then creates special inverted indices for it. This makes it super fast for searching logs on it. Developers usually search for logs using keyword, service name, or correlation ID. More details about Elastic Search can be found in [Search System Design](https://sweetcodey.com/free-resources/system-design/search-system/).
2. **TimescaleDB:** It is a database built on top of PostgreSQL but optimized for time-series data (data tracked over time like metrics). This stores metrics data like counts, error rates, or latency numbers which are used for tracking system trends over time and setting up alerts.
3. **S3:** This acts as an archive and also as a data lake for advanced analysis. It stores large volumes of logs for months or years at a very low cost. Logs are written in **Parquet** format daily for efficient storage.

**Technology chosen**

- **Amazon S3**: a reliable object storage service that’s cheap and highly durable.
- **Parquet**: a columnar file format that compresses data well and allows faster queries on big datasets.

## Query and dashboards

![Query and Dashboards](./images/09-query-and-dashboards.webp)

- **Kibana** (with ElasticSearch):
  - Lets developers search logs and build dashboards.
  - **Why chosen?**: Easy to use UI tightly integrated with ElasticSearch.
- **Grafana** (with TimescaleDB):
  - Shows metrics and trends on dashboards.
  - Can send alerts on error spikes or latency issues.
  - **Why chosen?**: Popular and flexible tool for time‑series visualization.
- **Athena** (with S3):
  - Runs large SQL queries directly on archived logs.
  - **Why chosen?**: No servers needed. Scales easily for ad‑hoc analysis.

With the help of the above, a developer can:

1. **Debug a request**: Search by Correlation ID (or other keywords) in ElasticSearch/Kibana.
2. **Spot errors**: Grafana alerts when error rate goes up in TimescaleDB.
3. **Run reports**: Athena can query across months of Parquet logs in S3 o create reports.

So, that gives us the final design as: ![Final Design](./images/10-final-design.webp)

## Deep Dive Insights

### Protobuf/Avro Serialization

- Why do we need serialization?
  - Logs are being generated continuously by many microservices. If we send them as raw JSON or plain text payloads become large (lots of repeating keys like "timestamp": in every log) and network traffic increases, which means higher latency and cost. Serialization solves this. It means converting data into a compact binary format before sending it over the network.

- For this we usually use Protobuf or Avro for serialization because both convert structured data into smaller, faster, binary messages using a predefined schema.
  - **Protobuf (Protocol Buffers)** is developed by Google and uses .proto schema files. It’s compact, language-independent, and works great with gRPC.
  - **Avro** is common in the Hadoop ecosystem and works well with Kafka. It stores schema along with the data, making it easy to evolve fields over time.

- How it works in our design?

  ![Protobuf Avro Serialization](./images/11-protobuf-avro-serialization.webp)

  - Microservice produces a log event (say as JSON internally).
  - Log Agent serializes it into Protobuf/Avro before sending to Kafka.
    - Example: Instead of sending full JSON `{"service":"payments", "ts":"2025-09-25T12:00Z", "level":"ERROR"}`, it sends a binary-encoded message that is much smaller.
  - Kafka stores serialized logs in topics (like `logs.raw`).
  - Consumers (Flink, Elasticsearch, TSDB) use the same schema to deserialize back into human-readable form or structured objects.
  - This ensures **low latency, high throughput** log pipelines.

### Flink Beginner’s Guide

- What is Apache Flink?
  - It is a framework for **real-time stream processing**. It processes data as it arrives (not in batches) and can perform transformations, aggregations, filtering, and enrichment on the fly. In short, think of Flink as a data transformer that reads from Kafka, cleans and enriches the data, and sends it to the right places.

- How Flink transforms our log data?

  ![Apache Flink](./images/12-apache-flink.webp)

  - Let’s say Kafka receives this raw log event: `{"service":"payments","status":500,"latency":3100,"region":"us-east-1"}`
    - Step 1: Flink reads it from logs.raw.
    - Step 2: Flink enriches it i.e. adds derived fields: `{"service":"payments","status":500,"status_class":"5xx","latency":3100,"region":"us-east-1","timestamp":"2025-09-25T12:00Z"}`
    - Step 3: Flink filters out unnecessary fields (e.g., debug logs).
    - Step 4: Flink computes aggregates like: `{"service":"payments","window":"5min","error_rate":0.12,"avg_latency":2800}`
    - Step 5:
      - Sends enriched logs → OpenSearch
      - Sends aggregated metrics → TimescaleDB
      - Stores hourly batches → S3

- How does metrics aggregation happen?
  - Flink groups the logs by time windows to calculate metrics like error rate or latency trends. Here are the three common windowing strategies:
    - Tumbling Window: Fixed, non-overlapping time intervals. Example: If you want the average latency every 10 minutes, Flink groups all logs that arrive between `12:00–12:10`, `12:10–12:20`, `12:20–12:30`, and so on. So, we will have one average latency each for each of those window.

      ![Tumbling Window](./images/13-tumbling-window.webp)

    - Hopping Window: Fixed window size, but windows overlap because they start at regular hops. Example: A 10-minute window with a 5-minute hop means:
      - First window: `12:00–12:10`

      - Second window: `12:05–12:15`

      - Third window: `12:10–12:20`

      - So a single log at `12:12` contributes to two windows. This is useful for rolling averages or moving trends.

        ![Hopping Window](./images/14-hopping-window.webp)

    - Sliding Window: This is like a continuously moving window. It updates with every new event. Example: If you want the latest error rate over the past 10 minutes, the window slides by every incoming log. Flink recomputes metrics dynamically as new data arrives. This is used for real-time monitoring dashboards.

      ![Sliding Window](./images/15-sliding-window.webp)

---

[← 04. Multi-Channel Notification System](../04.%20Multi-Channel%20Notification%20System/README.md) · [🏠 Index](../README.md) · [06. Instagram News Feed →](../06.%20Instagram%20News%20Feed/README.md)

<sub>Notes adapted from the free resource published by Sweet Codey: https://sweetcodey.com/free-resources/system-design/distributed-logging/</sub>
