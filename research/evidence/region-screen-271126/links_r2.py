#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dokumentenlinks (PDF/Merkblatt/Konditionen) aus BAB+IBB Produktseiten ziehen."""
import re

targets = [
    ("BAB Rund ums Haus",
     "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/bremen/bab-rund-ums-haus.html"),
    ("BAB WEG",
     "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/bremen/bab-weg-finanzierungen.html"),
    ("BAB Mieter-Modernisierung",
     "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/bremen/bab-modernisierung-mietwohnungen.html"),
    ("IBB KfW-Altersgerecht",
     "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/berlin/ibb-kfw-altersgerecht-umbauen.html"),
    ("IBB Altersgerecht Wohnen",
     "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/berlin/ibb-altersgerecht-wohnen.html"),
    ("IBB Wohnraum Modernisieren",
     "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/berlin/ibb-wohnraum-modernisieren.html"),
]
for label, path in targets:
    raw = open(path, encoding="utf-8", errors="replace").read()
    print("=" * 20, label)
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.{0,120}?)</a>', raw, flags=re.S):
        url, inner = m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip()
        if any(k in url.lower() for k in [".pdf", "merkblatt", "kondition", "richtlinie", "dokument", "antrag", "vordruck", "info"]):
            print(f"  {url}  || {inner[:80]}")
