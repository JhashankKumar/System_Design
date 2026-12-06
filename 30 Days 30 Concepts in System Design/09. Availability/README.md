# Day 9 · Availability

[← 08. Scalability](../08.%20Scalability/README.md) · [🏠 Index](../README.md) · [10. SPOF →](../10.%20SPOF/README.md)

<p align="center"><img src="./images/00-cover.png" alt="System Design: What is Availability?" width="420"></p>

> **Day:** 9 of 30  
> **Category:** Scalability & Reliability  
> **Source:** [AlgoMaster — System Design: What is Availability?](https://blog.algomaster.io/p/system-design-what-is-availability)

## 📑 Table of Contents

- [What is Availability?](#what-is-availability)
- [Availability Tiers](#availability-tiers)
- [Strategies for Improving Availability](#strategies-for-improving-availability)
  - [1. Redundancy](#1-redundancy)
  - [2. Load Balancing](#2-load-balancing)
  - [3. Failover Mechanisms](#3-failover-mechanisms)
  - [4. Data Replication](#4-data-replication)
  - [5. Monitoring and Alerts](#5-monitoring-and-alerts)
- [Best Practices for High Availability](#best-practices-for-high-availability)

---

In this blog, we'll explore the concept of availability, availability tiers, strategies to improve availability, and best practices for achieving high availability.

## What is Availability?

> Availability refers to the proportion of time a system is operational and accessible when required.

It is usually expressed as a percentage, indicating the system's uptime over a specific period.

The formal definition of availability is:

```
Availability = Uptime / (Uptime + Downtime)
```

**Uptime**: The period during which a system is functional and accessible.

**Downtime**: The period during which a system is unavailable due to failures, maintenance, or other issues.

---

## Availability Tiers

Availability is often expressed in `"nines"`. The higher the availability, the less downtime there is.

![Availability Tiers](./images/01-availability-tiers.png)

Each additional "nine" represents an order of magnitude improvement in availability.

> **Example:** 99.99% availability represents a **10-fold** improvement in uptime compared to 99.9%.

## Strategies for Improving Availability

### 1. Redundancy

Redundancy involves having backup components that can take over when primary components fail.

![1. Redundancy](./images/02-1-redundancy.png)

#### Techniques:

- **Server Redundancy**: Deploying multiple servers to handle requests, ensuring that if one server fails, others can continue to provide service.
- **Database Redundancy:** Creating a replica database that can take over if the primary database fails.
- **Geographic Redundancy**: Distributing resources across multiple geographic locations to mitigate the impact of regional failures.

### 2. Load Balancing

Load balancing distributes incoming network traffic across multiple servers to ensure no single server becomes a bottleneck, enhancing both performance and availability.

![2. Load Balancing](./images/03-2-load-balancing.png)

#### Techniques:

- **Hardware Load Balancers**: Physical devices that distribute traffic based on pre-configured rules.
- **Software Load Balancers**: Software solutions that manage traffic distribution, such as HAProxy, Nginx, or cloud-based solutions like AWS Elastic Load Balancer.

### 3. Failover Mechanisms

Failover mechanisms automatically switch to a redundant system when a failure is detected.

![3. Failover Mechanisms](./images/04-3-failover-mechanisms.png)

#### Techniques:

- **Active-Passive Failover**: A primary active component is backed by a passive standby component that takes over upon failure.
- **Active-Active Failover**: All components are active and share the load. If one fails, the remaining components continue to handle the load seamlessly.

### 4. Data Replication

Data replication involves copying data from one location to another to ensure that data is available even if one location fails.

![4. Data Replication](./images/05-4-data-replication.png)

#### Techniques:

- **Synchronous Replication**: Data is replicated in real-time to ensure consistency across locations.
- **Asynchronous Replication**: Data is replicated with a delay, which can be more efficient but may result in slight data inconsistencies.

### 5. Monitoring and Alerts

Continuous health monitoring involves checking the status of system components to detect failures early and trigger alerts for immediate action.

![5. Monitoring and Alerts](./images/06-5-monitoring-and-alerts.png)

#### Techniques:

- **Heartbeat Signals**: Regular signals sent between components to check their status.
- **Health Checks**: Automated scripts or tools that perform regular health checks on components.
- **Alerting Systems**: Tools like PagerDuty or OpsGenie that notify administrators of detected issues.

## Best Practices for High Availability

1. **Design for Failure**: Assume that any component of your system can fail at any time and design your system accordingly.
2. **Implement Health Checks**: Regular health checks allow you to detect and respond to issues before they become critical failures.
3. **Use Multiple Availability Zones**: Distribute your system across different data centers to prevent localized failures.
4. **Practice Chaos Engineering**: Intentionally introduce failures to test system resilience.
5. **Implement Circuit Breakers**: Prevent cascading failures by quickly cutting off problematic services.
6. **Use Caching Wisely**: Caching can improve availability by reducing load on backend systems.
7. **Plan for Capacity**: Ensure your system can handle both expected and unexpected load increases.

Availability is a critical aspect of system design that ensures users can access services reliably and continuously.

By implementing strategies like redundancy, load balancing, failover mechanisms, and data replication, you can design highly available systems.

---

[← 08. Scalability](../08.%20Scalability/README.md) · [🏠 Index](../README.md) · [10. SPOF →](../10.%20SPOF/README.md)

<sub>Notes adapted from the free article published by AlgoMaster (Ashish Pratap Singh): https://blog.algomaster.io/p/system-design-what-is-availability</sub>
