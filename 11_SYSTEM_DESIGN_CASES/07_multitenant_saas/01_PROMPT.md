# Case 7: Multi-Tenant SaaS GenAI Assistant

> **Classification:** Required  
> **Target:** FDE II–IV

## Customer situation

A B2B SaaS company serves 8,000 tenants. It wants a configurable assistant that answers product questions, summarizes tenant records, and calls workflow tools. Enterprise customers require isolation, custom retention, regional processing, audit exports, and customer-managed source connectors. Smaller tenants need low cost and rapid onboarding.

## Candidate task

Design a reusable platform and tenant onboarding model. Define isolation, identity, retrieval, configuration, tool governance, noisy-neighbor control, observability, evaluation, and pricing economics. Explain what is shared and what is tenant-specific.

## Requirement changes

- One tenant demands a custom system prompt that conflicts with platform policy.
- A cache key bug exposes a synthetic response from another tenant.
- A large tenant consumes 40% of model quota during a campaign.
- A connector sends documents without tenant labels.
- Product wants every tenant to bring arbitrary MCP servers.

## Deliverables

- Control-plane/data-plane architecture.
- Tenant isolation and cache strategy.
- Configuration precedence and policy model.
- Connector publication contract.
- Quota, cost, and noisy-neighbor design.
- Incident containment and customer evidence.

## Interviewer intent

This case tests multi-tenancy, platform versus customization trade-offs, policy precedence, connector trust, quota economics, and the ability to contain and investigate isolation failures.

## Quantitative constraints

The first release targets 200 enterprise tenants across three regions and 5,000 smaller tenants on a shared tier. The design must support per-tenant deletion within seven days, auditable authorization decisions, configurable tool enablement, and cost attribution per tenant. Explain which controls are hard isolation guarantees and which are operational safeguards.
