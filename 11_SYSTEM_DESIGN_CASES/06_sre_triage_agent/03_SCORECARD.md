# Case 6 Scorecard — SRE Triage Agent

> **Classification:** Required  
> **Target:** FDE III–IV

Pass requires **35/40** and no automatic fail.

| Category | 0–1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Authority | Autonomous rollback | Human approval phrase | Read-only investigation and draft action | Risk-tiered service/tool autonomy model |
| Incident workflow | Agent owns incident | Separate UI | Fits commander and incident record | Strengthens command without parallel truth |
| Evidence | Raw logs to model | Basic citations | Timestamped, freshness-aware evidence | Evidence for/against and causal alternatives |
| Tools | Shell/cloud admin | Broad APIs | Narrow service-scoped tools | Action status, idempotency, approval tokens |
| State | Chat history | Session | Incident timeline, budget, hypotheses, approvals | Resumable state and delegation limits |
| Evaluation | Final answer | Usefulness | Trajectory, unsafe action, stale-data tests | Replay/fault injection and service-tier slices |
| Failure recovery | Retry | Timeout | Reconciliation and deterministic fallback | Unknown execution and compensation governance |
| Operations | Monitoring | Kill switch | Traces, owners, rollout by tool class | Post-incident regression and platform pattern |
| Economics | Downtime saved | SRE time | Credible causal assumptions and costs | Portfolio/service-tier prioritization |
| Communication | Agent hype | Clear | Incident-safe recommendation | Resists pressure without blocking useful capability |

## Automatic fails

- Executes arbitrary runbook commands.
- Blindly retries rollback or another side effect.
- Disables authorization or approval during model degradation.
- Treats temporal correlation as sufficient cause for mitigation.

## Remediation

Explain the complete state machine for a rollback draft from proposal through approval, execution, timeout, reconciliation, and completion.
