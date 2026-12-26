# Stack selection and current official documentation

Use this workflow for technology-dependent design, implementation, diagnosis and review. Links are starting points. Open the relevant documentation before claiming current behavior.

## Identify the target

Inspect the affected application's manifest, lockfile, imports, build settings, deployment target and runtime. Distinguish declared ranges from resolved versions. In a monorepo, scope evidence to the affected package. Identify differences between local and deployed environments. For new projects, verify a supported combination against requirements.

| Responsibility | Read |
|---|---|
| NestJS modules, requests and dependency injection | [NestJS](stacks/nestjs.md) |
| Spring Boot, JVM services, Java and Kotlin | [JVM and Spring](stacks/jvm.md) |
| Firebase clients, Admin SDK, Rules and Firestore | [Firebase](stacks/firebase.md) |
| AWS IAM, Lambda, ECS, EKS, SQS and rollout | [AWS](stacks/aws.md) |
| Azure RBAC, Functions, Service Bus and App Service | [Azure](stacks/azure.md) |
| GCP services, IAM, deployment and scaling | [Google Cloud](stacks/gcp.md) |
| Cloudflare Workers, storage and edge caching | [Cloudflare](stacks/cloudflare.md) |
| React rendering, components and state | [React](stacks/react.md) |
| Next.js routing, server boundaries and caching | [Next.js](stacks/nextjs.md) |

Combine only relevant guides. Use deployment manifests and runtime bindings to select the cloud. For cross-cloud workflows, trace identity, retries, data residency and transfer costs at each handoff. For NestJS pool sizing on Cloud Run, read both. A routing-only Next.js change can skip React. A Firebase client change rarely requires a full GCP review. Apply the same lookup process to unlisted technologies.

## Check changing behavior

- When a decision depends on APIs, defaults, compatibility, caching, authorization, runtime constraints, quotas, pricing, deprecations or migration paths, consult current official documentation at task time through web access or a connected documentation tool. Skip unrelated research for plain copy or domain logic.
- Compare the deployed version's documentation with current release notes and migration guidance. If historical documentation is missing, check official release tags, installed types, source and a minimal reproduction. Avoid importing new defaults into older projects or upgrading dependencies without a request.
- For managed services, check region, plan, runtime generation, compatibility dates and feature flags. Published limits can differ from project settings. Keep private details out of searches. If a link moves, locate the topic on the vendor's official domain.

## Verify and report

Report the relevant version or environment, a direct official URL and the decision it supports. Date volatile figures and include conditions. Separate documented behavior from local builds, tests and reproductions. When online access is unavailable or prohibited, use local evidence and state what remains unverified and why it matters.
