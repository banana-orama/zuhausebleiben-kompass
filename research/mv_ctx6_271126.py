#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klaerung 6: echte KfW-H1-Titel (Entities-dekodiert, U+00AD-Strip)."""
import html as html_mod
import re
from pathlib import Path

EV = Path("research/evidence/region-mv-271126-parent")
SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2007": " ", "\u2008": " "}


def norm(text):
    t = text.replace("\u00ad", "")
    for k, v in SPACES.items():
        t = t.replace(k, v)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    t = html_mod.unescape(t)
    t = t.replace("\n", " ")
    return re.sub(r"\s+", " ", t).strip()


for name in ("kfw-455", "kfw-159"):
    t = norm((EV / (name + ".html")).read_text(encoding="utf-8", errors="replace"))
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", (EV / (name + ".html")).read_text(encoding="utf-8", errors="replace"), re.S)
    print(f"== {name} raw-h1:", html_mod.unescape(re.sub(r"<[^>]+>", " ", h1.group(1))).strip() if h1 else "n/a")
    for needle in ("Altersgerecht Umbauen", "Barrierereduzierung"):
        cnt = len(re.findall(re.escape(needle), t))
        first = t.find(needle)
        print(f"   '{needle}' x{cnt}  ctx: {t[max(0, first-60):first+90] if first >= 0 else '-'}")
