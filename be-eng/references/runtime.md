# Server resource budgets

- Distinguish request rate from concurrency. Estimate average in-flight work at steady state as throughput times mean residence time in seconds. Test bursts and tail latency separately. Record queue wait and execution time.
- Sum peak simultaneous instances including rollout overlap × processes per instance × pool cap per process across services. Add batch and administrative connections. With a limit of 100, 20 reserved connections and ten equal application processes, the ceiling is eight each. Tune below the ceiling using acquisition wait and database saturation.
- PostgreSQL work_mem may apply to multiple sort or hash operations. Account for sessions, operators, hash multipliers, parallel workers, shared buffers and OS headroom. Investigate query plans and statistics before testing session-level adjustments for spills.
- Measure peaks across baseline usage, per-request working sets, queued payloads, caches, native buffers and headroom. Stream large results in bounded chunks. Honor backpressure and release cursors, streams and work on disconnect.
- Bound workers, queues and retries. Reject or defer excess traffic according to the contract. Propagate remaining deadlines and check for orphaned work after cancellation. Avoid accumulating all batch results in memory.
- Justify caches with hit rates and origin cost. Include permissions, version and filters in keys. Bound bytes and entries, define expiry, eviction and write invalidation, and coalesce simultaneous misses. TTL alone cannot cap peak memory.
- Under sustained load and slow dependencies, trace retention paths, RSS, GC pauses, threads, sockets and pool usage. After removing load, verify queue drainage and resource stabilization. Distinguish leaks from working sets before raising limits.

See [PostgreSQL resources](https://www.postgresql.org/docs/current/runtime-config-resource.html) and [Google SRE overload](https://sre.google/sre-book/handling-overload/).
