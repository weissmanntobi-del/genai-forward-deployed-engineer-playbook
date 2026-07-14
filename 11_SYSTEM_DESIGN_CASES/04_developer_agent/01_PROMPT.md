# Case 4: Governed Enterprise Developer Agent

> **Classification:** Required  
> **Target:** FDE II–IV

## Customer situation

A company has a 20-million-line monorepo, 3,000 engineers, strict code ownership, and regulated release processes. Leadership wants an agent that can understand a ticket, change code, run tests, and open a pull request. Past automation created large, hard-to-review changes and accidentally exposed secrets in logs.

## Candidate task

Design a bounded developer agent from task intake through pull-request creation. Define repository access, context selection, tools, sandboxing, state, test strategy, human review, observability, rollout, and cost. Compare deterministic workflows with agentic planning.

## Requirement changes

- The agent must work across repositories with different build systems.
- Security prohibits production credentials and unrestricted internet egress.
- A team asks the agent to merge “safe” dependency updates automatically.
- During pilot, test pass rate improves but reviewers spend longer understanding generated diffs.
- A tool timeout occurs after a commit may have been pushed.

## Deliverables

- Agent/tool architecture and trust boundaries.
- Action-risk classification and approval policy.
- Evaluation of code quality, reviewability, and side effects.
- Recovery from ambiguous tool execution.
- Rollout by task class.
- Two alternatives and a recommendation.

## Interviewer intent

This case tests whether the candidate designs an engineering system rather than a coding demo: narrow tools, repository authorization, sandboxing, idempotency, review ergonomics, trajectory evaluation, and rollback.

## Quantitative constraints

The pilot begins with 150 low-risk maintenance tickets per week. A successful proposal must cap changed files and diff size, preserve branch protection, measure reviewer time and escaped-defect rate, and define what happens when build evidence is incomplete. The candidate should separate code-generation quality from whether the overall engineering workflow produces a safely reviewable change.
