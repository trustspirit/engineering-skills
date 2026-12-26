# Shared engineering rules

Apply these rules even when a specialist is invoked directly. For architecture, ownership or deployment decisions, read [system design](system-design.md). For technology-dependent choices, follow [stack selection and documentation](stacks.md). Read each document once.

## Before changing code

- Distinguish design, review, diagnosis and implementation. Check repository instructions, nearby code, public contracts, tests and commands. Keep design and review requests read-only unless implementation is requested.
- Define success as observable behavior. For example, losing a response must still leave one order. Reproduce a defect before fixing it where possible.
- Check consequential assumptions against code and examples. Ask about unresolved choices that affect data loss or compatibility. State reasonable assumptions for small reversible decisions.
- Prefer the simplest solution that meets the requirement. Defer speculative configuration, abstractions and dependencies. Tie every change to the request or verification. Avoid unrelated refactors and formatting. Clean up unused code introduced by this change.
- For multi-step work, pair each step with a check. Keep small tasks brief.

## Implementation and verification

- Assign ownership of data and rules that change together. Separate policy from external I/O. Validate boundary inputs. Search for existing solutions and share behavior when its meaning and reasons to change align.
- For public contract changes, check consumers, defaults, missing versus null values, units, time zones, error codes and mixed-version deployments. Plan rollout, stop conditions and recovery for hard-to-reverse changes.
- Define resource ownership, lifetime, size and concurrency bounds, including failure and cancellation cleanup. Apply [measurement](performance.md) to suspected leaks, large workloads, performance requests and material changes to hot paths.
- Use [diagnosis](diagnosis.md) for regressions, incidents and unexplained slowdowns. Test pure rules in isolation, storage and network boundaries through integration, and critical workflows through observable behavior.
- Review the final diff. Run relevant tests, type checks, lint and builds on the current revision. Inspect exit codes, skipped cases and actual output. Distinguish existing failures from new ones.
- Report decisions, evidence, unverified behavior and uncertainty. In reviews, prioritize findings by impact and include location, trigger, consequence and a regression check.
