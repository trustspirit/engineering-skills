# Stack selection and current official documentation

Use this workflow for technology-dependent design, implementation, diagnosis and review. Links are starting points. Open the relevant documentation before claiming current behavior.

## Identify the target

Inspect the affected application's manifest, lockfile, imports, build settings, deployment target and runtime. Distinguish declared ranges from resolved versions. In a monorepo, scope evidence to the affected package. Identify differences between local and deployed environments. For new projects, verify a supported combination against requirements.

| Responsibility | Read |
|---|---|
| NestJS modules, requests and dependency injection | [NestJS](stacks/nestjs.md) |
| Spring Boot, JVM services, Java and Kotlin | [JVM and Spring](stacks/jvm.md) |
| Firebase clients, Admin SDK, Rules and Firestore | [Firebase](stacks/firebase.md) |
| Redis caching, leases, eviction and failover | [Redis](stacks/redis.md) |
| Work queue selection or replacement | [Queue contract](../../be-eng/references/queues.md) and the affected providers |
| RabbitMQ exchanges, routing, acknowledgments and dead lettering | [RabbitMQ](stacks/rabbitmq.md) |
| SQS Standard or FIFO, consumer acknowledgments and redrive | [Amazon SQS](stacks/sqs.md) |
| Kafka producers, consumer groups, partitions and replay | [Apache Kafka](stacks/kafka.md) |
| AWS IAM, Lambda, ECS, EKS and rollout | [AWS](stacks/aws.md) |
| Azure RBAC, Functions, Service Bus and App Service | [Azure](stacks/azure.md) |
| GCP services, IAM, deployment and scaling | [Google Cloud](stacks/gcp.md) |
| Cloudflare Workers, storage and edge caching | [Cloudflare](stacks/cloudflare.md) |
| React rendering, components and state | [React](stacks/react.md) |
| Next.js routing, server boundaries and caching | [Next.js](stacks/nextjs.md) |

Combine only relevant guides. Use deployment manifests and runtime bindings to select the cloud. For cross-cloud workflows, trace identity, retries, data residency and transfer costs at each handoff. For NestJS pool sizing on Cloud Run, read both. A routing-only Next.js change can skip React. A Firebase client change rarely requires a full GCP review. Apply the same lookup process to unlisted technologies.

## Decide by capability

Use this process across all stacks. Apply it once per decision, even when a technology guide links back here. Keep correctness requirements stable as APIs and defaults change.

1. **State the invariant.** For example, one committed business effect must survive duplicate delivery. Identify the minimum capability the proposed solution requires.
2. **Check effective behavior.** Separate requested configuration from resolved dependencies, runtime overrides, provider restrictions and feature flags. Prefer read-only evidence from the target when authorized. Use a local contract test or documented capability check when possible. A client method alone does not establish server support. Distinguish a permission error from an unsupported feature.
3. **Handle mixed versions.** Include old readers, writers, workers and rollback versions still in service. Use the common supported behavior or stage a compatible transition. Test both paths where they differ. Gate optional optimizations until all affected participants can handle them.
4. **Degrade safely.** If documentation moves, find the official product index and version selector. If offline, inspect pinned artifacts, bundled docs, code, configuration and isolated tests. Continue independent work. When support is unknown, choose a verified compatible path, such as reading authoritative data instead of relying on a cache optimization. If no safe path preserves the invariant, identify the exact blocked decision and missing evidence. Never silently weaken durability, authorization or consistency.

Treat example numbers, feature names and vendor links as contextual. Do not hardcode current defaults, assume that emulators match production or require a particular documentation plugin. Use repository-native commands and available tooling.

## Check changing behavior

- When a decision depends on APIs, defaults, compatibility, caching, authorization, runtime constraints, quotas, pricing, deprecations or migration paths, consult current official documentation at task time through web access or a connected documentation tool. Skip unrelated research for plain copy or domain logic.
- Compare the deployed version's documentation with current release notes and migration guidance. If historical documentation is missing, check official release tags, installed types, source and a minimal reproduction. Avoid importing new defaults into older projects or upgrading dependencies without a request.
- For managed services, check region, plan, runtime generation, compatibility dates and feature flags. Published limits can differ from project settings. Keep private details out of searches. If a link moves, locate the topic on the vendor's official domain.

## Verify and report

Report the relevant version or environment, a direct official URL and the decision it supports. Date volatile figures and include conditions. Separate documented behavior from local builds, tests and reproductions. When online access is unavailable or prohibited, use local evidence and state what remains unverified and why it matters.
