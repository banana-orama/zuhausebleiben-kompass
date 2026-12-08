#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Maschineller Verbatim-Check fuer Region-Screen 081226 (Saarland).

Prueft JEDES Zitat aus research/region-screen-081226-saarland-ledger.json
verbatim gegen die gespeicherte Evidenz in
research/evidence/region-screen-081226/saarland/.

Normalisierung (dokumentiert, deterministisch):
1. unicodedata.normalize("NFC", text)  — OCR (tesseract) liefert zerlegte
   Umlaute (NFD); ohne NFC faehrt 'Aufzügen' nicht auf 'aufzug'.
2. Soft-Hyphen (U+00AD) strippen.
3. Geschuetzte Leerzeichen (U+00A0, U+202F, U+2009, U+2007, U+2008) -> Leerzeichen.
4. De-Hyphenation am Zeilenumbruch: "Wort-\\nrest" -> "Wortrest", AUSSER wenn das
   erste Zeichen des Nachlaufs ein Grossbuchstabe ist.
5. Alle Whitespace-Laeufe (inkl. Formfeed an PDF-Seitenumbruechen) -> je ein Leerzeichen.
6. Case-sensitive Substring-Pruefung des normalisierten Zitats im normalisierten
   Evidenztext.

Exit-Code 0 <=> alle Zitate PASS.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

RESEARCH = Path(__file__).resolve().parent
ROOT = RESEARCH.parent
EV = ROOT / "research" / "evidence" / "region-screen-081226" / "saarland"

SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2007": " ", "\u2008": " "}


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\u00ad", "")
    for k, v in SPACES.items():
        text = text.replace(k, v)

    def dehyph(m: "re.Match") -> str:
        left, right = m.group(1), m.group(2)
        if right and right[0].isupper():
            return left + "-" + right
        return left + right

    text = re.sub(r"(\w)-\n(\w)", dehyph, text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def main() -> int:
    ledger = json.loads((RESEARCH / "region-screen-081226-saarland-ledger.json").read_text(encoding="utf-8"))
    total = passed = failed = 0
    for src in ledger["sources"]:
        ev_file = EV / src["evidence"]
        raw = ev_file.read_text(encoding="utf-8", errors="replace")
        norm_ev = normalize(raw)
        for q in src.get("quotes", []):
            total += 1
            nq = normalize(q)
            if nq in norm_ev:
                passed += 1
            else:
                failed += 1
                print(f"FAIL [{src['id']}] {src['evidence']}: {q[:110]!r}")
        # Treppenlift-Needles: erwartete case-insensitive Counts (NFC-normalisiert)
        needles = src.get("needles", {})  # {keyword: erwarteter Count}
        norm_ev_low = unicodedata.normalize("NFC", raw).replace("\u00ad", "").lower()
        for kw, expected in needles.items():
            total += 1
            n_kw = unicodedata.normalize("NFC", kw).lower()
            n = norm_ev_low.count(n_kw)
            if n == expected:
                passed += 1
            else:
                failed += 1
                print(f"NEEDLE-FAIL [{src['id']}] {src['evidence']}: '{kw}' = {n}, erwartet {expected}")
    print(f"SOURCES: {len(ledger['sources'])} | QUOTES: {total} | PASS: {passed} | FAIL: {failed}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
