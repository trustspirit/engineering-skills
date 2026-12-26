# Browser performance and memory

Separate initial navigation, key interactions and repeated visits in production builds. For field data, compare mobile and desktop separately at the 75th percentile against LCP ≤ 2.5 seconds, INP ≤ 200 ms and CLS ≤ 0.1. Distinguish individual lab runs from field distributions.

1. **Network and initial display.** Inspect waterfalls for sequential independent requests, duplicates and blocking resources. Parallelize independent requests within resource limits. Split noncritical code and data. Make critical images discoverable early, defer offscreen images, reserve media dimensions and check font shifts.
2. **Interactions.** Separate input delay, handler time and presentation delay in traces. Split long tasks or consider workers after accounting for transfer costs. Batch DOM reads and writes and narrow state subscriptions. Memoize measured repeated work and compare retained memory.
3. **Large datasets.** Bound page size, cached pages and DOM nodes separately. When virtualizing, verify keyboard focus, reading order, scroll restoration and search. A small DOM can still retain an unbounded backing array.
4. **Lifetimes.** Assign ownership for listeners, timers, observers, sockets, subscriptions, object URLs and in-flight requests. Clean up on rerun, disposal and failure while preserving other consumers of shared work. Scope query keys by account and filters. Clear private data at logout.
5. **Leak checks.** Repeat navigation or dialog open and close cycles in batches. Compare settled heap snapshots for detached DOM, closures, subscriptions and retention paths. Exclude console references and expected caches. Consider images, canvas and GPU memory outside the JS heap. Compare growth per cycle and response times after fixes.

See [Web Vitals](https://web.dev/articles/vitals), [Chrome memory analysis](https://developer.chrome.com/docs/devtools/memory-problems) and [Vercel React performance](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md).
