# FDE I–IV Level Calibration Matrix

> **Classification:** Required  
> **Target:** All levels

This is an **unofficial preparation model** derived from public role signals and field-engineering expectations. It does not reproduce an internal Google rubric. Its purpose is to make answer depth, ownership, and evidence visibly different across four preparation levels.

## The same question at four levels

Question: “Design a GenAI support assistant.”

### FDE I — bounded implementation

The candidate clarifies basic requirements, implements a small permission-aware retrieval service, writes tests, handles empty results, and explains one success metric. Scope is explicit and unknown production details are escalated. The answer is strongest when code quality and basic safety are reliable.

### FDE II — independent workflow ownership

The candidate maps the support workflow, establishes a baseline, owns ingestion through pilot measurement, compares design alternatives, enforces query-time access, and defines release and rollback. They can deliver a customer-facing MVP without waiting for another person to “productionize” it.

### FDE III — production technical leadership

The candidate reasons across multiple source owners, agent or tool boundaries, SLOs, evaluation slices, incidents, regional controls, cost, adoption, and operating ownership. They diagnose failures from traces and align senior customer stakeholders on the release decision.

### FDE IV — strategic and reusable leadership

The candidate decides whether the workflow should be funded relative to alternatives, creates reusable permission/evaluation/tool patterns across customers, resolves central-versus-local ownership, quantifies portfolio value, and establishes mechanisms that survive the engagement.

## Calibration dimensions

| Dimension | FDE I | FDE II | FDE III | FDE IV |
|---|---|---|---|---|
| Problem scope | One bounded feature | One end-to-end workflow | Multi-system production program | Portfolio and reusable platform |
| Ambiguity | Asks and escalates | Converts ambiguity into MVP | Resolves cross-team constraints | Creates decision mechanisms |
| Coding | Correct, tested component | Integrated production-quality service | Reviews architecture and critical implementation | Sets technical standards and leverage |
| Architecture | Components and basic trade-offs | Coherent system with alternatives | Failure domains, operations, security, cost | Platform boundaries and organizational trade-offs |
| Customer work | Understands user need | Owns discovery and pilot | Influences senior stakeholders | Aligns executives and multiple business units |
| Evaluation | Unit and basic quality tests | Representative workflow evaluation | Slice, trajectory, online release evidence | Enterprise evidence standard and investment gates |
| Reliability | Handles errors | SLO, timeout, retry, rollback | Incident leadership and graceful degradation | Fleet/portfolio risk and operating model |
| Security | Avoids obvious leakage | Implements domain authorization | Threat models full data/tool path | Defines reusable governance and exception mechanisms |
| Economics | Connects feature to metric | Calculates pilot value and cost | Owns unit economics and adoption | Allocates capital and validates portfolio value |
| Communication | Clear technical explanation | Customer recommendation | Executive and technical alignment | Strategic choices and influence without authority |

## Score interpretation

A technically excellent answer can still be below the target level if the ownership boundary is too narrow. Conversely, strategic language without implementation detail is not FDE IV. Higher levels include lower-level credibility; they do not replace it.

- **0 — harmful or absent:** ignores requirement or creates material risk.
- **1 — weak:** names concepts but cannot apply them.
- **2 — acceptable below target:** reasonable answer with important gaps.
- **3 — target-level evidence:** makes appropriate decisions and handles challenge.
- **4 — exceptional:** changes the problem representation, quantifies trade-offs, and creates reusable mechanisms.

## Promotion-boundary drills

For every answer, ask:

1. Why is this FDE II rather than FDE I?
2. What production ownership would make it FDE III?
3. What reusable or portfolio mechanism would make it FDE IV?
4. Which implementation detail proves the strategy is credible?

A candidate should be able to rewrite the same answer at all four levels without merely adding more services or longer language.
