# MCP, Agent-to-Agent, and Enterprise Integration

> **Classification:** Required  
> **Target:** All levels

## Protocols standardize interfaces; they do not establish trust

Model Context Protocol and agent-to-agent patterns can make tools, resources, prompts, and specialized agents easier to discover and reuse. They do not solve authentication, authorization, tenancy, data classification, schema governance, or operations. Every protocol boundary must be treated as an external integration boundary, even when both sides are built by the same team.

## 1. Decide whether a protocol is needed

Use a protocol when multiple clients need a consistent capability, discovery has real value, independent teams own components, or reusable agent interoperability is a strategic goal. Prefer a direct API or deterministic event contract when the integration is narrow, performance-sensitive, highly regulated, or owned by one team.

Compare:

| Option | Strength | Main risk |
|---|---|---|
| Direct API | Explicit, easy to govern | More custom adapters |
| Event contract | Loose coupling and replay | Eventual consistency and schema evolution |
| MCP server | Standardized tool/resource exposure | Broad capability discovery and trust expansion |
| A2A interaction | Delegation to specialized agents | Ambiguous responsibility and compounded failures |

The answer should be “the narrowest interface that preserves required interoperability,” not “use MCP everywhere.”

## 2. Define the trust model

For each caller and server, document:

- Workload and end-user identity.
- Authentication mechanism.
- Delegated authority.
- Tenant and resource scope.
- Permitted capabilities.
- Data classifications allowed in requests and responses.
- Network path.
- Audit owner.
- Revocation mechanism.

Do not forward a powerful service credential merely because the model selected a tool. Translate the caller’s intent into a scoped, verified authorization decision.

## 3. Capability design

Expose narrow capabilities. A server offering `search_customer_records` needs enforced tenant filters and field-level controls. A tool called `execute_query` is difficult to govern. Separate read, draft, and execute capabilities. Mark side effects and require approval metadata.

Version schemas and document backward compatibility. Reject unknown fields when they could change meaning. Validate enums, ranges, identifiers, and payload size. Treat descriptions as user experience for the model, not as enforcement.

## 4. Discovery and allow-listing

Dynamic discovery can improve extensibility but expands the attack surface. Use an application-side allow-list or policy that restricts which discovered capabilities are eligible for a workflow. Pin trusted server identities and versions. Require review before a new capability becomes production-available.

The model should not be able to connect to an arbitrary server supplied in user content. Server configuration belongs in trusted control-plane configuration.

## 5. Input and output trust

Validate all protocol inputs before execution. Treat outputs as untrusted because a server may be compromised, misconfigured, or contain prompt injection. Apply:

- Schema validation.
- Size and type limits.
- Content classification.
- Source labeling.
- Prompt-injection handling.
- Secret and PII redaction.
- Timeouts and response truncation.

Keep policy instructions separate from returned content. Never append protocol output directly to the model context without delimiters and provenance.

## 6. Reliability contracts

Define timeout, retry, idempotency, rate limits, and circuit breaking. A tool call can fail before execution, during execution, after execution but before acknowledgement, or while returning a partial result. Side-effect tools require idempotency keys and a way to query status.

For A2A delegation, define who owns the overall task when the delegated agent fails. Set a recursion and hop limit. Avoid cycles where two agents delegate to each other. Propagate a trace identifier and remaining budget.

## 7. State and correlation

Use explicit correlation identifiers for request, session, workflow, user, tenant, and tool execution. Do not rely on free-form natural language to carry state between agents. Persist only the minimum required state and record provenance.

A receiving agent should know:

- The requested subtask.
- Constraints and non-goals.
- Authorized data scope.
- Deadline and budget.
- Expected output schema.
- Evidence already collected.
- Who remains accountable for the final decision.

## 8. Security threats

Test at least:

- Malicious server advertises a powerful capability.
- Tool description contains hidden instructions.
- Cross-tenant identifier is supplied in arguments.
- Server returns secret material.
- Replay repeats a side effect.
- Agent delegates beyond its authority.
- Schema version changes semantics.
- Compromised server returns plausible but false evidence.
- Excessive response causes context or cost exhaustion.
- A user attempts to register an untrusted server.

## 9. Observability and audit

Record caller identity, server identity, capability, arguments after redaction, policy decision, execution status, latency, response classification, version, and trace ID. For delegated agents, record the delegation graph and final responsibility. Monitor unusual capability use, denial spikes, repeated failures, and cost per successful task.

## 10. Google ADK integration approach

ADK can wrap Python functions as tools and support agent-to-agent delegation. Use these mechanisms with an application policy layer. The agent receives only tools that are eligible for the current user and workflow. Tool functions validate domain authorization again. Session state stores bounded workflow data, not unrestricted credentials. Callbacks can capture policy and observability events.

When integrating an MCP server, place an adapter between the server and the domain application. The adapter handles identity translation, allow-listing, schema validation, redaction, retry, and audit. This preserves the ability to replace the protocol without rewriting domain policy.

## 11. Worked example: CRM support tool

A support copilot needs to read customer entitlements and create a draft follow-up task.

- Expose `get_entitlement(customer_id)` as read-only and `create_followup_draft(case_id, summary)` as draft-only.
- Derive tenant and region from authenticated claims, not model arguments.
- Validate that the case belongs to the caller’s queue.
- Return a minimal response schema.
- Require human confirmation before a draft becomes an external task.
- Use an idempotency key tied to case and proposed action.
- Propagate trace ID across the MCP adapter and CRM API.
- Test cross-tenant IDs, injected summaries, timeout after create, and duplicate retries.

## Weak, acceptable, strong, and exceptional signals

**Automatic fail:** connects to arbitrary user-supplied servers, forwards broad credentials, or allows recursive delegation without limits.

**Weak:** says protocols make integration secure and standardized.

**Acceptable:** adds authentication, schema validation, and timeouts.

**Strong:** defines delegated authority, capability allow-lists, output trust, idempotency, revocation, and traceability.

**Exceptional:** argues against a protocol where it adds no value, designs an adapter that preserves domain policy, and handles ambiguous execution and multi-agent responsibility.

## Practical exercise

Design an MCP adapter for a ticketing system. Specify two resources and three narrow tools, the identity mapping, authorization decision, schemas, retry rules, audit events, and six adversarial tests. Then redesign the same integration as a direct API and explain which option you would choose for one customer and for a reusable field platform.
