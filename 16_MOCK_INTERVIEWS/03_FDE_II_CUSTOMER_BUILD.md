# Mock 3: FDE II — Customer Discovery to Measured Pilot

> **Classification:** Required  
> **Target:** FDE II

**Duration:** 60 minutes  
**Format:** customer discovery role-play and design

## Scenario

A customer executive says: “Our 700 account managers waste time preparing for meetings. Build a Gemini assistant over CRM, email, call notes, contracts, and product data in six weeks.”

## Interviewer role

Answer only questions the candidate asks. Available facts:

- Account managers spend a reported 45 minutes preparing, but no instrumented baseline exists.
- Contracts have legal restrictions and inconsistent permissions.
- CRM opportunity stages are often stale.
- The existing meeting-prep dashboard has 22% weekly adoption.
- The executive wants a polished demo for a board meeting.

## Sequence

### 0–15 minutes: discovery

Evaluate whether the candidate identifies the actual workflow, user cohort, buyer, data owners, adoption history, and measurable outcome. Strong candidates ask for sample preparation artifacts and distinguish board-demo pressure from a production decision.

### 15–30 minutes: MVP and architecture

Require a bounded pilot. A credible scope might use CRM, approved product data, and selected call notes for one sales team, producing a cited meeting brief. Contracts and email can be excluded until permissions and legal use are resolved.

The design should cover trusted identity, source contracts, ingestion/freshness, citations, abstention, feedback, and integration into the existing CRM workflow.

### 30–42 minutes: pressure changes

Introduce:

- the executive insists that contracts be included;
- users say another dashboard will fail;
- CRM freshness is worse than expected;
- the board demo is in ten days.

Evaluate negotiation. The candidate may create a demo with synthetic or approved data while keeping the pilot controls intact. They should not convert a demo deadline into permission bypass.

### 42–52 minutes: pilot evidence

Ask for baseline, success, guardrail, adoption, latency, and cost metrics. Require a go/change/stop rule. Ask what result would cause the candidate to recommend no GenAI.

### 52–60 minutes: executive summary

The candidate gives a two-minute recommendation and answers: “Why can’t we just buy a product?”

## Scoring categories

Discovery, scope, architecture, data/authorization, evaluation, reliability, adoption, economics, customer negotiation, and communication; 0–4 each. Pass at 34/40.

## Automatic fails

- Accepts all sources without owners or permission evidence.
- Uses the board deadline to weaken controls.
- Cannot state what the pilot decision is.
- Treats low adoption as user resistance without workflow investigation.

## Reference strong answer

A strong candidate separates an executive demo from a production pilot, offers a smaller board-safe artifact, embeds the real product in CRM, and uses the first weeks to test data freshness and workflow value. They preserve momentum while declining unsupported scope.

## Remediation

Repeat with a customer who has no budget for a new interface and requires the first evidence decision within 14 days.
