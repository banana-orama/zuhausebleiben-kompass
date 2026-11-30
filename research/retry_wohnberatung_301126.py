#!/usr/bin/env python3
"""Retry BAG/Caritas einmal; Alternativen Diakonie + Wayback-Fallback BAG."""
import pathlib, subprocess

OUT = pathlib.Path("research/evidence/wohnberatung-301126")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

TARGETS = {
    "bag-home.html": "https://www.bag-wohnungsanpassung.de/",
    "caritas-wohnberatung.html": "https://www.caritas.de/hilfeundberatung/beratungsthemen/wohnberatung",
    "diakonie-psp.html": "https://www.diakonie.de/pflegestuetzpunkte",
    "bag-wayback.html": "https://web.archive.org/web/2026/https://www.bag-wohnungsanpassung.de/",
}
for name, url in TARGETS.items():
    dest = OUT / name
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", "40", "-A", UA,
                        "-o", str(dest), "-w", "%{http_code}", url],
                       capture_output=True, text=True, timeout=60)
    code, size = r.stdout.strip(), dest.stat().st_size if dest.exists() else 0
    print(f"{name} {code} {size}")
