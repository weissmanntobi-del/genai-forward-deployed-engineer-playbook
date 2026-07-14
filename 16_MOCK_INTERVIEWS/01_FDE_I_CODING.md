# Mock 1: FDE I — Permission-Aware Retrieval Coding

> **Classification:** Required  
> **Target:** FDE I

**Duration:** 60 minutes  
**Format:** live coding plus explanation

## Candidate brief

Implement an in-memory retrieval component over documents containing `id`, `text`, `source`, and `allowed_groups`. The method `search(query, user_groups, top_k)` must return only authorized evidence, rank relevant results, behave deterministically, and handle empty or malformed input.

## Interviewer script

### 0–5 minutes: requirements

Ask the candidate to clarify authorization semantics, tie-breaking, empty queries, missing group metadata, and expected complexity. A strong candidate states deny-by-default behavior for missing permissions rather than assuming public access.

### 5–25 minutes: implementation

Require readable types and separation between embedding/scoring and authorization. Do not prescribe an algorithm. Interrupt if the candidate writes all logic in one function or filters permissions after constructing the answer.

### 25–35 minutes: tests

Request tests for:

- authorized and unauthorized users;
- identical scores and deterministic ordering;
- no relevant result;
- `top_k=0` or invalid value;
- duplicate document IDs;
- missing permission metadata.

### 35–45 minutes: change request

“Permissions now change after indexing. How do you avoid stale access?” Expect the candidate to distinguish immutable chunk metadata from an entitlement lookup or re-index/update path. FDE I need not design a global IAM platform, but should identify the correctness risk and add a testable interface.

### 45–52 minutes: cloud explanation

Ask how the component would become a service on Google Cloud. Target evidence: authenticated API, service identity, configuration, logs, tests, and a datastore/index chosen from requirements. Product lists without a request path are weak.

### 52–60 minutes: reflection

Ask: “What is still unsafe or incomplete?” Strong answers mention persistent storage, current entitlements, load, privacy-safe logs, evaluation data, and deployment—not “nothing.”

## Scoring anchors

- **Engineering correctness (0–4):** code runs, types are clear, edge cases are handled.
- **Authorization (0–4):** filters before evidence use, deny-by-default, negative tests.
- **Testing (0–4):** meaningful behavior rather than line coverage only.
- **Design (0–4):** replaceable scoring/index interfaces.
- **Communication (0–4):** explains decisions and responds to hints.

Pass requires 17/20 and no automatic fail.

## Automatic fails

- Removes the authorization test to make the suite pass.
- Returns unauthorized chunks and plans to hide them later.
- Uses nondeterministic behavior without controlling it.

## Reference target

The best FDE I performance is not the most sophisticated embedding model. It is a correct, testable component with precise limitations and a credible path to production validation.

## Remediation

Repeat with a requirement that users may belong to multiple groups and a document may require both tenant and role scope. Write the authorization truth table before coding.
