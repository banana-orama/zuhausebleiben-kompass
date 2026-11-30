#!/usr/bin/env python3
"""Diagnose der 3 Content-Gate-Fails: echten HTML-Wortlaut gegen JSON vergleichen."""
import json
import pathlib
import re

ROOT = pathlib.Path(".")
a = json.loads((ROOT / "content-ready/hausnotruf-kuendigen.json").read_text(encoding="utf-8"))
html = (ROOT / "dist/hausnotruf-kuendigen.html").read_text(encoding="utf-8")

plain = lambda t: re.sub(r"\s+", " ", re.sub(r"\[\d\]", "", t)).strip()

# Fail 1: sec6 paragraphs einzeln
s6 = a["sections"][6]
print("=== sec6:", s6["heading"])
for j, p in enumerate(s6["paragraphs"]):
    frag = plain(p)[:90]
    print(f"  p{j} in html: {frag in html}  | {frag[:60]}")
    if frag not in html:
        # suche im HTML nach dem Anfang ohne Umlaute-Rendering-Probleme
        probe = frag[:40]
        idx = html.find(probe)
        print("    probe found at:", idx)
        if idx >= 0:
            print("    html dort:", repr(html[idx:idx + 140]))

# Fail 2/3: CTA-Elemente anzeigen
print("\n=== reader-actions Blöcke ===")
for m in re.finditer(r'<div class="reader-actions".*?</div>', html, re.S):
    print(m.group(0)[:400])
    print("---")
print("compare-target hrefs:", re.findall(r'href="[^"]*hausnotruf-kosten-anbieter-vergleich[^"]*"', html))
print("data-cta-ids:", re.findall(r'data-cta-id="([a-z_]+)"', html))
