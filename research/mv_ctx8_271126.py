#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klaerung 8: exakte Reproduktion der Verify-Checks (FILES wie verify_quotes)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, "research")
import html as html_mod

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


def html_text(path):
    t = path.read_text(encoding="utf-8", errors="replace")
    t = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", t)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    return html_mod.unescape(t)


rl = norm("\n".join((EV / f"lfi-rl{s}.txt").read_text(encoding="utf-8", errors="replace") for s in ("", ".layout", ".raw")))
psp = norm(html_text(EV / "psp.html"))
pm = norm(html_text(EV / "pm-aufstockung.html"))

q1 = norm("die Summe aus Landeszuschuss und Zuschuss der Pflegeversicherung die zuwendungsfähigen Ausgaben nicht übersteigen")
print("A) short-kumul in rl:", q1 in rl)
i = rl.find(q1[:30])
print("   rl@:", rl[max(0, i-40):i+len(q1)+60] if i >= 0 else "n/a")

q2 = norm("Mit 19 Pflegestützpunkten in Mecklenburg-Vorpommern bieten die Kranken- und Pflegekassen gemeinsam mit den Landkreisen und kreisfreien Städten allen Ratsuchenden eine kostenfreie und trägerunabhängige Beratung, wenn es um Fragen rund um das Thema Pflege geht.")
print("B) psp full:", q2 in psp)
j = psp.find("Mit 19 Pflegest")
print("   psp@:", psp[j:j+len(q2)+10] if j >= 0 else "n/a")

q3 = norm("Ende Juli fast vollständig belegt")
print("C) 'Ende Juli fast' in pm:", q3 in pm)
k = pm.find("Ende Juli")
print("   pm@:", pm[k-40:k+80] if k >= 0 else "n/a")
