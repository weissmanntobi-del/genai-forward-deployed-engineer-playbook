# Google Cloud Platform Architecture and Decision Guide

> **Classification:** Required  
> **Target:** All levels

## Principle: design from requirements, not product memory

A strong Google Cloud FDE answer is not a catalogue of services. It is a traceable set of decisions: each component exists because of a requirement, each managed service has an owner and failure mode, and each choice includes an alternative that was rejected for a reason. Product availability, quotas, model names, and regional behavior change; verify current official documentation before a real implementation. The interview skill is durable reasoning.

## 1. Start with the nonfunctional requirements

Before drawing boxes, establish:

- Data residency and permitted processing locations.
- Authentication source and user identity propagation.
- Tenant and environment isolation.
- Expected traffic, burst pattern, payload size, and concurrency.
- Latency and availability objectives.
- Data retention, deletion, and audit obligations.
- Inbound and outbound network restrictions.
- Existing systems, event buses, APIs, and data warehouses.
- Operational team, deployment frequency, and incident model.
- Cost ceiling and forecast confidence.

A prototype may run in one project under a developer credential. A production system normally requires separate environments, service identities, secrets, controlled deployment, logging policies, budgets, and rollback. State the transition explicitly.

## 2. Choose the application runtime

### Cloud Run

Good default for stateless HTTP services, event handlers, and containerized APIs. It supports rapid deployment and scales to demand, but the design still needs concurrency limits, request timeouts, background-work handling, cold-start expectations, and dependency resilience.

### Google Kubernetes Engine

Use when the customer requires Kubernetes-level control, specialized networking, sidecars, custom scheduling, complex multi-service topology, or an established platform team. Do not select GKE merely to sound production-grade; it introduces cluster, policy, upgrade, and operational responsibility.

### Functions or event-driven handlers

Appropriate for narrow triggers and lightweight integration. Be explicit about execution duration, retries, idempotency, and observability across asynchronous boundaries.

### Managed agent runtime or ADK-based deployment

Useful when the application benefits from agent lifecycle, sessions, tools, or managed evaluation and operations. Keep domain authorization and tool governance outside the model’s discretionary control. The runtime does not replace system design.

## 3. Separate data plane and control plane

The **data plane** handles user requests, retrieval, model calls, tool execution, and response delivery. The **control plane** manages prompts, model configuration, indexes, policies, evaluation datasets, release approvals, and feature flags.

Separating them improves auditability and rollback. A prompt edit should not silently bypass the same review process as a model or tool change. Record the version of every material dependency in traces and evaluation results.

## 4. Identity and authorization

Use a clear identity chain:

1. Authenticate the end user through the customer’s identity provider.
2. Validate the application session and claims.
3. propagate only the claims required for authorization.
4. Use dedicated workload identities or service accounts for service-to-service calls.
5. Enforce resource access in the data/tool layer, not in prompt text.
6. Log the principal, decision, policy version, and resource scope without leaking sensitive data.

Avoid broad service accounts shared across environments. Distinguish user-delegated access from application authority. For a support copilot, the retrieval service should apply the user’s existing document entitlements before ranking. For a tool that changes a ticket, the execution service should verify the user or workflow is authorized for that specific action.

## 5. Project and environment structure

A common production pattern uses separate development, staging, and production projects, with shared networking or security projects only where the organization’s landing zone supports it. Benefits include policy isolation, budget visibility, cleaner IAM, and lower blast radius. Trade-offs include more configuration and cross-project permissions.

Define:

- Who can deploy to each environment.
- Which service accounts exist and what they can access.
- How secrets are stored and rotated.
- How artifact provenance is verified.
- How configuration moves between environments.
- Which logs and traces may leave a region or security perimeter.
- How break-glass access is approved and reviewed.

## 6. Networking and data boundaries

Ask whether public ingress or egress is permitted. Consider private connectivity, controlled egress, service perimeters, regional endpoints, DNS, proxy inspection, and customer-managed connectivity requirements. A network boundary reduces exposure but does not replace IAM or application authorization.

Draw trust boundaries around:

- User devices and corporate network.
- Application ingress.
- GenAI/model endpoint.
- Retrieval stores.
- Tool targets and third-party APIs.
- Observability systems.
- Administrative interfaces.

For every crossing, state identity, encryption, allowed data, failure behavior, and audit evidence.

## 7. Data and retrieval choices

Choose storage based on access patterns, consistency, scale, and ownership—not because one service is popular. Separate source-of-truth data from derived indexes. A vector index is disposable and rebuildable; the canonical document, ACL metadata, and lineage should remain elsewhere.

Key decisions include:

- Batch versus streaming ingestion.
- Change-data capture or periodic snapshots.
- Document parsing and metadata validation.
- Embedding model version and backfill process.
- Hybrid lexical/vector retrieval.
- Tenant and ACL filter support.
- Freshness SLO and deletion propagation.
- Backup, restore, and index rollback.

## 8. Model access and configuration

Use the current Google Gen AI SDK for new Python integrations rather than relying on deprecated generative modules. Keep the model identifier configurable. Decide region or global endpoint based on availability, residency, latency, and policy. Specify:

- System instruction and prompt version.
- Structured output schema.
- Sampling settings and token limits.
- Safety and content controls.
- Tool declarations and maximum remote calls.
- Timeout, retry, and fallback behavior.
- Context caching or prompt reuse where justified.
- Model change evaluation and rollback.

Do not let a model update silently become a production release. Treat model aliases and behavior changes as dependencies requiring regression evidence.

## 9. Integration patterns

### Synchronous request

Best when the user waits for a bounded response. Use explicit timeouts and graceful degradation. Avoid chaining many remote calls inside one request without a latency budget.

### Asynchronous job

Use for long-running document processing, bulk evaluation, or workflows that can be resumed. Include idempotency keys, status persistence, dead-letter handling, replay, and user-visible progress.

### Event-driven workflow

Useful when source changes, business events, or tool outcomes should trigger processing. Define ordering, duplicate handling, schema evolution, and poison-message behavior.

### Direct API versus MCP/A2A

A protocol can improve interoperability but adds another contract and trust boundary. Select it when multiple clients or agents benefit from a standardized interface; prefer a narrow direct adapter when the integration is single-purpose and tightly governed.

## 10. Observability and operations

Instrument each request across ingress, retrieval, reranking, model generation, tool calls, policy checks, and post-processing. Capture version identifiers, latency, token counts, result status, and error class. Redact or hash sensitive fields. Create dashboards for user outcome, quality, safety, latency, cost, and adoption rather than only infrastructure health.

Define:

- SLO and error budget.
- On-call ownership.
- Alert thresholds tied to user harm.
- Runbooks and rollback authority.
- Canary and shadow strategy.
- Incident evidence retention.
- Dependency degradation behavior.

## 11. Cost architecture

Estimate the full unit economics per successful outcome. Include model input/output tokens, embeddings, retrieval, compute, storage, network, logging, retries, and human review. Use budgets and anomaly alerts. Separate fixed platform cost from variable request cost. A model with a lower token price may be more expensive if it needs more retries or creates rework.

## 12. Example architecture decision

For a permission-aware support copilot, a reasonable starting design might be:

- Cloud Run API for stateless orchestration.
- Identity-aware ingress integrated with the customer identity provider.
- Source connectors writing canonical content and ACL metadata to controlled storage.
- A rebuildable retrieval index with query-time filters.
- Vertex-hosted Gemini access through the Google Gen AI SDK.
- A policy service around tool calls.
- Pub/Sub or a job queue for ingestion and re-indexing.
- Centralized metrics and traces with privacy controls.
- Separate projects for development, staging, and production.

A credible answer then explains why GKE was rejected, how a regional restriction changes the model endpoint, what happens when the index is stale, and how production is rolled back.

## Weak, acceptable, strong, and exceptional signals

**Automatic fail:** uses a system prompt as authorization, embeds long-lived credentials, or claims current service behavior without verification.

**Weak:** names many products but cannot connect them to requirements.

**Acceptable:** selects a runtime, datastore, model endpoint, and basic IAM model.

**Strong:** separates control/data planes, defines identity propagation, environment boundaries, failure handling, evaluation, and cost.

**Exceptional:** adapts the design when residency, ownership, or organizational constraints change; names the operational burden of each choice; and proposes a migration path from prototype to governed production.

## Interview drill

Draw a production architecture in seven minutes. Then remove one assumption at a time: public egress is prohibited, the source system has no stable ACL API, p95 must remain below two seconds, the platform team mandates GKE, or the customer cannot operate a new datastore. For every change, state which boxes, contracts, metrics, and owners change.


## Practical implementation exercise

Create two architecture decision records for the same customer workflow. In the first, use Cloud Run, a managed retrieval layer, Pub/Sub, and the Google Gen AI SDK. In the second, use GKE, customer-managed indexing, and a private service perimeter. For each design, document identity propagation, regional constraints, deployment ownership, p95 latency budget, failure degradation, unit economics, and rollback. Then defend which design you would pilot and name the evidence that would cause you to reverse the choice.
