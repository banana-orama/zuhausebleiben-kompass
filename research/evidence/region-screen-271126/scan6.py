#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exakte Zitat-Basis: gezielte Satz-Harvests fuer das Ledger."""
import re

BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126"


def show(path, pattern, width=260, limit=6):
    txt = open(path, encoding="utf-8", errors="replace").read()
    print("=" * 18, path.split("271126/")[-1])
    hits = list(re.finditer(pattern, txt, flags=re.I))
    if not hits:
        print("   KEIN TREFFER")
    for i, m in enumerate(hits[:limit]):
        s = max(0, m.start() - 60)
        print(f"  [{i+1}/{len(hits)}]", re.sub(r"\s+", " ", txt[s:m.end() + width])[:430])
    print()


B = BASE
show(B + "/berlin/ibb-altersgerecht-wohnen.txt", r"IBB Altersgerecht Wohnen|Wer wird gefördert|Vermieter:innen|Zinssubvention|bis zu 50\.000")
show(B + "/berlin/ibb-wohnraum-modernisieren.txt", r"Treppenliften|selbstnutzende|50\.000 EUR|Vorhabensbeginn|Antrag")
show(B + "/berlin/service-berlin-egh-324484.txt", r"Amt für Soziales in Ihrem Wohnbezirk|Zuständigkeit")
show(B + "/berlin/senbauen-neubaufoerderung.txt", r"barrierefreien Wohnungen|WFB 2026|Zuschlag", width=300)
show(B + "/bremen/bab-konditionentableau-ruh-261109.txt", r"159")
show(B + "/bremen/bab-modernisierung-mietwohnungen.txt", r"barrierearme Modernisierung|Mietwohnungen mit mehr als zwei", width=300)
show(B + "/bremen/bau-bremen-wohnraumfoerderung.txt", r"2027 möglich|WRP 2026 enthält")
show(B + "/bremen/bau-bremen-rl-modernisierung-wrp2026.txt", r"Einkommensgrenzen des § 9", width=300)
show(B + "/bremen/bab-rund-ums-haus.txt", r"längeren Bearbeitungszeiten", width=320)
show(B + "/bremen/SEKUNDAER-regional-treppenlift-bab-bremen.txt", r"BAB|Konditionen|Zuschuss|Förderlotse", width=200, limit=5)
