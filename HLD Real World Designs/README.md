# 🏗️ HLD Real-World System Designs

Fifteen end-to-end system design case studies, each worked through the same interview-style framework: **requirements → capacity estimation → API design → high-level design → deep dives**. Every note is a self-contained Markdown file with all diagrams stored locally.

> Source: the free system design handbooks published by [Sweet Codey](https://sweetcodey.com/free-resources/). Each note links back to its original article.

---

## 🖼️ Gallery

<table>
<tr>
<td align="center" width="33%"><a href="./01.%20TinyURL%20Link%20Shortening/README.md"><img src="./01.%20TinyURL%20Link%20Shortening/images/00-cover.jpg" width="220" alt="TinyURL Link Shortening"><br><b>01. TinyURL Link Shortening</b></a></td>
<td align="center" width="33%"><a href="./02.%20API%20Rate%20Limiter/README.md"><img src="./02.%20API%20Rate%20Limiter/images/00-cover.jpg" width="220" alt="API Rate Limiter"><br><b>02. API Rate Limiter</b></a></td>
<td align="center" width="33%"><a href="./03.%20OTP%20Service/README.md"><img src="./03.%20OTP%20Service/images/00-cover.jpg" width="220" alt="OTP Service"><br><b>03. OTP Service</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./04.%20Multi-Channel%20Notification%20System/README.md"><img src="./04.%20Multi-Channel%20Notification%20System/images/00-cover.jpg" width="220" alt="Multi-Channel Notification System"><br><b>04. Multi-Channel Notification System</b></a></td>
<td align="center" width="33%"><a href="./05.%20Distributed%20Logging/README.md"><img src="./05.%20Distributed%20Logging/images/00-cover.jpg" width="220" alt="Distributed Logging"><br><b>05. Distributed Logging</b></a></td>
<td align="center" width="33%"><a href="./06.%20Instagram%20News%20Feed/README.md"><img src="./06.%20Instagram%20News%20Feed/images/00-cover.jpg" width="220" alt="Instagram News Feed"><br><b>06. Instagram News Feed</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./07.%20WhatsApp%20Messaging/README.md"><img src="./07.%20WhatsApp%20Messaging/images/00-cover.jpg" width="220" alt="WhatsApp Messaging"><br><b>07. WhatsApp Messaging</b></a></td>
<td align="center" width="33%"><a href="./08.%20Social%20Media%20Search/README.md"><img src="./08.%20Social%20Media%20Search/images/00-cover.jpg" width="220" alt="Social Media Search"><br><b>08. Social Media Search</b></a></td>
<td align="center" width="33%"><a href="./09.%20YouTube%20Video%20Streaming/README.md"><img src="./09.%20YouTube%20Video%20Streaming/images/00-cover.jpg" width="220" alt="YouTube Video Streaming"><br><b>09. YouTube Video Streaming</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./10.%20Ride-Hailing%20%28Uber%29/README.md"><img src="./10.%20Ride-Hailing%20%28Uber%29/images/00-cover.jpg" width="220" alt="Ride-Hailing (Uber)"><br><b>10. Ride-Hailing (Uber)</b></a></td>
<td align="center" width="33%"><a href="./11.%20Google%20Maps%20Navigation/README.md"><img src="./11.%20Google%20Maps%20Navigation/images/00-cover.jpg" width="220" alt="Google Maps Navigation"><br><b>11. Google Maps Navigation</b></a></td>
<td align="center" width="33%"><a href="./12.%20Airbnb%20Booking/README.md"><img src="./12.%20Airbnb%20Booking/images/00-cover.jpg" width="220" alt="Airbnb Booking"><br><b>12. Airbnb Booking</b></a></td>
</tr>
<tr>
<td align="center" width="33%"><a href="./13.%20Online%20Shopping%20and%20Checkout/README.md"><img src="./13.%20Online%20Shopping%20and%20Checkout/images/00-cover.jpg" width="220" alt="Online Shopping and Checkout"><br><b>13. Online Shopping and Checkout</b></a></td>
<td align="center" width="33%"><a href="./14.%20Payment%20Processing/README.md"><img src="./14.%20Payment%20Processing/images/00-cover.jpg" width="220" alt="Payment Processing"><br><b>14. Payment Processing</b></a></td>
<td align="center" width="33%"><a href="./15.%20Stock%20Trading%20Platform/README.md"><img src="./15.%20Stock%20Trading%20Platform/images/00-cover.jpg" width="220" alt="Stock Trading Platform"><br><b>15. Stock Trading Platform</b></a></td>
</tr>
</table>

---

## 📚 Designs by Category

Ordered as a suggested study path: start with the reusable building blocks, then move to larger product systems.


### Core Building Blocks

| # | Design | Key Deep Dives | Diagrams |
|---|---|---|---|
| 01 | [TinyURL Link Shortening](./01.%20TinyURL%20Link%20Shortening/README.md) | Collision handling, counters + ZooKeeper, Base62 encoding, 301 redirects | 20 |
| 02 | [API Rate Limiter](./02.%20API%20Rate%20Limiter/README.md) | Token/Leaky bucket, fixed & sliding windows, race conditions | 24 |
| 03 | [OTP Service](./03.%20OTP%20Service/README.md) | OTP generation/verification, cache choice, storage & in-transit security, HA | 12 |
| 04 | [Multi-Channel Notification System](./04.%20Multi-Channel%20Notification%20System/README.md) | Multi-channel fan-out, decoupling with queues, data modeling | 23 |
| 05 | [Distributed Logging](./05.%20Distributed%20Logging/README.md) | Correlation IDs, Kafka buffering, Flink processing, Protobuf/Avro | 15 |

### Social, Messaging & Media

| # | Design | Key Deep Dives | Diagrams |
|---|---|---|---|
| 06 | [Instagram News Feed](./06.%20Instagram%20News%20Feed/README.md) | Feed generation, likes, media processing, pre-signed URLs | 19 |
| 07 | [WhatsApp Messaging](./07.%20WhatsApp%20Messaging/README.md) | WebSockets, message & online status, group messages, E2E encryption | 31 |
| 08 | [Social Media Search](./08.%20Social%20Media%20Search/README.md) | Fuzzy search, ranking, query correction, Elasticsearch | 14 |
| 09 | [YouTube Video Streaming](./09.%20YouTube%20Video%20Streaming/README.md) | Video upload pipeline, HLS encoding, adaptive streaming | 22 |

### Location-Based Systems

| # | Design | Key Deep Dives | Diagrams |
|---|---|---|---|
| 10 | [Ride-Hailing (Uber)](./10.%20Ride-Hailing%20%28Uber%29/README.md) | Driver matching, live ride tracking, geo-indexing, routing | 50 |
| 11 | [Google Maps Navigation](./11.%20Google%20Maps%20Navigation/README.md) | Map tile rendering, routing, HMM map matching, Douglas-Peucker | 31 |

### Commerce & Fintech

| # | Design | Key Deep Dives | Diagrams |
|---|---|---|---|
| 12 | [Airbnb Booking](./12.%20Airbnb%20Booking/README.md) | Property search, booking flow, concurrent booking updates | 19 |
| 13 | [Online Shopping and Checkout](./13.%20Online%20Shopping%20and%20Checkout/README.md) | Cart & checkout, inventory consistency, search, recommendations | 31 |
| 14 | [Payment Processing](./14.%20Payment%20Processing/README.md) | Idempotency, auditing, PCI DSS, securing card data, no data loss | 25 |
| 15 | [Stock Trading Platform](./15.%20Stock%20Trading%20Platform/README.md) | Order matching, connection choices, fan-out scaling, order state machine | 27 |

---

## 🧭 How Each Design Is Structured

| Step | What it covers | Why it matters in an interview |
|---|---|---|
| **1. Introduction** | What the system is and why it exists | Shows you understand the problem space |
| **2. Requirements** | Functional and non-functional requirements | Scopes the problem and sets the success criteria |
| **3. Capacity Estimation** | DAU/MAU, throughput, storage, memory, bandwidth | Drives decisions about sharding, caching and replication |
| **4. API Design** | Endpoints, HTTP methods, request and response bodies | Defines the contract between clients and services |
| **5. High-Level Design** | Services, data flow, diagrams for each requirement | The core architecture |
| **6. Deep Dives** | Database selection, data modeling, the hard parts | Where you show depth and reason through trade-offs |

See also: [System Design Framework](../HLD/03.%20System%20Design%20Framework/Readme.md) · [Back of the Envelope Estimation](../HLD/02.%20Back%20Of%20the%20Envelope%20Estimation/Readme.md) · [Scaling](../HLD/01.%20Scaling/Readme.md)

---

## 📁 Folder Layout

```
HLD Real World Designs/
├── README.md                      ← you are here
├── 01. TinyURL Link Shortening/
│   ├── README.md                  ← full notes (TOC, sections, diagrams)
│   └── images/                    ← 00-cover.jpg + numbered diagrams in reading order
├── 02. API Rate Limiter/
└── ...
```

<sub>Content adapted for personal study from Sweet Codey's free resources: https://sweetcodey.com/free-resources/</sub>
