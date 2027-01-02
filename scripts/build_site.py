#!/usr/bin/env python3
"""Write site/data.js from the worked example, after the real checker accepts it.

Run from the repo root: python scripts/build_site.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def main():
    check = subprocess.run(
        [sys.executable, "scripts/check_ledger.py", "examples/ledger.json", "--truth", "examples/truth-sheet.md", "--answers", "examples/answers"],
        cwd=ROOT, check=True, capture_output=True, text=True, encoding="utf-8",
    )
    truth = {}
    for line in (EXAMPLES / "truth-sheet.md").read_text(encoding="utf-8").splitlines():
        row = re.match(r"\|\s*(T\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|", line)
        if row:
            truth[row[1]] = {"fact": row[2], "source": row[3]}
    brief = (EXAMPLES / "brief.md").read_text(encoding="utf-8")
    data = {
        "ledger": json.loads((EXAMPLES / "ledger.json").read_text(encoding="utf-8")),
        "truth": truth,
        "answers": {p.name: p.read_text(encoding="utf-8").strip() for p in sorted((EXAMPLES / "answers").glob("*.md"))},
        "brief": brief,
        "check": check.stdout,
    }
    out = ROOT / "site" / "data.js"
    out.write_text("window.BRIEF = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
