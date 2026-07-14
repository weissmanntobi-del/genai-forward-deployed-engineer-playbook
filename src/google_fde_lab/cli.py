from __future__ import annotations

import argparse
from pathlib import Path

from .factory import build_service


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the offline FDE support copilot")
    parser.add_argument(
        "query", nargs="?", default="How do we evaluate a production GenAI release?"
    )
    parser.add_argument("--group", action="append", default=["all"])
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    response = build_service(root / "data/knowledge_base").answer(args.query, frozenset(args.group))
    print(response.answer)
    for c in response.citations:
        print(f"- {c.source}#{c.chunk_id}")
    print(f"trace={response.trace_id} cost=${response.estimated_cost_usd:.8f}")


if __name__ == "__main__":
    main()
