#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klaerung 4: Formularname auf LFI-Seite? + Merkblatt-Treppenlift-Absenz (27.11.)."""
import re
from pathlib import Path

EV = Path("research/evidence/region-mv-271126-parent")
SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2007": " ", "\u2008": " "}


def norm(text):
    t = text.replace("\u00ad", "")
    for k, v in SPACES.items():
        t = t.replace(k, v)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    t = t.replace("\n", " ")
    return re.sub(r"\s+", " ", t).strip()


lfi = norm((EV / "lfi-page.html").read_text(encoding="utf-8", errors="replace"))
mb_raw = (EV / "lfi-merkblatt.txt").read_text(encoding="utf-8", errors="replace")
mb = norm(mb_raw)

print("== Formularname auf lfi-page:", len(re.findall(r"Erklärung Eigentümer", lfi, re.I)))
for m in list(re.finditer(r"Erklärung", lfi, re.I))[:5]:
    print("   ctx:", lfi[max(0, m.start()-100):m.start()+180])
print("== 'Formular' auf lfi-page:", len(re.findall(r"Formular", lfi, re.I)))
for m in list(re.finditer(r"Formular", lfi, re.I))[:6]:
    print("   ctx:", lfi[max(0, m.start()-120):m.start()+160])
print("== merkblatt Treppenlift-Treffer:", len(re.findall(r"Treppenlift", mb, re.I)))
print("== merkblatt 'Mieter' ctx:")
for m in list(re.finditer(r"Mieter", mb, re.I))[:4]:
    print("   ctx:", mb[max(0, m.start()-100):m.start()+160])
