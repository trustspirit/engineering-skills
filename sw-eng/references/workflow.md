# Delivery workflow

Use this workflow for implementation. Match the depth of planning and verification to the risk. Keep advisory and review requests read-only.

## Specify before implementation

Identify the user outcome, constraints and observable acceptance examples. Check existing specifications and tests. Resolve decisions that would change the contract. For a new system or high-risk change, document scope, exclusions, interfaces, failure behavior, operational constraints and rollout using the project's conventions. For a small feature, an inline example and a short plan are sufficient.

Use the [system design guide](system-design.md) where boundaries change. Define [security checks](security.md) for trust boundaries and [rollout and recovery](operations.md) for operational changes before coding. Break the work into independently verifiable behaviors. Decide whether [delegation](delegation.md) will help before assigning implementation or review. Settle shared interfaces before parallel edits.

## Select the loop

| Work | Sequence |
|---|---|
| New system or feature | Specify behavior → design boundaries → plan slices → apply test-driven development to each testable behavior |
| Defect | [Diagnose](diagnosis.md) → reproduce with a failing regression test where feasible → fix → rerun adjacent cases |
| Behavior-preserving refactor | Establish passing characterization tests → refactor in small steps → verify unchanged behavior |
| Performance or memory | [Measure a baseline](performance.md) → change one bottleneck → repeat under matching conditions and check correctness |
| UI | Specify states and interactions → test behavior → implement → inspect responsive layouts, accessibility and recovery |
| Trivial change | Make the smallest change and run a focused check |

For copy-only fixes, check the rendered text and accessible name. Expand validation if the wording changes behavior, layout or accessibility.

For mixed work, combine the relevant checks. A new form can use interaction tests for submission and browser inspection for layout.

## Test-driven development

1. **Red.** Inspect existing coverage using [test maintenance](general.md#maintain-tests-with-each-change). Update or add the smallest test for one missing behavior. Run it and confirm it fails for the intended reason. If it already passes, check whether the requirement is already met or the assertion misses the risk.
2. **Green.** Implement the smallest complete change that satisfies the contract. Run the focused test and relevant neighboring cases.
3. **Refactor.** Simplify code and consolidate redundant tests while preserving unique failure detection. Rerun the affected suite before taking the next slice.

When an executable test is impractical, specify an observable alternative before implementation and report what was actually checked. Do not claim an unobserved failing or passing run.

## Integrate and verify

Reconcile contributions against the same acceptance examples. For high-risk changes, apply [independent review](review.md) to the integrated diff. Resolve findings, then run [final verification](verification.md) on the combined revision. Report material gaps and residual risks.
