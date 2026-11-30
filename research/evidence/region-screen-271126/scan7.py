#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Letzte Verbatim-Konfirmationen vor dem Ledger."""
import re

BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126"

txt = open(BASE + "/bremen/bremerhaven-sozialamt-egh.txt", encoding="utf-8", errors="replace").read()
m = re.search(r"Aufgabe der Eingliederungshilfe ist es", txt)
print("[bremerhaven]", re.sub(r"\s+", " ", txt[m.start():m.start() + 420]))

txt = open(BASE + "/bremen/bab-modernisierung-mietwohnungen.txt", encoding="utf-8", errors="replace").read()
for pat in ["Gefördert wird", "Modernisierung von Mietwohnungen", "zinsgünstige"]:
    m = re.search(pat, txt)
    if m:
        print("[bab-mod]", re.sub(r"\s+", " ", txt[max(0, m.start() - 60):m.start() + 380]))
        break

txt = open(BASE + "/berlin/SEKUNDAER-pflegede-foerderprogramme.txt", encoding="utf-8", errors="replace").read()
m = re.search(r"Berlin", txt)
print("[pflegede-berlin]", re.sub(r"\s+", " ", txt[max(0, m.start() - 200):m.start() + 200]))

txt = open(BASE + "/shared/bgb-554.iso.txt", encoding="utf-8", errors="replace").read()
m = re.search(r"\(1\) Der Mieter", txt)
print("[bgb554]", re.sub(r"\s+", " ", txt[m.start():m.start() + 480]))
