# Engineering Skills

Three skills for Claude Code and Codex share one set of engineering rules. Use `sw-eng` for system design or work that crosses layers. Use `be-eng` or `fe-eng` directly when the scope is clear. The skill instructions are written in Korean.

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

To update an existing checkout, run these commands from its root.

```sh
git pull --ff-only
./install.sh
```

The installer retires previous long-name links only when they point to the old directories in this checkout. Start a new session if the skill list has not refreshed.

For project-only use, copy all three skill directories together into the project's `.claude/skills/` or `.agents/skills/` directory. Keep them as siblings so relative references resolve. To uninstall a user-wide installation, remove only the three symlinks pointing to this checkout from each tool's skill directory.

## Use the skills

```text
/sw-eng Design a booking flow that survives a lost response without reserving twice.
$be-eng Review the NestJS connection pool against our Cloud Run scaling settings.
/fe-eng Reuse our React dialog for refunds and verify focus restoration.
```

Both tools can select skills automatically. Explicit invocation allows you to choose the entry point. The router reads relevant references in the same session. Each specialist also applies the [shared rules](sw-eng/references/general.md) when called directly.

## Architecture and technology guidance

The [system design guide](sw-eng/references/system-design.md) covers ownership, consistency, failure recovery, capacity and rollout. The [measurement guide](sw-eng/references/performance.md) covers latency, throughput and retained memory under repeatable workloads.

The [stack guide](sw-eng/references/stacks.md) directs the agent to identify the deployed version and consult current official documentation when a decision depends on changing behavior. It checks the project's supported version before applying new defaults. If online documentation is unavailable, the agent should report what local evidence establishes and what remains uncertain. This is a lookup during a task, with no scheduled updates or automatic dependency upgrades.

| Guide | Decisions to check |
|---|---|
| [NestJS](sw-eng/references/stacks/nestjs.md) | Module boundaries, provider lifetime and request isolation |
| [Java, Kotlin and Spring Boot](sw-eng/references/stacks/jvm.md) | JVM compatibility, transaction proxies, cancellation and blocking I/O |
| [Firebase](sw-eng/references/stacks/firebase.md) | Client rules, server permissions, retryable transactions and listeners |
| [Google Cloud](sw-eng/references/stacks/gcp.md) | Service identities, autoscaling, downstream limits and delivery guarantees |
| [Cloudflare](sw-eng/references/stacks/cloudflare.md) | Compatibility dates, edge caching, storage consistency and resource limits |
| [React](sw-eng/references/stacks/react.md) | State ownership, effects, identity and rendering costs |
| [Next.js](sw-eng/references/stacks/nextjs.md) | Router selection, server boundaries, authorization and cache invalidation |

## Routing checks

Try each request in a fresh session without a skill name to assess automatic selection. Inspect the references used and the evidence behind the answer.

| Request | Expected behavior |
|---|---|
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
