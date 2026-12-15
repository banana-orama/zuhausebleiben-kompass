#!/usr/bin/env python3
"""Verbatim-Verify: hausnotruf-uebernahme-151226-Ledger gegen Rohseiten (15.12.2026).

Prueft jedes Ledger-Zitat verbatim gegen den gecleaneten Text der Rohseite
(gleicher Cleaner auf beiden Seiten: Tags strippen, Entities dekodieren,
U+00AD strippen, Whitespace kollabieren, casefold). Plus Absenz-Check
(§ 45b nennt keinen Hausnotruf) und JSON-Integritaet.
Exit 0 = alle Checks PASS.
"""
import html
import json
import re
import sys
from pathlib import Path

REPO = Path("/Users/mac/agentic-business/barrierefrei-leads")
EVID = REPO / "research" / "evidence" / "hausnotruf-uebernahme-151226"
LEDGER = REPO / "research" / "hausnotruf-uebernahme-151226-ledger.json"


def clean(raw: bytes) -> str:
    for enc in ("utf-8", "cp1252", "iso-8859-1"):
        try:
            t = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t).replace("\u00ad", "")
    return re.sub(r"\s+", " ", t)


def main() -> int:
    data = json.loads(LEDGER.read_text(encoding="utf-8"))
    fails = 0
    total = 0
    for src in data["sources"]:
        f = EVID / src["file"]
        if not f.exists():
            print(f"FAIL {src['file']}: Rohseite fehlt")
            fails += 1
            continue
        text = clean(f.read_bytes())
        for q in src.get("quotes", []):
            total += 1
            if q.casefold() not in text.casefold():
                print(f"FAIL [{src['id']}] {src['file']}: Zitat fehlt: {q[:90]!r}")
                fails += 1
    for a in data.get("absenzen", []):
        f = EVID / a["file"]
        text = clean(f.read_bytes())
        total += 1
        if a["needle_absent"].casefold() in text.casefold():
            print(f"FAIL {a['file']}: Absenz-Needle GEFUNDEN: {a['needle_absent']!r}")
            fails += 1
    for c in data.get("arithmetik", []):
        total += 1
        if c.get("result") != "PASS":
            print(f"FAIL arithmetik: {c.get('check')}")
            fails += 1
    print(f"\nErgebnis: {total - fails}/{total} PASS, {fails} FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
