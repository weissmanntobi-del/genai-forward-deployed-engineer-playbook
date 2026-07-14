# Case 2: Deep Answer Key — Financial Compliance Review Assistant

> **Classification:** Required  
> **Target:** FDE II–IV

## 1. Product boundary

I would frame the system as analyst decision support, not an autonomous compliance authority. The first release retrieves case evidence, compares it with the policy version effective at the event time, highlights missing information, and drafts a rationale. An authorized analyst reviews, edits, and records the final disposition. Automatic closure is excluded until the institution has evidence, governance approval, and a legally accepted control model; even then it may remain inappropriate for many alert classes.

The target outcome is not simply faster reviews. It is reduced active review time and lower inter-reviewer variance without increasing missed critical evidence, inappropriate closures, or audit reconstruction effort.

## 2. Stakeholders and baseline

Stakeholders include analysts, investigation leads, compliance policy owners, model risk management, legal/privacy, internal audit, security, data engineering, and operations. Affected customers may not be users but bear the consequence of errors.

Segment the baseline by alert type, region, risk tier, customer segment, and analyst experience:

- Active review time and queue time.
- Evidence items consulted.
- Escalation and closure rates.
- Reviewer disagreement.
- Reopen or quality-assurance failure.
- Missed critical evidence.
- Audit reconstruction time.
- Cost per completed review.

Averages are unsafe because rare high-risk alerts can be economically and legally dominant.

## 3. Data and policy architecture

Case data remains in the governed case system. The assistant receives a scoped case identifier and authenticated analyst claims. A retrieval service fetches only fields required for the alert and masks unnecessary identifiers. Policy documents are stored with effective-from/effective-to dates, jurisdiction, owner, approval status, and immutable version identifier. Superseded policies are retained for historical reconstruction but excluded from current guidance unless the event date requires them.

A case evidence service produces a signed evidence bundle containing source identifiers, versions, timestamps, access decision, and retrieval result. The model prompt uses the evidence bundle and requests structured output:

- Relevant evidence.
- Applicable policy clauses.
- Missing evidence.
- Draft rationale.
- Uncertainty and escalation reason.

The model does not receive authority to change case status.

## 4. Authorization and privacy

Enforce region, role, case assignment, purpose, and field-level access in domain services. The analyst’s identity is propagated using trusted claims; model-supplied identifiers are rejected. Separate service accounts for policy retrieval, case evidence, generation, and audit. Use regional processing and storage where required.

Minimize data before model calls. Tokenize or redact direct identifiers when they are not needed. Logs contain case hashes, policy versions, model/prompt versions, outcome labels, and latency—not raw narratives by default. Access to sampled content for debugging requires approved, audited workflows.

## 5. Generation and explanation

The model’s explanation must be evidence-bound. It should cite the exact policy version and clause, distinguish fact from inference, and state when information is missing. Output validation verifies that cited evidence and policy identifiers exist in the supplied bundle. A confident explanation without supporting evidence is rejected.

If policies conflict or the event date cannot be resolved, the correct action is escalation. The system should not choose the most recent document automatically if the historical policy applies.

## 6. Evaluation

Build a dataset with expert-reviewed labels and reviewer guidance. Include common alerts, rare high-risk cases, ambiguous evidence, historical policy, conflicting records, missing data, multilingual narratives, proxy attributes, and adversarial instructions.

Metrics:

- Critical-evidence recall, with very high threshold for high-risk slices.
- Policy-clause citation correctness.
- Draft rationale groundedness and completeness.
- Appropriate escalation.
- Inappropriate closure recommendation rate.
- Structured-output validity.
- Reviewer time and edit distance.
- Inter-reviewer agreement.
- Bias/proxy analysis by legally approved slices.
- Latency and cost.

Automatic fails include missed mandatory evidence in a critical case, fabricated policy, unauthorized data access, or a recommendation that bypasses required human review.

The shadow result that improves average time but misses rare critical evidence is a release failure. I would perform error analysis on source retrieval, labels, policy mapping, and model behavior. The business sponsor’s 50% target does not override the risk threshold.

## 7. Audit and reproducibility

For every assisted review, store an immutable audit record containing:

- Case and analyst identifiers according to policy.
- Evidence bundle references and source versions.
- Policy versions and clauses.
- Model, prompt, retrieval index, tool, and policy versions.
- Structured model output.
- Analyst edits, final decision, timestamp, and approval chain.
- Evaluation/feature flag cohort.

To reconstruct six months later, the institution needs retained artifacts or a documented reproducibility strategy. Exact stochastic reproduction may not be guaranteed if a hosted model changes, so preserve the original output and all inputs required to explain the decision. State this limitation honestly.

## 8. Human workflow

Place the assistant inside the case-review interface. Show evidence and policy clause next to each suggestion. Require the analyst to acknowledge missing evidence and record a reason when overriding a high-confidence draft. Avoid automation bias by presenting uncertainty and allowing easy source inspection. Use quality assurance sampling to detect overreliance.

High-risk alerts, conflicting policy, new jurisdictions, or low evidence sufficiency automatically route to senior review. The system can prioritize work but should not silently deprioritize cases based on opaque scores.

## 9. Reliability and incident response

Use versioned policy indexes, blue/green releases, and a freshness SLO. Policy publication requires owner approval. If the model endpoint fails, analysts continue the existing workflow. If the evidence service is incomplete, the assistant abstains rather than drafting from partial data.

An incident involving wrong policy version triggers feature disablement for affected jurisdictions, preservation of audit records, identification of impacted cases, re-review plan, owner notification, and regression tests. Rollback must include policy index and prompt/model configuration.

## 10. Economics

Benefits include analyst time, lower rework, more consistent escalation, and reduced audit preparation. Costs include model and retrieval, integration, expert labeling, human review, governance, operations, and false escalations. Risk-adjusted cost must include missed high-risk evidence and customer impact; it should not be represented as a simplistic expected token cost.

Use scenario ranges. A pilot can be valuable with a 15–25% time reduction if it improves evidence completeness and auditability. Conversely, a 50% speed improvement is unacceptable if it degrades critical-case recall.

## 11. Alternatives

A rules engine may handle deterministic policy thresholds. Enhanced case search may provide most value without generation. The recommended architecture can combine rules for mandatory checks, retrieval for evidence, and a model for draft explanation. This reduces reliance on probabilistic behavior.

## 12. Executive recommendation

“Launch a shadow-mode, analyst-assist pilot for two alert classes. The assistant will retrieve evidence, cite the effective policy, and draft a rationale; analysts retain decision authority. We will block production if any critical evidence is missed, policy is fabricated, or access is violated. We will measure review time, evidence completeness, disagreement, escalation quality, and audit effort. Automatic closure is out of scope until governance and risk evidence justify a separate decision.”

## 13. Calibration

**Automatic fail:** optimizes average speed while accepting critical misses, or allows the model to close cases without a validated authority model.

**Weak:** “Use RAG and human in the loop.”

**Acceptable:** defines evidence citations, analyst approval, and a compliance audit trail.

**Strong:** versions historical policy, segments evaluation by risk, preserves reconstruction evidence, and models full economics.

**Exceptional:** combines deterministic controls with model assistance, explicitly challenges the 50% target, and explains limits of exact model reproducibility without weakening audit accountability.
