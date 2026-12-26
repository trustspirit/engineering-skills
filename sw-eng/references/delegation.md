# Selective subagent delegation

The primary agent owns the specification, routing, shared contracts, integration and final verification. Use native subagents when available and permitted by the environment and user. Keep working locally when unavailable.

## Decide when to delegate

- Delegate when independent work can proceed concurrently and justifies coordination cost, or when an independent review would materially reduce risk. Examples include investigating unrelated bottlenecks, implementing separate UI and API changes against an agreed contract, or reviewing a migration for data loss.
- Keep small changes, tightly coupled decisions, overlapping writes and sequential work on the primary agent. Resolve the dependency first, then reassess. A full-stack request alone does not require parallelism.
- Use the fewest workers needed. A reviewer should receive the acceptance criteria and evidence without being told what conclusion to reach.

## Assign and integrate

1. Give each worker a bounded objective, relevant skill and reference paths, agreed contract, allowed files or read-only scope, expected checks and return format. Supply essential context explicitly. Workers apply the assigned guidance directly without restarting the router or spawning more workers.
2. Assign one writer per file or shared artifact. Keep shared schema, generated output and lockfile changes under a single owner. Workers must respect the original permissions and surface contract conflicts before broadening scope.
3. Continue independent work locally. Ask workers to return findings, changed files, executed checks, failures and assumptions. Reconcile disagreements against the specification and actual code.
4. Inspect the combined diff and rerun integration and acceptance checks on the final state. A worker's success report is evidence about its own scope only. If a worker fails, recover the remaining work locally or reassign a narrower task.

For example, agree on retry semantics and response fields before splitting checkout work. Give the API worker [be-eng](../../be-eng/SKILL.md) and ownership of server code. Give the UI worker [fe-eng](../../fe-eng/SKILL.md) and ownership of form behavior. The primary agent verifies that a lost response followed by retry yields one order and one visible confirmation.
