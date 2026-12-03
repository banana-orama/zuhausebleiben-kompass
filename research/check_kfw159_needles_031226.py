#!/usr/bin/env python3
"""KfW-159-Needles auf der geretteten Produktseite (/tmp/kfw159.html, 03.12.2026) prüfen."""
import re, html as h, sys

raw = open("/tmp/kfw159.html", encoding="utf-8", errors="replace").read()
txt = re.sub(r"<[^>]+>", " ", raw)
txt = h.unescape(txt).replace("\u00ad", "").replace("\u202f", " ").replace("\xa0", " ")
txt = re.sub(r"\s+", " ", txt)

needles = [
    "bis zu 50.000 Euro je Wohneinheit",
    "Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte installieren",
    "Ausnahme: Wird eine Maßnahme",
    "vor dem Abschluss von Lieferungs- oder Leistungsverträgen",
]
fails = 0
for n in needles:
    c = txt.count(n)
    print(("PASS" if c else "FAIL"), n, "->", c)
    fails += 0 if c else 1
sys.exit(1 if fails else 0)
