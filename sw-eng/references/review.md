# Independent review

Use for review requests and before final verification of consequential changes. Prioritize authorization, sensitive data, payments, concurrency, destructive migrations, public contracts and failures that are difficult to reverse. A small local change usually needs only a focused diff check.

## Establish independence

For high-risk changes, request a read-only reviewer who did not implement the change when [delegation](delegation.md) is available and permitted. Provide the original requirements, acceptance examples, base and current revision or working diff, relevant files and environment constraints. Avoid leading conclusions. If unavailable, perform a separate self-review from the requirements and identify it as such. Assigned reviewers never delegate recursively.

## Inspect behavior

- Trace one successful path and one credible failure across the changed boundary. Compare the implementation to the contract. Check missing requirements, unintended changes, compatibility, cancellation, retries, races and data recovery.
- Apply [security](security.md) and [release checks](operations.md) when applicable. Inspect resource lifetime and latency risks. Look for unnecessary abstractions, duplicated behavior and opportunities to reuse existing components.
- Check whether tests would fail for the defect they claim to cover. Inspect removed assertions, redundant cases, skips and untested boundaries. Run safe, relevant checks if available.

## Resolve findings

Rank findings by impact and likelihood. Give file and line, trigger, observable consequence and the smallest useful regression check. Separate confirmed defects, uncertainty and optional improvements. If no defects are found, describe the scope and remaining gaps.

For implementation work, the primary agent verifies findings against code, fixes confirmed in-scope issues and reruns affected checks. Re-review material changes to high-risk paths. Report unresolved release risks. For review-only requests, return findings without editing.
