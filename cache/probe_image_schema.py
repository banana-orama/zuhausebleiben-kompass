#!/usr/bin/env python3
"""Top-level image-Objekt + FAQ-Struktur der Hausnotruf-Artikel ausgeben."""
import json

d = json.load(open("content-ready/hausnotruf-mobil-gps-unterwegs.json"))
img = d["image"]
print("IMAGE:", json.dumps(img, ensure_ascii=False, indent=1)[:1200])
print()
print("FAQ[0]:", json.dumps(d["faqs"][0], ensure_ascii=False))
print("status:", d["status"])
print()
d2 = json.load(open("content-ready/hausnotruf-kosten-anbieter-vergleich.json"))
print("FAQ count:", len(d2["faqs"]), "| status:", d2["status"])
print("FAQ[0]:", json.dumps(d2["faqs"][0], ensure_ascii=False))
# Section mit bullets/paragraphs_after suchen
for i, s in enumerate(d2["sections"]):
    extras = [k for k in s.keys() if k not in ("heading", "paragraphs")]
    if extras:
        print(f"sec[{i}] extra keys: {extras}")
