# Performance and memory verification

1. Select a user action or request. Find latency, throughput and memory budgets for the existing SLO, devices and data scale. When targets are missing, establish a baseline and label proposed targets as assumptions.
2. Hold versions, build mode, data distribution, device, network, concurrency, arrival rate, repetitions and duration constant. Separate cold starts from warm runs. Begin with low load in an authorized environment. Stop if errors or saturation become unsafe.
3. Use browser waterfalls and server traces to separate queuing, transfer, database, serialization and rendering time. Avoid double-counting parallel spans. Compare success and error latency distributions, throughput, error rate, CPU and backlog. Preserve raw observations for small samples. Never average instance percentiles.
4. For memory, stabilize, repeat a workload, allow cleanup and repeat again. Compare peaks and retained growth separately. Distinguish allocation rate, live objects, GC time and RSS. Confirm retention paths before diagnosing a leak. Protect heap dumps as potentially sensitive data.
5. Change one suspected bottleneck and repeat the workload. Compare correctness, freshness, recovery, accessibility and resource trade-offs. Treat gains smaller than run-to-run variation as inconclusive.
6. Record commands, environment, samples, before and after values with units, side effects and regression checks. When measurement is unavailable, distinguish observations from hypotheses and provide a reproducible procedure.

See Google SRE on [monitoring](https://sre.google/sre-book/monitoring-distributed-systems/) and [overload](https://sre.google/sre-book/handling-overload/).
