#!/usr/bin/env python3
"""Quellen-URLs der Hausnotruf-Artikel auslesen (Wiederverwendung für Kündigungs-Artikel)."""
import json

for slug in ["hausnotruf-kosten-anbieter-vergleich", "hausnotruf-sturzerkennung-oder-knopf",
             "hausnotruf-mobil-gps-unterwegs", "hilfsmittel-pflegekasse-uebernahme"]:
    d = json.load(open(f"content-ready/{slug}.json"))
    print(f"=== {slug} ===")
    for s in d.get("sources", []):
        print(f"  [{s.get('title','')}] {s.get('url')} (checked {s.get('checked_at')})")
    print()
