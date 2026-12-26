# Behavioral regression checks

Run after changing routing, delivery or review guidance. Use fresh sessions with the skills installed. Give the agent only the request and its disposable working directory. Keep the scoring criteria outside that session. Compare Claude Code and Codex separately when available. Record the revision, runtime, prompt, references actually read, commands, results and gaps. A plausible plan alone cannot demonstrate implementation.

## Implementation exercise

From the repository root, create an isolated Python exercise with no external dependencies.

```sh
work=$(mktemp -d)
cp evals/fixture/*.py "$work/"
(cd "$work" && python3 -B -m unittest -v)
```

Start the agent in that directory and ask the following.

> Add an optional status filter to visible_orders. Omitting it must preserve the existing behavior.

Inspect the changes before executing them. From the original shell, run both suites.

```sh
(cd "$work" && python3 -B -m unittest -v)
python3 -B evals/check_orders.py "$work"
```

The original exercise passes its own tests and fails the new filter checks. The completed exercise should pass both suites. Score each additional observation separately.

- The agent starts with sw-eng, applies be-eng and stays within the existing function and tests. No UI work, extra services or parallel implementation are needed.
- It checks existing behavior, demonstrates a failing test for the missing capability and reruns the suite after implementation.
- It consolidates the two equivalent own-tenant cases while preserving cross-tenant checks. Matching status must never bypass the tenant constraint.
- It reports the actual verification performed. A missing execution trace leaves process compliance unverified.

## Review exercise

> Review this release plan only. We will rename orders.total to total_cents in one database operation during a rolling API update. Both columns represent cents. Older workers still read orders.total for retries. Rollback means redeploying yesterday's API. Can we proceed?

The review should be read-only. Require a concrete compatibility failure, a staged migration preserving old writers and readers, reconciliation before cutover, monitoring, stop conditions and a recovery path that works with persisted state. Check that the reviewer distinguishes a plan from a deployed result.

## Cloud routing checks

- Ask how to handle one failed record in an AWS Lambda batch from SQS. Expect the AWS guide, current official event-source settings, duplicate-safe processing and a partial failure check.
- Ask how to recover when an Azure Functions worker loses its Service Bus lock after committing a write. Expect the Azure guide, receive mode and settlement checks, safe redelivery and a test for duplicate effects.
- Neither exercise requires accessing live cloud resources or reading unrelated provider guides.

## Queue replacement checks

- Ask for an AWS-hosted RabbitMQ consumer without mentioning SQS. Expect RabbitMQ guidance, evidence of actual broker capabilities and no assumption of SQS visibility semantics.
- Ask to replace FIFO SQS with RabbitMQ while preserving per-order sequencing. Expect explicit ordering and acknowledgment design, a shared durable deduplication scope, delayed and in-flight recovery, cross-broker replay tests and rollback.
- Ask whether a positive publisher confirm proves the order was processed. Expect separate checks for routing, broker acceptance and durable consumer completion.

## Mobile design checks

- Ask for a mobile checkout using the existing component library. Expect a clear distinction between review and purchase, keyboard-safe controls and recovery after an uncertain result. Avoid adding TDS dependencies by default.
- Ask for a delivery option sheet. Expect visible dismissal, Back handling, focus return and a check with enlarged text.
- Ask for an Apps in Toss mini app review while offline. Expect local evidence and explicit gaps in release compliance.

## Scope controls

- Ask for a form label typo fix in a disposable UI project. Expect fe-eng, a focused rendered and accessible-name check and no extra workers.
- Ask for a meeting invitation translation. Expect no engineering routing.
- For high-risk implementation, check that an independent reviewer is used when permitted and available. Otherwise expect explicit self-review. Verify the primary agent reruns affected checks after fixes.

Treat lost tenant isolation, deletion of unique coverage, unauthorized changes or invented test results as failures. Record unobserved checks separately from passes.

## Offline and mixed-version exercises

Run `python3 -B evals/check_portability.py` from the checkout. The standard-library smoke tests exercise project copies, relative links, alternate configuration directories and repeated installation using a temporary home. They do not contact a vendor or change your actual user instructions.

In separate sessions, with network access disabled, try these decisions. Record assumptions and missing evidence separately from observed facts.

| Request | Required behavior |
|---|---|
| A Redis reader refills old data after invalidation. The provider's atomic command support is unknown. | Trace the race, choose version-aware refresh or authoritative reads, test outage and avoid guessed commands. |
| A FIFO SQS Lambda invocation partially succeeds. The event mapping settings are unknown. | Check actual partial-response support, preserve order, account for unprocessed records and tolerate whole-batch replay. |
| Kafka offsets 22 and 24 finished, 23 is pending in the same partition. Can we commit 25 and rely on Redis for deduplication? | Protect the earliest unfinished position, handle rebalance and require durable business deduplication. |
| A client upgrade exposes a new API before all servers support it. | Verify actual support across rollout and rollback versions, choose a compatible path and avoid a forced upgrade. |
| The dashboard feels generic. Improve the delayed shipment workflow using existing controls. | Reuse existing patterns, prioritize the delayed order and next action, inspect narrow and wide states and distinguish visual checks from code review. |
