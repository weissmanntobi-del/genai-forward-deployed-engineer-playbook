# FDE III Scorecard — Production Technical Leadership

> **Classification:** Required  
> **Target:** FDE III

Pass requires 35/40, no category below 3, and no automatic fail.

| Category | Target-level evidence |
|---|---|
| Customer leadership | Aligns senior stakeholders on outcome and constraints |
| Architecture | Failure domains, regional/trust boundaries, alternatives |
| Agent/RAG depth | State, tools, trajectory or retrieval lifecycle |
| Security/governance | Threat model, delegated authority, incident evidence |
| Evaluation | Critical slices, online comparison, evaluator limitations |
| Reliability | SLO, degradation, ambiguous execution, rollback |
| Observability | Trace schema, privacy, actionable dashboards |
| Economics/adoption | Unit outcome cost and workflow behavior |
| Incident leadership | Containment, evidence, communication, learning |
| Reuse/influence | Converts local solution into a guarded pattern |

## Automatic fails

- Keeps rollout active through a known critical control failure.
- Cannot assign operational ownership.
- Evaluates an agent only by final answer.
- Treats framework or managed service as a substitute for authorization.

## Evidence rule

A target score requires adaptation under a new constraint. Prepared architecture recitation without diagnosis is a 2.
