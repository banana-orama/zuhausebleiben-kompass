#!/usr/bin/env python3
"""Findet Download-URLs (uuid-basiert) im L-Bank-HTML — Region BW Runde 2."""
import re, pathlib

raw = pathlib.Path("research/evidence/region-bw-251126/lbank-barrierefreiheit.html").read_text(errors="replace")
ids = {}
for m in re.finditer(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', raw):
    s, e = max(0, m.start() - 200), min(len(raw), m.end() + 200)
    ctx = re.sub(r"\s+", " ", raw[s:e])
    ids.setdefault(m.group(0), ctx)
for uid, ctx in ids.items():
    print(uid, "->", ctx)
    print("====")
