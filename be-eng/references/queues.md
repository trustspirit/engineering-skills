# Replaceable work queues

Choose the queue from the requested target and the actual deployment. AWS hosting alone does not imply SQS. Inspect infrastructure, bindings, SDKs and runtime configuration. For a new choice, compare ordering needs, routing, operational ownership, reliability, throughput and cost. Read the [SQS](../../sw-eng/references/stacks/sqs.md) or [RabbitMQ](../../sw-eng/references/stacks/rabbitmq.md) guide for the selected provider. Read both for a migration.

## Keep the business contract stable

- Reuse the existing messaging boundary. Keep the business handler independent of SDK types. Preserve the logical event ID, operation ID, schema version, payload and required ordering key across retries and broker changes. Keep delivery handles, credentials, routing configuration and retry bookkeeping in the adapter.
- Distinguish acceptance by the broker from completion by the consumer. Define durable success, retryable failure and terminal failure. Map these outcomes to provider-specific actions after the business transaction. Use [idempotency and outbox patterns](idempotency.md) where needed. A provider switch must preserve the same logical consumer identity and deduplication store.
- Define ordering scope, maximum outstanding bytes and messages, retry budget, failure isolation and replay procedure. If a target cannot satisfy an invariant, redesign the flow or block that cutover. Avoid implementing a second adapter unless the task needs it.

| Concern | Amazon SQS | RabbitMQ with AMQP 0-9-1 |
|---|---|---|
| Publish | Check send results per entry | Check publisher confirms and routing outcomes |
| Complete work | Delete with a receipt handle or follow the trigger contract | Acknowledge the delivery tag on the receiving channel |
| Retry | Visibility expiry or managed retry | Explicit retry policy, negative acknowledgment or redelivery on channel loss |
| Per-key order | FIFO message groups | Stable routing to serialized processing with sequence checks where needed |
| Isolate failures | Redrive policy and dead-letter queue | Dead-letter exchange, bindings and target queue with verified delivery guarantees |

## Replace a broker safely

1. Run the same contract scenarios against each adapter in isolation. Test invalid routing, duplicate publication, commit followed by lost acknowledgment, poison messages, reordering and replay. Verify durable effects and bounded resource usage.
2. Choose a cutover boundary. Prefer pausing producers, draining the old path and reconciling outstanding work before switching. Include in-flight, delayed, dead-lettered and pending outbox messages. If overlap is necessary, coordinate publication through durable state and deduplicate across both paths. Preserve per-key sequencing across the transition.
3. Compare accepted IDs with completed, pending and isolated IDs. Monitor age, backlog, duplicate effects, gaps and failures. On mismatch, stop expansion and account for target-only work before reverting routing. Keep old infrastructure until the replay and rollback windows close. Follow [operational readiness](../../sw-eng/references/operations.md).
