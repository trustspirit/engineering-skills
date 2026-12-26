# Cloudflare

- Identify execution boundaries between CDN, Pages, Workers and origin. Isolate personalized and authenticated responses from shared caches. Specify cache keys, invalidation scope and acceptable staleness during origin outages.
- Keep per-request state out of mutable globals. Separate bindings and secrets by environment. Check full-body buffering, CPU time, memory and subrequests.
- KV is eventually consistent. Use an authoritative atomic operation for immediate global deduplication. For Durable Objects, validate coordination boundaries and hot-key load per object. Test cross-region read-after-write behavior and cross-user cache isolation.

Compare deployed Wrangler settings with [compatibility dates and flags](https://developers.cloudflare.com/workers/configuration/compatibility-dates/), [limits](https://developers.cloudflare.com/workers/platform/limits/), [KV](https://developers.cloudflare.com/kv/concepts/how-kv-works/), [Durable Objects](https://developers.cloudflare.com/durable-objects/) and the [changelog](https://developers.cloudflare.com/changelog/product/workers/).
