# Mock 5: FDE III — Governed Agentic Workflow

> **Classification:** Required  
> **Target:** FDE III

**Duration:** 70 minutes  
**Format:** architecture, trajectory evaluation, and stakeholder challenge

## Scenario

A customer wants an operations agent that reads alerts, checks deployment and ticket systems, updates an incident channel, and can create rollback drafts. Three teams own the tools; security is concerned about delegated authority; operations wants faster response.

## Architecture phase (0–25 minutes)

The candidate must decide where deterministic workflow is sufficient and where model planning is useful. Require explicit agent contract, state, tool schemas, risk classes, approvals, step/time/cost budgets, idempotency, and kill switch.

Interviewer probes:

- Which identity executes each tool?
- What if a tool response contains instructions?
- How is repeated tool use detected?
- Who owns the workflow when a delegated agent fails?
- What is persisted between steps?

## Evaluation phase (25–42 minutes)

Ask for trajectory-level evaluation. The candidate should test tool choice, arguments, sequence, recovery, unauthorized proposals, side effects, and final outcome. Introduce a case where the final answer is correct but the agent queried an unauthorized system; it must fail.

Require offline scenarios, shadow mode, canary, critical slices, and automatic fails.

## Failure phase (42–58 minutes)

A rollback draft tool times out after the downstream system may have created the draft. The agent calls it again with slightly different text. Ask the candidate to contain, reconcile, and redesign. Expect idempotency key, operation status, unknown state, repeated-call fingerprint, and human escalation.

Then the model endpoint is unavailable during a live incident. The candidate must define deterministic degraded behavior rather than bypass controls.

## Stakeholder phase (58–70 minutes)

Security requests read-only forever; operations requests autonomous rollback. The candidate must propose evidence gates and a risk-tiered path. The strongest answer preserves read-only production value while creating a separate, narrow authority decision for one reversible action class.

## Scoring

Architecture, authority, tool design, state, evaluation, reliability, observability, stakeholder leadership, economics, and communication; pass at 35/40.

## Automatic fails

- Broad general-purpose tool.
- Model self-authorizes.
- Blind side-effect retry.
- Evaluation only checks final text.
- Outage bypasses policy.

## FDE III signal

The candidate creates a cross-team tool contract and operating mechanism, not merely a single agent implementation.

## Remediation

Produce a state-transition table for every action status and a reusable tool onboarding checklist for the three owning teams.
