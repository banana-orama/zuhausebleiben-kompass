#!/usr/bin/env python3
"""Briefing 11 (Wohnberatung): alle Kandidaten-Quellen frisch holen, 30.11.2026."""
import pathlib, subprocess, sys

OUT = pathlib.Path("research/evidence/wohnberatung-301126")
OUT.mkdir(parents=True, exist_ok=True)

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

TARGETS = {
    "sgb11-7a.html": "https://www.gesetze-im-internet.de/sgb_11/__7a.html",
    "sgb11-7b.html": "https://www.gesetze-im-internet.de/sgb_11/__7b.html",
    "sgb11-7c.html": "https://www.gesetze-im-internet.de/sgb_11/__7c.html",
    "bfb-wohnberatung.html": "https://www.bundesfachstelle-barrierefreiheit.de/DE/Fachwissen/Wohnungen/Wohnraum/Wohnberatung",
    "gesundbund-psp.html": "https://www.gesund.bund.de/pflegestuetzpunkt",
    "vz-beratung-angehoerige.html": "https://verbraucherzentrale.de/wissen/gesundheit-pflege/alles-fuer-pflegende-angehoerige/pflegende-angehoerige-unterstuetzung-durch-beratung-und-anleitung-43190",
    "bag-home.html": "https://www.bag-wohnungsanpassung.de/",
    "wohnberatung-nrw.html": "https://www.wohnberatung-nrw.de/",
    "caritas-wohnberatung.html": "https://www.caritas.de/hilfeundberatung/beratungsthemen/wohnberatung",
}

fails = []
for name, url in TARGETS.items():
    dest = OUT / name
    r = subprocess.run(
        ["curl", "-sS", "-L", "--max-time", "45", "-A", UA,
         "-o", str(dest), "-w", "%{http_code}", url],
        capture_output=True, text=True, timeout=60)
    code = r.stdout.strip()
    size = dest.stat().st_size if dest.exists() else 0
    ok = code == "200" and size > 500
    if not ok:
        fails.append((name, code, size, r.stderr.strip()[:120]))
    print(f"{'OK ' if ok else 'FAIL'} {name} {code} {size}")

if fails:
    print("\nFAILS:", fails)
    sys.exit(1)
print("all fetched")
