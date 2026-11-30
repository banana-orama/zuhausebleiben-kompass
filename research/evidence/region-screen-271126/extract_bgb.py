#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""§ 554 BGB: ISO-8859-1 dekodieren + Entities, dann Text-Extrakt (Korrektur der Runde-8-Extrakts)."""
import html
import re

BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126"
raw_bytes = open(BASE + "/shared/bgb-554.html", "rb").read()
raw = raw_bytes.decode("iso-8859-1")
txt = re.sub(r"<script.*?</script>", "", raw, flags=re.S | re.I)
txt = re.sub(r"<style.*?</style>", "", txt, flags=re.S | re.I)
txt = re.sub(r"</(p|div|h1|h2|h3|li|tr)>", "\n", txt, flags=re.I)
txt = re.sub(r"<[^>]+>", " ", txt)
txt = html.unescape(txt)
txt = txt.replace("\u00a0", " ").replace("\u202f", " ")
txt = "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in txt.splitlines())
txt = re.sub(r"\n{3,}", "\n\n", txt)
open(BASE + "/shared/bgb-554.iso.txt", "w", encoding="utf-8").write(txt)
print(txt[:1400])
