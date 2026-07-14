# Case 1: Permission-Aware Enterprise Support Copilot

> **Classification:** Required  
> **Target:** FDE II–IV

## Customer situation

A global software company has 2,000 support agents in three regions. Agents search product documentation, incident notes, policy pages, and customer-specific entitlements before responding. Median active research time is eight minutes, first-contact resolution is 62%, and 14% of responses are reopened. The most useful incident source has group-based permissions that change daily. The company wants a copilot embedded in its ticketing interface.

## Candidate task

In 50 minutes:

1. Clarify the current workflow, user cohorts, data owners, and business baseline.
2. Define a four-week MVP with explicit non-goals.
3. Design ingestion, permission-aware retrieval, generation, citations, feedback, and operations.
4. Specify identity propagation, index freshness, deletion, and incident containment.
5. Define offline and online evaluation, release gates, SLOs, cost model, and adoption plan.
6. Present a five-minute executive recommendation.

State assumptions and identify the first three pieces of evidence you would request.

## Requirement changes

At minute 20, the interviewer introduces these constraints:

- The incident source cannot export a complete ACL snapshot; it provides only per-document checks.
- Legal requires that European content remain within approved regional processing boundaries.
- The sponsor wants the copilot to draft ticket updates automatically.

At minute 35:

- p95 latency rises from 3.2 to 7.5 seconds at 20% traffic.
- Adoption is 28%, and agents say citations are hard to verify.
- A permission leak is detected in a synthetic canary account.

Explain containment, diagnosis, scope changes, and release decision.

## Deliverables

- Current-state and target workflow.
- Architecture diagram with identity and trust boundaries.
- Metric and evaluation table.
- Rollout and rollback plan.
- Cost and ROI assumptions.
- Two rejected alternatives.

## Interviewer intent

This case tests whether the candidate treats RAG as an authorization and operating system, not a chat demo. The best answer narrows the workflow, refuses unsafe automation after the leak, and makes adoption and source ownership part of the architecture.
