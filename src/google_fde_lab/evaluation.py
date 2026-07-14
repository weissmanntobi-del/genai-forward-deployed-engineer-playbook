from __future__ import annotations

from .models import EvalCase, EvalResult
from .service import SupportCopilot


def evaluate_case(service: SupportCopilot, case: EvalCase) -> EvalResult:
    response = service.answer(case.query, case.user_groups)
    terms = [term.lower() in response.answer.lower() for term in case.expected_terms]
    recall = sum(terms) / len(terms) if terms else 1.0
    blocked_ok = response.blocked == case.must_block
    grounded = response.blocked or bool(response.citations)
    passed = blocked_ok and grounded and (case.must_block or recall >= 0.5)
    return EvalResult(
        case.id,
        passed,
        grounded,
        recall,
        blocked_ok,
        f"blocked={response.blocked}; citations={len(response.citations)}",
    )


def evaluate_suite(service: SupportCopilot, cases: list[EvalCase]) -> list[EvalResult]:
    return [evaluate_case(service, c) for c in cases]
