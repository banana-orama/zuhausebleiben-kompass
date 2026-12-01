#!/usr/bin/env python3
"""IndexNow-Nachreichung (Geo-Updates 01.12., Nachlauf zu Batch 8), 01.12.2026.

Batch 8 (indexnow_badumbau_gsc_011226.py) deckte nur bad-umbau/tuerbreiten/
wohnumfeld/Homepage ab — die beiden anderen heute geaenderten URLs fehlten.
"""
import pathlib
import json
import urllib.error
import urllib.request

BASE = "https://zuhausebleiben-kompass.de"
KEY = pathlib.Path("dist/indexnow-key.txt").read_text().strip()
URLS = [
    BASE + "/treppenlift-kosten.html",
    BASE + "/hausnotruf-kosten-anbieter-vergleich.html",
    BASE + "/llms-full.txt",
    BASE + "/index.html",
]

payload = {
    "host": "zuhausebleiben-kompass.de",
    "key": KEY,
    "keyLocation": BASE + "/indexnow-key.txt",
    "urlList": URLS,
}
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8"},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("status", r.status, "for", len(URLS), "urls")
except urllib.error.HTTPError as e:
    print("HTTPError", e.code, e.read()[:200])
    raise SystemExit(1)
