from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from quality_checks import maximum_similarity, run_checks, word_count  # noqa: E402


def test_substantive_premium_quality_gate_passes() -> None:
    failures = [check for check in run_checks(ROOT) if not check.passed]
    assert not failures, "\n".join(f"{item.name}: {item.evidence}" for item in failures)


def test_answer_keys_are_deep_and_not_near_duplicates() -> None:
    answers = sorted((ROOT / "11_SYSTEM_DESIGN_CASES").glob("*/02_STRONG_ANSWER.md"))
    assert len(answers) == 8
    assert min(word_count(path) for path in answers) >= 1000
    similarity, pair = maximum_similarity(answers)
    assert similarity <= 0.12, f"near-duplicate answer keys: {pair} ({similarity:.3f})"


def test_mock_interviews_are_differentiated_and_calibrated() -> None:
    mocks = sorted((ROOT / "16_MOCK_INTERVIEWS").glob("*.md"))
    assert len(mocks) == 8
    assert min(word_count(path) for path in mocks) >= 350
    similarity, pair = maximum_similarity(mocks)
    assert similarity <= 0.18, f"near-duplicate mocks: {pair} ({similarity:.3f})"
    for path in mocks:
        text = path.read_text(encoding="utf-8").lower()
        assert "automatic fail" in text
        assert "remediation" in text


def test_level_tracks_define_distinct_ownership_boundaries() -> None:
    calibration = sorted(ROOT.glob("1[2-5]_FDE_*_TRACK/03_LEVEL_CALIBRATION.md"))
    scorecards = sorted(ROOT.glob("1[2-5]_FDE_*_TRACK/01_SCORECARD.md"))
    assert len(calibration) == len(scorecards) == 4
    assert all(word_count(path) >= 100 for path in calibration)
    similarity, pair = maximum_similarity(scorecards)
    assert similarity <= 0.20, f"near-duplicate level scorecards: {pair} ({similarity:.3f})"


def test_full_model_tool_orchestration_has_behavioral_coverage() -> None:
    service = (ROOT / "src/google_fde_lab/full_service.py").read_text(encoding="utf-8")
    tools = (ROOT / "src/google_fde_lab/tools.py").read_text(encoding="utf-8")
    tests = (ROOT / "tests/test_full_service.py").read_text(encoding="utf-8")
    for signal in ["search", "generate", "execute", "max_tool"]:
        assert signal in service.lower()
    assert "approved_call_ids" in service
    assert "human_approval_required" in tools
    assert tests.count("def test_") >= 8


def test_red_team_set_has_category_and_control_diversity() -> None:
    records = [
        json.loads(line)
        for line in (ROOT / "data/red_team/red_team_fixtures.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.strip()
    ]
    assert len(records) == 25
    assert len({record["category"] for record in records}) >= 20
    assert len({record["expected_control"] for record in records}) >= 15


def test_single_readiness_policy_is_consistent() -> None:
    policy = (ROOT / "18_FINAL_READINESS/00_READINESS_POLICY.md").read_text(encoding="utf-8")
    assert "80%" in policy and "85%" in policy
    assert "automatic fail" in policy.lower()
