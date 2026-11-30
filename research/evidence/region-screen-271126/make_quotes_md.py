#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Per-Land-Quote-Counts + QUOTES.md-Protokoll schreiben."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/Users/mac/agentic-business/barrierefrei-leads/research")
LEDGER = ROOT / "region-screen-271126-berlin-bremen-ledger.json"
ledger = json.loads(LEDGER.read_text(encoding="utf-8"))

berlin = [s for s in ledger["sources"] if s["id"] <= 13 or s["id"] == 14]
bremen = [s for s in ledger["sources"] if s["id"] >= 15]

def count(sources):
    q = sum(len(s.get("quotes", [])) for s in sources)
    n = sum(len(s.get("needles_absent", {})) + len(s.get("needles", [])) for s in sources)
    return q, n, len(sources)

bq, bn, bsrc = count(berlin)
mq, mn, msrc = count(bremen)
print(f"BERLIN(+BUND §554): {bsrc} Quellen, {bq} Zitate, {bn} Needles")
print(f"BREMEN: {msrc} Quellen, {mq} Zitate, {mn} Needles")

# Checker laeuft lassen und Protokoll speichern
out = subprocess.run(
    [sys.executable, str(ROOT / "check_quotes_region_screen_271126_berlin_bremen.py")],
    capture_output=True, text=True,
)
protocol = out.stdout + out.stderr
Path(ROOT / "evidence/region-screen-271126/QUOTES.md").write_text(
    "# Verbatim-Check Region-Screen Berlin+Bremen (27.11.2026)\n\n"
    "Ledger: `research/region-screen-271126-berlin-bremen-ledger.json`\n"
    "Checker: `research/check_quotes_region_screen_271126_berlin_bremen.py`\n\n"
    "```\n" + protocol + "```\n",
    encoding="utf-8",
)
print("exit:", out.returncode, "| QUOTES.md geschrieben")
