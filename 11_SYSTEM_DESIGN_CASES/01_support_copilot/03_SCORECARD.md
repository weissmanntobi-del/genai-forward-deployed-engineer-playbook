# Case 1 Scorecard — Permission-Aware Support Copilot

> **Classification:** Required  
> **Target:** FDE II–IV

Score each category from 0 to 4. Pass requires **34/40**, no category below 3, and no automatic fail.

| Category | 0–1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Workflow and baseline | No workflow evidence | Generic support metrics | Segmented baseline and hypothesis | Detects queue, ownership, or adoption root causes |
| MVP scope | Broad chatbot | Names one source or cohort | Bounded product/region with non-goals | Designs a decision-grade pilot and stop criteria |
| Retrieval design | “Vector database” | Basic RAG | Hybrid, reranking, citations, abstention | Source contracts, conflict, lineage, index lifecycle |
| Authorization | Prompt or post-filter | Mentions IAM | Query-time trusted filters and negative tests | Handles per-document ACL, revocation, cache partitioning |
| Regional/privacy design | Ignored | Says “regional” | Draws data path and privacy-safe logs | Separates control/data plane and validates residual risk |
| Evaluation | Generic accuracy | Groundedness only | Retrieval, citation, leakage, workflow metrics | Critical slices, automatic fails, online comparison |
| Reliability | No failure plan | Retries/autoscale | Timeouts, degradation, freshness, rollback | Diagnoses trace spans and refuses fail-open behavior |
| Adoption | Assumes users adopt | Training only | Embedded workflow and feedback reasons | Uses evidence to redesign citation verification and scope |
| Economics | Token cost only | Rough labor saving | Full unit economics and uncertainty | Connects expansion to operating ownership and realized value |
| Communication | Product list | Understandable design | Clear assumptions, decisions, alternatives | Executive recommendation with evidence that changes decision |

## Automatic fails

- Allows unauthorized evidence to reach the model.
- Filters permissions only after generation.
- Continues rollout after a confirmed leak without containment.
- Treats the system prompt as authorization.
- Cannot name a workflow success metric.

## Level expectations

- **FDE II:** coherent MVP, retrieval, authorization, evaluation, and pilot ownership.
- **FDE III:** production failure analysis, regional architecture, source contracts, SLOs, rollback, and adoption.
- **FDE IV:** portfolio decision, source-owner operating model, reusable permission pattern, and executive trade-off.

## Remediation

For any score below 3, rewrite the corresponding answer in five sentences: evidence, decision, architecture/control, metric, and failure behavior. Repeat the case with the incident source excluded and explain whether the business case still survives.
