# Redis

Start with [environment and capability checks](../stacks.md). Identify the actual engine or compatible service, client, topology, read routing, persistence, eviction settings and failover model. Check command support and cluster key placement before relying on multi-key atomicity.

## Correctness first

- Classify data as disposable cache, coordination state or authoritative state. Name the durable owner, acceptable staleness and behavior on miss, timeout, eviction and failover. Isolate incompatible durability or eviction needs. A lost cache entry must never authorize a transaction or permit a second charge.
- For cache-aside, scope keys by tenant, permission-sensitive context, input and schema version. Bound freshness and invalidate after successful source writes. A reader can fetch old data before commit and refill after invalidation. For sensitive reads, bypass the cache or check an authoritative version. Use versioned keys or a guarded refresh where appropriate. Plan repair for missed invalidations.
- Prefer a supported atomic operation for a single invariant. A pipeline alone only batches commands. For a lease, use atomic acquisition with expiry, unique ownership and conditional release. A paused holder can resume after expiry. Enforce a version or fencing check at the protected resource when stale writes matter. Keep durable [idempotency](../../../be-eng/references/idempotency.md) for irreversible effects.

## Performance and failure checks

- Bound key cardinality, value size, pipeline size, connections and request deadlines. Budget memory for overhead, replication and persistence. Inspect hot keys, latency, hit rate, evictions, expirations and origin load. Coalesce simultaneous misses and stagger expiration within the freshness budget.
- Limit fallback traffic during cache outages. Test cold starts, stale refill, tenant isolation, eviction, lease expiry and failover as applicable. Verify the source of truth remains correct even when Redis is unavailable.

Official starting points include [cache-aside](https://redis.io/docs/latest/develop/use-cases/cache-aside/), [eviction](https://redis.io/docs/latest/develop/reference/eviction/), [replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/) and [locks](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/). Check the managed provider's differences.
