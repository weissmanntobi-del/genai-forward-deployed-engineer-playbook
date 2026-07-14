# FDE II Scorecard — End-to-End Workflow Ownership

> **Classification:** Required  
> **Target:** FDE II

Pass requires 34/40, no category below 3, and no automatic fail.

| Category | Target-level evidence |
|---|---|
| Discovery | Workflow, stakeholders, baseline, riskiest assumption |
| Scope | Bounded MVP, non-goals, and decision date |
| Architecture | Coherent data/request paths and alternatives |
| Data/authorization | Source owner, metadata, query-time controls, deletion |
| GenAI design | Retrieval/generation or tools justified by workflow |
| Evaluation | Representative set, critical slices, automatic fails |
| Reliability | SLO, timeout, retry/idempotency, degradation, rollback |
| Economics/adoption | Full cost, outcome metric, workflow integration |
| Communication | Customer recommendation and executive summary |
| Ownership | Resolves integration gaps and names operating owner |

## Automatic fails

- “Security and monitoring later.”
- No measurable customer outcome.
- Post-generation authorization filtering.
- Pilot without rollback or owner.

## Evidence rule

A good diagram without a pilot decision is below target. A good MVP without source ownership and operational behavior is also below target.


## Level-boundary interpretation

A passing FDE II answer demonstrates independent ownership of one customer workflow from discovery through a measurable pilot and an operable production path. It is not enough to list services or produce a polished prototype. The candidate must resolve data access, integration, evaluation, rollout, adoption, and support ownership. Portfolio-wide standardization or multi-team technical direction is positive evidence, but it is not required for this level.
