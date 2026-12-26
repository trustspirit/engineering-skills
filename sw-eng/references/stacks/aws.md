# AWS

- Identify the target account, Region, service, deployment revision and infrastructure owner. Separate deployer and runtime roles. Prefer temporary credentials and scope actions, resources and conditions to the workload. Check cross-account trust and resource policies where relevant.
- For Lambda, distinguish reserved concurrency from provisioned capacity. For ECS or EKS, account for task or pod counts and rollout overlap. Translate peak concurrency into downstream connections, write capacity and queue pressure. Measure throttling, queue age, memory and cost per successful operation before increasing capacity.
- Select [queue guidance](../../../be-eng/references/queues.md) by actual transport. For Amazon MQ for RabbitMQ, check provider restrictions and the [RabbitMQ guide](rabbitmq.md). For SQS, check [polling or trigger behavior](sqs.md).
- For a release, verify the actual traffic switch, previous version and configuration, health signals and data compatibility using [operational readiness](../operations.md). Verify applied quotas and prices for the target account and Region.

Start with [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html), [IAM guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), [Lambda concurrency](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html) and [Lambda with SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html). Select only the deployed services.
