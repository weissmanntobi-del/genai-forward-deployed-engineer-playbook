from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from pathlib import Path

from quality_checks import run_checks

root = Path(__file__).resolve().parents[1]
errors: list[str] = []


def included(path: Path) -> bool:
    rel = path.relative_to(root)
    return (
        path.is_file()
        and not any(
            part in {".git", ".pytest_cache", ".ruff_cache", ".venv", "__pycache__"}
            for part in rel.parts
        )
        and path.suffix != ".pyc"
    )


for check in run_checks(root):
    if not check.passed:
        errors.append(f"quality check {check.name}: {check.evidence}")

start = (root / "00_START_HERE/00_CANONICAL_START_HERE.md").read_text(encoding="utf-8")
if "only authoritative starting document" not in start:
    errors.append("canonical authority statement missing")
if "unofficial" not in (root / "README.md").read_text(encoding="utf-8").lower():
    errors.append("unofficial leveling disclaimer missing")

fixtures = [
    json.loads(line)
    for line in (root / "data/red_team/red_team_fixtures.jsonl")
    .read_text(encoding="utf-8")
    .splitlines()
    if line.strip()
]
ids = [item["id"] for item in fixtures]
if len(ids) != len(set(ids)):
    errors.append("duplicate red-team ids")

# Build the manifest after generated audit evidence exists.
subprocess.run([sys.executable, str(root / "scripts/build_manifest.py")], check=True)
manifest = list(csv.DictReader((root / "CONTENT_MANIFEST.csv").open(encoding="utf-8")))
actual = {
    path.relative_to(root).as_posix()
    for path in root.rglob("*")
    if included(path) and path.name != "CONTENT_MANIFEST.csv"
}
listed = {row["path"] for row in manifest}
if actual != listed:
    errors.append(
        f"manifest mismatch missing={sorted(actual - listed)} extra={sorted(listed - actual)}"
    )

# Defensive check that validation itself is not back to a 180-character/file-count gate.
validation_text = Path(__file__).read_text(encoding="utf-8")
if re.search(r"len\(text\)\s*<\s*\d+", validation_text):
    errors.append("character-count quality gate detected; use asset-specific word/structure checks")

if errors:
    print("CONTENT VALIDATION FAILED")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(1)

print(
    "CONTENT VALIDATION PASSED "
    f"substantive_checks={len(run_checks(root))} files={len(actual)} red_team={len(fixtures)}"
)
