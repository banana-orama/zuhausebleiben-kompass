#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verbatim-Sammel: PSP-Berlin-Traeger, EGH-Fristen/-Formlosigkeit, bau.bremen.de WRP-Quotes."""
import re

BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126"


def show(path, pattern, width=350, limit=6):
    txt = open(path, encoding="utf-8", errors="replace").read()
    print("=" * 22, path.split("271126/")[-1])
    hits = list(re.finditer(pattern, txt, flags=re.I))
    for i, m in enumerate(hits[:limit]):
        s = max(0, m.start())
        print(f"  [{i+1}/{len(hits)}]", re.sub(r"\s+", " ", txt[s:m.end() + width])[:500])
    print()


# Berlin PSP Traeger-Satz
show(BASE + "/berlin/berlin-pflegestuetzpunkte.txt", r"Träger der Pflegestützpunkte")
# Berlin EGH: Formlosigkeit/Fristen/Online
show(BASE + "/berlin/service-berlin-egh-324484.txt", r"formlos|frist|schriftlich|online erledigen|Beantrag\w* \w+ Leistungen")
# Bremen service EGH: Formlosigkeit + Gutachtenfristen + Aktualisiert
show(BASE + "/bremen/service-bremen-egh-11348.txt", r"formlos|innerhalb von 2 Wochen|innerhalb von 3 Wochen|Aktualisiert am|Zuständig für alle anderen")
# bau.bremen.de: WRP/BAB-Bestätigung/Eigenes Zitat
show(BASE + "/bremen/bau-bremen-wohnraumfoerderung.txt", r"Wohnraumförderungsprogramm|BAB|Bestätigung|2026", width=280)
# Berlin Neubaufoerderung: barrierefreie Wohnungen Mehrkosten-Satz
show(BASE + "/berlin/senbauen-neubaufoerderung.txt", r"barrierefrei\w*")
# IBB Foerderungen root (SPA-rendered? nur curl-Shell) - skip; BAB Foerderlotse Kurzquote
show(BASE + "/bremen/bab-foerderlotse.txt", r"FÖRDERLOTSE|kostenfreie|Netzwerk", width=220, limit=3)
# BAB Modernisierung Mieter-Quote
show(BASE + "/bremen/bab-modernisierung-mietwohnungen.txt", r"barrierearm\w*|Mietwohnungen mit mehr als zwei", width=260, limit=4)
