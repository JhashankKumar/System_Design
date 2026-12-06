# 📅 30 Days, 30 System Design Concepts

One core system design concept per day, in a fixed study order: start with how services talk to each other, then traffic and reliability, data storage, caching, messaging and finally real-time and data-processing patterns. Every concept is a self-contained Markdown note with its diagrams stored locally.

> Source: the free system design articles published on the [AlgoMaster newsletter](https://blog.algomaster.io/) by Ashish Pratap Singh. Each note links back to its original article.

---

## 🖼️ Gallery

<table>
<tr>
<td align="center" width="33%"><a href="./01.%20APIs/README.md"><img src="./01.%20APIs/images/00-cover.png" width="220" alt="APIs"><br><b>01. APIs</b></a></td>
<td align="center" width="33%"><a href="./02.%20API%20Gateways/README.md"><img src="./02.%20API%20Gateways/images/00-cover.png" width="220" alt="API Gateways"><br><b>02. API Gateways</b></a></td>
<td align="center" width="33%"><a href="./03.%20JWTs/README.md"><img src="./03.%20JWTs/images/00-cover.png" width="220" alt="JWTs"><br><b>03. JWTs</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./04.%20Webhooks/README.md"><img src="./04.%20Webhooks/images/00-cover.png" width="220" alt="Webhooks"><br><b>04. Webhooks</b></a></td>
<td align="center" width="33%"><a href="./05.%20REST%20vs%20GraphQL/README.md"><img src="./05.%20REST%20vs%20GraphQL/images/00-cover.png" width="220" alt="REST vs GraphQL"><br><b>05. REST vs GraphQL</b></a></td>
<td align="center" width="33%"><a href="./06.%20Load%20Balancing/README.md"><img src="./06.%20Load%20Balancing/images/00-cover.png" width="220" alt="Load Balancing"><br><b>06. Load Balancing</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./07.%20Proxy%20vs%20Reverse%20Proxy/README.md"><img src="./07.%20Proxy%20vs%20Reverse%20Proxy/images/00-cover.png" width="220" alt="Proxy vs Reverse Proxy"><br><b>07. Proxy vs Reverse Proxy</b></a></td>
<td align="center" width="33%"><a href="./08.%20Scalability/README.md"><img src="./08.%20Scalability/images/00-cover.png" width="220" alt="Scalability"><br><b>08. Scalability</b></a></td>
<td align="center" width="33%"><a href="./09.%20Availability/README.md"><img src="./09.%20Availability/images/00-cover.png" width="220" alt="Availability"><br><b>09. Availability</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./10.%20SPOF/README.md"><img src="./10.%20SPOF/images/00-cover.png" width="220" alt="SPOF"><br><b>10. SPOF</b></a></td>
<td align="center" width="33%"><a href="./11.%20CAP%20Theorem/README.md"><img src="./11.%20CAP%20Theorem/images/00-cover.png" width="220" alt="CAP Theorem"><br><b>11. CAP Theorem</b></a></td>
<td align="center" width="33%"><a href="./12.%20SQL%20vs%20NoSQL/README.md"><img src="./12.%20SQL%20vs%20NoSQL/images/00-cover.png" width="220" alt="SQL vs NoSQL"><br><b>12. SQL vs NoSQL</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./13.%20ACID%20Transactions/README.md"><img src="./13.%20ACID%20Transactions/images/00-cover.png" width="220" alt="ACID Transactions"><br><b>13. ACID Transactions</b></a></td>
<td align="center" width="33%"><a href="./14.%20Database%20Indexes/README.md"><img src="./14.%20Database%20Indexes/images/00-cover.png" width="220" alt="Database Indexes"><br><b>14. Database Indexes</b></a></td>
<td align="center" width="33%"><a href="./15.%20Database%20Sharding/README.md"><img src="./15.%20Database%20Sharding/images/00-cover.png" width="220" alt="Database Sharding"><br><b>15. Database Sharding</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./16.%20Consistent%20Hashing/README.md"><img src="./16.%20Consistent%20Hashing/images/00-cover.png" width="220" alt="Consistent Hashing"><br><b>16. Consistent Hashing</b></a></td>
<td align="center" width="33%"><a href="./17.%20CDC/README.md"><img src="./17.%20CDC/images/00-cover.png" width="220" alt="CDC"><br><b>17. CDC</b></a></td>
<td align="center" width="33%"><a href="./18.%20Caching/README.md"><img src="./18.%20Caching/images/00-cover.png" width="220" alt="Caching"><br><b>18. Caching</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./19.%20Caching%20Strategies/README.md"><img src="./19.%20Caching%20Strategies/images/00-cover.png" width="220" alt="Caching Strategies"><br><b>19. Caching Strategies</b></a></td>
<td align="center" width="33%"><a href="./20.%20Cache%20Eviction%20Policies/README.md"><img src="./20.%20Cache%20Eviction%20Policies/images/00-cover.png" width="220" alt="Cache Eviction Policies"><br><b>20. Cache Eviction Policies</b></a></td>
<td align="center" width="33%"><a href="./21.%20CDN/README.md"><img src="./21.%20CDN/images/00-cover.png" width="220" alt="CDN"><br><b>21. CDN</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./22.%20Rate%20Limiting%20Algorithms/README.md"><img src="./22.%20Rate%20Limiting%20Algorithms/images/00-cover.png" width="220" alt="Rate Limiting Algorithms"><br><b>22. Rate Limiting Algorithms</b></a></td>
<td align="center" width="33%"><a href="./23.%20Message%20Queues/README.md"><img src="./23.%20Message%20Queues/images/00-cover.png" width="220" alt="Message Queues"><br><b>23. Message Queues</b></a></td>
<td align="center" width="33%"><a href="./24.%20Bloom%20Filters/README.md"><img src="./24.%20Bloom%20Filters/images/00-cover.png" width="220" alt="Bloom Filters"><br><b>24. Bloom Filters</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./25.%20Idempotency/README.md"><img src="./25.%20Idempotency/images/00-cover.png" width="220" alt="Idempotency"><br><b>25. Idempotency</b></a></td>
<td align="center" width="33%"><a href="./26.%20Concurrency%20vs%20Parallelism/README.md"><img src="./26.%20Concurrency%20vs%20Parallelism/images/00-cover.png" width="220" alt="Concurrency vs Parallelism"><br><b>26. Concurrency vs Parallelism</b></a></td>
<td align="center" width="33%"><a href="./27.%20Long%20Polling%20vs%20WebSockets/README.md"><img src="./27.%20Long%20Polling%20vs%20WebSockets/images/00-cover.png" width="220" alt="Long Polling vs WebSockets"><br><b>27. Long Polling vs WebSockets</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./28.%20Stateful%20vs%20Stateless%20Architecture/README.md"><img src="./28.%20Stateful%20vs%20Stateless%20Architecture/images/00-cover.png" width="220" alt="Stateful vs Stateless Architecture"><br><b>28. Stateful vs Stateless Architecture</b></a></td>
<td align="center" width="33%"><a href="./29.%20Batch%20vs%20Stream%20Processing/README.md"><img src="./29.%20Batch%20vs%20Stream%20Processing/images/00-cover.png" width="220" alt="Batch vs Stream Processing"><br><b>29. Batch vs Stream Processing</b></a></td>
<td align="center" width="33%"><a href="./30.%20Geohashing/README.md"><img src="./30.%20Geohashing/images/00-cover.jpg" width="220" alt="Geohashing"><br><b>30. Geohashing</b></a></td>
</tr>
</table>

---

## 📚 Concepts by Day

Days are grouped into themes, but the day number is the suggested reading order.


### APIs & Communication

| Day | Concept | Key Topics | Diagrams |
|---|---|---|---|
| 01 | [APIs](./01.%20APIs/README.md) | Public/private/partner APIs, REST·SOAP·GraphQL·gRPC, request/response anatomy | 3 |
| 02 | [API Gateways](./02.%20API%20Gateways/README.md) | Routing, auth, rate limiting, aggregation, caching at the edge | 3 |
| 03 | [JWTs](./03.%20JWTs/README.md) | Header·payload·signature, auth flow, storage, security best practices | 3 |
| 04 | [Webhooks](./04.%20Webhooks/README.md) | Push vs polling, payload anatomy, receivers, scalable delivery with retries | 4 |
| 05 | [REST vs GraphQL](./05.%20REST%20vs%20GraphQL/README.md) | Over/under-fetching, schemas, mutations, subscriptions, when to pick which | 3 |

### Networking & Traffic Management

| Day | Concept | Key Topics | Diagrams |
|---|---|---|---|
| 06 | [Load Balancing](./06.%20Load%20Balancing/README.md) | Round robin, weighted RR, least connections, least response time, IP hash | 11 |
| 07 | [Proxy vs Reverse Proxy](./07.%20Proxy%20vs%20Reverse%20Proxy/README.md) | Forward proxy use cases, reverse proxy for LB/SSL/caching/security | 6 |

### Scalability & Reliability

| Day | Concept | Key Topics | Diagrams |
|---|---|---|---|
| 08 | [Scalability](./08.%20Scalability/README.md) | Vertical vs horizontal scaling, LB, caching, sharding, async, CDN | 9 |
| 09 | [Availability](./09.%20Availability/README.md) | Nines & availability tiers, redundancy, failover, monitoring | 6 |
| 10 | [SPOF](./10.%20SPOF/README.md) | Identifying SPOFs, redundancy, LB, replication, geo-distribution | 5 |
| 11 | [CAP Theorem](./11.%20CAP%20Theorem/README.md) | Consistency/availability/partition tolerance, CP vs AP, PACELC | 4 |

### Databases & Data Distribution

| Day | Concept | Key Topics | Diagrams |
|---|---|---|---|
| 12 | [SQL vs NoSQL](./12.%20SQL%20vs%20NoSQL/README.md) | Data model, schema, scaling, query language, transactions, use cases | 6 |
| 13 | [ACID Transactions](./13.%20ACID%20Transactions/README.md) | Atomicity, consistency, isolation levels, durability (WAL) | 8 |
| 14 | [Database Indexes](./14.%20Database%20Indexes/README.md) | B-trees, clustered vs non-clustered, composite indexes, trade-offs | 9 |
| 15 | [Database Sharding](./15.%20Database%20Sharding/README.md) | Range/hash/directory/geo sharding, rebalancing, cross-shard queries | 5 |
| 16 | [Consistent Hashing](./16.%20Consistent%20Hashing/README.md) | Hash ring, minimal remapping, virtual nodes, Python implementation | 11 |
| 17 | [CDC](./17.%20CDC/README.md) | Log-based vs trigger vs polling CDC, Debezium + Kafka, use cases | 6 |

### Caching & Content Delivery

| Day | Concept | Key Topics | Diagrams |
|---|---|---|---|
| 18 | [Caching](./18.%20Caching/README.md) | Cache types & layers, invalidation, eviction, stampede, penetration | 1 |
| 19 | [Caching Strategies](./19.%20Caching%20Strategies/README.md) | Read-through, cache-aside, write-through, write-around, write-back | 6 |
| 20 | [Cache Eviction Policies](./20.%20Cache%20Eviction%20Policies/README.md) | LRU, LFU, FIFO, random, MRU, TTL, two-tiered caching | 7 |
| 21 | [CDN](./21.%20CDN/README.md) | Edge servers, PoPs, cache hits/misses, use cases, providers | 3 |

### Traffic Control & Messaging

| Day | Concept | Key Topics | Diagrams |
|---|---|---|---|
| 22 | [Rate Limiting Algorithms](./22.%20Rate%20Limiting%20Algorithms/README.md) | Token bucket, leaky bucket, fixed window, sliding log, sliding counter | 11 |
| 23 | [Message Queues](./23.%20Message%20Queues/README.md) | Producers/consumers/brokers, point-to-point vs pub/sub, DLQs, Kafka/RabbitMQ/SQS | 4 |
| 24 | [Bloom Filters](./24.%20Bloom%20Filters/README.md) | Bit array + hash functions, false positives, real-world uses | 8 |
| 25 | [Idempotency](./25.%20Idempotency/README.md) | Idempotency keys, unique constraints, optimistic locking, retries | 6 |

### Concurrency, Real-Time & Data Processing

| Day | Concept | Key Topics | Diagrams |
|---|---|---|---|
| 26 | [Concurrency vs Parallelism](./26.%20Concurrency%20vs%20Parallelism/README.md) | Context switching vs multi-core execution, combinations, examples | 7 |
| 27 | [Long Polling vs WebSockets](./27.%20Long%20Polling%20vs%20WebSockets/README.md) | HTTP limits, long polling, WebSocket handshake, SSE/MQTT alternatives | 5 |
| 28 | [Stateful vs Stateless Architecture](./28.%20Stateful%20vs%20Stateless%20Architecture/README.md) | Session stickiness, stateless scaling, JWT/external state stores | 4 |
| 29 | [Batch vs Stream Processing](./29.%20Batch%20vs%20Stream%20Processing/README.md) | Batch vs stream, latency trade-offs, Spark/Flink/Kafka Streams | 5 |
| 30 | [Geohashing](./30.%20Geohashing/README.md) | Base32 encoding, precision levels, proximity search, edge cases | 6 |

---

## 🗓️ 30-Day Checklist

- [ ] **Day 1** — [APIs](./01.%20APIs/README.md)
- [ ] **Day 2** — [API Gateways](./02.%20API%20Gateways/README.md)
- [ ] **Day 3** — [JWTs](./03.%20JWTs/README.md)
- [ ] **Day 4** — [Webhooks](./04.%20Webhooks/README.md)
- [ ] **Day 5** — [REST vs GraphQL](./05.%20REST%20vs%20GraphQL/README.md)
- [ ] **Day 6** — [Load Balancing](./06.%20Load%20Balancing/README.md)
- [ ] **Day 7** — [Proxy vs Reverse Proxy](./07.%20Proxy%20vs%20Reverse%20Proxy/README.md)
- [ ] **Day 8** — [Scalability](./08.%20Scalability/README.md)
- [ ] **Day 9** — [Availability](./09.%20Availability/README.md)
- [ ] **Day 10** — [SPOF](./10.%20SPOF/README.md)
- [ ] **Day 11** — [CAP Theorem](./11.%20CAP%20Theorem/README.md)
- [ ] **Day 12** — [SQL vs NoSQL](./12.%20SQL%20vs%20NoSQL/README.md)
- [ ] **Day 13** — [ACID Transactions](./13.%20ACID%20Transactions/README.md)
- [ ] **Day 14** — [Database Indexes](./14.%20Database%20Indexes/README.md)
- [ ] **Day 15** — [Database Sharding](./15.%20Database%20Sharding/README.md)
- [ ] **Day 16** — [Consistent Hashing](./16.%20Consistent%20Hashing/README.md)
- [ ] **Day 17** — [CDC](./17.%20CDC/README.md)
- [ ] **Day 18** — [Caching](./18.%20Caching/README.md)
- [ ] **Day 19** — [Caching Strategies](./19.%20Caching%20Strategies/README.md)
- [ ] **Day 20** — [Cache Eviction Policies](./20.%20Cache%20Eviction%20Policies/README.md)
- [ ] **Day 21** — [CDN](./21.%20CDN/README.md)
- [ ] **Day 22** — [Rate Limiting Algorithms](./22.%20Rate%20Limiting%20Algorithms/README.md)
- [ ] **Day 23** — [Message Queues](./23.%20Message%20Queues/README.md)
- [ ] **Day 24** — [Bloom Filters](./24.%20Bloom%20Filters/README.md)
- [ ] **Day 25** — [Idempotency](./25.%20Idempotency/README.md)
- [ ] **Day 26** — [Concurrency vs Parallelism](./26.%20Concurrency%20vs%20Parallelism/README.md)
- [ ] **Day 27** — [Long Polling vs WebSockets](./27.%20Long%20Polling%20vs%20WebSockets/README.md)
- [ ] **Day 28** — [Stateful vs Stateless Architecture](./28.%20Stateful%20vs%20Stateless%20Architecture/README.md)
- [ ] **Day 29** — [Batch vs Stream Processing](./29.%20Batch%20vs%20Stream%20Processing/README.md)
- [ ] **Day 30** — [Geohashing](./30.%20Geohashing/README.md)

---

## 🔗 Where These Concepts Show Up

| Concept | Applied in |
|---|---|
| Rate Limiting Algorithms (Day 22) | [API Rate Limiter](../HLD%20Real%20World%20Designs/02.%20API%20Rate%20Limiter/README.md) |
| Message Queues (Day 23) | [Multi-Channel Notification System](../HLD%20Real%20World%20Designs/04.%20Multi-Channel%20Notification%20System/README.md), [Distributed Logging](../HLD%20Real%20World%20Designs/05.%20Distributed%20Logging/README.md) |
| Long Polling vs WebSockets (Day 27) | [WhatsApp Messaging](../HLD%20Real%20World%20Designs/07.%20WhatsApp%20Messaging/README.md), [Stock Trading Platform](../HLD%20Real%20World%20Designs/15.%20Stock%20Trading%20Platform/README.md) |
| Geohashing (Day 30) | [Ride-Hailing (Uber)](../HLD%20Real%20World%20Designs/10.%20Ride-Hailing%20%28Uber%29/README.md), [Google Maps Navigation](../HLD%20Real%20World%20Designs/11.%20Google%20Maps%20Navigation/README.md) |
| Idempotency (Day 25) | [Payment Processing](../HLD%20Real%20World%20Designs/14.%20Payment%20Processing/README.md) |
| CDN (Day 21) | [YouTube Video Streaming](../HLD%20Real%20World%20Designs/09.%20YouTube%20Video%20Streaming/README.md) |

See also: [HLD Real World Designs](../HLD%20Real%20World%20Designs/README.md) · [System Design Framework](../HLD/03.%20System%20Design%20Framework/Readme.md) · [Scaling](../HLD/01.%20Scaling/Readme.md)

---

## 📁 Folder Layout

```
30 Days 30 Concepts in System Design/
├── README.md                      ← you are here
├── 01. APIs/
│   ├── README.md                  ← full notes (TOC, sections, diagrams, code)
│   └── images/                    ← 00-cover + numbered diagrams in reading order
├── 02. API Gateways/
└── ...
```

<sub>Content adapted for personal study from the free AlgoMaster articles: https://blog.algomaster.io/</sub>
