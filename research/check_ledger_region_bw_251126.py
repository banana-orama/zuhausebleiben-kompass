#!/usr/bin/env python3
"""Ledger-Check: JSON parsen + alle quotes aus research/region-bw-251126-ledger.json
als Substring (normalisiert) in der referenzierten Evidenz-Datei prüfen."""
import json, pathlib, re, sys

BASE = pathlib.Path("research/evidence/region-bw-251126")
LEDGER = pathlib.Path("research/region-bw-251126-ledger.json")

def norm(s: str) -> str:
    s = s.replace("\\", '"')  # \" -> " (Ledger-Escapes)
    s = re.sub(r"[\u0000-\u001f\u007f]", " ", s)
    s = (s.replace("\u00ad", "").replace("\u200b", "").replace("\u2060", "")
           .replace("\u202f", " ").replace("\u00a0", " "))
    return re.sub(r"\s+", " ", s).strip()

def main() -> int:
    data = json.loads(LEDGER.read_text(encoding="utf-8"))
    fails = total = 0
    for src in data["sources"]:
        ev = BASE / src["evidence"]
        if not ev.exists():
            print(f"FEHLT EVIDENZ: {src['evidence']}")
            fails += 1
            continue
        hay = norm(ev.read_text(encoding="utf-8", errors="replace"))
        for q in src.get("quotes", []):
            total += 1
            qn = norm(q)
            if qn not in hay:
                fails += 1
                print(f"FAIL [{src['evidence']}] {qn[:100]}")
        for n in src.get("needles", []):
            total += 1
            nn = norm(n)
            present = nn in hay
            expected_absent = "Absenz" in src.get("needles_note", "")
            if expected_absent:
                if present:
                    fails += 1
                    print(f"FAIL-ABSENZ [{src['evidence']}] {nn} SOLLTE FEHLEN")
                else:
                    print(f"PASS-ABSENZ [{src['evidence']}] {nn} fehlt korrekt")
            elif not present:
                fails += 1
                print(f"FAIL-NEEDLE [{src['evidence']}] {nn}")
    print(f"\n=== Ledger: {total} Strings geprüft, {fails} FAILS, Quellen: {len(data['sources'])}, sources_checked-Feld: {data['sources_checked']} ===")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
