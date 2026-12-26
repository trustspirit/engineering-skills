---
name: sw-eng
description: Default entry point for every software implementation request in any language, including single-layer features, bug fixes, refactoring, tests, configuration and optimization. Also use for software architecture, system design, debugging and code review.
---

# Software engineering

Start here before editing, even for a single file. Apply the [shared rules](references/general.md) once. Infer scope from the requested behavior and inspect the relevant entry points and callers. Follow the links below relative to this file. Read and apply the selected skills in the same session before changing their respective areas.

For implementation, follow the [delivery workflow](references/workflow.md). Use [selective subagent delegation](references/delegation.md) for independent work or high-value review when permitted. The primary agent owns shared contracts and [final verification](references/verification.md).

| Responsibility | Guidance |
|---|---|
| Architecture, service boundaries or deployment | [System design](references/system-design.md) and relevant specialists |
| Trust boundaries, identity, sensitive data, secrets or dependencies | [Security](references/security.md) |
| Cloud deployment, migrations or recovery | [Operational readiness](references/operations.md), [stack guidance](references/stacks.md) and [be-eng](../be-eng/SKILL.md) for service or data changes |
| Review requests or high-risk changes | [Independent review](references/review.md) |
| Technology-specific decisions | [Stack selection and official documentation](references/stacks.md) |
| API, authorization, domain, persistence, caching, messaging, workers or server resources | [be-eng](../be-eng/SKILL.md) |
| Web or mobile UI, interactions, components, client state or browser resources | [fe-eng](../fe-eng/SKILL.md) |
| Both sides of a contract or workflow | Both specialists |
| Unknown source of latency or memory growth | [Measurement](references/performance.md), then the implicated specialist |

- Route by responsibility. A form using an unchanged API needs fe-eng. A compatible query change needs be-eng. A standalone build script may need only shared rules.
- For cross-layer work, agree on one example covering input, authorization, success, failure, retries and compatibility. Trace it from storage to user feedback. Test relevant cases such as a delayed response, duplicate submission or lost acknowledgment.
- Reassess scope as evidence changes. Load each document once and resolve nested links relative to their containing file. Avoid recursive invocation. Return one integrated result. Skip unrelated tasks.
