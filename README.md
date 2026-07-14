# Google Cloud GenAI Forward Deployed Engineer I–IV Repository

An independent, production-oriented interview and implementation
repository focused on Google Cloud GenAI FDE preparation.

> **Independent educational project:** This repository is not affiliated
> with, endorsed by, sponsored by, or produced by Google. The FDE I–IV
> progression is an unofficial preparation framework based on publicly
> available role descriptions and production engineering practices.

> **Classification:** Required  
> **Target:** All levels

A production-oriented interview and implementation repository for candidates progressing from **FDE I engineering foundations** to **FDE IV portfolio and executive ownership**. Candidates do not merely read questions: they discover a customer problem, choose boundaries, design alternatives, implement a governed system, evaluate it, operate it under failure, defend the economics, and communicate a release decision.

## Companion Book

This repository is the implementation and practice companion to
**[Complete GenAI Forward Deployed Engineer Interview System](https://tobiweissmann.gumroad.com/l/dlufiv)**.

The repository provides runnable code, tests, cases, evaluation fixtures,
incident exercises and readiness evidence. The companion book provides
extended explanations, interview strategy and additional guided material.

## Repository and Companion Book

| GitHub repository | Companion book |
|---|---|
| Runnable implementation | Extended conceptual explanations |
| Tests and evaluation scripts | Guided interview strategy |
| Practical system-design cases | Additional walkthroughs and context |
| Incident and red-team exercises | Structured study narrative |
| Readiness evidence | Broader preparation material |

**Book:** [Complete GenAI Forward Deployed Engineer Interview System](https://tobiweissmann.gumroad.com/l/dlufiv)

## Version 2.0 premium upgrade

This release resolves the six quality blockers identified in the strict product review:

1. Eight core modules now contain decision frameworks, architecture reasoning, production failure modes, weak-to-exceptional answer calibration, and practical exercises.
2. The eight system-design cases and eight mocks are domain- and level-specific rather than duplicated shells.
3. Every case has a 1,000+ word worked answer with alternatives, security, evaluation, operations, economics, rollout, and answer calibration.
4. FDE I–IV have distinct ownership boundaries, scorecards, behavioral signals, and “why this is not the next level” guidance.
5. The optional full path wires authorized retrieval to generation, application-controlled tool policy, human approval, tool execution, reconciliation, citations, tracing, and cost estimation.
6. Quality gates inspect depth, required reasoning sections, near-duplicate similarity, domain evidence, level differentiation, runnable behavior, metadata, links, and adversarial-fixture diversity—not file counts alone.

## What makes the repository practical

- One canonical start guide, diagnostic, 7-/14-/30-day routes, four level tracks, and a consistent readiness policy.
- A deterministic offline support copilot for repeatable tests and a second optional full orchestration path for model and tool practice.
- Permission-aware retrieval, prompt-injection controls, explicit tool risk, per-call approval, repeated-call detection, tracing, evaluation, cost estimation, and release gates.
- Eight differentiated cases, eight mocks, ten incidents, twenty-five red-team fixtures, level scorecards, a capstone, and evidence-based readiness assessment.
- Optional Sentence Transformer and Vertex AI integrations without making the default test suite depend on credentials, downloads, or network access.
- Substantive release controls that fail on thin modules, duplicated answer keys, generic cases, incomplete calibration, broken links, placeholder copy, or disconnected model/tool code.

## Canonical start

Open [`00_START_HERE/00_CANONICAL_START_HERE.md`](00_START_HERE/00_CANONICAL_START_HERE.md). Do not begin by browsing random folders.

## Install and run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e '.[dev]'
make release
```

Useful individual commands:

```bash
make demo          # deterministic retrieval and guardrail demo
make full-demo     # retrieval -> model -> governed tool -> final response
make evals         # deterministic evaluation and technical release gate
make audit         # 32 substantive product-quality checks
make validate      # quality checks, links, metadata, fixtures, manifest
```

## Optional Vertex AI path

Install the optional dependency and configure a Google Cloud project only in an environment where credentialed testing is appropriate:

```bash
python -m pip install -e '.[vertex]'
```

See [`examples/full_vertex_tool_copilot/README.md`](examples/full_vertex_tool_copilot/README.md). The application disables automatic SDK function execution so tool authorization, approval, budgets, and ambiguous outcomes remain controlled by the orchestration layer.

## Repository map

| Folder | Purpose | Primary audience |
|---|---|---|
| `00_START_HERE` | Canonical route, diagnostic, and study plans | Everyone |
| `01_ROLE_SIGNAL_MAP` | Public evidence and unofficial level calibration | Everyone |
| `02`–`09` | Discovery, Google Cloud, RAG, agents, protocols, security, evals, reliability | Depth varies by level |
| `10_PYTHON_ENGINEERING_LABS` | Implementation and debugging exercises | FDE I–III |
| `11_SYSTEM_DESIGN_CASES` | Eight end-to-end customer cases with worked answers | FDE II–IV |
| `12`–`15` | Distinct FDE I, II, III, and IV tracks | Target level |
| `16_MOCK_INTERVIEWS` | Eight timed, differentiated interview loops | All levels |
| `17_CAPSTONE` | Build, measure, release, and present | FDE II–IV |
| `18_FINAL_READINESS` | Prerequisites, automatic fails, evidence, scoring | All levels |
| `19_PRODUCTION_INCIDENTS` | Diagnosis, mitigation, and learning reviews | FDE II–IV |
| `20_RED_TEAM_WORKBOOK` | Security, misuse, and operational adversarial testing | All levels |
| `src`, `tests`, `apps`, `examples` | Runnable canonical and optional full lab paths | Engineering practice |

## Quality evidence

The repository currently passes:

- Ruff static analysis.
- 63 Python and repository-quality tests.
- 32 of 32 substantive quality checks.
- Six of six deterministic evaluation cases and the 90% technical release gate.
- Content, metadata, link, red-team diversity, and manifest validation.

## Verification

The current release passes the repository's automated test, content,
duplication, link, evaluation and orchestration checks.

See:

- `VERIFICATION_REPORT.md`
- `QUALITY_AUDIT_REPORT.md`
- `PRODUCT_QUALITY_STANDARD.md`

Automated verification does not replace independent interviewer review,
credentialed cloud testing or candidate outcome evidence.

Read [`QUALITY_AUDIT_REPORT.md`](QUALITY_AUDIT_REPORT.md) and [`VERIFICATION_REPORT.md`](VERIFICATION_REPORT.md) before making commercial claims.

## Scope and honesty

This is an independent educational repository. It is not affiliated with, endorsed by, or produced by Google. The FDE I–IV competency model is an evidence-informed preparation framework, not an official Google leveling rubric. It does not contain insider interview questions or guarantee an interview or offer. Cloud APIs, roles, models, regions, quotas, and controls change; verify current official documentation before a live interview or deployment.

## Quality contract

A release is not premium because it is large. It is premium when a serious buyer can navigate it, perform realistic work, inspect differentiated answers, run the code, measure readiness, and understand limitations. Broken tests, thin core modules, copied templates, generic answer keys, disconnected orchestration, unverifiable claims, missing ownership, and conflicting thresholds are release blockers.
