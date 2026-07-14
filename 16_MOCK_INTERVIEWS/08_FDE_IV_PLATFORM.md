# Mock 8: FDE IV — Reusable Field Platform from Customer Deployments

> **Classification:** Required  
> **Target:** FDE IV

**Duration:** 75 minutes  
**Format:** cross-customer pattern extraction and investment decision

## Scenario

Three deployments exist:

1. A support copilot needs permission-aware RAG and regional processing.
2. An SRE agent needs governed tools, incident state, and ambiguous-execution recovery.
3. A compliance assistant needs evidence lineage, policy versioning, and immutable audit.

Leadership asks for a “universal FDE platform” that all future teams must use.

## Phase 1: identify reusable and local concerns (0–20 minutes)

The candidate classifies capabilities:

- shared contracts such as identity, versioning, tool policy, evaluation evidence, trace schema;
- configurable patterns such as retrieval adapters, approval rules, and retention;
- domain-owned components such as support workflow, incident action, or compliance policy.

Strong candidates reject a universal prompt or one data model.

## Phase 2: architecture and adoption (20–40 minutes)

Require platform interfaces, reference implementation, conformance tests, migration strategy, and ownership. Ask how a business-unit team can opt into the paved road without surrendering its roadmap.

Introduce a team that needs a feature the platform does not support. The candidate defines extension and exception criteria, owner, expiry, and whether the feature is local or promoted after repeated demand.

## Phase 3: economics and prioritization (40–55 minutes)

The platform team can build only three capabilities this quarter. The candidate must choose and justify them using repeated demand, risk reduction, onboarding savings, and operating leverage. “Everything foundational” is not an answer.

## Phase 4: failure and governance (55–67 minutes)

A shared tool-policy library has a defect affecting two deployments. Ask for fleet containment, version rollback, impact analysis, communication, and prevention. The candidate should explain both the benefit and correlated risk of reuse.

## Phase 5: executive close (67–75 minutes)

Present the platform charter, non-goals, first-quarter investment, adoption metric, and condition that would cause the strategy to change.

## Scoring

Pattern extraction, boundary judgment, interface design, conformance, adoption, economics, correlated risk, operating ownership, influence, and executive clarity; pass at 36/40.

## Automatic fails

- Forces domain authorization into prompts or generic configuration only.
- Promotes a capability after one customer without evidence of reuse.
- Ignores correlated blast radius of a shared component.
- Cannot state platform non-goals.

## Exceptional signal

The candidate treats the platform as a product with customers, adoption, SLOs, and economic opportunity cost, while preserving domain accountability.

## Remediation

Write an ADR that rejects two tempting platform capabilities and specifies the evidence required to reconsider them.
