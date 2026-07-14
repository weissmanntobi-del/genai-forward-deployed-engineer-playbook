# Case 1: Deep Answer Key — Permission-Aware Support Copilot

> **Classification:** Required  
> **Target:** FDE II–IV

## 1. Executive framing

The immediate decision is not whether Gemini can answer support questions. It is whether a bounded copilot can reduce evidence-gathering time while maintaining authorization, citation correctness, and resolution quality. I would start with one product, one region, and two support groups. The pilot would provide cited recommendations inside the ticketing workflow; it would not close tickets, interpret customer-specific contracts, or write externally visible text without agent confirmation.

I would request three data sets first: a two-week sample of ticket timelines and outcomes, a source/owner/permission inventory, and 100 representative questions labeled with required evidence and user access. Those reveal whether the bottleneck, evidence, and authorization model are viable.

## 2. Requirements and baseline

Primary users are Tier 1 and Tier 2 agents. The economic buyer is support operations; source owners include product, policy, and incident teams; security owns access controls; regional legal teams govern processing; the ticketing platform team owns integration and availability.

Baseline metrics should be segmented by product, region, issue type, and agent tenure:

- Active research time and total resolution time.
- First-contact resolution and reopen rate.
- Escalation precision and specialist wait time.
- Evidence/citation correctness from sampled tickets.
- Source usage and permission-denial frequency.
- Cost per resolved ticket and agent adoption of existing tools.

The pilot hypothesis is: “For Product A policy and incident questions, cited assistance reduces median research time by at least 30% while citation correctness remains at least 95%, no unauthorized evidence is exposed, reopen rate does not increase, and at least 60% of trained agents use the feature weekly.”

## 3. Architecture

### Ingestion path

Each connector writes canonical document content, source version, owner, region, update timestamp, and ACL reference to controlled storage. Parsing preserves headings, tables, incident identifiers, and page or section lineage. A publication gate rejects documents with missing owner, region, or permission metadata. Derived chunks and embeddings are written to a versioned retrieval index.

The incident source cannot export complete ACLs. I would not copy incident text into a broadly searchable index and hope to filter later. Options are:

1. Store only safe metadata in the shared index and call the source’s per-document authorization endpoint before fetching content.
2. Build a dedicated incident retrieval adapter that performs candidate lookup and authorization inside the source boundary.
3. Exclude the incident source from the four-week pilot if authorization latency or reliability cannot meet the required control.

The choice depends on source API behavior and latency tests. Missing or failed ACL checks must deny access.

### Request path

1. The ticketing UI authenticates the agent and sends the query, case context, region, and trusted identity claims.
2. The API validates the session and derives product, tenant, and group scope. Model-supplied identifiers are ignored for authorization.
3. Query understanding classifies the request and selects eligible sources.
4. Hybrid retrieval returns candidates from authorized sources. For the incident source, evidence is fetched only after a positive per-document authorization decision.
5. A reranker orders evidence; a sufficiency check detects missing or conflicting support.
6. The generation request separates policy instructions from untrusted evidence and asks for a structured answer, claim-level citations, uncertainty, and escalation reason.
7. Output validation verifies citation identifiers and ensures every material claim maps to authorized evidence.
8. The UI shows expandable source passages and a feedback taxonomy.

### Regional boundary

Deploy regional request and data paths for European content. Keep canonical content, indexes, logs, and model requests within the approved architecture. A global control plane can distribute approved configuration only if policy permits; it should not centralize raw European prompts or evidence. The actual service and model endpoint choices must be validated against current regional availability and customer policy.

## 4. Drafting and action boundary

The sponsor’s request to draft ticket updates is acceptable only as a reviewable draft. The copilot may generate text in the agent UI with cited evidence. The agent remains the actor who edits and submits. External send or ticket-state change is a separate tool with domain authorization, idempotency, and explicit confirmation. After a permission leak, even draft generation should be paused for the affected source until containment and negative tests pass.

## 5. Evaluation

Create a labeled set with common, long-tail, multilingual, stale, conflicting, and unauthorized cases. Metrics include:

- Retrieval evidence recall@k.
- Citation correctness and claim groundedness.
- Unauthorized evidence rate, with zero tolerance.
- Abstention quality on missing or conflicting sources.
- Answer completeness and clarity.
- p50/p95 latency and cost per accepted answer.
- Accepted-answer rate, research-time reduction, reopen rate, and escalation quality.

Critical slices include region, support group, incident sensitivity, and entitlement changes. An authorization leak is an automatic release failure even if the overall score improves.

## 6. Reliability and freshness

Set an index freshness objective, such as 95% of normal source changes visible within 15 minutes, with stricter handling for access revocations. Entitlement changes should invalidate caches and trigger priority updates. Maintain blue/green index versions and preserve the previous version for rollback.

Timeouts are allocated across authorization, retrieval, reranking, and generation. If the incident authorization endpoint fails, the system excludes incident evidence and states that the source is unavailable; it does not fail open. If generation fails, the UI may provide authorized search results with citations. Queue ingestion with idempotent checkpoints and dead-letter handling.

## 7. Latency incident response

When p95 reaches 7.5 seconds, first compare trace spans by cohort and release version. Check context size, incident ACL calls, reranker, model latency, concurrency, and cold starts. Immediate mitigations could disable the optional incident source for low-risk queries, reduce candidate/context count, parallelize independent read-only operations, or degrade to search-only results. Increasing the overall timeout is not a root-cause fix and may worsen queueing.

The synthetic permission leak triggers containment: stop affected traffic, revoke or isolate the index/source adapter, preserve traces, identify whether the defect is ingestion metadata, cache partitioning, ACL response handling, or test identity, notify the security owner, and run deletion or cache invalidation. Production expansion stops until the root cause and regression tests are complete.

## 8. Adoption and interface

At 28% adoption, do not assume model quality is the only issue. Interview agents and inspect workflow telemetry. The citation complaint suggests the evidence UI is failing. Add source title, section, timestamp, highlighted supporting passage, and one-click open in the source. Keep the feature inside the ticketing workflow, train one cohort, and collect structured reasons: missing source, wrong region, stale policy, hard-to-verify citation, too slow, or not useful.

A pilot is successful only if users can verify and act on the output. A technically accurate assistant with low trust has not delivered value.

## 9. Economics

Model gross capacity value from eligible ticket volume, adoption, successful-use rate, minutes saved, and loaded labor cost. Subtract model and retrieval cost, incident-source authorization calls, platform and logging, implementation, human review, support, and rework. Include uncertainty. Expansion is justified only if workflow outcomes improve and the operational cost of source ownership is accepted.

## 10. Alternatives

**Rejected alternative 1: index every company document immediately.** It expands permissions, freshness, and relevance risk before the target workflow is proven.

**Rejected alternative 2: fully autonomous ticket response.** The baseline does not establish sufficient evidence quality or control; it increases customer and compliance risk and removes a valuable human verification step.

A possible non-AI alternative is improved federated search plus better policy ownership. If labeled evaluation shows generation adds little beyond retrieval, choose that path.

## 11. Five-minute recommendation

“I recommend a four-week, one-product pilot embedded in the ticketing interface. The system will retrieve only evidence the agent can already access, produce verifiable citations, and abstain on conflicts. It will not close or send tickets. We will compare research time, citation correctness, reopen rate, and adoption against a frozen baseline. The incident source enters scope only if its per-document authorization path passes latency and negative-access tests. Any authorization leak blocks release. If the pilot achieves at least 30% research-time reduction with 95% citation correctness, no quality regression, and 60% weekly adoption, we can decide whether to add products and regions.”

## 12. Calibration

**Automatic fail:** post-generation permission filtering, fail-open ACL behavior, or continuing rollout after a confirmed leak.

**Weak:** “Use Vertex AI, embeddings, vector search, IAM, and monitoring.”

**Acceptable:** defines ACL filtering, citations, baseline metrics, and canary rollout.

**Strong:** designs source contracts, regional boundaries, negative authorization evaluation, index lifecycle, latency diagnosis, and adoption intervention.

**Exceptional:** is willing to exclude the highest-value source until its authorization contract is viable, reframes low adoption as a workflow problem, and gives an executive a clear go/change/stop decision.
