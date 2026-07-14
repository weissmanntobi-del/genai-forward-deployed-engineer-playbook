# Case 5: Deep Answer Key — Retail Forecasting Explanation Copilot

> **Classification:** Required  
> **Target:** FDE II–IV

## 1. Reframe the request

A language model should not replace the statistical forecasting system or claim causal certainty from correlations. I would design a planner copilot that explains available forecast inputs and model diagnostics, retrieves relevant promotion and event data, runs governed what-if scenarios through the existing forecasting service, and drafts an override rationale. Production forecast changes remain in the planning application with explicit planner approval and audit.

The first product question is whether planners lack understandable evidence, whether input data is stale, or whether the forecast itself is inaccurate. Those require different interventions.

## 2. Baseline and stakeholders

Stakeholders include planners, merchandising, supply-chain operations, data science, store operations, finance, promotion teams, and the forecasting platform owner. Baseline by category, region, and horizon:

- Forecast error and bias.
- Stockout and lost-sales proxies.
- Excess inventory and markdown.
- Planner review and override time.
- Override frequency and realized effect.
- Promotion-data lateness.
- Forecast freshness and failed jobs.
- Trust/adoption measures.

A useful pilot target is not “helpful explanations.” It is lower planner analysis time and better decision quality without increasing harmful overrides or inventory cost.

## 3. Architecture and data contracts

The existing forecast remains the system of record. A read-only forecast API exposes forecast value, confidence interval, model version, feature contributions when available, historical actuals, and data freshness. Promotion, price, event, and inventory services expose timestamped inputs with owners.

The copilot request path:

1. Authenticates the planner and checks category/region scope.
2. Retrieves the selected forecast and its versioned input snapshot.
3. Fetches approved contextual data such as promotions, inventory, and known events.
4. Builds a structured evidence object separating observed facts, forecast diagnostics, and missing inputs.
5. Generates a plain-language explanation that cites evidence and states uncertainty.
6. For “what if promotion moves two days,” calls a scenario tool that invokes the approved forecasting service in a non-production workspace.
7. Produces a comparison table and draft rationale.
8. The planner may submit an override through the planning system, which enforces policy and records the actor.

The copilot never writes directly to production tables.

## 4. Explanation design

The output must distinguish:

- **Observed data:** sales history, inventory, promotion schedule.
- **Model diagnostics:** feature contribution or sensitivity reported by the forecasting system.
- **Scenario result:** output from a governed simulation.
- **Inference:** a tentative interpretation, clearly labeled.
- **Missing evidence:** unavailable weather or late promotion data.

Do not let the model claim “the forecast increased because of weather” when weather is unavailable. If the forecasting model cannot provide reliable feature attribution, say so and explain only the observable difference between input snapshots and outputs.

## 5. Tool governance

Tools are read-only by default: `get_forecast`, `get_promotion`, `get_inventory`, `run_scenario`, and `get_actuals`. `run_scenario` accepts bounded parameters and writes to an isolated workspace. It has quotas and a model/version identifier.

A production override is not a model tool. It is a human action in the planning system. If later exposed as `create_override_draft`, it remains a draft with policy checks, reason codes, idempotency, and approval. Direct database editing is an automatic fail.

## 6. Data freshness and missing regions

Each evidence item carries an as-of timestamp and freshness status. The UI shows stale or missing inputs prominently. Promotions changing within 24 hours require event-driven or frequent updates and a cutoff policy. When weather is unavailable, the system must not impute a confident narrative; it can state that the scenario excludes weather and show historical sensitivity only if validated.

Monitor late-arriving data, failed joins, schema changes, and forecast/input version mismatch. An explanation generated from a different snapshot than the forecast is invalid.

## 7. Evaluation

Evaluate explanation correctness against the evidence object, not subjective fluency. Metrics include:

- Claim support and citation correctness.
- Correct distinction among observed, diagnostic, scenario, and inference.
- Detection of stale or missing data.
- Scenario-tool argument correctness.
- Planner time and comprehension.
- Override frequency, acceptance, and downstream result.
- Forecast error, stockout, markdown, inventory days, and service level.
- Cost and latency.

The pilot result—helpful explanations but more overrides and no stockout improvement—means the product has not proven value. Investigate whether explanations create false confidence, whether overrides are poor, or whether the business outcome is constrained by supply. Add an override holdout or matched comparison and analyze realized outcomes by override reason.

## 8. Causal limitations

A/B or phased rollouts can estimate product impact, but inventory systems have spillovers and seasonality. Work with finance and data science to define a credible comparison. Avoid attributing all changes to the copilot. Track inventory transfer, substitutions, markdown, and service level so “savings” are not merely shifted between metrics or periods.

## 9. Reliability and operations

The planning process has deadlines. Set freshness and scenario latency SLOs. If the copilot is unavailable, planners use the existing forecast interface. If a data source is stale, disable affected explanations or mark them incomplete. Cache only by forecast version and authorized scope. Version prompt, evidence schema, scenario service, and model.

A wrong-input incident triggers withdrawal of affected explanations, identification of impacted overrides, data correction, and re-evaluation. The production forecast remains unchanged unless a planner acted through the governed system.

## 10. Economics

Value includes reduced planner effort, improved forecast decisions, lower stockouts, reduced excess inventory, and fewer markdowns. Costs include integration, model calls, scenario compute, data quality, human review, and change management. Use contribution margin and inventory carrying cost, not only revenue. Finance should validate whether savings persist at portfolio level.

## 11. Alternatives

A redesigned forecast UI with better diagnostics may solve most trust problems. Improving promotion-data timeliness may create more value than GenAI. The copilot is justified when it helps synthesize multiple governed sources and scenarios without obscuring the underlying forecast.

## 12. Executive recommendation

“Pilot a read-only explanation and scenario assistant for two categories. The forecasting system remains authoritative; the copilot cites versioned inputs, labels uncertainty, and cannot edit production. We will measure planner time, override quality, forecast and inventory outcomes, not explanation ratings alone. If helpfulness rises without operational improvement, we will change or stop the product rather than claim success.”

## 13. Calibration

**Automatic fail:** lets the model edit production forecasts, invents causal claims, or evaluates only user satisfaction.

**Weak:** “Use RAG over forecast data and let planners approve.”

**Acceptable:** separates explanation from execution and measures forecast outcomes.

**Strong:** versions input snapshots, uses governed scenario tools, handles missing data, and evaluates overrides causally.

**Exceptional:** identifies that late promotion data may be the dominant problem, protects finance from shifted metrics, and is willing to replace the copilot with a better diagnostic interface if evidence supports it.
