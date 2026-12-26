---
name: be-eng
disable-model-invocation: true
description: Backend specialist for sw-eng routing or explicit be-eng requests covering APIs, databases, idempotency, server resources, NestJS, Spring Boot, Redis, SQS, RabbitMQ, Kafka, Firebase, AWS, Azure, GCP and Cloudflare.
---

# Backend engineering

If selected implicitly for implementation before [sw-eng](../sw-eng/SKILL.md), apply the router first. Proceed directly when explicitly requested or already routed. Apply [shared rules](../sw-eng/references/general.md) once.

- Framework, cache, queue or streaming behavior → apply [capability checks](../sw-eng/references/stacks.md) and the affected stack guides.
- Work queues, consumers or broker replacement → apply [queue contracts](references/queues.md) and the selected provider guidance.
- Writes, retries, webhooks or asynchronous delivery → [idempotency and recovery](references/idempotency.md)
- Schema, consistency, queries, migrations or DB settings → [database design](references/database.md)
- Throughput, memory, batches, caching or pools → [server resources](references/runtime.md) and [measurement](../sw-eng/references/performance.md)
- Changes to UI behavior → also apply [fe-eng](../fe-eng/SKILL.md) once.

## Boundaries and contracts

1. Specify who may change which resource in each state. Assign write ownership to a module and keep atomic invariants together. Weigh independent deployment and isolation against distributed consistency costs.
2. Validate shape, size, ranges and allowed fields at ingress. Derive identity from trusted server context. Check tenant and object permissions on reads, batches, cache hits and replays. Parameterize queries and allowlist dynamic identifiers.
3. Keep transaction and failure boundaries in the use case. Isolate domain rules from HTTP and ORM types. Select response fields explicitly and return stable error codes, retry guidance and safe explanations.
4. Correlate requests through completion. Observe failure rates, latency, dependency errors and backlog. Keep secrets and raw personal data out of logs and bound metric label cardinality.
5. Test relevant failure cases including cross-tenant access, stale writes and dependency timeouts. Verify persisted state and external effects.

See [Azure domain analysis](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis).
