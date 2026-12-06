# Day 8 · Scalability

[← 07. Proxy vs Reverse Proxy](../07.%20Proxy%20vs%20Reverse%20Proxy/README.md) · [🏠 Index](../README.md) · [09. Availability →](../09.%20Availability/README.md)

<p align="center"><img src="./images/00-cover.png" alt="System Design: What is Scalability?" width="420"></p>

> **Day:** 8 of 30  
> **Category:** Scalability & Reliability  
> **Source:** [AlgoMaster — System Design: What is Scalability?](https://blog.algomaster.io/p/scalability)

## 📑 Table of Contents

- [How can a System Grow?](#how-can-a-system-grow)
- [How to Scale a System?](#how-to-scale-a-system)
  - [1. Vertical Scaling (Scale up)](#1-vertical-scaling-scale-up)
  - [2. Horizontal Scaling (Scale out)](#2-horizontal-scaling-scale-out)
  - [3. Load Balancing](#3-load-balancing)
  - [4. Caching](#4-caching)
  - [5. Content Delivery Networks (CDNs)](#5-content-delivery-networks-cdns)
  - [6. Sharding/Partitioning](#6-shardingpartitioning)
  - [7. Asynchronous communication](#7-asynchronous-communication)
  - [8. Microservices Architecture](#8-microservices-architecture)
  - [9. Auto-Scaling](#9-auto-scaling)
  - [10. Multi-region Deployment](#10-multi-region-deployment)

---

As a system grows, the performance starts to **degrade** unless we adapt it to deal with that growth.

**Scalability** is the property of a system to handle a growing amount of load by **adding resources** to the system.

> A system that can continuously evolve to support a growing amount of work is scalable.

In this article, we will explore different ways a system can grow and common ways to make a system scalable.

---

## How can a System Grow?

A system can grow in several dimensions.

![How can a System Grow?](./images/01-how-can-a-system-grow.png)

#### 1. Growth in User Base

More users started using the system, leading to increased number of requests.

- **Example:** A social media platform experiencing a surge in new users.

#### 2. Growth in Features

More features were introduced to expand the system's capabilities.

- **Example:** An e-commerce website adding support for a new payment method.

#### 3. Growth in Data Volume

Growth in the amount of data the system stores and manages due to user activity or logging.

- **Example:** A video streaming platform like youtube storing more video content over time.

#### 4. Growth in Complexity

The system's architecture evolves to accommodate new features, scale, or integrations, resulting in additional components and dependencies.

- **Example:** A system that started as a simple application is broken into smaller, independent systems.

#### 5. Growth in Geographic Reach

The system is expanded to serve users in new regions or countries.

- **Example:** An e-commerce company launching websites and distribution in new international markets.

## How to Scale a System?

Here are 10 common ways to make a system scalable:

### 1. Vertical Scaling (Scale up)

This means adding more power to your existing machines by upgrading server with more RAM, faster CPUs, or additional storage.

It's a good approach for simpler architectures but has limitations in how far you can go.

![1. Vertical Scaling (Scale up)](./images/02-1-vertical-scaling-scale-up.png)

### 2. Horizontal Scaling (Scale out)

This means adding more machines to your system to spread the workload across multiple servers.

It's often considered the most effective way to scale for large systems.

![2. Horizontal Scaling (Scale out)](./images/03-2-horizontal-scaling-scale-out.png)

> **Example:** Netflix uses horizontal scaling for its streaming service, adding more servers to their clusters to handle the growing number of users and data traffic.

### 3. Load Balancing

Load balancing is the process of distributing traffic across multiple servers to ensure no single server becomes overwhelmed.

![3. Load Balancing](./images/04-3-load-balancing.png)

> **Example:** Google employs load balancing extensively across its global infrastructure to distribute search queries and traffic evenly across its massive server farms.

### 4. Caching

Caching is a technique to store frequently accessed data in-memory (like RAM) to reduce the load on the server or database.

Implementing caching can dramatically improve response times.

![4. Caching](./images/05-4-caching.png)

> **Example:** Reddit uses caching to store frequently accessed content like hot posts and comments so that they can be served quickly without querying the database each time.

### 5. Content Delivery Networks (CDNs)

CDN distributes static assets (images, videos, etc.) closer to users. This can reduce latency and result in faster load times.

> **Example:** Cloudflare provides CDN services, speeding up website access for users worldwide by caching content in servers located close to users.

![Credit: https://www.cloudflare.com/learning/cdn/what-is-a-cdn/](./images/06-credit-https-www-cloudflare-com-learning.png)

<p align="center"><em>Credit: https://www.cloudflare.com/learning/cdn/what-is-a-cdn/</em></p>

### 6. Sharding/Partitioning

Partitioning means splitting data or functionality across multiple nodes/servers to distribute workload and avoid bottlenecks.

![6. Sharding/Partitioning](./images/07-6-sharding-partitioning.png)

> **Example:** Amazon DynamoDB uses partitioning to distribute data and traffic for its NoSQL database service across many servers, ensuring fast performance and scalability.

### 7. Asynchronous communication

Asynchronous communication means deferring long-running or non-critical tasks to background queues or message brokers.

This ensures your main application remains responsive to users.

> **Example:** Slack uses asynchronous communication for messaging. When a message is sent, the sender's interface doesn't freeze; it continues to be responsive while the message is processed and delivered in the background.

### 8. Microservices Architecture

Micro-services architecture breaks down application into smaller, independent services that can be scaled independently.

This improves resilience and allows teams to work on specific components in parallel.

![8. Microservices Architecture](./images/08-8-microservices-architecture.png)

> **Example:** Uber has evolved its architecture into microservices to handle different functions like billing, notifications, and ride matching independently, allowing for efficient scaling and rapid development.

### 9. Auto-Scaling

Auto-Scaling means automatically adjusting the number of active servers based on the current load.

This ensures that the system can handle spikes in traffic without manual intervention.

![9. Auto-Scaling](./images/09-9-auto-scaling.png)

> **Example:** AWS Auto Scaling monitors applications and automatically adjusts capacity to maintain steady, predictable performance at the lowest possible cost.

### 10. Multi-region Deployment

Deploy the application in multiple data centers or cloud regions to reduce latency and improve redundancy.

> **Example:** Spotify uses multi-region deployments to ensure their music streaming service remains highly available and responsive to users all over the world, regardless of where they are located.

---

[← 07. Proxy vs Reverse Proxy](../07.%20Proxy%20vs%20Reverse%20Proxy/README.md) · [🏠 Index](../README.md) · [09. Availability →](../09.%20Availability/README.md)

<sub>Notes adapted from the free article published by AlgoMaster (Ashish Pratap Singh): https://blog.algomaster.io/p/scalability</sub>
