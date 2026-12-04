#!/usr/bin/env python3
"""Inspect Vergleichsseite section 6 + FAQ wording + check 'Kostenuebernahme' presence (04.12)."""
import json, re, glob

P = "content-ready/hausnotruf-kosten-anbieter-vergleich.json"
d = json.load(open(P))

s6 = d["sections"][6]
print("=== SECTION [6] RAW ===")
print(json.dumps(s6, ensure_ascii=False, indent=1))

print("=== 'uebernahme'/'übernahme' occurrences in article JSON ===")
raw = open(P, encoding="utf-8").read()
for needle in ["Kostenübernahme", "kostenübernahme", "Übernahme", "übernimmt"]:
    print(f"  {needle!r}: {raw.count(needle)}")

print("=== FAQ Q3 full ===")
for f in d["faqs"]:
    if "Übernimmt" in f.get("question", ""):
        print(json.dumps(f, ensure_ascii=False, indent=1))

print("=== Sources list (id -> title, url, checked_at) ===")
for i, s in enumerate(d.get("sources", []), 1):
    print(f"  [{i}] {s.get('title','')[:70]} | {s.get('url','')[:80]} | {s.get('checked_at','')}")

print("=== Gate scripts pinning section-6 heading or article ===")
for f in sorted(glob.glob("research/verify_*.py")):
    txt = open(f, encoding="utf-8").read()
    hits = []
    if "hausnotruf-kosten-anbieter-vergleich" in txt:
        hits.append("article-ref")
    if "Pflegekasse: 27 Euro monatlich" in txt:
        hits.append("pins-s6-heading")
    if hits:
        print(f"  {f}: {','.join(hits)}")
