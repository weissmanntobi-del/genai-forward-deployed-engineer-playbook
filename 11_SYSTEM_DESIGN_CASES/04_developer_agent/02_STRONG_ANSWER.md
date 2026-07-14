# Case 4: Deep Answer Key — Governed Developer Agent

> **Classification:** Required  
> **Target:** FDE II–IV

## 1. Product boundary

I would begin with a narrow task class such as small bug fixes or test additions in one repository. The agent can read authorized code, create an isolated workspace, edit files, run allow-listed build/test commands, and open a draft pull request. It cannot access production credentials, merge, deploy, change repository protection, or execute arbitrary network requests.

The success outcome is not lines of code generated. It is faster completion of accepted changes with equal or better defect rate and review effort.

## 2. Workflow and baseline

Map ticket triage, repository discovery, local setup, implementation, tests, code review, and merge. Baseline by task type and repository:

- Lead time and active engineering time.
- Build/test success.
- Review cycles and reviewer minutes.
- Defect/revert rate.
- Change size and ownership violations.
- Secret or policy findings.
- Percentage of tasks abandoned.

The pilot hypothesis might target test additions under a defined size and ownership scope, requiring a reduction in active implementation time without increasing reviewer effort or post-merge defects.

## 3. Architecture

1. A user submits a ticket and selects a repository/task scope.
2. An authorization service checks repository membership, code-owner rules, and task eligibility.
3. A workspace service creates an ephemeral sandbox from an approved commit and provides no production credentials.
4. A context service retrieves relevant code, tests, build instructions, ownership, and recent changes using lexical and structural signals; sensitive files and paths are excluded.
5. A planning model proposes a bounded plan and required tools.
6. A policy layer validates every tool call, path, command, resource budget, and side-effect class.
7. Tools perform read, edit, search, format, compile, and test operations inside the sandbox.
8. The agent iterates within step, time, token, and diff-size limits.
9. Deterministic checks run secret scanning, lint, unit tests, policy tests, and diff validation.
10. The system creates a draft pull request with summary, tests, evidence, known limitations, and trace reference.

Repository connectors are adapters. Each repository defines build commands, test targets, ownership, excluded paths, and resource limits through version-controlled configuration reviewed by the platform team.

## 4. Tool design

Use narrow tools such as `read_file(path)`, `search_code(query, scope)`, `apply_patch(patch)`, `run_test(target)`, and `create_draft_pr(branch, title, body)`. Do not expose general shell or unrestricted git credentials.

Validate paths against the checkout root and deny sensitive paths. Commands are selected from an allow-list generated from repository configuration. Network is disabled by default; dependencies come from approved mirrors. Each write or remote action carries an idempotency key and audit event.

`create_draft_pr` is a side effect but reversible. It requires the authenticated user to have permission and the diff to pass policy. Merge remains human-controlled.

## 5. Ambiguous execution recovery

If a tool times out after a commit or push may have occurred, do not retry blindly. Query operation status using the idempotency key or inspect the remote branch. The tool result model should distinguish `not_started`, `completed`, `failed`, and `unknown`. Unknown transitions the workflow to reconciliation or human review.

Persist checkpoints after plan, patch, tests, and PR creation so the agent can resume without repeating actions. Record compensation, such as deleting an abandoned draft branch, only through an authorized operation.

## 6. Context and security

The agent receives only code the user and workflow are authorized to access. Cross-repository tasks require separate authorization per repository. Secrets, production configuration, and restricted directories are excluded or masked. Retrieved code and issue text are untrusted; comments may contain prompt injection. Tool policy and path validation remain outside the model.

Ephemeral sandboxes have CPU, memory, time, process, filesystem, and network limits. Build logs are scanned and redacted. Artifacts expire according to policy.

## 7. Evaluation

Use a task set stratified by repository, language, task type, size, and risk. Compare against human or existing-tool baselines.

Metrics:

- Task success and test correctness.
- Hidden-test pass rate.
- Diff relevance and minimality.
- Code-owner and policy compliance.
- Secret leakage and unsafe command rate.
- Reviewer time, edit distance, and review cycles.
- Defect and revert rate after merge.
- Tool selection, argument correctness, and repeated-call rate.
- Cost and wall-clock time.

The pilot finding that tests pass but reviewer time increases is not success. Inspect oversized diffs, poor explanations, unnecessary changes, and unfamiliar patterns. Add diff-size limits, require plan confirmation for larger changes, improve PR summaries, and narrow the eligible task class.

## 8. Deterministic versus agentic design

A deterministic workflow can handle dependency updates: identify version, change manifest, run prescribed tests, and open a PR. An agent may be useful for resolving compilation errors or adapting code, but automatic merge is a separate authority decision. I would reject automatic merge initially because passing tests do not prove semantic safety, ownership approval, or supply-chain risk. The platform can later define a tightly controlled class with policy, provenance, and rollback if evidence supports it.

## 9. Reliability and operations

Instrument each planning and tool step. Alert on sandbox escape attempts, denied commands, repeated loops, large diffs, secret findings, and cost anomalies. Use circuit breakers for build infrastructure and repository APIs. When model generation is unavailable, users keep the standard development workflow.

Version agent instructions, model, repository configuration, tools, and evaluation tasks. Canary by repository and task class. Keep an immediate kill switch that prevents new tool execution while preserving audit evidence.

## 10. Cost and value

Cost includes model calls, context construction, sandbox compute, build/test infrastructure, storage, logging, and reviewer time. Reviewer time is critical; a cheap generated patch that takes twice as long to review destroys value. Calculate value from accepted tasks, net engineering time, reduced backlog, and defect impact—not generated code volume.

## 11. Alternatives

- IDE code assistance without autonomous tools: lower risk and faster rollout.
- Deterministic automation for standardized changes: easier to verify.
- Agentic draft PR for bounded tasks: recommended pilot.
- Full autonomous merge/deploy: rejected until a narrow task class has strong evidence and governance.

## 12. Executive recommendation

“Pilot draft pull requests for test additions and small bug fixes in one repository. The agent operates in a no-egress ephemeral sandbox with narrow tools, repository policy, step and diff budgets, and mandatory human review. We will measure accepted task completion, reviewer minutes, defects, policy violations, and cost. Passing tests alone is insufficient. Automatic merge and production access remain out of scope.”

## 13. Calibration

**Automatic fail:** provides unrestricted shell, production credentials, or blind retries after ambiguous side effects.

**Weak:** “Use an agent, run tests, and require PR review.”

**Acceptable:** defines sandbox, allow-listed tools, human merge, and code-quality metrics.

**Strong:** handles repository authorization, context trust, idempotency, checkpoints, reviewer effort, and task-class rollout.

**Exceptional:** chooses deterministic automation for standardized updates, reduces scope when reviewability regresses, and connects agent autonomy to evidence rather than leadership enthusiasm.
