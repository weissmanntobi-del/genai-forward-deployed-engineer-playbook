# Reliability, Cost, and Latency Engineering

> **Classification:** Required  
> **Target:** All levels

## Reliability is part of product correctness

A GenAI system can return a high-quality answer and still fail the customer because it is too slow, too expensive, unavailable under load, or unsafe during dependency failure. Define service objectives, budgets, and degradation behavior before optimization.

## 1. Map the critical path

Break a request into:

- Ingress and authentication.
- Policy and authorization.
- Query processing.
- Retrieval and reranking.
- Model generation.
- Tool calls.
- Output validation.
- Persistence and response delivery.

Measure each span. A total p95 does not explain whether the model, retrieval, or a downstream API caused the problem.

## 2. Define SLOs

Examples:

- 99.9% successful responses for eligible requests.
- p95 response latency below 4 seconds for read-only answers.
- 99% of ingestion changes searchable within 15 minutes.
- Zero unauthorized evidence disclosures.
- 99.5% tool-call completion excluding user rejection.

Use an error budget to govern release pace. Safety and authorization failures may have zero tolerance even when availability has a normal budget.

## 3. Create a latency budget

Allocate target time to each stage. Example for a four-second p95:

| Stage | Budget |
|---|---:|
| Ingress and policy | 150 ms |
| Query processing | 150 ms |
| Retrieval and reranking | 500 ms |
| Model generation | 2,600 ms |
| Validation and response | 200 ms |
| Contingency | 400 ms |

This forces trade-offs. If two sequential tools each take two seconds, the design cannot meet the target without changing user experience, parallelizing safe work, using asynchronous execution, or relaxing the SLO.

## 4. Timeouts, retries, and idempotency

Set a timeout for every remote dependency. Retry only transient failures and use exponential backoff with jitter. Bound total retry time. Do not retry a side effect unless it has an idempotency key or a reliable status check.

Distinguish:

- Connection failed before request.
- Server rejected request.
- Server timed out before executing.
- Server executed but response was lost.
- Partial result returned.

The recovery differs for each case.

## 5. Circuit breakers and load shedding

When a dependency is failing, repeated calls can amplify the incident. Use circuit breakers, concurrency limits, queues, and rate limits. Shed low-priority work before high-priority workflows. Preserve a useful degraded path, such as lexical search with citations when generation is unavailable.

## 6. Graceful degradation

Define behavior for:

- Model endpoint unavailable.
- Retrieval index stale or unreachable.
- Reranker timeout.
- Tool failure.
- Observability outage.
- Quota exhaustion.
- Cost budget exceeded.

Possible responses include cached public guidance, search-only results, draft without tool execution, asynchronous completion, or explicit unavailability. Never bypass authorization or safety to remain available.

## 7. Capacity and load testing

Model steady traffic, bursts, concurrency, document ingestion, and background evaluation. Test realistic token and document sizes. Measure queueing, saturation, cold starts, memory, downstream quotas, and cost. Include failure injection.

Use backpressure. An ingestion pipeline should slow or queue rather than silently dropping updates. Define maximum backlog and freshness impact.

## 8. Cost model

Calculate cost per eligible request, successful task, and business outcome. Components include:

- Input and output tokens.
- Embeddings and retrieval operations.
- Reranking.
- Compute and memory.
- Storage and network.
- Tool/API calls.
- Logging and traces.
- Evaluation traffic.
- Failed retries.
- Human review and operations.

Track distributions, not only averages. Long conversations or agent loops can dominate cost. Set per-request and daily budgets with anomaly alerts.

## 9. Cost optimization hierarchy

Optimize in this order:

1. Remove unnecessary calls or steps.
2. Improve retrieval and context selection.
3. Cache safe, stable work.
4. Route simple tasks to cheaper paths.
5. Reduce output length and retries.
6. Tune model choice only after measuring quality impact.

A smaller model is not cheaper if it causes more escalations, corrections, or repeated calls.

## 10. Reliability of agentic workflows

Agents multiply dependencies and state transitions. Add:

- Maximum steps and wall-clock duration.
- Repeated-call detection.
- Persistent checkpointing.
- Tool-level idempotency.
- Compensation for partial completion.
- Human takeover.
- Budget exhaustion behavior.
- Delegation hop limits.

Measure task success and side-effect correctness, not only HTTP success.

## 11. Rollout and rollback

A release may change model, prompt, index, tool, or policy. Use independent version identifiers and feature flags so the affected component can be rolled back. Precompute the rollback action and authority. Verify rollback in staging. For index changes, keep the previous index available until the canary is stable.

## 12. Worked incident: p95 latency doubles

The team first compares trace spans by version and cohort. Retrieval latency is unchanged; generation latency increased after a longer context template and tool calls are occasionally serialized. Immediate containment disables the optional second tool and reduces context for low-risk queries. The team canary-tests parallel read-only tools and adds a context-size guard. It does not blindly increase timeout, because that would worsen queueing and user experience.

The post-incident action includes a latency regression test, per-span alert, context token dashboard, and an architecture decision on asynchronous long-running tasks.

## Weak, acceptable, strong, and exceptional signals

**Automatic fail:** retries destructive actions without idempotency, removes authorization during degradation, or has no rollback for a high-risk release.

**Weak:** says “autoscale and cache.”

**Acceptable:** defines SLOs, timeouts, retries, and a cost estimate.

**Strong:** allocates a latency budget, plans degradation, tests load and failure, tracks unit economics, and designs rollback by component.

**Exceptional:** recognizes organizational and dependency constraints, quantifies the quality-cost-latency frontier, and chooses a product experience that remains trustworthy under failure.

## Practical exercise

Given a six-second p95 trace, create a four-second target budget. Propose two optimizations and one degradation path. Then calculate cost per successful task under base and high-load scenarios, including retries and human review. State which metric would invalidate your recommendation.
