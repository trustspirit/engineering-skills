# Shared engineering rules

Apply these rules even when a specialist is invoked directly. For architecture, ownership or deployment decisions, read [system design](system-design.md). For technology-dependent choices, follow [stack selection and documentation](stacks.md). Read each document once.

For implementation, follow the [delivery workflow](workflow.md) even on direct specialist entry. Assigned workers follow only their scoped steps and return results to the primary agent.

For any entry point, apply [security](security.md) to changes in identity, trust boundaries, data exposure, secrets, dependencies or deployment privileges, [operations](operations.md) to deployment and recovery risks, and [independent review](review.md) to reviews and high-risk changes. Assigned workers stay within their scope.

## Before changing code

- Distinguish design, review, diagnosis and implementation. Check repository instructions, nearby code, public contracts, tests and commands. Keep design and review requests read-only unless implementation is requested.
- Define success as observable behavior. For example, losing a response must still leave one order. Reproduce a defect before fixing it where possible.
- Check consequential assumptions against code and examples. Ask about unresolved choices that affect data loss or compatibility. State reasonable assumptions for small reversible decisions.
- Prefer the simplest solution that meets the requirement. Defer speculative configuration, abstractions and dependencies. Tie every change to the request or verification. Avoid unrelated refactors and formatting. Clean up unused code introduced by this change.
- For multi-step work, pair each step with a check. Keep small tasks brief.

## Reuse shared logic deliberately

- Trace existing callers, helpers, components and contract tests by behavior before adding a new implementation. Compare invariants, permissions, error handling and reasons to change.
- Put a shared business rule in its owning module. Keep transport, persistence and presentation differences in small adapters. For example, HTTP and queue handlers can call the same order transition while mapping failures to different responses. Client previews may reuse compatible pure rules while the server validates the final decision.
- Prefer composition and narrow interfaces. Keep superficially similar rules separate when they evolve independently. Avoid a catch-all utility module or a shared component with conflicting flags. For a changed shared contract, verify representative consumers and preserve distinct failure cases.

## Maintain tests with each change

Whenever writing or updating tests, review the existing tests for the affected behavior in the same change. Keep cleanup local to that scope.

1. **Inspect before adding.** Find related cases by behavior, including parameterized cases and regression tests. Compare preconditions, actions, observable outcomes and the boundary each test exercises. Run the affected suite before editing when feasible.
2. **Reuse or consolidate.** Update an existing case when its contract changes. Merge cases that catch the same failure under equivalent conditions. Use named parameterized cases when only inputs and expected values vary. Add a separate test for a distinct risk or setup. Keep failures independently diagnosable.
3. **Retire obsolete coverage.** Remove a test only when another case preserves its meaningful assertions or the supported contract has explicitly retired that behavior. Remove fixtures, mocks and helpers left unused after checking callers. A failing or flaky test needs diagnosis. If equivalence is uncertain, retain the case.
4. **Verify the result.** Rerun the affected suite and check discovery, skips and preserved outcomes. For a regression, confirm the retained case catches the original defect when practical. Explain material removals by naming the surviving coverage or retired requirement. Test counts and line coverage alone cannot establish equivalence.

For example, merge two identical sequential retry tests. Keep a concurrent retry test that exercises a database race and a browser test that verifies recovery after a lost response, even if all three expect one order.

## Implementation and verification

- Assign ownership of data and rules that change together. Separate policy from external I/O. Validate boundary inputs. Search for existing solutions and share behavior when its meaning and reasons to change align.
- For public contract changes, check consumers, defaults, missing versus null values, units, time zones, error codes and mixed-version deployments. Plan rollout, stop conditions and recovery for hard-to-reverse changes.
- Define resource ownership, lifetime, size and concurrency bounds, including failure and cancellation cleanup. Apply [measurement](performance.md) to suspected leaks, large workloads, performance requests and material changes to hot paths.
- Use [diagnosis](diagnosis.md) for regressions, incidents and unexplained slowdowns. Test pure rules in isolation, storage and network boundaries through integration, and critical workflows through observable behavior.
- Complete [final verification](verification.md) on the combined revision.
- Report decisions, evidence, unverified behavior and uncertainty. In reviews, prioritize findings by impact and include location, trigger, consequence and a regression check.
