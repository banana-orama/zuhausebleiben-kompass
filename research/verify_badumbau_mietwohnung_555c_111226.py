# -*- coding: utf-8 -*-
"""Print cleaned 555c text for needle selection."""
import html, re

raw = open("research/evidence/badumbau-mietwohnung-111226/gii-bgb-555c.html", encoding="utf-8").read()
txt = html.unescape(raw)
txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt, flags=re.S | re.I)
txt = re.sub(r"<[^>]+>", " ", txt)
txt = txt.replace("\u00ad", "")
txt = re.sub(r"\s+", " ", txt).strip()
print(txt[:1600])
