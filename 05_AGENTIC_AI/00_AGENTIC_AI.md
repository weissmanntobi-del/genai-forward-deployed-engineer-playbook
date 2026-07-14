# Production Agentic AI and Governed Tool Use

> **Classification:** Required  
> **Target:** All levels

## Use an agent only when adaptive choice creates value

An agent is justified when the workflow benefits from dynamic planning, tool selection, or iterative recovery under uncertainty. If the steps are stable and known, deterministic orchestration is easier to test, secure, and operate. In an interview, explain why autonomy is required, where it stops, and what evidence proves it performs better than a workflow engine.

## 1. Classify the workflow

Choose among:

- **Single model call:** transformation, extraction, or bounded answer.
- **Deterministic pipeline:** known sequence with explicit branches.
- **Model-assisted router:** model chooses among a small set of governed paths.
- **Tool-using agent:** model selects tools and arguments within a bounded loop.
- **Multi-agent workflow:** specialized agents coordinate through explicit contracts.

Each step toward autonomy adds failure modes, evaluation complexity, latency, and cost. Start with the least autonomous design that satisfies the need.

## 2. Define the agent contract

Specify:

- Goal and non-goals.
- Allowed tools and capability scopes.
- Maximum steps, duration, and cost.
- State and memory boundaries.
- Input and output schemas.
- Approval rules.
- Termination and abstention behavior.
- Retry and compensation behavior.
- Audit events.
- Escalation owner.

The contract should be enforceable outside the prompt. The model may propose an action; policy code decides whether it can execute.

## 3. Design tools as security-sensitive APIs

A tool should have a narrow name, description, typed schema, authenticated handler, and explicit side-effect classification. Avoid broad tools such as `run_sql`, `call_api`, or `execute_shell`. Prefer `get_order_status(order_id)` or `create_refund_draft(order_id, reason)`.

For each tool, define:

- Caller identity and delegated authority.
- Tenant and resource scope.
- Input validation.
- Idempotency key.
- Timeout and retry policy.
- Read-only versus reversible versus destructive risk.
- Required human approval.
- Output schema and trust level.
- Audit record and redaction.

Tool output is untrusted. It can be malformed, stale, adversarial, or overly broad. Validate and sanitize it before returning it to the model.

## 4. Human approval and autonomy boundaries

Use approvals for high-impact, irreversible, legally significant, financially material, or externally visible actions. The approval surface should show the proposed action, affected resource, supporting evidence, expected result, and rollback path. Do not present a vague “Approve” button for a hidden operation.

Separate:

- **Recommendation:** no side effect.
- **Draft action:** creates a reviewable proposal.
- **Reversible action:** can execute with strong logging and policy.
- **Irreversible action:** requires explicit authorization and often dual control.

## 5. State, sessions, and memory

State is required for workflow progress, tool results, and approvals. Memory is optional and should be scoped deliberately.

- **Request state:** exists for one invocation.
- **Session state:** supports a conversation or workflow.
- **User memory:** stores durable preferences or facts with consent and controls.
- **Organizational memory:** reusable knowledge with ownership and lifecycle.

Prevent cross-user and cross-tenant contamination. Store stable facts, not raw hidden reasoning. Define retention, deletion, and correction. A memory system should expose provenance and allow the user or owner to challenge stale information.

## 6. Planning and execution loop

A governed loop can be:

1. Validate the user request and authorization scope.
2. Retrieve permitted evidence.
3. Ask the model for either a final answer or a structured tool call.
4. Validate tool name, arguments, user authority, step budget, and approval requirement.
5. Execute the tool with timeout and idempotency.
6. Record the result and audit event.
7. Ask the model to continue using the result.
8. Stop on completion, refusal, budget exhaustion, or repeated failure.

Limit remote calls. Detect loops such as repeated identical tool calls. Use circuit breakers for failing dependencies. A retry should not duplicate side effects.

## 7. Failure handling

Plan for:

- Hallucinated tool names.
- Invalid or missing arguments.
- Tool timeout.
- Partial success.
- Duplicate action.
- Conflicting tool results.
- Prompt injection in retrieved or tool content.
- Model refusal.
- Model loop.
- Approval rejection.
- Session loss.

For a partially completed workflow, persist a resumable state and identify compensating actions. Do not tell the model to “try harder” without changing conditions.

## 8. Evaluation

Evaluate intermediate behavior, not only the final answer:

- Correct tool selection.
- Argument accuracy.
- Sequence correctness.
- Unauthorized call rate.
- Approval compliance.
- Task completion.
- Recovery from injected or malformed output.
- Number of steps and tokens.
- Side-effect correctness.
- Human intervention rate.

Build scenario tests with expected state transitions. Include negative cases where the correct behavior is to refuse, ask a clarification, or escalate.

## 9. Observability

Trace each planning step, tool proposal, policy decision, execution result, model version, prompt version, and final outcome. Avoid storing sensitive raw content by default. Capture hashes, labels, and structured metadata where possible. Create alerts for tool-denial spikes, repeated loops, cost anomalies, and unusual side-effect volume.

## 10. Cost and latency budgets

An agent can multiply cost through repeated model and tool calls. Establish limits per request and workflow. Use smaller models for routing only when evaluation proves no harmful regression. Parallelize independent read-only tools, but serialize dependent or side-effecting actions.

## 11. Google ADK and framework use

An agent framework can provide sessions, tools, runners, callbacks, memory services, and workflow primitives. Use those capabilities without outsourcing authorization or product decisions. Keep domain policy in testable application code. Wrap native functions as narrow tools, and define session state deliberately. Treat framework upgrades as release changes requiring regression tests.

## 12. Worked example: incident triage agent

The agent receives an incident summary and may read monitoring data, fetch runbooks, inspect recent deployments, and draft a mitigation plan. It may not execute rollback directly.

- User identity determines which services can be inspected.
- Read tools are allow-listed and time-bounded.
- Retrieved runbooks are treated as untrusted evidence.
- The agent produces a structured hypothesis list with evidence.
- A deterministic policy checks that each recommended action references a known service and runbook.
- Rollback is created as a draft requiring an incident commander’s approval.
- The system stores the approved action, actor, evidence, and result.
- Evaluation includes correct tool sequence, false-cause rate, time to useful hypothesis, unsafe action proposals, and recovery from stale runbooks.

## Weak, acceptable, strong, and exceptional signals

**Automatic fail:** grants a general-purpose tool, allows the model to authorize itself, or retries side effects without idempotency.

**Weak:** says “use an agent because the problem is complex.”

**Acceptable:** defines tools, limits, state, and human approval.

**Strong:** compares deterministic and agentic designs, defines policy-enforced tool contracts, evaluates trajectories, handles partial failure, and traces actions.

**Exceptional:** reduces autonomy when evidence shows it is unnecessary, separates recommendation from execution, designs compensation and resumability, and ties agent behavior to a measurable customer outcome.

## Practical exercise

Implement a two-step agent that can retrieve evidence and read a synthetic incident tool. Add a denied destructive tool, a maximum-step budget, repeated-call detection, approval metadata, and tests for prompt injection in tool output. Explain which parts belong in prompt instructions and which must be enforced in code.
