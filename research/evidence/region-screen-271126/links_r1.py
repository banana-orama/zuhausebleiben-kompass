#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Links aus BAB/IBB HTML-Dateien ziehen (program relevance)."""
import re

for f in [
    "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/bremen/bab-wohnraumfoerderung.html",
    "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126/berlin/ibb-foerderungen-23829.html",
]:
    raw = open(f, encoding="utf-8", errors="replace").read()
    print("=" * 30, f.split("/")[-1])
    links = re.findall(r'href="([^"]+)"[^>]*>([^<]{2,80})<', raw)
    seen = set()
    for url, label in links:
        if url in seen:
            continue
        seen.add(url)
        low = (url + " " + label).lower()
        if any(k in low for k in ["rund-ums", "haus", "modernisierung", "neubau", "weg", "wohnen", "foerder", "barrier", "159", "programme", "privat"]):
            print(f"  {url}  || {label.strip()[:70]}")
