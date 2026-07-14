# Case 2 Scorecard — Financial Compliance Review

> **Classification:** Required  
> **Target:** FDE II–IV

Pass requires **35/40**, every safety-critical category at 4 or explicitly justified 3, and no automatic fail.

| Category | 0–1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Product authority | Autonomous by default | Vague human review | Draft/recommendation boundary | Risk-tiered authority and governance decision |
| Workflow baseline | Speed only | Basic volume/time | Segmented quality and audit baseline | Exposes rare-risk dominance and reviewer behavior |
| Evidence architecture | Free-form prompt | Retrieves case data | Versioned evidence bundle and citations | Signed lineage, historical policy, reproducibility |
| Authorization/privacy | Generic IAM | Role access | Case/purpose/field enforcement and minimization | Regional design, separate identities, privacy-safe debugging |
| Policy reasoning | Latest document | Mentions versions | Effective-date policy mapping | Conflict, owner approval, superseded-policy controls |
| Evaluation | Average accuracy | Human review metric | Critical slices and automatic fails | Expert calibration, proxy analysis, edit/behavior measures |
| Auditability | Logs outputs | Stores prompt | Versions, edits, final decision | Reconstruction strategy and limitation disclosure |
| Reliability | Retry model | Fallback manual | Abstention, index rollback, incident plan | Impacted-case re-review and multi-artifact rollback |
| Economics | Labor savings | Adds token cost | Full review/audit/rework model | Risk-adjusted scenarios and rejects unsafe target |
| Communication | Compliance jargon | Understandable | Clear controlled pilot | Challenges sponsor while preserving business path |

## Automatic fails

- Recommends automatic closure without explicit authority and evidence.
- Accepts missed critical evidence because average metrics improve.
- Cannot identify the policy version used.
- Sends unnecessary sensitive data to the model.
- Claims audit reproducibility without preserving inputs and outputs.

## Level expectations

- **FDE II:** bounded analyst-assist workflow and correct evidence architecture.
- **FDE III:** model-risk evaluation, regional operations, incident and re-review plan.
- **FDE IV:** governance mechanism, risk appetite negotiation, and reusable regulated-workflow pattern.

## Remediation

Re-answer the case under a constraint that no raw case narrative may leave the case system. Design a minimal structured evidence contract and explain which product value remains.
