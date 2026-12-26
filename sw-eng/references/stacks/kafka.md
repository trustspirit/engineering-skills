# Apache Kafka

Apply [environment checks](../stacks.md) separately to brokers, client libraries, framework wrappers, managed service and schema tooling. Determine group type, assignment, acknowledgment mode, effective settings and supported features. The offset guidance below assumes a conventional partition-based consumer group.

## Delivery and consistency

- Choose topic boundaries, event identity, schema compatibility, partition key and replay horizon from domain needs. Ordering is per partition. Check key skew, producer partitioning and key remapping before increasing partition count. Test mixed schema versions before removing fields.
- Check producer acknowledgments, retries, in-flight requests, replication and minimum in-sync replicas together. Producer idempotence covers eligible retries within its protocol scope. It cannot deduplicate an independently republished business event.
- For Kafka-to-Kafka processing, verify transaction support, atomic offset and output publication and downstream isolation before asserting exactly-once behavior. Database writes, calls and payments need their own [idempotency and recovery boundary](../../../be-eng/references/idempotency.md).
- Commit the next position to resume only after durable processing. For parallel processing, track each partition separately and never advance beyond an unfinished earlier record. For example, if 22 and 24 are durable but 23 is still running in the same partition and all prior work is complete, resume at 23. Protect 24 against replay. Account for gaps in delivered offsets. On partition revocation, stop new work for that assignment, drain or cancel within bounds and prevent stale workers from acknowledging or overwriting newer work.
- Classify transient and permanent failures. Bounded retries, retry topics or dead-letter handling must preserve the required ordering or explicitly reconcile gaps. Plan replay from retained history with compatible schemas and deduplication. Isolate projection rebuilds from live side effects.

## Capacity and checks

Bound fetch and producer buffers, batch sizes and concurrent work by bytes as well as records. Compare processing time with poll deadlines. Observe per-partition lag, event age, rebalance frequency, retry rate, throughput and memory. Test a rebalance mid-batch, crash between effect and commit, duplicate delivery and replay across a schema change.

Use the [Apache Kafka documentation](https://kafka.apache.org/documentation/) version selector for delivery semantics, producer and consumer configuration and the deployed client API. Verify framework-managed commits and provider-specific limits against their own documentation.
