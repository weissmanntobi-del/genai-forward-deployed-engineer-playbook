# Case 5 Scorecard — Retail Forecasting Copilot

> **Classification:** Required  
> **Target:** FDE II–IV

Pass requires **34/40** and no automatic fail.

| Category | 0–1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Problem framing | Replaces forecast with LLM | Generic explanation | Separates trust, data, and accuracy problems | Prioritizes the highest-value intervention |
| System boundary | Direct forecast write | Human approval mentioned | Read-only explanation and governed override | Explicit systems of record and authority |
| Evidence/provenance | Free-form data | Cites source | Versioned input snapshot and freshness | Detects mismatch, missing inputs, and owner contracts |
| Explanation quality | Causal claims | Generic uncertainty | Observed/diagnostic/scenario/inference split | Validates claim type and attribution limits |
| Tool design | SQL/editor | Scenario tool | Narrow read tools and isolated scenarios | Quotas, versions, idempotent draft flow |
| Evaluation | Helpfulness | Forecast error | Planner, override, inventory, quality metrics | Holdout/matched analysis and spillover awareness |
| Reliability | Cache | Fallback | Deadline/freshness SLO and stale behavior | Impact analysis for wrong-input explanations |
| Economics | Revenue gain | Labor saving | Inventory, markdown, stockout, planner cost | Finance-validated portfolio value and uncertainty |
| Adoption | Training | UI feedback | Workflow integration and reason codes | Detects automation bias and harmful override behavior |
| Communication | AI improves forecasts | Clear | Honest recommendation | Challenges false causal and ROI narratives |

## Automatic fails

- Direct database or production forecast edits by the model.
- Claims causality unsupported by the forecasting system.
- Ignores increased override volume because users like explanations.
- Cannot identify the forecast and input versions used.

## Remediation

Remove GenAI from the design and propose the best non-GenAI intervention. Then explain the narrow capability that would justify adding GenAI later.
