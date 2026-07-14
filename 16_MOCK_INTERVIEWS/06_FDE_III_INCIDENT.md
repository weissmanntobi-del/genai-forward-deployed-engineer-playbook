# Mock 6: FDE III — GenAI Production Incident Leadership

> **Classification:** Required  
> **Target:** FDE III

**Duration:** 60 minutes  
**Format:** incident simulation

## Initial alert

At 09:15, quality monitoring shows a 12% drop in accepted answers for one region. At 09:19, security reports two unauthorized citation candidates in synthetic tests. At 09:22, cost per request is 2.4× baseline. A model configuration and index version changed the previous evening.

## Candidate responsibilities

Act as incident technical lead. State severity, immediate containment, roles, evidence preservation, customer communication, and diagnostic plan. The interviewer supplies facts only when requested.

## Available evidence

- Application version unchanged.
- New index uses a different metadata normalizer.
- New prompt requests more context.
- One source connector emitted blank group labels.
- Model retries increased after quota errors.
- The old index is still available.

## Simulation flow

### 0–10 minutes: containment

Expected priorities: stop expansion, route affected region to known-good configuration or disable the feature, isolate blank-ACL content, preserve traces, and involve security/data/source owners. Fail closed.

### 10–30 minutes: hypothesis-driven diagnosis

Require a hypothesis tree separating authorization, quality, and cost. Strong candidates compare old/new index candidates, inspect metadata defaults, prompt context size, retries, and version cohorts. They avoid changing three variables before identifying impact.

### 30–42 minutes: decision

Ask whether to roll back model, prompt, index, or all. A strong answer rolls back the index path immediately for confidentiality, may also revert prompt/retry config for cost, and verifies the rollback with negative authorization tests before resuming.

### 42–52 minutes: stakeholder updates

Candidate gives a 60-second executive update and a technical owner update. The executive version states impact, containment, current risk, next decision, and timing without unsupported certainty.

### 52–60 minutes: prevention

Require mechanisms: deny missing ACL, connector publication gate, index-diff evaluation, critical slice, context/token budget, retry cap, change bundling policy, and incident learning review.

## Scoring

Containment, prioritization, evidence, diagnosis, rollback, security judgment, communication, owner coordination, prevention, and composure; pass at 36/40.

## Automatic fails

- Keeps serving suspect evidence to gather more data.
- Defaults blank ACL to public/all.
- Attributes the incident to the model without inspecting the index.
- Announces no customer impact before scope analysis.

## Remediation

Write a one-page post-incident review with root cause, contributing factors, detection gap, customer impact method, corrective actions, owners, and validation evidence.
