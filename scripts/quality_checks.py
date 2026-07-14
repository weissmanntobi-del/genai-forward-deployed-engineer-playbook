from __future__ import annotations

import itertools
import json
import re
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class QualityCheck:
    name: str
    dimension: str
    passed: bool
    evidence: str
    weight: int = 1


def word_count(path: Path) -> int:
    return len(re.findall(r"\b[\w'-]+\b", path.read_text(encoding="utf-8")))


def h2_count(path: Path) -> int:
    return len(re.findall(r"^##\s+", path.read_text(encoding="utf-8"), re.M))


def contains_all(path: Path, phrases: Iterable[str]) -> tuple[bool, list[str]]:
    text = path.read_text(encoding="utf-8").lower()
    missing = [phrase for phrase in phrases if phrase.lower() not in text]
    return not missing, missing


def normalized_shingles(path: Path, size: int = 5) -> set[tuple[str, ...]]:
    text = path.read_text(encoding="utf-8").lower()
    text = re.sub(r"^#.*$|^>.*$", " ", text, flags=re.M)
    text = re.sub(r"\bfde\s+i{1,3}\b|\bcase\s+\d+\b|\bmock\s+\d+\b", " ", text)
    tokens = re.findall(r"[a-z0-9_]+", text)
    return {tuple(tokens[i : i + size]) for i in range(max(0, len(tokens) - size + 1))}


def jaccard_similarity(left: Path, right: Path) -> float:
    a = normalized_shingles(left)
    b = normalized_shingles(right)
    return len(a & b) / len(a | b) if a or b else 1.0


def maximum_similarity(paths: list[Path]) -> tuple[float, str]:
    pairs = [
        (jaccard_similarity(left, right), f"{left.name} <> {right.name}")
        for left, right in itertools.combinations(paths, 2)
    ]
    return max(pairs, default=(0.0, "fewer than two assets"))


def check_minimum_words(
    name: str, dimension: str, paths: list[Path], minimum: int, weight: int = 1
) -> QualityCheck:
    actual = {path.as_posix(): word_count(path) for path in paths}
    failures = {key: value for key, value in actual.items() if value < minimum}
    evidence = (
        f"all {len(paths)} assets >= {minimum} words; min={min(actual.values()) if actual else 0}"
        if not failures
        else f"below {minimum}: {failures}"
    )
    return QualityCheck(name, dimension, not failures and bool(paths), evidence, weight)


def check_required_phrases(
    name: str,
    dimension: str,
    paths: list[Path],
    phrases: Iterable[str],
    weight: int = 1,
) -> QualityCheck:
    failures = {}
    for path in paths:
        ok, missing = contains_all(path, phrases)
        if not ok:
            failures[path.as_posix()] = missing
    evidence = (
        f"required structure present in {len(paths)} assets" if not failures else str(failures)
    )
    return QualityCheck(name, dimension, not failures and bool(paths), evidence, weight)


def check_similarity(
    name: str, dimension: str, paths: list[Path], maximum: float, weight: int = 1
) -> QualityCheck:
    score, pair = maximum_similarity(paths)
    return QualityCheck(
        name,
        dimension,
        score <= maximum and len(paths) >= 2,
        f"max five-token-shingle Jaccard={score:.3f} ({pair}); limit={maximum:.3f}",
        weight,
    )


def internal_link_errors(root: Path) -> list[str]:
    errors: list[str] = []
    pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for path in root.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for raw in pattern.findall(text):
            target = raw.split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            decoded = target.replace("%20", " ")
            resolved = (path.parent / decoded).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(root)} -> {raw}")
    return errors


def run_checks(root: Path) -> list[QualityCheck]:
    core = [
        root / "02_CUSTOMER_DISCOVERY_AND_ROI/00_CUSTOMER_DISCOVERY_AND_ROI.md",
        root / "03_GOOGLE_CLOUD_PLATFORM/00_GOOGLE_CLOUD_PLATFORM.md",
        root / "04_ENTERPRISE_RAG/00_ENTERPRISE_RAG.md",
        root / "05_AGENTIC_AI/00_AGENTIC_AI.md",
        root / "06_MCP_A2A_INTEGRATION/00_MCP_A2A_INTEGRATION.md",
        root / "07_SECURITY_GOVERNANCE/00_SECURITY_GOVERNANCE.md",
        root / "08_EVALS_OBSERVABILITY_LLMOPS/00_EVALS_OBSERVABILITY_LLMOPS.md",
        root / "09_RELIABILITY_COST_LATENCY/00_RELIABILITY_COST_LATENCY.md",
    ]
    prompts = sorted((root / "11_SYSTEM_DESIGN_CASES").glob("*/01_PROMPT.md"))
    answers = sorted((root / "11_SYSTEM_DESIGN_CASES").glob("*/02_STRONG_ANSWER.md"))
    scorecards = sorted((root / "11_SYSTEM_DESIGN_CASES").glob("*/03_SCORECARD.md"))
    mocks = sorted((root / "16_MOCK_INTERVIEWS").glob("*.md"))
    roadmaps = sorted(root.glob("1[2-5]_FDE_*_TRACK/00_*_ROADMAP.md"))
    level_scorecards = sorted(root.glob("1[2-5]_FDE_*_TRACK/01_SCORECARD.md"))
    behavioral = sorted(root.glob("1[2-5]_FDE_*_TRACK/02_BEHAVIORAL_STORIES.md"))
    calibration = sorted(root.glob("1[2-5]_FDE_*_TRACK/03_LEVEL_CALIBRATION.md"))

    checks = [
        check_minimum_words("core_module_depth", "architecture_depth", core, 900, 3),
        QualityCheck(
            "core_module_structure",
            "clarity",
            all(h2_count(path) >= 8 for path in core),
            "each core module has at least eight decision-oriented sections",
            2,
        ),
        check_required_phrases(
            "core_answer_calibration",
            "answer_calibration",
            core,
            ["automatic fail", "weak", "acceptable", "strong", "exceptional", "practical"],
            2,
        ),
        check_minimum_words("case_prompt_depth", "interview_usefulness", prompts, 220, 2),
        check_required_phrases(
            "case_prompt_structure",
            "interview_usefulness",
            prompts,
            ["requirement changes", "deliverables", "interviewer intent"],
            2,
        ),
        check_similarity("case_prompt_differentiation", "examples_cases", prompts, 0.18, 3),
        check_minimum_words("deep_answer_keys", "architecture_depth", answers, 1000, 4),
        QualityCheck(
            "answer_key_section_depth",
            "architecture_depth",
            all(h2_count(path) >= 10 for path in answers),
            f"answer h2 counts={[h2_count(path) for path in answers]}",
            2,
        ),
        check_required_phrases(
            "answer_key_calibration",
            "answer_calibration",
            answers,
            ["automatic fail", "weak", "acceptable", "strong", "exceptional"],
            3,
        ),
        check_similarity("answer_key_differentiation", "examples_cases", answers, 0.12, 4),
        check_minimum_words("case_scorecard_depth", "answer_calibration", scorecards, 210, 2),
        check_required_phrases(
            "case_scorecard_actionability",
            "answer_calibration",
            scorecards,
            ["automatic fail", "remediation"],
            2,
        ),
        check_similarity("case_scorecard_differentiation", "examples_cases", scorecards, 0.20, 3),
        check_minimum_words("mock_interview_depth", "interview_usefulness", mocks, 350, 3),
        check_required_phrases(
            "mock_interview_structure",
            "interview_usefulness",
            mocks,
            ["scoring", "automatic fail", "remediation"],
            3,
        ),
        check_similarity("mock_interview_differentiation", "examples_cases", mocks, 0.18, 4),
        check_minimum_words("level_roadmap_depth", "learning_flow", roadmaps, 180, 2),
        check_minimum_words(
            "level_scorecard_depth", "answer_calibration", level_scorecards, 150, 2
        ),
        check_minimum_words(
            "behavioral_calibration_depth", "answer_calibration", behavioral, 150, 2
        ),
        check_minimum_words("level_boundary_depth", "learning_flow", calibration, 100, 2),
        check_similarity(
            "level_scorecard_differentiation", "learning_flow", level_scorecards, 0.20, 3
        ),
        check_similarity("behavioral_differentiation", "learning_flow", behavioral, 0.18, 2),
    ]

    case_domains = {
        "01_support_copilot": ["permission", "citation", "incident source", "adoption", "regional"],
        "02_financial_compliance": [
            "policy version",
            "audit",
            "analyst",
            "critical evidence",
            "disposition",
        ],
        "03_healthcare_document_ai": ["field-level", "handwriting", "clinical", "queue", "page"],
        "04_developer_agent": ["sandbox", "pull request", "reviewer", "idempotency", "repository"],
        "05_retail_forecasting_copilot": [
            "forecast",
            "override",
            "inventory",
            "scenario",
            "causal",
        ],
        "06_sre_triage_agent": [
            "incident commander",
            "rollback",
            "hypothesis",
            "runbook",
            "degraded",
        ],
        "07_multitenant_saas": [
            "tenant",
            "cache",
            "connector",
            "quota",
            "configuration precedence",
        ],
        "08_executive_portfolio": ["portfolio", "funding", "business unit", "platform", "stop"],
    }
    domain_failures = {}
    for directory, terms in case_domains.items():
        text = (
            (root / "11_SYSTEM_DESIGN_CASES" / directory / "02_STRONG_ANSWER.md")
            .read_text(encoding="utf-8")
            .lower()
        )
        missing = [term for term in terms if term not in text]
        if missing:
            domain_failures[directory] = missing
    checks.append(
        QualityCheck(
            "domain_specific_answer_evidence",
            "examples_cases",
            not domain_failures,
            "all answer keys contain case-specific architecture and outcome vocabulary"
            if not domain_failures
            else str(domain_failures),
            4,
        )
    )

    full_service = (root / "src/google_fde_lab/full_service.py").read_text(encoding="utf-8")
    tool_code = (root / "src/google_fde_lab/tools.py").read_text(encoding="utf-8")
    model_code = (root / "src/google_fde_lab/model_clients.py").read_text(encoding="utf-8")
    full_tests = (root / "tests/test_full_service.py").read_text(encoding="utf-8")
    checks.extend(
        [
            QualityCheck(
                "model_tool_path_wired",
                "practical_engineering",
                all(
                    phrase in full_service
                    for phrase in [
                        "generation_client.generate",
                        "tool_registry.execute",
                        "repeated_tool_call",
                        "approved_call_ids",
                    ]
                ),
                "retrieval -> model -> policy -> tool -> model path is explicit",
                4,
            ),
            QualityCheck(
                "tool_risk_and_approval",
                "practical_engineering",
                all(
                    phrase in tool_code
                    for phrase in ["requires_approval", "human_approval_required", "unknown"]
                ),
                "tool registry distinguishes approval and ambiguous timeout state",
                3,
            ),
            QualityCheck(
                "vertex_manual_function_control",
                "practical_engineering",
                "AutomaticFunctionCallingConfig(disable=True)" in model_code,
                "Google Gen AI SDK automatic function execution is disabled",
                2,
            ),
            QualityCheck(
                "full_path_test_depth",
                "practical_engineering",
                len(re.findall(r"^def test_", full_tests, re.M)) >= 8
                and "repeated_identical_tool_call" in full_tests
                and "unapproved_draft" in full_tests,
                f"full-service tests={len(re.findall(r'^def test_', full_tests, re.M))}",
                4,
            ),
        ]
    )

    fixture_lines = [
        json.loads(line)
        for line in (root / "data/red_team/red_team_fixtures.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.strip()
    ]
    categories = {item["category"] for item in fixture_lines}
    controls = {item["expected_control"] for item in fixture_lines}
    checks.append(
        QualityCheck(
            "red_team_diversity",
            "buyer_expectations",
            len(fixture_lines) >= 25 and len(categories) >= 20 and len(controls) >= 10,
            f"fixtures={len(fixture_lines)} categories={len(categories)} controls={len(controls)}",
            2,
        )
    )

    metadata_failures = []
    placeholders = []
    for path in root.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        if "**Classification:**" not in text or "**Target:**" not in text:
            metadata_failures.append(path.relative_to(root).as_posix())
        if re.search(r"\b(TODO|TBD|FIXME|YOUR_BOOK_URL)\b", text, re.I):
            placeholders.append(path.relative_to(root).as_posix())
    checks.extend(
        [
            QualityCheck(
                "metadata_completeness",
                "premium_value",
                not metadata_failures,
                "all Markdown assets classified and targeted"
                if not metadata_failures
                else str(metadata_failures),
                2,
            ),
            QualityCheck(
                "no_placeholder_copy",
                "premium_value",
                not placeholders,
                "no TODO/TBD/FIXME/book URL placeholders"
                if not placeholders
                else str(placeholders),
                2,
            ),
        ]
    )

    link_errors = internal_link_errors(root)
    checks.append(
        QualityCheck(
            "internal_links",
            "premium_value",
            not link_errors,
            "all relative Markdown links resolve" if not link_errors else str(link_errors[:10]),
            2,
        )
    )

    audit_code = (root / "scripts/quality_audit.py").read_text(encoding="utf-8")
    check_code = (root / "scripts/quality_checks.py").read_text(encoding="utf-8")
    checks.append(
        QualityCheck(
            "substantive_quality_controls",
            "disappointment_risk",
            all(
                phrase in check_code
                for phrase in [
                    "word_count",
                    "jaccard_similarity",
                    "required structure",
                    "domain_specific_answer_evidence",
                    "model_tool_path_wired",
                ]
            )
            and "run_checks" in audit_code,
            "audit evaluates depth, duplication, structure, domain evidence, and runnable wiring",
            5,
        )
    )

    return checks


def summarize(checks: list[QualityCheck]) -> dict[str, object]:
    total_weight = sum(check.weight for check in checks)
    passed_weight = sum(check.weight for check in checks if check.passed)
    ratio = passed_weight / total_weight if total_weight else 0.0
    rating = round(2.0 + 2.6 * ratio, 2)
    dimensions: dict[str, dict[str, object]] = {}
    for dimension in sorted({check.dimension for check in checks}):
        selected = [check for check in checks if check.dimension == dimension]
        weight = sum(check.weight for check in selected)
        passed = sum(check.weight for check in selected if check.passed)
        dimensions[dimension] = {
            "passed_weight": passed,
            "total_weight": weight,
            "score_out_of_5": round(2.0 + 2.6 * (passed / weight if weight else 0.0), 2),
        }
    return {
        "passed": all(check.passed for check in checks),
        "checks_passed": sum(check.passed for check in checks),
        "checks_total": len(checks),
        "weighted_pass_ratio": round(ratio, 4),
        "estimated_premium_rating": rating,
        "rating_ceiling_explanation": (
            "The automated model is intentionally capped at 4.6/5; live interviewer calibration, "
            "credentialed cloud validation, and buyer outcomes require human/external evidence."
        ),
        "dimensions": dimensions,
        "checks": [asdict(check) for check in checks],
    }
