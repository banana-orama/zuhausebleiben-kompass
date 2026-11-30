#!/usr/bin/env python3
"""Pre-Check für hausnotruf-kuendigen.json: JSON valide, [n]-Zitate <= Quellenzahl,
alle Quellen zitiert, SVG-Datei existiert, Slug-Kollision geprüft."""
import json
import pathlib
import re

ROOT = pathlib.Path(".")
a = json.loads((ROOT / "content-ready/hausnotruf-kuendigen.json").read_text(encoding="utf-8"))
n_src = len(a["sources"])
def all_strings(o):
    if isinstance(o, str):
        return [o]
    if isinstance(o, list):
        return [s for x in o for s in all_strings(x)]
    if isinstance(o, dict):
        return [s for x in o.values() for s in all_strings(x)]
    return []


blob = a["intro"] + " " + " ".join(all_strings(a["sections"]) + all_strings(a["faqs"]))
used = sorted(set(int(n) for n in re.findall(r"\[(\d+)\]", blob)))
assert used == list(range(1, n_src + 1)), f"Zitat-Indices {used} != 1..{n_src}"
svg = ROOT / a["image"]["src"]
assert svg.exists(), f"SVG fehlt: {svg}"
slugs = [json.loads(p.read_text(encoding="utf-8"))["slug"]
         for p in (ROOT / "content-ready").glob("*.json")]
assert slugs.count("hausnotruf-kuendigen") == 1, "Slug-Kollision/Duplikat"
assert a["status"] == "editorial-reviewed-preview"
# Kernzahlen-Schreibweise für Gate-Needles (prose):
for needle in ["14 Tage", "27 Euro", "zwei Jahre", "einem Monat", "zwölf Monate und 14 Tage"]:
    assert needle in blob, f"Needle fehlt in Prose: {needle}"
print(f"PRECHECK PASS: {n_src} Quellen, Zitate {used}, SVG ok ({svg.stat().st_size} bytes), {len(slugs)} Artikel gesamt")
