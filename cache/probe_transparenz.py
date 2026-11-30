#!/usr/bin/env python3
"""Transparenz-Sektion + Malteser-CTA-Wortlaut der Vergleichsseite ausgeben (Vorlage)."""
import json

d = json.load(open("content-ready/hausnotruf-kosten-anbieter-vergleich.json"))
for s in d["sections"]:
    if "Transparenz" in s["heading"]:
        print(json.dumps(s, ensure_ascii=False, indent=1))
print("\n=== FAQ letzte 2 ===")
for f in d["faqs"][-2:]:
    print(json.dumps(f, ensure_ascii=False)[:400])
print("\n=== sources ===")
for s in d["sources"]:
    print(json.dumps(s, ensure_ascii=False))
