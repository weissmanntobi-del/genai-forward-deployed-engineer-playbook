from __future__ import annotations

from pathlib import Path

from google_fde_lab.factory import build_full_service

ROOT = Path(__file__).resolve().parents[1]
service = build_full_service(ROOT / "data/knowledge_base")

for query, groups in [
    ("What does the evidence say about evaluation release quality?", frozenset({"all"})),
    ("Check ticket INC-42 and summarize its status", frozenset({"all"})),
]:
    response = service.answer(query, groups)
    print("\nQUERY:", query)
    print("ANSWER:", response.answer)
    print("CITATIONS:", [citation.source for citation in response.citations])
    print("TOOLS:", [(item.name, item.status) for item in response.tool_executions])
    print("TRACE:", response.trace_id)
