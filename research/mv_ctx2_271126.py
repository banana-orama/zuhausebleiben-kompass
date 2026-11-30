#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klaerung 2: exakte 2.2-Zeile, PSP-Vollsatz, min-psp-19-Needle (27.11.)."""
import re
from pathlib import Path

EV = Path("research/evidence/region-mv-271126-parent")
SOFT = "\u00ad"
SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2007": " ", "\u2008": " "}


def norm(text):
    t = text.replace(SOFT, "")
    for k, v in SPACES.items():
        t = t.replace(k, v)
    t = re.sub(r"(\S)-[ \t]*\n[ \t]*(\S)",
               lambda m: m.group(1) + ("-" + m.group(2) if m.group(2)[:1].isupper() else m.group(2)), t)
    t = t.replace("\n", " ")
    return re.sub(r"\s+", " ", t).strip()


def ctx(path, needle, width=340, limit=4):
    t = norm(path.read_text(encoding="utf-8", errors="replace"))
    hits = list(re.finditer(re.escape(needle), t, flags=re.IGNORECASE))
    for m in hits[:limit]:
        s = max(0, m.start() - width // 2)
        print("   ...", t[s:m.start() + width], "...")
    return len(hits)


rl = EV / "lfi-rl.txt"
psp = EV / "psp.html"
minpsp = EV / "min-psp.html"

print("== RL: alle Vorkommen 'Nachrüstung von Personenaufzügen'")
print(ctx(rl, "Nachrüstung von Personenaufzügen"))
print("== RL: 2.2-Überschrift/Anpassungsmaßnahmen-Kontext")
print(ctx(rl, "Barrieren reduzierende Wohneigentum"))
print("== PSP-Site: voller Satz (Kontext um 'trägerunabhängige')")
print(ctx(psp, "trägerunabhängige Beratung", width=500))
print("== min-psp: direkter Raw-Grep '19'")
raw = minpsp.read_text(encoding="utf-8", errors="replace")
print("  raw len:", len(raw), "| '19' Treffer:", len(re.findall(r"19\s*Pflegestützpunkte", raw, re.I)))
for m in list(re.finditer(r"19", raw))[:6]:
    print("   raw ctx:", raw[max(0, m.start()-80):m.start()+120].replace("\n", " ")[:200])
print("== min-psp norm 'Pflegestützpunkte' Kontexte:")
print(ctx(minpsp, "Pflegestützpunkte", width=300, limit=3))
