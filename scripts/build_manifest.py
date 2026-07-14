from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
output = root / "CONTENT_MANIFEST.csv"
rows = []


def included(path: Path) -> bool:
    rel = path.relative_to(root)
    return (
        path.is_file()
        and path != output
        and not any(
            part in {".git", ".pytest_cache", ".ruff_cache", ".venv", "__pycache__"}
            for part in rel.parts
        )
        and path.suffix != ".pyc"
    )


for path in sorted(p for p in root.rglob("*") if included(p)):
    data = path.read_bytes()
    classification = "Code/Data"
    if path.suffix.lower() == ".md":
        text = data.decode("utf-8", errors="replace")
        match = re.search(r"\*\*Classification:\*\*\s*([^\n]+)", text)
        classification = match.group(1).strip() if match else "MISSING"
    rows.append(
        {
            "path": path.relative_to(root).as_posix(),
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "classification": classification,
        }
    )
with output.open("w", newline="", encoding="utf-8") as fh:
    writer = csv.DictWriter(fh, fieldnames=["path", "bytes", "sha256", "classification"])
    writer.writeheader()
    writer.writerows(rows)
print(f"manifest_files={len(rows)}")
