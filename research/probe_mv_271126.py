#!/usr/bin/env python3
"""Parent-Probe 27.11.: URLs der MV-Belege + Wayback-Frische (Region MV)."""
import json, re, subprocess, sys

EV = "research/evidence/region-screen-271126/mv/"
files = [
    "mv-pm-183-2026-presseportal.html", "mv-pm-aufstockung-1208-2026-presseportal.html",
    "mv-psp.html", "mv-ministerium-wohnraumfoerderung.html",
    "lfi-barrierearmes-wohnen.html",
]
for f in files:
    try:
        t = open(EV + f, encoding="utf-8", errors="replace").read()
    except OSError as e:
        print(f"== {f}: ERR {e}")
        continue
    m = re.findall(r'web\.archive\.org/web/(\d{4,14})/(https?://[^"\'\s)<>]+)', t)
    can = re.findall(r'rel="canonical"\s+href="([^"]+)"', t)
    og = re.findall(r'property="og:url"\s+content="([^"]+)"', t)
    print(f"== {f}")
    print("  wayback:", m[:3])
    print("  canonical:", can[:2], "og:", og[:2])

print("== wayback latest snapshots")
urls = [
    "www.lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen",
    "lfi-mv.de/export/sites/lfi/.galleries/personenaufzuege-und-lifte-barrierearmes-wohnen/lesefassung-richtlinie-inkl-aenderungserlasse.pdf",
    "lfi-mv.de/export/sites/lfi/.galleries/personenaufzuege-und-lifte-barrierearmes-wohnen/merkblatt-personenaufzuege-lifte-barrierearmes-wohnen.pdf",
    "www.regierung-mv.de/Landesregierung/im/Aktuell",
]
for u in urls:
    r = subprocess.run(["curl", "-s", "-m", "15",
                        f"http://archive.org/wayback/available?url={u}"],
                       capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
        snap = d.get("archived_snapshots", {}).get("closest", {})
        print(f"  {u[:70]} -> {snap.get('timestamp')} {snap.get('url')}")
    except (ValueError, AttributeError):
        print(f"  {u[:70]} -> PARSE-ERR {r.stdout[:120]}")
