# Google Cloud Deployment Trade-offs

> **Classification:** Required  
> **Target:** FDE III–IV


Evaluate managed agent runtimes, Cloud Run, and GKE from workload needs. Managed runtimes can reduce lifecycle work and align with agent tooling. Cloud Run can suit stateless containerized services with rapid scaling and modest infrastructure ownership. GKE can provide deeper control for complex networking, sidecars, specialized scheduling, or platform-standard Kubernetes operations. None is universally “most production grade.”

Compare cold starts, concurrency, streaming, long-running work, private connectivity, workload identity, observability, release strategy, regional resilience, quotas, team skills, and cost. Separate synchronous user paths from asynchronous ingestion or evaluation. Define canary, rollback, configuration and secret delivery, and disaster recovery. Revalidate current service capabilities before implementation.
