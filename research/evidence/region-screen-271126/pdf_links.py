#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Alle PDF-Links aus Bremen/Berlin HTMLs listen + Vorvertragliche-Info-Link finden."""
import re
import glob

for path in sorted(glob.glob("/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/*/*.html")):
    raw = open(path, encoding="utf-8", errors="replace").read()
    hits = re.findall(r'href="([^"]+\.pdf[^"]*)"', raw, flags=re.I)
    hits = sorted(set(hits))
    if hits:
        print("=" * 20, path.split("/")[-1])
        for h in hits:
            print(" ", h)
# Vorvertragliche Informationen: volle URL im IBB KfW-159 HTML finden
raw = open("/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/berlin/ibb-kfw-altersgerecht-umbauen.html", encoding="utf-8", errors="replace").read()
idx = raw.find("Vorvertragliche")
print("=" * 20, "Vorvertragliche-Kontext (2000 Zeichen um Fundstelle):")
print(raw[max(0, idx - 800):idx + 1200])
