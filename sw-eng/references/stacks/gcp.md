# Google Cloud

- Separate deployment identities, runtime service accounts and end users. Scope permissions by service. Follow project, region and network boundaries to verify data residency and transfer costs.
- For Cloud Run and similar platforms, budget instance concurrency, maximum instances, process pools and downstream limits together. Include overlapping revisions, cold starts, request termination and peak memory. Keep durable state outside disposable instances.
- For Pub/Sub and other asynchronous systems, verify subscription delivery, acknowledgment deadlines, redelivery and dead-letter settings. Measure throughput, backlog and cost under slow consumers, duplicates and downstream saturation.

Consult the [architecture framework](https://cloud.google.com/architecture/framework), [Cloud Run concurrency](https://cloud.google.com/run/docs/about-concurrency), [IAM](https://cloud.google.com/iam/docs/overview) and [release notes](https://docs.cloud.google.com/release-notes). Check the specific service's regional limits and pricing.
