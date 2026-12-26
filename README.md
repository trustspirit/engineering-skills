# Engineering Skills

Three skills for Claude Code and Codex share one set of engineering rules. Implementation requests start with `sw-eng`, including changes to a single layer. Use `be-eng` or `fe-eng` directly when the scope is clear. All skill instructions are in English. Requests can be written in any language.

| Skill | Claude Code | Codex | Scope |
|---|---|---|---|
| [Software engineering](sw-eng/SKILL.md) | `/sw-eng` | `$sw-eng` | Architecture, system design, cross-layer changes and diagnosis |
| [Backend](be-eng/SKILL.md) | `/be-eng` | `$be-eng` | APIs, storage, transactions, idempotency and server resources |
| [Frontend](fe-eng/SKILL.md) | `/fe-eng` | `$fe-eng` | Component reuse, interaction design, accessibility and browser performance |

## Install or update

On macOS or Linux, run the following commands for a user-wide installation.

```sh
git clone https://github.com/trustspirit/engineering-skills.git
cd engineering-skills
./install.sh
```

The installer links all three directories into [Claude Code](https://code.claude.com/docs/en/skills) at `~/.claude/skills/` and [Codex](https://developers.openai.com/codex/skills) at `~/.agents/skills/`. Keep the checkout in place. The installer checks for name conflicts before creating links and leaves unrelated installations alone.

The installer appends one marked routing instruction to [Codex user instructions](https://developers.openai.com/codex/guides/agents-md) and [Claude Code user instructions](https://code.claude.com/docs/en/memory). It preserves existing content and uses a nonempty Codex override file when present. Use `./install.sh --skills-only` to skip that step.

To update an existing checkout, run these commands from its root.

```sh
git pull --ff-only
./install.sh
```

The installer retires previous long-name links only when they point to the old directories in this checkout. Start a new session if the skill list has not refreshed.

For project-only use, copy all three skill directories together into the project's `.claude/skills/` or `.agents/skills/` directory. Keep them as siblings so relative references resolve. For the same routing in a project-only installation, add the marked instruction from `install.sh` to the project's `AGENTS.md` and `CLAUDE.md`. To uninstall, remove the three links from each tool and the block delimited by `engineering-skills:start` and `engineering-skills:end` in the instruction files.

## Use the skills

```text
/sw-eng Design a booking flow that survives a lost response without reserving twice.
$be-eng Review the NestJS connection pool against our Cloud Run scaling settings.
/fe-eng Reuse our React dialog for refunds and verify focus restoration.
```

You can also use ordinary language without naming a skill.

| Request | Expected path |
|---|---|
| Add a loading state to the existing search form. | sw-eng → fe-eng |
| Implement an idempotent webhook handler. | sw-eng → be-eng |
| Add saved searches with a new API and a settings screen. | sw-eng → be-eng + fe-eng |
| Fix a standalone build script. | sw-eng → shared rules |

Codex uses `agents/openai.yaml` to allow implicit selection of sw-eng and keep specialists explicit. Claude Code uses `disable-model-invocation: true` on each specialist. The router reads specialist files directly. Routing uses model instructions. Tool settings and higher-priority instructions can affect selection. Explicit invocation lets you choose the entry point. The router reads relevant references in the same session. Each specialist also applies the [shared rules](sw-eng/references/general.md) when called directly.

## Architecture and technology guidance

The [system design guide](sw-eng/references/system-design.md) covers ownership, consistency, failure recovery, capacity and rollout. The [measurement guide](sw-eng/references/performance.md) covers latency, throughput and retained memory under repeatable workloads.

The [stack guide](sw-eng/references/stacks.md) directs the agent to identify the deployed version and consult current official documentation when a decision depends on changing behavior. It checks the project's supported version before applying new defaults. If online documentation is unavailable, the agent should report what local evidence establishes and what remains uncertain. This is a lookup during a task, with no scheduled updates or automatic dependency upgrades.

| Guide | Decisions to check |
|---|---|
| [NestJS](sw-eng/references/stacks/nestjs.md) | Module boundaries, provider lifetime and request isolation |
| [Java, Kotlin and Spring Boot](sw-eng/references/stacks/jvm.md) | JVM compatibility, transaction proxies, cancellation and blocking I/O |
| [Firebase](sw-eng/references/stacks/firebase.md) | Client rules, server permissions, retryable transactions and listeners |
| [Redis](sw-eng/references/stacks/redis.md) | Cache consistency, invalidation races, memory limits, leases and failover |
| [RabbitMQ](sw-eng/references/stacks/rabbitmq.md) | Exchanges, publisher confirms, consumer acknowledgments, prefetch and dead lettering |
| [Amazon SQS](sw-eng/references/stacks/sqs.md) | Standard and FIFO queues, visibility, batch handling, redelivery and recovery |
| [Apache Kafka](sw-eng/references/stacks/kafka.md) | Partition ordering, producer guarantees, consumer offsets, replay and schemas |
| [AWS](sw-eng/references/stacks/aws.md) | IAM roles, workload concurrency, SQS retries and rollout |
| [Azure](sw-eng/references/stacks/azure.md) | Managed identities, Functions scaling, Service Bus settlement and slot swaps |
| [Google Cloud](sw-eng/references/stacks/gcp.md) | Service identities, autoscaling, downstream limits and delivery guarantees |
| [Cloudflare](sw-eng/references/stacks/cloudflare.md) | Compatibility dates, edge caching, storage consistency and resource limits |
| [React](sw-eng/references/stacks/react.md) | State ownership, effects, identity and rendering costs |
| [Next.js](sw-eng/references/stacks/nextjs.md) | Router selection, server boundaries, authorization and cache invalidation |

### Mobile UX

For mobile and responsive flows, fe-eng uses [Toss-informed mobile guidance](fe-eng/references/mobile.md) for action hierarchy, copy, touch, bottom sheets, software keyboards and safe areas. Keep the product's design system. Apps in Toss release requirements apply only to that host.

### Replaceable work queues

Use SQS or RabbitMQ according to the actual deployment. The [queue contract](be-eng/references/queues.md) separates business processing from broker-specific delivery, ordering, retries and recovery. When switching brokers, verify both adapters against the same business outcomes and reconcile in-flight work before retiring the old path.

### Compatibility across environments

The [capability checks](sw-eng/references/stacks.md#decide-by-capability) cover mixed versions, managed services, unsupported features and offline work. Keep the business invariant fixed, verify the available mechanism and test a compatible fallback. The [shared logic rules](sw-eng/references/general.md#reuse-shared-logic-deliberately) complement [component reuse](fe-eng/references/components.md) and [product-specific design](fe-eng/references/design.md).

## Engineering workflow

The [delivery workflow](sw-eng/references/workflow.md) pairs specification-driven development with test-driven implementation. Scale the specification to the task. For each testable behavior, verify a failing test, implement the change and refactor. Refactors start with passing characterization tests. Performance work starts with a baseline.

[Subagent delegation](sw-eng/references/delegation.md) is conditional on runtime support and permission. The primary agent can split independent work after agreeing on shared contracts or request an independent review of a risky change. It owns integration and runs final checks. Small or tightly coupled changes stay local.

### Security, review and release readiness

- Apply [security engineering](sw-eng/references/security.md) when trust boundaries, permissions, private data, secrets or dependencies change.
- Use [independent review](sw-eng/references/review.md) for consequential changes. The primary agent validates findings and identifies self-review when a separate reviewer is unavailable.
- Check [operational readiness](sw-eng/references/operations.md) for mixed versions, rollout signals, stop conditions and recovery.
- Complete [final verification](sw-eng/references/verification.md) on the integrated revision and report unverified behavior.

## Test maintenance

All three skills apply the [shared test maintenance rules](sw-eng/references/general.md#maintain-tests-with-each-change). When changing tests, inspect existing coverage first, consolidate equivalent cases and remove obsolete tests and unused fixtures within the affected scope. Keep distinct regression scenarios and verify that the remaining suite still detects the relevant failures.

## Routing checks

Run `python3 -B evals/check_portability.py` to check project copies and isolated installation without network access. Run the [behavioral regression exercises](evals/README.md) for a disposable implementation task with independent acceptance checks and a read-only release review.

Try each request in a fresh session without a skill name to assess automatic selection. Inspect the references used and the evidence behind the answer.

| Request | Expected behavior |
|---|---|
| Add retry coverage where two sequential retry tests already exist. | Consolidate equivalent cases, preserve distinct concurrency checks and add only missing coverage. |
| A checkout retry charged the customer twice. Review the UI and API. | Apply both specialists. Trace one intent through the provider and reconcile unknown outcomes. |
| Can we double the database pool on Cloud Run? | Compare pool wait time, peak process count and database capacity before changing settings. |
| Why did a Kotlin Spring service commit after an exception? | Check the actual proxy boundary, exception policy and transaction outcome. |
| Our Next.js Pages Router shows stale account details. | Verify the installed version and router before recommending cache changes. |
| Opening a React dialog repeatedly slows down the tab. | Compare retained objects and subscriptions after repeated open and close cycles. |
| Translate a meeting invitation. | Skip all three skills. |

## Design sources

- [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876) and the [community interpretation](https://github.com/forrestchang/andrej-karpathy-skills) informed the guidance on assumptions, scope and verifiable outcomes.
- Superpowers informed [skill structure](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md), [diagnosis](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) and [verification](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md).
- [Anthropic frontend design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) and [Vercel React best practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) informed the UI and performance guidance.
- Individual references link to the relevant vendor documentation and standards.
