# Next.js

- Identify App Router or Pages Router per route. They can coexist. Verify rendering location, data loading, mutations, runtime, static export constraints and deployment adapter support.
- In App Router, place client boundaries around browser APIs and interaction. Keep server modules and secrets outside client dependency graphs. Pass only required fields. In Pages Router, use the installed version's page data contracts.
- Treat Server Actions, Route Handlers and API Routes as externally callable. Apply [be-eng](../../../be-eng/SKILL.md) for permissions, data access or mutations and [fe-eng](../../../fe-eng/SKILL.md) for component behavior.
- Separate request deduplication, server data and rendered output, CDN and client router caches. Identify invalidation paths. Compare account changes, reads after writes, back navigation and reloads in a production build. Verify defaults for the actual version.

Select the relevant version in [App Router](https://nextjs.org/docs/app/getting-started/server-and-client-components), [Pages Router](https://nextjs.org/docs/pages), [data security](https://nextjs.org/docs/app/guides/data-security) and [upgrade guides](https://nextjs.org/docs/app/guides/upgrading).
