# Customer Discovery, Pilot Design, and ROI

> **Classification:** Required  
> **Target:** All levels

## Why this module matters

A Forward Deployed Engineer is not rewarded for attaching a model to an unclear problem. The job is to turn an ambiguous customer request into a bounded technical decision with measurable business evidence. In an interview, the strongest candidates make the discovery process visible: they separate symptoms from root causes, distinguish users from buyers and risk owners, quantify the current workflow, and state what evidence would justify building, changing, or stopping the solution.

The central discipline is **problem-first sequencing**:

1. Observe the current workflow.
2. Establish the baseline and failure cost.
3. Identify the decision that the customer is trying to improve.
4. Test the riskiest assumption with the smallest credible intervention.
5. Define a pilot that can produce a go, change, or stop decision.
6. Scale only after the operating model, controls, and economics are understood.

A candidate who begins with “I would use Gemini, a vector database, and Cloud Run” has skipped the most important FDE work. A candidate who can say “the claimed problem is slow research, but the baseline shows that the dominant delay is permission escalation rather than search” demonstrates field judgment.

## 1. Map the current workflow before designing the future one

Create a concrete current-state map. Name the actor, trigger, systems touched, handoffs, waiting time, active work time, common exceptions, and final decision. Avoid a generic user journey such as “agent asks a question and receives an answer.” A useful map might show that a support agent searches three knowledge systems, asks a subject-matter expert in chat, copies a policy paragraph into a ticket, and waits for a regional approver when the policy is ambiguous.

Capture at least five kinds of friction:

- **Time friction:** queue time, search time, review time, and rework.
- **Quality friction:** incorrect decisions, missed evidence, inconsistent answers, and escalation errors.
- **Control friction:** inaccessible sources, unclear ownership, privacy restrictions, and audit requirements.
- **Adoption friction:** context switching, poor interface placement, lack of trust, and weak feedback loops.
- **Economic friction:** labor cost, delayed revenue, customer churn, compliance exposure, or opportunity cost.

Ask for examples, not opinions. “Research takes too long” is a hypothesis. Ten sampled cases with timestamps and outcome labels are evidence.

## 2. Separate the stakeholder roles

One person rarely represents the whole customer. Explicitly identify:

- **End user:** performs the workflow and experiences the friction.
- **Economic buyer:** controls investment and expects a business outcome.
- **Process owner:** defines the operating policy and accepts workflow changes.
- **Data owner:** controls access, retention, and source quality.
- **Security or compliance approver:** accepts or rejects risk.
- **Operations owner:** carries the pager, incident response, and service-level obligations.
- **Affected non-user:** may bear risk without interacting with the system, such as a patient or applicant.

Conflicts among these roles are normal. A buyer may want autonomy, while compliance requires human review. A user may want every source indexed, while a data owner cannot guarantee permissions. State the conflict and propose a decision mechanism instead of pretending that all goals can be maximized simultaneously.

## 3. Establish a quantitative baseline

The baseline should contain volume, time, quality, and cost. Example measures include:

| Category | Baseline example | Why it matters |
|---|---:|---|
| Weekly case volume | 18,000 | Sizes throughput and cost |
| Median active handling time | 14 minutes | Measures labor opportunity |
| p90 total elapsed time | 9 hours | Captures queues and escalation |
| Reopen rate | 11% | Detects low-quality resolution |
| Correct evidence citation | 73% | Measures auditability |
| Escalation precision | 61% | Shows avoidable specialist load |
| Fully loaded labor cost | €58/hour | Converts time into economics |

Do not use a single average when the long tail matters. A pilot may improve median speed while making rare, high-risk cases worse. Segment the baseline by region, workflow, product, language, user group, or risk tier.

## 4. Frame the problem as a decision

A strong problem statement contains the user, workflow, undesirable outcome, current evidence, target outcome, and constraints.

**Weak:** “Build an AI assistant for support.”

**Stronger:** “For German-speaking Tier 1 agents handling Product A policy questions, reduce median evidence-gathering time from 8 minutes to 4 minutes without lowering citation correctness below 95% or exposing documents outside the agent’s existing access. The pilot excludes customer-specific contract interpretation and any automatic ticket closure.”

The stronger statement creates a testable decision and makes non-goals explicit.

## 5. Identify the riskiest assumption

The biggest uncertainty may not be model quality. Common assumptions include:

- Required sources can be accessed and have usable ownership metadata.
- The workflow has enough repeated volume to justify automation.
- Users will trust and adopt the intervention.
- A model can meet field-level quality thresholds on representative data.
- Tool APIs are reliable and support idempotent operations.
- Security reviewers will accept the proposed data path.
- Benefits remain positive after human review and operational cost.

Rank assumptions by impact and uncertainty. Design the first experiment around the top assumption. For example, if permissions are inconsistent, test permission-preserving ingestion and negative access cases before investing in prompt optimization.

## 6. Design a pilot that can produce a decision

A credible pilot has:

- One bounded workflow and a named owner.
- A representative user cohort rather than only enthusiastic volunteers.
- A frozen baseline period.
- Success, guardrail, and adoption metrics.
- A comparison method: shadow, A/B, phased rollout, or matched cohort.
- A duration long enough to capture normal variance.
- A feedback taxonomy, not only thumbs-up and thumbs-down.
- A pre-agreed decision date and expansion criteria.

### Metric hierarchy

Use three layers:

1. **Technical leading indicators:** retrieval recall, field extraction accuracy, tool-call success, groundedness, latency, and cost.
2. **Workflow indicators:** accepted-answer rate, handling time, review effort, escalation quality, and task completion.
3. **Business outcomes:** customer resolution, revenue, risk reduction, adoption, or employee capacity.

Technical quality is necessary but not sufficient. A 95% grounded answer rate has limited value if users ignore the assistant because it sits outside their ticketing workflow.

## 7. Build an ROI model that includes the full cost

A simple labor model is:

`annual gross benefit = eligible tasks × adoption × minutes saved × loaded hourly cost / 60`

Then subtract:

- Model, embedding, retrieval, storage, and network cost.
- Integration and engineering effort.
- Human review time.
- Operations, on-call, and incident handling.
- Security and compliance review.
- Rework caused by low-quality outputs.
- Change-management and training cost.

Also account for risk. For high-consequence workflows, expected loss from a rare failure may dominate token savings. State uncertainty ranges rather than presenting a single precise number. A useful interview answer might give a base, optimistic, and conservative scenario and name the variables that most affect the result.

### Example pilot calculation

Suppose 400 agents perform 30 eligible tasks per week. Baseline research time is 7 minutes, and the pilot saves 3 minutes on 55% of tasks with 65% adoption. At €52 loaded hourly cost:

- Eligible annual tasks: `400 × 30 × 48 = 576,000`
- Adopted successful tasks: `576,000 × 0.65 × 0.55 = 205,920`
- Gross capacity value: `205,920 × 3 / 60 × €52 ≈ €535,000`

This is not yet net ROI. Subtract model and platform cost, human review, implementation, support, and the value of any quality regressions. Also clarify whether saved minutes become real capacity, reduced backlog, or merely unclaimed theoretical benefit.

## 8. Handle “build versus buy versus no AI” honestly

Compare at least four options:

- Improve the existing search or taxonomy.
- Automate deterministic workflow steps.
- Add a bounded GenAI assistant.
- Buy or configure an existing product.

Choose based on data readiness, differentiation, integration complexity, risk, time to value, and total ownership cost. Rejecting GenAI when the customer lacks a stable workflow is a strength, not a failure.

## 9. Interview answer structure

Use this sequence under time pressure:

1. Restate the workflow and desired outcome.
2. Ask for baseline and stakeholder evidence.
3. State the highest-risk assumption.
4. Define a narrow MVP and explicit non-goals.
5. Describe measurement and rollout.
6. Explain architecture only after the product boundary is clear.
7. Quantify value and full cost.
8. End with the decision you expect the pilot to enable.

## Weak, acceptable, strong, and exceptional signals

**Automatic fail:** invents customer data, ignores a stated safety owner, or promises autonomous decisions in a regulated workflow without an authorization model.

**Weak:** lists discovery questions without using the answers to change scope.

**Acceptable:** identifies users, baseline, pilot, and one success metric.

**Strong:** prioritizes assumptions, segments metrics, defines guardrails and a go/change/stop decision, and connects technical evidence to workflow value.

**Exceptional:** detects that the stated AI request is not the root problem, negotiates a smaller intervention, quantifies uncertainty, establishes an operating owner, and explains how the pilot can be stopped without organizational damage.

## Practical deliverable

Produce a one-page discovery memo containing: current workflow, stakeholders, baseline, problem statement, constraints, riskiest assumptions, MVP, non-goals, metric hierarchy, pilot design, ROI range, risks, owners, and decision date. Then present it in five minutes to both a technical lead and an executive, changing the emphasis without changing the facts.
