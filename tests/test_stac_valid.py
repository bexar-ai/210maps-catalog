#!/usr/bin/env python3
"""STAC 1.1.0 validity gate, via stac-check.

Validates every STAC object under the published directory against the official
STAC 1.1.0 schemas. Best-practice notes print as informational messages and do
not fail the build.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from publish import load_config  # noqa: E402

try:
    from stac_check.lint import Linter
except ImportError:
    print("error  stac-check is not installed")
    raise SystemExit(1)

config = load_config()
BASE = ROOT / config["publish_dir"]
STAC_TYPES = {"Catalog", "Collection", "Feature"}

errors: list[str] = []
checked = 0

for path in sorted(BASE.rglob("*.json")):
    rel = path.relative_to(BASE)
    if any(part.startswith(".") for part in rel.parts):
        continue
    if path.name.endswith(".style.json") or "styles" in path.parts:
        continue
    try:
        doc = json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        errors.append(f"{rel}: invalid JSON ({exc})")
        continue
    if not isinstance(doc, dict) or doc.get("type") not in STAC_TYPES:
        continue

    checked += 1
    linter = Linter(str(path), recursive=False)
    if not linter.valid_stac:
        errors.append(f"{rel}: {linter.error_msg}")

if errors:
    print("\n".join(f"error  {e}" for e in errors))
    raise SystemExit(1)
print(f"OK: {checked} STAC object(s) valid")
