#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exakte Wortlaut-Kontexte aus der frischen MV-Parent-Evidenz (27.11.)."""
import re
from pathlib import Path

EV = Path("research/evidence/region-mv-271126-parent")
SOFT = "\u00ad"
SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " "}


def norm(text):
    t = text.replace(SOFT, "")
    for k, v in SPACES.items():
        t = t.replace(k, v)
    t = re.sub(r"(\S)-[ \t]*\n[ \t]*(\S)", lambda m: m.group(1) + m.group(2), t)
    t = t.replace("\n", " ")
    return re.sub(r"\s+", " ", t).strip()


def ctx(path, needle, width=260, limit=3):
    t = norm(path.read_text(encoding="utf-8", errors="replace"))
    out = []
    for m in list(re.finditer(re.escape(needle), t))[:limit]:
        s = max(0, m.start() - width // 2)
        out.append(t[s:m.start() + width])
    return out


rl = EV / "lfi-rl.txt"
lfi = EV / "lfi-page.html"
psp = EV / "psp.html"
minpsp = EV / "min-psp.html"

for name, path, needle in [
    ("RL 198 000", rl, "198 000"),
    ("RL 33 000", rl, "33 000"),
    ("RL 2.1 sentence", rl, "barrierefreien Personenaufzügen"),
    ("RL 2.2 bad", rl, "Barrieren reduzierender Umbau"),
    ("RL fee", rl, "Bearbeitungsentgelt von 1,5 Prozent"),
    ("LFI table row", lfi, "30 % von max. 15.000"),
    ("PSP site trägerunabh", psp, "trägerunabhängig"),
    ("MinPSP 19", minpsp, "19 Pflegestützpunkte"),
]:
    for i, c in enumerate(ctx(path, needle)):
        print(f"== {name} [{i}]")
        print("   ", c)
    if not ctx(path, needle):
        print(f"== {name}: NICHT GEFUNDEN in {path.name}")
