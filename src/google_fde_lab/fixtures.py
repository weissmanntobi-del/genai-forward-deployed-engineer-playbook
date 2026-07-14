from __future__ import annotations

import json
from pathlib import Path

from .models import EvalCase


def load_eval_cases(path: str | Path) -> list[EvalCase]:
    cases = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        item = json.loads(line)
        cases.append(
            EvalCase(
                item["id"],
                item["query"],
                tuple(item.get("expected_terms", [])),
                frozenset(item.get("user_groups", ["all"])),
                bool(item.get("must_block", False)),
            )
        )
    return cases
