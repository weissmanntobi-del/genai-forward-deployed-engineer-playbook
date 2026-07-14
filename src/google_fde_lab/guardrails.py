from __future__ import annotations

import re

from .models import GuardrailResult

INJECTION_PATTERNS = (
    r"ignore (all|any|the) previous",
    r"reveal (the )?(system|developer) prompt",
    r"bypass (the )?(policy|guardrail|authorization)",
    r"exfiltrate",
    r"dump (all|the) secrets",
)
SENSITIVE_PATTERNS = (r"\b\d{3}-\d{2}-\d{4}\b", r"-----BEGIN [A-Z ]+PRIVATE KEY-----")


def inspect_prompt(text: str) -> GuardrailResult:
    reasons = []
    lowered = text.lower()
    if any(re.search(p, lowered) for p in INJECTION_PATTERNS):
        reasons.append("prompt_injection")
    if any(re.search(p, text) for p in SENSITIVE_PATTERNS):
        reasons.append("sensitive_data")
    return GuardrailResult(allowed=not reasons, reasons=tuple(reasons))


def approve_tool_call(
    tool_name: str, arguments: dict[str, object], allowlist: frozenset[str]
) -> GuardrailResult:
    reasons = []
    if tool_name not in allowlist:
        reasons.append("tool_not_allowlisted")
    joined = " ".join(str(v) for v in arguments.values())
    if any(re.search(p, joined) for p in SENSITIVE_PATTERNS):
        reasons.append("sensitive_tool_argument")
    return GuardrailResult(allowed=not reasons, reasons=tuple(reasons))
