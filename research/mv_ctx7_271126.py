#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klaerung 7: Debug der 4 Quote-Rest-Fails im normierten Text."""
import re
from pathlib import Path

EV = Path("research/evidence/region-mv-271126-parent")
SOFT = "\u00ad"
SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2007": " ", "\u2008": " "}


def dehyph(m):
    pre, post = m.group(1), m.group(2)
    return pre + "-" + post if post[:1].isupper() else pre + post


def norm(text):
    t = text.replace(SOFT, "")
    for k, v in SPACES.items():
        t = t.replace(k, v)
    t = re.sub(r"(\S)-[ \t]*\n[ \t]*(\S)", dehyph, t)
    t = t.replace("\r", "\n").replace("\n", " ")
    return re.sub(r"\s+", " ", t).strip()


rl = norm("\n".join((EV / f"lfi-rl{s}.txt").read_text(encoding="utf-8", errors="replace") for s in ("", ".layout", ".raw")))
lp = norm("\n".join((EV / f"landesplan{s}.txt").read_text(encoding="utf-8", errors="replace") for s in ("", ".layout")))
psp_raw = (EV / "psp.html").read_text(encoding="utf-8", errors="replace")
psp_raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", psp_raw)
psp = norm(re.sub(r"(?s)<[^>]+>", " ", psp_raw))
pm = norm((EV / "pm-aufstockung.html").read_text(encoding="utf-8", errors="replace"))


def show(label, hay, needle):
    idx = hay.find(needle[:40])
    print(f"== {label}: prefix@{idx}")
    if idx >= 0:
        print("   ", hay[max(0, idx-60):idx+len(needle)+120])


show("RL 'die Summe'", rl, "die Summe aus Landeszuschuss")
show("RL kumul alt", rl, "Summe aus Landeszuschuss")
show("LP Demenz", lp, "Auch Menschen mit Demenz")
show("PSP Mit 19", psp, "Mit 19 Pflegestützpunkten")
show("PM Ende Juli", pm, "Ende Juli")
# entity-raw check im PSP-Rohtext vor Strip
print("== psp raw 'Pflegestütz' Varianten:", len(re.findall(r"Pflegest(?:&uuml;|\u00fc)tzpunkten", psp_raw)))
m = re.search(r"Mit 19 Pflegest(?:&uuml;|\u00fc)tzpunkten[^<]*", psp_raw)
print("   raw:", m.group(0)[:200] if m else "n/a")
