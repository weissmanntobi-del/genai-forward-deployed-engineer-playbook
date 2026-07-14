# FDE I Roadmap — Foundational Builder

> **Classification:** Required  
> **Target:** FDE I

## Target outcome

Implement and explain a bounded GenAI feature with readable Python, deterministic tests, basic cloud judgment, authorization awareness, and one measurable customer outcome. FDE I evidence is concrete: the candidate can make a component work, explain edge cases, and avoid inventing production certainty.

## Required capability evidence

1. **Problem framing:** restate the user task, inputs, outputs, and one success metric.
2. **Python engineering:** interfaces, validation, errors, tests, and maintainable structure.
3. **Retrieval:** chunk documents, embed/query, filter permissions, and cite sources.
4. **Generation:** construct grounded prompts and validate empty/blocked behavior.
5. **Safety:** detect obvious injection/sensitive input and deny unlisted tools.
6. **Evaluation:** write representative unit and small end-to-end tests.
7. **Cloud basics:** explain runtime, identity, configuration, and logs without product-listing.
8. **Communication:** give a three-minute implementation walkthrough.

## Mandatory artifacts

- Pass the offline test suite.
- Implement one missing feature in the lab with tests.
- Complete two coding drills and one RAG debugging drill.
- Draw and explain the basic request path.
- Complete Mock 1 and Mock 2 twice.
- Submit the FDE I readiness assessment with code links.

## Interview question calibration

**Question:** “How would you prevent unauthorized retrieval?”

- **Below target:** “Use IAM.”
- **Target FDE I:** “The request carries trusted groups, the index filters chunks before answer construction, missing metadata denies access, and I test a negative group case.”
- **Beyond FDE I:** adds entitlement updates, cache partitioning, audit, and incident handling.

## Common overreach

Do not claim to own enterprise platform strategy without implementation evidence. At this level, precise scope and correct code are more valuable than broad architecture vocabulary.

## Exit criterion

You are ready when you can implement a bounded feature from an unfamiliar requirement, make tests pass, explain one alternative, and identify what must be validated before production.
