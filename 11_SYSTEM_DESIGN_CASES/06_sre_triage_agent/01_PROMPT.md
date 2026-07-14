# Case 6: SRE Incident Triage Agent

> **Classification:** Required  
> **Target:** FDE III–IV

## Customer situation

A platform team supports 300 services. During incidents, responders search dashboards, recent deployments, runbooks, tickets, and chat history. Mean time to useful hypothesis is 18 minutes. Leadership wants an agent that investigates alerts and rolls back bad deployments automatically.

## Candidate task

Design a production incident-triage agent that gathers evidence, proposes hypotheses, and assists mitigation without creating unsafe actions. Define tool boundaries, state, approval, observability, evaluation, failure recovery, and the operating model with incident command.

## Requirement changes

- Monitoring APIs are occasionally stale or inconsistent.
- Runbooks contain commands copied from old environments.
- The agent recommends rollback after a dependency, not the service itself, changed.
- A rollback request times out after execution may have started.
- During a major incident, the model endpoint is degraded and responders demand a bypass.

## Deliverables

- Incident workflow and authority map.
- Tool catalogue with risk classes.
- Evidence and hypothesis schema.
- Trajectory evaluation and red-team plan.
- Ambiguous-execution recovery.
- Degraded-mode and kill-switch design.

## Interviewer intent

This case tests advanced agent reliability: evidence freshness, stale runbooks, causal uncertainty, side-effect idempotency, human command structure, and safe degradation under pressure.

## Quantitative constraints

The platform has a fifteen-minute mitigation objective for severity-one incidents, but only the incident commander may authorize a production mutation. Evidence older than five minutes must be labeled stale. The candidate must define an append-only action ledger, a maximum tool-call budget, and a deterministic fallback that remains useful when the model endpoint or one telemetry source is unavailable.
