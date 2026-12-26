# Idempotency and recovery

## Identify the intent

- Define the effect of repeating the same intent. Even a state replacement may duplicate notifications, charges or version increments. For order creation, preserve one client-generated key across retries. Two identical payloads can represent separate orders.
- Scope uniqueness by authenticated tenant, caller, operation and key. Store a versioned fingerprint of canonical semantic input. Bound key length and storage. Reject reuse with a different fingerprint according to the conflict contract.
- Publish retention and expiry behavior based on retry windows, delayed delivery and offline recovery. Use a separate business uniqueness constraint when duplicates must remain impossible beyond key expiry.

## Choose the consistency boundary

**Short local writes.** Atomically claim a unique key, change domain state and persist a replayable outcome plus any outbox record in one transaction. Avoid check-then-insert races. A competing request should wait and read the committed outcome in a fresh snapshot or receive bounded retry guidance. Leave a failed transaction before querying again. Recheck access before replaying the same resource identity and equivalent result. Distinguish rollback from a lost response after commit.

**Long jobs and external calls.** Persist a job and its delivery event together. Return a status lookup for pending work. Guard worker updates with a lease and ownership version to reject stale completions. Protect external effects separately. Propagate a stable operation key to the provider. Reconcile uncertain outcomes before retrying. When neither deduplication nor lookup is possible, pause automatic execution and retain an unresolved record for recovery.

**Events.** A crash after publication but before marking an outbox row can cause redelivery. Commit consumer-specific event IDs with local changes and acknowledge after commit. Use entity versions to distinguish gaps and stale events when order matters. Retry transient failures in one layer with deadlines, attempt limits, exponential backoff and jitter. Provide isolation and replay after exhaustion.

## Replays and derived state

Trace the same business operation across producers, brokers, consumers, the authoritative store and derived caches. Distinguish operation IDs from event IDs and transport delivery handles. Include the logical consumer in the deduplication scope. Keep the record through permitted replay and recovery windows or enforce a permanent business constraint. A cache with expiring or evictable entries cannot be the only guard for irreversible effects.

For a historical rebuild, write into a separate projection or generation and suppress external side effects. Reconcile counts, versions and missing events before switching readers. Test a late older event after a newer write and a retry after deduplication storage expires.

## Regression scenarios

Synchronize concurrent requests with a barrier or controlled fault. Verify one business record and one logical effect. Test lost responses, mismatched payloads, tenant isolation, expiry, duplicate events and worker termination immediately after provider success.

See [AWS idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) and [transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html).
