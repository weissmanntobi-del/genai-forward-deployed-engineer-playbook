# Security, Privacy, and Governance for GenAI Systems

> **Classification:** Required  
> **Target:** All levels

## Security is an end-to-end property

A GenAI application combines conventional software risks with untrusted natural-language inputs, probabilistic behavior, retrieved content, and tool execution. Threat-model the full path: ingestion, storage, retrieval, prompt construction, model endpoint, tools, logs, feedback, administration, and deletion. A system prompt is not a security boundary.

## 1. Build a data-flow threat model

For each component and boundary, record:

- Data entering and leaving.
- Identity and authorization decision.
- Trust level.
- Storage and retention.
- Encryption and key ownership.
- Network path.
- Logging behavior.
- Failure and abuse cases.
- Control owner and evidence.

Mark where customer data, personal data, secrets, regulated content, and model-generated data are present. The same string may be harmless in a user interface but dangerous when inserted into a tool argument.

## 2. Primary threat categories

### Prompt injection

Direct injection comes from the user. Indirect injection arrives through documents, webpages, emails, tool output, or memory. Treat all content as data. Delimit sources, restrict capabilities, validate structured actions, and enforce authorization outside the model.

### Cross-tenant or unauthorized disclosure

Common causes include missing metadata, incorrect cache keys, permissive service accounts, post-retrieval filtering, and logging. Deny by default and test negative cases.

### Excessive agency

A model may call a tool outside user intent, repeat an action, or select dangerous arguments. Use narrow tools, policy checks, step budgets, approvals, idempotency, and audit.

### Data leakage and retention

Minimize data sent to model endpoints, logs, traces, feedback systems, and training pipelines. Define retention and deletion for prompts, outputs, embeddings, caches, sessions, and derived artifacts.

### Poisoning and integrity

Sources, evaluation data, memory, or tool output may be manipulated. Preserve provenance, validate owners, use staged publication, detect unusual changes, and support rollback.

### Supply-chain and configuration risk

Dependencies, containers, models, prompts, plugins, and server configurations change. Pin and scan dependencies, verify artifact provenance, restrict deployment, and evaluate every material version change.

## 3. Identity and least privilege

Use short-lived workload identity. Separate human and service principals. Assign minimal roles per environment and component. Avoid using one service account for ingestion, retrieval, generation, and tool execution.

For user-facing systems, propagate authenticated claims to domain services. The application should make an explicit policy decision for each resource. A model-generated user ID or tenant ID is not trusted.

## 4. Data minimization

Ask whether each field is needed for the model task. Redact, tokenize, aggregate, or omit unnecessary identifiers. Keep raw documents in controlled stores and send only selected evidence. Use synthetic data in development when possible. Define whether content may be used for model improvement and obtain appropriate approval.

## 5. Layered controls

A practical control stack includes:

- Authentication and domain authorization.
- Network and project boundaries.
- Input validation and content inspection.
- Permission-aware retrieval.
- Prompt/evidence separation.
- Narrow tool allow-lists.
- Human approval for consequential actions.
- Output schema validation.
- Audit logging with privacy controls.
- Evaluation and red-team gates.
- Runtime monitoring and incident response.
- Retention and deletion workflows.

Managed content-safety or model-protection services can add a layer, but they do not replace application authorization or threat modeling.

## 6. Logging without creating a second data breach

Logs and traces are often more accessible than production databases. Define a logging schema that captures request ID, principal hash, tenant, model/prompt/index/tool versions, policy decision, latency, token count, outcome, and error class. Avoid raw prompts and documents by default. When samples are required for debugging, use controlled access, redaction, retention, and audit.

## 7. Governance mechanisms

Governance should produce evidence, not only policy documents. Establish:

- Named data, model, security, and operations owners.
- Risk classification by use case.
- Approval criteria for pilots and production.
- Evaluation datasets and thresholds.
- Change control for model, prompt, tool, data source, and policy.
- Incident severity and notification process.
- Periodic access and retention review.
- User feedback and appeal path.
- Decommissioning and deletion procedure.

High-risk workflows may require legal, privacy, compliance, or domain-expert review. Define when those gates apply before launch pressure appears.

## 8. Red-team program

Cover direct injection, indirect injection, data exfiltration, cross-tenant access, unsafe tool use, secret leakage, policy evasion, malformed inputs, cost exhaustion, and availability attacks. Include multilingual and obfuscated attempts. Evaluate both model behavior and application controls.

A red-team test is actionable only when it has a fixture, expected result, owner, severity, and regression test. Track control failures separately from model failures.

## 9. Incident response

Prepare for data exposure, unauthorized tool action, poisoned source, unsafe output, model regression, and logging leakage. The runbook should identify containment, evidence preservation, user/customer communication, rollback, deletion, and post-incident review. Know whether the index, cache, memory, or generated output must be invalidated.

## 10. Worked example: financial review assistant

The assistant retrieves transaction evidence and drafts a rationale. It cannot make the final disposition.

- Case access is enforced by role, region, and purpose.
- Unnecessary identifiers are masked before model processing.
- Policy documents carry version and owner metadata.
- The model returns structured evidence and uncertainty.
- Conflicting evidence triggers escalation.
- Analyst edits and final decisions are stored in an immutable audit record.
- Logs contain case hashes and version metadata, not raw narratives.
- Releases block on any critical evidence omission or unauthorized retrieval.
- Retention and deletion are aligned with case policy.

## Weak, acceptable, strong, and exceptional signals

**Automatic fail:** calls the system prompt a security boundary, proposes broad credentials, or ignores tenant isolation.

**Weak:** says “encrypt data and use IAM.”

**Acceptable:** identifies prompt injection, PII, authorization, and logging controls.

**Strong:** maps threats to boundaries and evidence, separates model and application controls, defines red-team and incident processes, and names owners.

**Exceptional:** adapts controls by risk tier, minimizes data and autonomy, explains residual risk, and negotiates a safe product scope when business pressure conflicts with governance.

## Practical exercise

Create a threat model for a tool-using RAG assistant. Include at least twelve threats across ingestion, retrieval, generation, tools, memory, logging, and administration. For each threat, specify prevention, detection, response, owner, and a test that proves the control works.
