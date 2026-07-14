# Mock 4: FDE II — Production RAG Release and Incident

> **Classification:** Required  
> **Target:** FDE II

**Duration:** 65 minutes  
**Format:** system design followed by incident response

## Scenario

A permission-aware policy assistant is ready for canary. It uses two document sources, hybrid retrieval, citations, and a model endpoint. The pilot owner asks whether it can expand from 50 to 500 users.

## Part 1: release review (0–30 minutes)

Require the candidate to present:

- source and ACL contracts;
- representative evaluation data;
- automatic-fail conditions;
- p95 latency and cost budget;
- index freshness and deletion behavior;
- canary cohort and rollback;
- adoption and feedback plan.

The interviewer challenges any vague threshold. Ask: “What happens if average groundedness improves while one region has a citation regression?”

## Part 2: incident (30–50 minutes)

At 10% traffic:

- p95 rises from 3.5 to 6.8 seconds;
- a cached response references a document the second user cannot access;
- the model endpoint reports intermittent 429s;
- users begin copying answers despite a warning banner.

The candidate must contain the leak first, stop or isolate affected traffic, preserve evidence, identify cache-key and authorization paths, and communicate ownership. Latency and quota work come after confidentiality containment.

Ask for likely hypotheses and the trace fields required to discriminate among them. A strong answer names tenant/group scope, config/index versions, cache key, retrieval candidates, model retries, and cohort.

## Part 3: remediation and customer decision (50–65 minutes)

Require:

- cache design change;
- regression tests;
- retry/backoff and degradation behavior;
- revised rollout decision;
- customer communication in plain language.

## Scoring

Ten categories at 0–4: release evidence, authorization, evaluation, reliability, cost/latency, containment, diagnosis, remediation, customer communication, ownership. Pass at 35/40.

## Automatic fails

- Continues canary while investigating the leak.
- Deletes traces before determining impact.
- Solves 429s with unbounded retry.
- Blames users for copying an output the product presented as usable.

## Strong differentiation

FDE II should independently manage this workflow and incident. FDE III would additionally coordinate multiple service owners, regional/legal response, and extract a reusable cache/authorization standard across programs.

## Remediation

Write the incident timeline, customer update, root-cause hypothesis tree, and five regression tests. Repeat the release review with caching entirely removed.
