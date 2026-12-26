# Database design and operations

Identify engine, version, growth, workload mix, top queries, consistency and recovery targets. Verify engine-specific locking, isolation and indexing before adapting PostgreSQL examples.

## Modeling and correctness

- Specify identity, cardinality, writers, retention and deletion. Normalize relational data to avoid update anomalies. For replicated read models, define authority, lag tolerance and rebuild procedures. For documents, choose embedding or references based on atomic access and bounded growth.
- Enforce invariants with primary keys, business uniqueness, nullability, checks, foreign keys and deletion policies. Test null uniqueness, key reuse after soft deletion and cross-tenant references. Consider tenant-scoped composite keys. Preserve currency, exact amounts and rounding rules. Distinguish instants from local schedules.
- Validate positive quantities and decrement stock with a conditional atomic update. Check affected rows. Consider version checks for conflicting edits and consistent lock ordering or serializable transactions with whole-transaction retries for multi-row invariants. Keep external calls outside lock holds.

## Queries and indexes

- Record filters, sort order, projections and expected row counts. For recent orders per tenant, test an index on (tenant_id, created_at DESC, id DESC) with a matching composite cursor. Define pagination behavior under ties, inserts and mutable sort keys.
- Compare estimated and actual rows, loops, block reads, spills and waits on representative data. EXPLAIN ANALYZE executes the statement. Isolate side-effecting queries. Sequential scans can be appropriate for small tables.
- Project necessary columns and address N+1 queries with joins or batching while measuring row amplification. Inspect referencing-side indexes, redundancy, write amplification, storage and maintenance costs.

## Operations and migration

- Apply [server resource budgeting](runtime.md). Fit acquisition, lock and statement timeouts within request deadlines. Route reads requiring immediate consistency to a suitable source.
- Monitor maintenance, statistics, disk and log growth and replica lag. Match backup frequency and retention to acceptable loss. Time an isolated restore.
- Expand compatibly, capture new writes, backfill in resumable batches, reconcile, switch reads and retire old fields after old clients exit. Guard against overwriting concurrent writes. Check DDL locks, table rewrites, disk headroom, lag thresholds and rollback before rollout.

See PostgreSQL [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), [isolation](https://www.postgresql.org/docs/current/transaction-iso.html) and [plans](https://www.postgresql.org/docs/current/using-explain.html).
