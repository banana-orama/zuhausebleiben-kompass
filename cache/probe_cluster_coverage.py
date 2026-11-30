#!/usr/bin/env python3
"""Liste H2-Struktur (sections) der Hausnotruf-/Hilfsmittel-Artikel zur Cluster-Abgrenzung."""
import json

SLUGS = [
    "hausnotruf-kosten-anbieter-vergleich",
    "hausnotruf-sturzerkennung-oder-knopf",
    "hausnotruf-mobil-gps-unterwegs",
    "hilfsmittel-pflegekasse-uebernahme",
]
for slug in SLUGS:
    d = json.load(open(f"content-ready/{slug}.json"))
    print(f"=== {slug} ===")
    for s in d.get("sections", []):
        print(" -", s.get("heading"))
    faq = d.get("faq", [])
    if faq:
        print("FAQ:", len(faq), "Einträge")
    print()
