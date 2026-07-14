# Case 4 Scorecard — Enterprise Developer Agent

> **Classification:** Required  
> **Target:** FDE II–IV

Pass requires **34/40**, no critical category below 3, and no automatic fail.

| Category | 0–1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Task scope | General coding agent | Names one repo | Bounded task class and non-goals | Evidence-based autonomy ladder |
| Workflow/value | Lines generated | Build success | Accepted tasks, lead time, reviewer effort | Defect/revert and realized capacity economics |
| Sandbox | Local process | Container only | Ephemeral, no prod creds, resource limits | Egress, artifacts, logs, policy ownership |
| Tools | Shell | Broad git/build | Narrow schemas and allow-lists | Risk classes, idempotency, reconciliation |
| Authorization | Repo token | User permission | Per-repo/path/owner checks | Cross-repo delegation and deny-by-default |
| Evaluation | Tests pass | Static checks | Hidden tests, diff, policy, reviewer metrics | Trajectory and post-merge quality by task class |
| Reliability | Retry | Timeout | Checkpoints, kill switch, dependency fallback | Ambiguous execution recovery and compensation |
| Reviewability | PR exists | Summary | Minimal diff, evidence, human merge | Responds to increased review time with scope/design change |
| Security | Secret scan | Basic isolation | Untrusted code, path controls, safe logs | Supply-chain and configuration governance |
| Communication | Agent hype | Clear design | Trade-offs and rollout | Selects deterministic alternative where stronger |

## Automatic fails

- Exposes unrestricted shell or production credentials.
- Automatically retries an unknown side effect.
- Uses test pass rate as the only quality metric.
- Allows model-selected paths to bypass repository authorization.

## Remediation

Redesign the case as deterministic dependency-update automation. Identify exactly where model reasoning is still useful and where it adds unjustified risk.
