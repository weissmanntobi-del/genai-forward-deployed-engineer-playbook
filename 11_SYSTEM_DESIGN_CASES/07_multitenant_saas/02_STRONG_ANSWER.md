# Case 7: Deep Answer Key — Multi-Tenant SaaS Assistant

> **Classification:** Required  
> **Target:** FDE II–IV

## 1. Platform framing

The platform should provide a secure default assistant runtime with tenant-scoped retrieval, approved tools, evaluation, observability, and lifecycle controls. Tenant customization is allowed only inside platform policy. The goal is not unlimited configurability; it is repeatable onboarding without weakening isolation or operations.

Define service tiers. Smaller tenants may use shared regional infrastructure with logical isolation and standard retention. Enterprise tenants may require dedicated projects, indexes, keys, or endpoints. The architecture and pricing should reflect the isolation level.

## 2. Control plane and data plane

The control plane manages tenant configuration, region, retention, connector registrations, policy version, prompt templates, model selection, tool eligibility, quotas, feature flags, and evaluation status. Changes are authenticated, versioned, reviewed as required, and propagated to the data plane.

The data plane handles requests using a resolved immutable tenant configuration snapshot. Every request carries a trusted tenant identity derived from authentication. Services never accept tenant scope solely from model or user text.

## 3. Identity and isolation

At ingress, map the authenticated principal to tenant, role, and permissions. Propagate signed claims to retrieval and tool services. Partition canonical data, indexes, caches, sessions, and audit records by tenant and region. Deny documents with missing or invalid tenant labels.

Isolation options:

- Shared service and shared index with mandatory tenant filters.
- Shared service with per-tenant index.
- Dedicated data plane for high-assurance tenants.

Choose by risk, scale, regional needs, and operations. Regardless of topology, automated negative tests verify cross-tenant access.

## 4. Cache strategy and leak response

Cache keys include tenant, user/role scope when relevant, configuration version, model/prompt/index version, and query-derived key. Permission-sensitive responses should be cached conservatively or not at all. A global semantic cache is unsafe unless content is truly public and isolated from tenant context.

The synthetic cache leak triggers an automatic production block for the affected path. Disable or flush the cache, preserve traces, identify impacted keys and tenants, rotate or invalidate session data if needed, notify security and customer owners, and run a complete access review. Determine whether raw tenant data, citations, or only synthetic data was exposed. Add regression tests that send identical queries across tenant and role combinations.

## 5. Configuration precedence

Define precedence:

1. Non-overridable platform security and legal policy.
2. Regional and tenant contract policy.
3. Approved tenant configuration.
4. Application prompt defaults.
5. User request.

A custom system prompt cannot override platform policy, tool authorization, retention, or data boundaries. Validate prompt templates for prohibited instructions and version them. Expose the effective configuration to tenant administrators.

## 6. Connector contract

Connectors authenticate as tenant-scoped workloads. Each document must include tenant, source, owner, ACL, region, version, and retention classification. The publication gate rejects missing tenant labels rather than assigning a default. Derived chunks inherit labels. Deletion and entitlement changes propagate.

Customer-managed connectors run through a defined adapter contract and conformance suite. Monitor malformed metadata, unexpected volume, duplication, and content injection. A connector failure affects only its tenant and source where possible.

## 7. MCP and tools

Do not allow arbitrary MCP servers directly. Tenants may register servers through an onboarding process that verifies identity, network path, capability schemas, data classification, rate limits, and revocation. The platform maintains a tenant-specific allow-list. Tool calls recheck user and resource authorization.

Separate read, draft, and execute capabilities. Side-effect tools require idempotency and approval according to tenant policy. Returned content is untrusted and labeled.

## 8. Quotas and noisy neighbors

Enforce per-tenant request, token, concurrency, tool, storage, and evaluation quotas. Use weighted fair scheduling and reserved capacity for contracted tiers. A tenant consuming 40% of model quota should be throttled according to plan or shifted to reserved capacity; it should not degrade all tenants silently.

Monitor cost and latency by tenant, feature, and model. Provide budget alerts and admin visibility. The platform can route low-risk tasks to cheaper models only when tenant policy and evaluation allow it.

## 9. Evaluation and release

Maintain a platform baseline plus tenant-specific critical cases. Every tenant configuration is evaluated for authorization, retrieval, tool policy, structured output, and regional compliance. Enterprise tenants can contribute approved test sets.

A platform release uses offline regression, tenant-slice shadowing, and canary cohorts. Automatic fails include any cross-tenant access, tool execution outside policy, or regional violation. Model/prompt/index/tool versions are recorded per request.

## 10. Observability and customer evidence

Metrics are partitioned by tenant and aggregated with privacy controls. Tenants receive audit exports containing request identity, configuration version, data sources, tool actions, and result status according to contract. Internal operators need cross-tenant fleet health without unrestricted content access.

Alert on quota anomalies, connector failures, cache-key anomalies, tool-denial spikes, and cross-tenant test failures. Use break-glass operations with approval and audit.

## 11. Reliability and disaster recovery

Define regional failure behavior per tier. Shared tenants may accept regional failover only if data policy allows. Dedicated tenants may require tenant-specific recovery. Keep control-plane configuration replicated according to policy and support rebuilding derived indexes from canonical data. Tenant deletion removes data, index, cache, session, and audit artifacts according to legal requirements.

## 12. Economics and product strategy

Cost allocation includes model tokens, retrieval/index, storage, connectors, tools, logging, evaluation, support, and dedicated infrastructure. Price tiers should reflect isolation, quota, region, and support commitments. Avoid underpricing highly customized tenants whose connectors and policies create disproportionate operations.

Platform value comes from shared secure patterns, not forcing every customer into one architecture. Track onboarding time, support load, gross margin, incident rate, and feature adoption by tier.

## 13. Alternatives

A single shared assistant with prompt-level tenant separation is rejected. A fully dedicated stack for every tenant may be operationally and economically excessive. Use a tiered isolation model with common control-plane contracts and explicit exceptions.

## 14. Executive recommendation

“Build a policy-first multi-tenant platform with trusted tenant identity, tenant-scoped data and caches, connector publication gates, approved tool registries, quotas, and per-tenant evidence. Security policy is non-overridable. Arbitrary MCP registration is rejected; servers enter through conformance and allow-listing. A cross-tenant leak blocks release and triggers customer-impact analysis. Service tiers align isolation and cost.”

## 15. Calibration

**Automatic fail:** uses prompt text or a user-provided tenant ID for isolation, defaults unlabeled documents to a shared tenant, or allows arbitrary MCP servers.

**Weak:** “Use tenant IDs, IAM, and separate indexes.”

**Acceptable:** partitions data/caches, defines quotas, and enforces tool allow-lists.

**Strong:** separates control/data plane, defines configuration precedence, connector conformance, tiered isolation, and incident evidence.

**Exceptional:** balances enterprise exceptions with platform leverage, aligns pricing to operational burden, and can explain when dedicated infrastructure is justified without weakening the common security contract.
