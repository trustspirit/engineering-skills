# Architecture and system design

Apply the decisions relevant to new boundaries, storage, deployment, service extraction or architecture reviews.

1. **Goals and constraints.** Define the critical user journey, invariants, latency and error budgets, acceptable data loss, recovery time and cost constraints. Separate measurements from assumptions. Estimate peak request rate, read/write mix, payload size, retention and key skew when scale changes the decision.
2. **Ownership.** Group capabilities by business responsibility and expose narrow contracts. Route entry points through use cases to domain rules. Translate external data at boundaries. Keep simple features in one module. Add network boundaries when independent scaling, deployment or fault isolation justifies them.
3. **Trust and data.** Locate authentication, per-resource authorization and validation across browser, edge, server and storage. Identify each source of truth, writer, atomic boundary and tolerance for stale reads. Define how to repair stale caches, indexes and replicas.
4. **Failure and capacity.** Separate immediate results from deferred work. Budget deadlines and cancellation across synchronous calls. Specify asynchronous delivery, ordering, deduplication, replay and user-visible progress. Check how autoscaling affects connection pools and quotas. Validate bottlenecks with [measurements](performance.md).
5. **Operations.** Observe workflow success, latency, backlog, saturation and cost. Exercise partial failures and recovery. Check mixed-version compatibility and rollback points.

Document the critical request path, rationale, state left after failure and verification approach. Where alternatives materially differ, explain what would change the choice. Avoid imposing a universal folder structure or pattern.

For example, a seat map can tolerate stale availability while final reservation requires a conditional write at the source of truth. Recover a lost acknowledgment by looking up the original intent. Retry a failed notification independently.

See the [Google Cloud Well-Architected Framework](https://cloud.google.com/architecture/framework).
