#!/usr/bin/env python3
"""Check headings of bad-umbau-barrierefrei.json and hausnotruf-kostenuebernahme.json (04.12 run)."""
import json, sys

for path, label in [
    ("content-ready/bad-umbau-barrierefrei.json", "BAD-UMBAU-BARRIEREFREI"),
    ("content-ready/hausnotruf-kostenuebernahme.json", "HAUSNOTRUF-KOSTENUEBERNAHME"),
    ("content-ready/hausnotruf-kosten-anbieter-vergleich.json", "HAUSNOTRUF-VERGLEICH"),
]:
    try:
        d = json.load(open(path))
    except FileNotFoundError:
        print(f"{label}: FILE NOT FOUND: {path}")
        continue
    print(f"=== {label} ({path}) ===")
    print(f"slug: {d.get('slug')} | sources: {len(d.get('sources', []))} | faqs: {len(d.get('faqs', []))}")
    for i, s in enumerate(d.get("sections", [])):
        h = s.get("heading", "")
        extra = []
        if s.get("table"):
            extra.append(f"table({len(s['table'].get('rows', []))}r)")
        if s.get("paragraphs"):
            extra.append(f"{len(s['paragraphs'])}p")
        if s.get("paragraphs_after"):
            extra.append(f"{len(s['paragraphs_after'])}pa")
        if s.get("bullets"):
            extra.append(f"{len(s['bullets'])}b")
        print(f"  [{i}] {h}  ({', '.join(extra)})")
    print("FAQs:")
    for f in d.get("faqs", []):
        print(f"  Q: {f.get('question','')}")
    print()
