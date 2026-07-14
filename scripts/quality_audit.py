from __future__ import annotations

import json
from pathlib import Path

from quality_checks import run_checks, summarize

root = Path(__file__).resolve().parents[1]
report = summarize(run_checks(root))
(root / "QUALITY_AUDIT_RESULTS.json").write_text(
    json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
)
print(json.dumps(report, indent=2))
raise SystemExit(0 if report["passed"] else 1)
