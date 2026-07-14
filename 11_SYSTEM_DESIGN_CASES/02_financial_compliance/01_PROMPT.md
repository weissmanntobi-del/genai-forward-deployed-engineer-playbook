# Case 2: Financial Compliance Review Assistant

> **Classification:** Required  
> **Target:** FDE II–IV

## Customer situation

A regulated financial institution reviews 45,000 transaction-alert narratives per month. Analysts gather evidence from case data, policy versions, customer records, and prior investigations. Median review time is 22 minutes, disagreement between reviewers is 18%, and audit preparation is costly. The sponsor asks for an assistant that recommends case disposition.

## Candidate task

Design a system that improves analyst throughput and consistency while preserving human accountability and complete audit evidence. Define the product boundary, architecture, access model, evaluation, rollout, operations, and economics. Address protected data, policy versioning, bias or proxy risk, and regional processing.

## Requirement changes

- Compliance wants the model to explain which policy clause drove the recommendation.
- The policy corpus contains superseded documents that analysts still reference.
- The sponsor demands 50% productivity improvement and suggests automatic closure for “obvious” cases.
- During shadow testing, the assistant misses rare evidence linked to high-risk cases but improves average review time.
- A regulator requests a reconstruction of every model-assisted decision from six months ago.

## Deliverables

- Decision-support versus decision-authority boundary.
- Evidence and audit architecture.
- Risk-tiered evaluation and automatic-fail policy.
- Reviewer workflow and escalation.
- Retention and reproducibility plan.
- ROI model including false escalation, missed risk, and audit effort.

## Interviewer intent

This case tests whether the candidate resists average-metric optimization in a high-consequence workflow and can design for policy provenance, reproducibility, and human accountability.
