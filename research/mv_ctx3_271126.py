#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klaerung 3: PM-Millionen-Kontexte (27.11., Presseportal-Live-Evidenz)."""
import re
from pathlib import Path

EV = Path("research/evidence/region-mv-271126-parent")
SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " "}


def norm(text):
    t = text
    for k, v in SPACES.items():
        t = t.replace(k, v)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    t = t.replace("\n", " ")
    return re.sub(r"\s+", " ", t).strip()


for name in ("pm-aufstocking", "pm-aufstockung", "pm-183"):
    p = EV / (name + ".html")
    if not p.exists():
        continue
    t = norm(p.read_text(encoding="utf-8", errors="replace"))
    print(f"== {name} (norm len {len(t)})")
    for m in list(re.finditer(r"Millionen", t))[:8]:
        s = max(0, m.start() - 160)
        print("   ...", t[s:m.start() + 160], "...")
