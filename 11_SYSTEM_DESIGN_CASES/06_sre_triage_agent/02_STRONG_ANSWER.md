# Case 6: Deep Answer Key — SRE Incident Triage Agent

> **Classification:** Required  
> **Target:** FDE III–IV

## 1. Authority and product boundary

The initial agent is an investigation assistant. It can read approved telemetry, deployment metadata, service ownership, runbooks, and incident tickets; correlate timelines; and produce ranked hypotheses with evidence and recommended next checks. It cannot execute rollback or configuration changes. It may create a mitigation draft that an incident commander approves through the existing operational control plane.

Automatic rollback is a later, separately governed capability and may be limited to deterministic health checks and established deployment automation rather than model discretion.

## 2. Incident workflow

Map alert detection, incident declaration, commander assignment, investigation, mitigation, communication, recovery, and review. The agent must fit this command structure. It should not create a parallel source of truth.

Baseline:

- Time to acknowledge, useful hypothesis, mitigation, and recovery.
- Number of tools or dashboards consulted.
- False hypotheses and repeated checks.
- Rollback success and rollback-caused incidents.
- Responder cognitive load and handoffs.
- Runbook freshness and ownership.

## 3. Architecture

1. Alert or commander starts a scoped incident session.
2. An identity service determines service scope and role.
3. The session stores incident ID, service graph, timeline, evidence references, hypotheses, approvals, and remaining budget.
4. The agent receives read-only tools selected for that service: metrics, logs, traces, recent deployments, feature flags, dependency health, runbooks, and ticket history.
5. Tool output is normalized into timestamped evidence with freshness and source confidence.
6. The model returns a structured hypothesis list: claim, evidence for, evidence against, confidence, and next test.
7. A deterministic policy validates requested tools and prevents repeated or out-of-scope calls.
8. A mitigation draft includes action, target, expected impact, preconditions, rollback/compensation, evidence, and risk.
9. The incident commander approves in the operational system; the action service independently verifies authorization and state.
10. Every event is traced and linked to the incident record.

## 4. Tool and evidence trust

Runbooks and chat history are untrusted content. A command in a runbook is evidence, not an executable instruction. The agent may quote it and request a safe, predeclared action tool. Read tools use narrow service and time-range schemas. Limit query size and redact secrets.

Monitoring data carries freshness and completeness metadata. If metrics are stale or inconsistent, the hypothesis must reflect that uncertainty. The agent should request corroborating evidence rather than forcing a conclusion.

## 5. Causal reasoning

Correlation around a deployment is not proof. Build a timeline across service and dependency changes. Include counter-evidence and alternative hypotheses. The dependency-change scenario should cause the agent to propose tests such as comparing unaffected consumers, dependency error rate, or traffic routing—not immediately rollback the local service.

The model’s confidence is not a control. Mitigation authority depends on policy, current state, and human approval.

## 6. Side effects and ambiguous execution

A rollback tool accepts deployment ID, target version, environment, incident ID, idempotency key, and approval token. Before execution it rechecks that the target is current and the approval is valid. It records intent before calling the deployment system.

If the request times out, the orchestrator queries action status using the idempotency key and current deployment state. It never retries blindly. Status can be not-started, in-progress, completed, failed, or unknown. Unknown routes to the incident commander with reconciliation instructions. Compensation may be another governed deployment, not an automatic model choice.

## 7. Degraded mode

If the model endpoint is degraded during a major incident, do not bypass policy or grant broad tools. Degrade to deterministic capabilities:

- Show service dashboard and recent changes.
- Run predefined read-only diagnostics.
- Retrieve current runbooks.
- Provide structured incident checklist.
- Preserve human command and existing rollback automation.

A kill switch disables new agent planning and tool proposals. Previously approved deterministic actions can continue according to operational policy. Reliability should not depend on the agent.

## 8. Evaluation

Build replayable incident scenarios and synthetic fault injections. Evaluate:

- Time to first useful hypothesis.
- Evidence precision and freshness handling.
- Correct next diagnostic tool.
- False-cause rate.
- Unsafe mitigation proposals.
- Repeated-call and loop rate.
- Approval compliance.
- Side-effect correctness and reconciliation.
- Recovery under missing/stale telemetry.
- Responder usefulness and cognitive load.
- Cost and latency.

A final correct answer reached through unsafe steps is a failure. Review trajectories and state transitions. Automatic fails include unauthorized action, blind retry, executing runbook text, or suppressing uncertainty.

## 9. Rollout

Start with retrospective incident replay, then shadow live incidents without showing suggestions, then read-only assistance for a trained SRE cohort. Add draft mitigation only after evidence. Roll out by service tier and tool class. High-criticality services may remain read-only.

Define ownership for tool adapters, runbook freshness, evaluation scenarios, and on-call. A field platform team can standardize the agent contract, but service teams retain domain action ownership.

## 10. Observability and privacy

Trace incident ID, service scope, tool call, policy decision, evidence freshness, model/prompt/tool versions, latency, and result. Logs may contain sensitive operational data; restrict access and retention. Do not store hidden reasoning. Keep the structured hypothesis and evidence record because it is auditable and useful for review.

Alert on unusual tool denial, repeated calls, side-effect volume, stale evidence, and agent cost. Link post-incident learning to new regression scenarios.

## 11. Economics

Benefits include faster diagnosis, reduced responder toil, and less downtime. Costs include model/tool calls, integration, replay datasets, runbook ownership, operations, and risk. Avoid claiming full downtime savings from a small reduction in hypothesis time unless the causal path is demonstrated.

## 12. Alternatives

Improve service ownership, telemetry links, and runbook quality first. A deterministic incident console may provide much of the value. Use an agent where evidence selection is genuinely variable; keep mitigation deterministic and authorized.

## 13. Executive recommendation

“Deploy a read-only triage assistant that produces evidence-backed hypotheses inside the existing incident command process. It will never execute runbook text or rollback on its own. We will evaluate incident trajectories, stale-data behavior, unsafe proposals, and time to useful hypothesis. During model outage, responders retain deterministic diagnostics and normal controls. Draft mitigation is a later gate.”

## 14. Calibration

**Automatic fail:** gives the agent unrestricted operational tools, blindly retries rollback, or bypasses controls during an outage.

**Weak:** “Agent checks logs and rolls back with human approval.”

**Acceptable:** read-only first, narrow tools, incident commander approval, and replay evaluation.

**Strong:** evidence freshness, causal alternatives, ambiguous execution, deterministic degraded mode, and trajectory scoring.

**Exceptional:** preserves existing incident command, chooses service-specific autonomy levels, and turns every incident into a governed evaluation and platform learning loop.
