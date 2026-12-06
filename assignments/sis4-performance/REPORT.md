# SIS 4 performance test report

## Target and workload

The Week 12 server was changed from five concurrent request slots to three. Each GET still holds a slot for a 50 ms service delay and the response write. The two fixed paths return synthetic JSON and use no database or stored records. The workload models browsing with 70% `GET /items` requests and 30% `GET /items/42` requests. The mix comes from the handout and is an assumption. Each virtual user waits a uniformly random 0.5 to 1.5 seconds after receiving a response before sending its next request.

## Performance requirement

With 50 concurrent users issuing the stated list and detail mix, the combined p95 must be under 100 ms, p99 under 200 ms and error rate under 1% for at least 60 seconds at full load. The two fixed paths generate one JSON object per response and use zero stored records.

## Prediction

The [forecast](PREDICTION.md) was committed before running the test. Three slots divided by a 50 ms service delay give an upper bound of 60 req/s. At low load each user should generate about 0.95 req/s, giving an estimated saturation point of 63 users.

## Results

Locust ran each load level separately and reset its statistics after a 12-second warm-up at full user count. The measurement windows lasted 61.8 to 64.8 seconds. The numbers are from the `Aggregated` rows of the [Locust CSVs](results/). The error rate is failed requests divided by recorded requests. Percentiles cover both request paths together.

| Users | Throughput (req/s) | p50 (ms) | p95 (ms) | p99 (ms) | Error rate | Requests |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 19.10 | 52 | 63 | 85 | 0.00% | 1239 |
| 50 | 47.01 | 57 | 120 | 140 | 0.00% | 3000 |
| 65 | 57.96 | 110 | 190 | 230 | 0.00% | 3643 |
| 90 | 59.49 | 510 | 610 | 660 | 0.00% | 3738 |
| 120 | 59.56 | 1000 | 1100 | 1100 | 0.00% | 3681 |

The 50-user run recorded 3,000 requests over 63.8 seconds after warm-up. It missed the p95 limit by 20 ms. The p99 of 140 ms and the error rate of 0.00% met their limits. The overall performance requirement therefore failed.

## Saturation and the prediction gap

The server was already close to the plateau at 65 users. Going from 50 to 65 users added 10.95 req/s. Going from 65 to 90 added only 1.53 req/s, and going from 90 to 120 kept throughput near 60 req/s. Over the same range from 65 to 120, p95 climbed from 190 ms to 1,100 ms. This places the knee near 65 users, consistent with the estimate of 63. The 15-user gap between the 50- and 65-user steps limits how precisely it can be located.

The measured peak was 59.56 req/s, 0.44 req/s below the theoretical limit. The capacity estimate budgets exactly 50 ms per request slot. The handler also wakes after the sleep, builds the JSON and writes the response while holding the semaphore. Scheduling and HTTP handling therefore add time. The test did not measure their individual costs.

At 120 users, 114.3 req/s was the estimated demand if latency had stayed at 50 ms. Locust users wait for their current request and then pause, so growing latency reduces how often they send a new request. The measured throughput is the rate of completed samples in this closed-loop workload. Requests still in flight when the run stops may go uncounted.

## Conclusion

The knee is near 65 concurrent users and the saturated throughput is about 60 req/s. The p95 target was already missed at 50 users. In a real system, I would measure time spent waiting for a request slot separately from time spent holding it, then repeat the test in smaller steps between 50 and 70 users to locate the latency limit and the saturation point more precisely.

## AI appendix
The core idea, target modifications, test execution, and results are entirely my own, with AI used solely for assistance in breaking down the task, checking prerequisites, understanding Locust, Little's Law, and main metrics (throughput, percentiles, and the saturation knee), and structuring the report more formally. To avoid risks such as AI misreading or averaging percentile data, local resource contention, or unauthorized testing outside 127.0.0.1, I ran tests headlessly, verified every metric manually from the raw CSV output, improved the workflow by modeling capacity before running tests, and edited the AI's structured text for accuracy and conciseness
. A representative prompt used was: "Help me break down this Locust load test on a local semaphore-limited server, explain the main metrics and saturation knee without calculating percentiles, and organize my notes into a formal report while keeping my numbers unchanged."
