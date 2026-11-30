#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klaerung 5: Demenz-Satz im Landesplan + 'installieren' bei KfW-159 (27.11.)."""
import re
from pathlib import Path

EV = Path("research/evidence/region-mv-271126-parent")
SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2007": " ", "\u2008": " "}


def norm(text):
    t = text.replace("\u00ad", "")
    for k, v in SPACES.items():
        t = t.replace(k, v)
    t = re.sub(r"(\S)-[ \t]*\n[ \t]*(\S)",
               lambda m: m.group(1) + ("-" + m.group(2) if m.group(2)[:1].isupper() else m.group(2)), t)
    t = t.replace("\n", " ")
    return re.sub(r"\s+", " ", t).strip()


lp = norm("\n".join((EV / f"landesplan{s}.txt").read_text(encoding="utf-8", errors="replace")
                    for s in ("", ".layout")))
print("== landesplan 'Demenz im Erwerbsalter':", len(re.findall(r"Demenz im Erwerbsalter", lp)))
for m in list(re.finditer(r"Demenz im Erwerbsalter", lp))[:2]:
    print("   ctx:", lp[max(0, m.start()-200):m.start()+280])

k = norm((EV / "kfw-159.html").read_text(encoding="utf-8", errors="replace"))
print("== kfw-159 'Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte':",
      len(re.findall(r"Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte", k)))
for m in list(re.finditer(r"Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte", k))[:3]:
    print("   ctx:", k[max(0, m.start()-120):m.start()+200])
print("== kfw-159 'installieren' Kontexte:")
for m in list(re.finditer(r"installieren", k))[:5]:
    print("   ctx:", k[max(0, m.start()-160):m.start()+80])
