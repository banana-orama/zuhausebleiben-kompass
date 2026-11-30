#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Needle-Scan über alle Extrakte: Treppenlift, Barrieren-Kontexte, Status-Sätze."""
import glob
import re

BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126"
for path in sorted(glob.glob(BASE + "/*/*.txt")):
    txt = open(path, encoding="utf-8", errors="replace").read()
    tl = len(re.findall(r"treppenlift", txt, flags=re.I))
    if tl or path.endswith(("rl-modernisierung-wrp2026.txt", "ibb-kfw-altersgerecht-vvi.txt", "ibb-altersgerecht-wohnen-vvi.txt", "ibb-wohnraum-modernisieren-vvi.txt", "senbauen-root.txt")):
        print("=" * 25, path.split("271126/")[-1], f"| Treppenlift: {tl}")
        for m in re.finditer(r"treppenlift\w*", txt, flags=re.I):
            s = max(0, m.start() - 150)
            ctx = re.sub(r"\s+", " ", txt[s:m.end() + 200])
            print("   …", ctx, "…")
