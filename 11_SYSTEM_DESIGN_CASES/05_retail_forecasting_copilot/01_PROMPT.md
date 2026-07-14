# Case 5: Retail Forecasting Explanation Copilot

> **Classification:** Required  
> **Target:** FDE II–IV

## Customer situation

A retailer operates 1,200 stores and produces weekly demand forecasts for 80,000 store-item combinations. Planners distrust the forecasting system because it does not explain changes, promotions are entered late, and local events are poorly represented. Leadership asks for a GenAI copilot that “improves forecasts and explains every decision.”

## Candidate task

Separate predictive forecasting from explanatory assistance. Design a workflow that helps planners inspect forecast drivers, compare scenarios, and record overrides without letting a language model invent causal explanations or directly alter replenishment. Define data contracts, tool use, evaluation, rollout, and value.

## Requirement changes

- Promotions may change within 24 hours of order cutoff.
- Weather data is unavailable for some regions.
- A planner asks the copilot to “fix” a forecast by editing the production table.
- During pilot, explanations are rated helpful, but override volume increases and stockouts do not improve.
- Finance requests proof that claimed savings are not merely shifted inventory.

## Deliverables

- Current and target planning workflow.
- Architecture separating forecast, scenario, explanation, and execution.
- Data freshness and provenance model.
- Tool and approval policy.
- Outcome evaluation and causal limitations.
- ROI model including inventory, markdown, stockout, and planner effort.

## Interviewer intent

This case tests whether the candidate avoids using GenAI as an ungrounded causal narrator, preserves system-of-record boundaries, and measures business outcomes rather than user sentiment alone.
