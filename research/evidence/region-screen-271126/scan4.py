#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kernsaetze aus service.berlin.de EGH + berlin.de PSP + Bremen EGH-Seiten ziehen."""
import re

BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126"


def ctx(path, pattern, width=200, limit=8):
    txt = open(path, encoding="utf-8", errors="replace").read()
    print("=" * 22, path.split("271126/")[-1])
    hits = list(re.finditer(pattern, txt, flags=re.I))
    for i, m in enumerate(hits[:limit]):
        s = max(0, m.start() - width)
        print(f"  [{i+1}/{len(hits)}]", re.sub(r"\s+", " ", txt[s:m.end() + width])[:420])
    print()


ctx(BASE + "/berlin/service-berlin-egh-324484.txt", r"Die Leistungen|Leistungen zur|beantragen|Online-Dienst|Voraussetzungen|Antrag")

ctx(BASE + "/berlin/berlin-pflegestuetzpunkte.txt", r"Pflegestützpunkt\w*|beratung|kostenlos|unabh\w+")
ctx(BASE + "/berlin/pflegestuetzpunkteberlin-start.txt", r"Träger|getragen|Kassen|Bezirk\w*|kostenlos|neutral")

ctx(BASE + "/bremen/soziales-bremen-egh-60135.txt", r"Amt für Soziale Dienste|Fachdienst Teilhabe|zuständig|Träger")
ctx(BASE + "/bremen/service-bremen-egh-11348.txt", r"formlos|Frist|3 Wochen|2 Wochen|Amt für so\w+ Dienste|Beteiligung|Träger|Einkommen")
ctx(BASE + "/bremen/bremerhaven-sozialamt-egh.txt", r"Eingliederungshilfe|Aufgabe|zuständig|Träger")
ctx(BASE + "/bremen/gesundheit-bremen-hilfreiche-links-55092.txt", r"Pflegestützpunkt\w*")
ctx(BASE + "/bremen/bremen-pflegestuetzpunkt-ueber-uns.txt", r"Träger|getragen|Land Bremen|Städte|Kassen|kostenlos|neutral")
ctx(BASE + "/berlin/senbauen-neubaufoerderung.txt", r"Wohnraumförder\w*|IBB|Investitionsbank|Modernisierung|Ansprech|Zuständig")
