# Deployment and operational readiness

Use for changes to deployment, runtime configuration, storage, infrastructure, external contracts or failure recovery. Planning a rollout does not authorize a live deployment.

## Before rollout

- Identify the target environment, owner, previous known-good artifact and configuration, feature flags, service identities, secrets references and dependency versions. Check compatibility across old and new clients, servers, workers, events and data.
- Determine the failure radius, baseline and service objectives. Select concrete signals, observation window, stop conditions and a recovery owner from project evidence. If thresholds are unknown, state the gap. Avoid invented production limits.
- For state changes, apply the [migration guide](../../be-eng/references/database.md). Verify backups and restore procedures in isolation when relevant. Separate compatible expansion, resumable backfill, read switch and later destructive cleanup. Preserve a safe rollback window.

## During and after an authorized rollout

- Prefer an existing staged rollout or feature flag when risk warrants it. Check readiness, graceful shutdown, in-flight requests and worker draining. Compare canary and baseline under comparable load before widening exposure.
- Monitor user-visible success, errors, tail latency, memory, pool saturation, queue age, retries and domain invariants as relevant. Use correlated traces and redacted logs. Verify one critical journey and its recovery path with safe test data.
- Pause expansion on breached criteria. Follow the authorized runbook to disable a flag or restore compatible code and configuration. If persisted state is incompatible, protect writes and plan forward repair or verified restore. Reconcile duplicate events and external side effects separately.
- Verify recovery against the same signals, record residual risks and identify who will remove temporary flags and compatibility paths. Report separately what was planned, simulated and actually deployed.
