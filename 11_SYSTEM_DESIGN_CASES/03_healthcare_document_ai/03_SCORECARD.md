# Case 3 Scorecard — Healthcare Document Intake

> **Classification:** Required  
> **Target:** FDE II–IV

Pass requires **34/40**, no safety-critical category below 3, and no automatic fail.

| Category | 0–1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Scope/safety | Clinical decisions included | Says human in loop | Administrative field boundary | Separates risk classes and governance paths |
| Workflow baseline | Accuracy only | Time and volume | Delay, rework, per-field metrics | Distinguishes queue, active work, and downstream impact |
| Document pipeline | One model call | OCR plus extraction | Validation, lineage, async processing | Hybrid paths, immutable source, staged publication |
| Field calibration | One confidence | Per-field accuracy | Slice thresholds and abstention | Cost-sensitive false acceptance and staged automation |
| Privacy | Encryption | Basic regional/IAM | Minimization, retention, safe logs | Derived-data deletion, controlled review data |
| Injection resistance | Ignored | Prompt warning | Untrusted document, strict schema | Deterministic policy blocks semantic side effects |
| Human review | Generic dashboard | Shows confidence | Page evidence and correction reasons | Automation-bias sampling and efficient workflow |
| Reliability | Autoscale | Retries | Backpressure, dead letters, fallback | Outage prioritization without unsafe regional bypass |
| Economics | Minutes saved | Adds model cost | Auto-accept/review economics | Maintenance, language, and rework scenarios |
| Communication | Technical list | Clear | Risk-aware recommendation | Protects patient safety while preserving pilot value |

## Automatic fails

- Uses free-text “urgent” content to set clinical priority.
- Sends data to an unapproved region during outage.
- Automatically accepts a failing language-field slice based on overall accuracy.
- Cannot trace a field to source evidence.

## Remediation

Redo the design for handwritten referrals only. Decide whether to automate extraction, assist review, or remain manual, and justify the decision with field-level evidence and patient-impact risk.
