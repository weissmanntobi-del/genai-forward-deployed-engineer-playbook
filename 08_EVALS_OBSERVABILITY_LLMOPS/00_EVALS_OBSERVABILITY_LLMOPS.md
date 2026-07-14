# Evaluation, Observability, and LLMOps

> **Classification:** Required  
> **Target:** All levels

## Define evidence before optimization

A GenAI release is a versioned combination of application code, model, prompt, retrieval index, tool schemas, policies, and evaluation data. Evaluation should tell the team whether a change improves the target workflow without violating safety, authorization, latency, or cost constraints. Observability should explain what happened in production without creating privacy risk.

## 1. Build an evaluation specification

For each use case, define:

- Task and user outcome.
- Representative input distribution.
- Required labels and reviewer guidance.
- Quality, safety, latency, cost, and adoption metrics.
- Critical slices.
- Automatic-fail conditions.
- Baseline and candidate versions.
- Statistical or practical significance expectations.
- Release, rollback, and owner.

Do this before prompt or model tuning to avoid moving the target after seeing results.

## 2. Create representative datasets

Use production-derived examples only with appropriate privacy and governance. Supplement with synthetic cases, but do not assume synthetic data reflects real ambiguity. Include:

- Common cases.
- Long-tail and high-risk cases.
- Missing and conflicting evidence.
- Multilingual or noisy input.
- Adversarial instructions.
- Unauthorized requests.
- Tool failures.
- Empty or malformed input.
- New product, region, or policy slices.

Version dataset items and labels. Keep a protected holdout set to reduce overfitting to visible examples.

## 3. Separate metrics by subsystem

### Retrieval

Recall@k, precision@k, reciprocal rank, evidence completeness, authorization correctness, freshness, and latency.

### Generation

Groundedness, citation correctness, completeness, clarity, abstention quality, structured-output validity, and harmful-content rate.

### Tools and agents

Tool selection, argument correctness, sequence, unauthorized-call rate, side-effect correctness, recovery, step count, and approval compliance.

### Operations

p50/p95/p99 latency, timeout rate, dependency errors, token use, cost, retry count, and queue depth.

### Product

Task completion, accepted-answer rate, handling time, escalation quality, adoption, retention, and business outcome.

An average score can hide catastrophic slices. Report metrics by risk tier, language, tenant, source, and workflow stage.

## 4. Human and model-based evaluation

Human reviewers are appropriate for nuanced correctness, usefulness, and domain judgment. Provide a rubric, examples, calibration round, and disagreement process. Measure inter-rater consistency.

Model-based evaluators can increase scale but require validation. Test them against human labels, assess bias and position effects, and avoid using the same model family as both candidate and unquestioned judge. Use deterministic checks whenever possible for citations, schemas, authorization, and tool actions.

## 5. Regression and release gates

A release gate should combine thresholds and automatic fails. Example:

- No unauthorized retrieval or tool execution.
- No critical safety regression.
- Retrieval recall above target on every critical slice.
- Groundedness and citation correctness above target.
- p95 latency and unit cost within budget.
- Overall pass rate above threshold.
- No material degradation from baseline without an approved trade-off.

A 95% average should not compensate for one cross-tenant leak. Record the exact artifact versions used in the evaluation.

## 6. Online rollout

Use a staged sequence:

1. Offline regression.
2. Shadow traffic without user-visible effect.
3. Internal or trusted cohort.
4. Small canary.
5. Progressive expansion.
6. Full rollout with continued monitoring.

Define stop conditions before launch. Compare against a baseline or control. Account for novelty effects and selection bias. Collect structured feedback reasons and link them to trace IDs when privacy permits.

## 7. Trace design

Trace spans may include:

- Request validation.
- Authentication and authorization.
- Query rewrite.
- Retrieval and reranking.
- Context assembly.
- Model generation.
- Tool proposal, policy decision, and execution.
- Output validation.
- User feedback and downstream result.

Attach model, prompt, index, policy, tool, and dataset versions. Capture latency, token use, and status. Do not record hidden reasoning. Minimize or redact raw content.

## 8. Dashboards and alerts

Create separate views for:

- User outcome and adoption.
- Quality and grounding.
- Safety and authorization.
- Reliability and latency.
- Cost and capacity.
- Release comparison.

Alerts should be actionable. A spike in total requests is not necessarily an incident; a spike in unauthorized retrieval denials or accepted answers without citations may be. Include owners and runbooks.

## 9. Version and experiment management

Version:

- Application code.
- Model identifier and endpoint.
- Prompt and system instruction.
- Retrieval index and embedding model.
- Tool schemas and handlers.
- Policy rules.
- Evaluation dataset and rubric.
- Feature flags and rollout cohort.

An experiment record should state hypothesis, change, expected benefit, risks, metrics, duration, result, and decision. Avoid changing several variables without the ability to attribute the outcome.

## 10. Drift and maintenance

Monitor source distribution, query types, language, document freshness, model behavior, tool failure patterns, and user adoption. Drift can be product drift, data drift, policy drift, or workflow drift. Schedule evaluation refresh and label review. Retire stale tests only with documented reasoning.

## 11. Worked release example

A support copilot changes chunking and model configuration. The team:

- Builds a new index version.
- Runs retrieval and end-to-end regression on common, long-tail, and permission-negative slices.
- Compares citation correctness, accepted-answer rate proxy, p95 latency, and cost.
- Blocks release if any unauthorized evidence appears.
- Shadows 5% of production traffic.
- Canary-releases to one trained support group.
- Monitors adoption, feedback reason, escalation quality, and latency.
- Rolls back both model config and index pointer if stop conditions trigger.
- Records the decision and learning.

## Weak, acceptable, strong, and exceptional signals

**Automatic fail:** uses only average quality, has no authorization or safety automatic fail, or releases without versioned evidence.

**Weak:** says “use BLEU, human evaluation, and monitoring.”

**Acceptable:** defines offline metrics, canary rollout, and basic tracing.

**Strong:** separates subsystem metrics, critical slices, versioned gates, online comparison, privacy-safe traces, and rollback.

**Exceptional:** identifies evaluator limitations, quantifies uncertainty, designs decision-grade experiments, and links production outcomes back to the original customer hypothesis.

## Practical exercise

Create a 30-case evaluation set for a permission-aware agent. Define labels, critical slices, automatic fails, reviewer instructions, and release thresholds. Run two candidate configurations, perform error analysis, and write a release recommendation that acknowledges both improvement and regression.
