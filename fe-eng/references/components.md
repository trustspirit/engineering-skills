# Component reuse and state ownership

1. Search by name and role. Inspect design system APIs, consumers, keyboard and error behavior and platform support. Reuse suitable components and compose small differences.
2. Primitives own semantics, keyboard behavior and tokens. Shared patterns own recurring interaction. Features own business policy and data access. Avoid dependencies from shared controls to a screen's router, API or store.
3. Extract shared behavior when consumers share reasons to change and accessibility contracts. Similar appearance alone is insufficient. Delete and refund confirmations can share dialog mechanics and focus restoration while refund limits and approvals stay local.
4. Use explicit variants or state types for exclusive modes and slots or children for content. Revisit responsibilities when conflicting boolean flags proliferate. Test representative variants and existing consumers after public API changes.
5. Put shareable filters and pagination in URLs, server responses in query caches, unsaved input in forms and transient state near its owner. Derive computed values and avoid mirrored sources of truth.
6. Cancel stale requests or guard responses by generation. Define optimistic rollback and concurrent edit handling. Show pending feedback and preserve the server's idempotency key across retries of one intent. UI locking alone cannot prevent duplicate server effects.
7. Distinguish loading, empty, filtered empty, partial failure, permission denial and success where applicable. Preserve input on errors and offer recovery. Test roles, accessible names, keyboard interaction, long translations and visual regressions across consumers.

See [Thinking in React](https://react.dev/learn/thinking-in-react) and [GOV.UK contribution criteria](https://design-system.service.gov.uk/community/contribution-criteria/).
