# SIS 4 forecast

The Week 12 server uses three request slots instead of five. The service time stays at 50 ms for both routes. At low load, a Locust user completes a request in about 50 ms and then waits an average of 1.0 s. This gives the following estimates before measurement.

| Quantity | Estimate |
| --- | ---: |
| Ideal server capacity | 3 / 0.05 = 60 req/s |
| Request rate per user below saturation | 1 / (1.0 + 0.05) = 0.95 req/s |
| Users needed to reach ideal capacity | 60 × (1.0 + 0.05) = 63 users |

| Concurrent users | Demand if response time stayed at 50 ms |
| ---: | ---: |
| 20 | 19.0 req/s |
| 50 | 47.6 req/s |
| 65 | 61.9 req/s |
| 90 | 85.7 req/s |
| 120 | 114.3 req/s |

I expect throughput to rise through 50 users and start to flatten around 65 users. At 90 and 120 users, throughput should remain near or slightly below 60 req/s while requests spend longer waiting for a slot. The rates in the second table are estimates under low-load latency. Once latency rises, each Locust user waits longer to finish the cycle and sends requests less frequently.

The 50-user run will be used to check the performance requirement. With 50 concurrent users issuing a 70% list and 30% item-detail mix, combined p95 must be below 100 ms, combined p99 below 200 ms and failed requests below 1% over at least 60 seconds at full load. The target generates a small JSON response for each of two fixed request paths. It uses no stored dataset or database.
