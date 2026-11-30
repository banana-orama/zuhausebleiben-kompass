#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gezielter Scan: barriere-Nadeln in Bremen-RL, Zinssubvention/Konditionen in IBB-VVIs,
   Dokumenten-Links in BAB-HTMLs, Senat-Bauen-Gliederung."""
import re

BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126"


def ctx(path, pattern, width=160, limit=12):
    txt = open(path, encoding="utf-8", errors="replace").read()
    print("=" * 25, path.split("271126/")[-1])
    n = 0
    for m in re.finditer(pattern, txt, flags=re.I):
        n += 1
        if n > limit:
            break
        s = max(0, m.start() - width)
        print(f"  [{n}]", re.sub(r"\s+", " ", txt[s:m.end() + width])[:340])
    print(f"  total: {len(re.findall(pattern, txt, flags=re.I))}")


# 1) Bremen WRP-RL: Barrieren / Beguenstigte (Personenkreis 6) / Vorhabensbeginn
ctx(BASE + "/bremen/bau-bremen-rl-modernisierung-wrp2026.txt", r"barrier\w+")
ctx(BASE + "/bremen/bau-bremen-rl-modernisierung-wrp2026.txt", r"Vorhabensbeginn|Baubeginn")
ctx(BASE + "/bremen/bau-bremen-rl-modernisierung-wrp2026.txt", r"Begünstigte\w* sind|Personenkreis")

# 2) IBB VVI: Zinssubvention / auf einen Blick
ctx(BASE + "/berlin/ibb-altersgerecht-wohnen-vvi.txt", r"Zinssubvention|0,6|0,2")
ctx(BASE + "/berlin/ibb-wohnraum-modernisieren-vvi.txt", r"Zinssubvention|Altersgerecht Wohnen|Kombination")

# 3) BAB rund-ums-haus html: alle hrefs mit pdf/dokument
raw = open(BASE + "/bremen/bab-rund-ums-haus.html", encoding="utf-8", errors="replace").read()
print("=" * 25, "bab-rund-ums-haus.html hrefs (alle, geduppt)")
seen = set()
for m in re.finditer(r'href="([^"]+)"(?:[^>]*title="([^"]*)")?', raw):
    u, t = m.group(1), (m.group(2) or "")
    key = (u, t)
    if key in seen:
        continue
    seen.add(key)
    if not any(k in u for k in ["#", "javascript"]):
        low = (u + t).lower()
        if any(k in low for k in [".pdf", "dokument", "kondition", "merkblatt", "antrag", "formular", "beratungsvoranfrage"]):
            print("   ", u, "|", t[:60])

# 4) Berlin Senat Bauen Root: Wohnraumfoerderung/Modernisierung-Einstiege
ctx(BASE + "/berlin/senbauen-root.txt", r"Modernisierung|Wohnraumförderung|Barriere\w+", limit=15)
