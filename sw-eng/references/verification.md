# Final verification

The primary agent owns verification of the integrated result. Scale checks to the change. For a trivial edit, inspect the diff and verify the affected behavior directly.

1. Map each acceptance example to a command, observable interaction or inspection. Include a relevant failure path. Check the final diff for unrelated edits, accidental generated files, exposed secrets and missing integration work.
2. Run the affected tests and applicable type checks, lint and builds on the final combined revision. Inspect actual output, exit codes, discovered cases, skips and unexpected warnings. Compare failures with the baseline. Rerun invalidated checks after fixes.
3. Exercise changed boundaries. Check server state and external effects for writes, rendered and keyboard behavior for UI, and [before and after measurements](performance.md) for performance claims. Use [operational readiness](operations.md) for rollout risk.
4. Resolve material [review findings](review.md) before claiming readiness. If a check is blocked, attempt a safe narrower check and state the remaining gap. Distinguish a local pass from production readiness.
5. Report the outcome, meaningful evidence and unresolved risks concisely. State whether any requested independent review or deployment actually occurred. Avoid claiming execution from a plan, another agent's report or a stale test run.
