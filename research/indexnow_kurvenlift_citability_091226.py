#!/usr/bin/env python3
# IndexNow (Bing/Yandex/Ecosia/Seznam) nach dem Citability-Rewrite-Deploy:
# Artikel + Homepage. keyLocation = /indexnow-key.txt (Dateiinhalt = Key).
import json, urllib.request, urllib.error

KEY = open("dist/indexnow-key.txt", encoding="utf-8").read().strip()
HOST = "zuhausebleiben-kompass.de"
URLS = [
    "https://zuhausebleiben-kompass.de/treppenlift-kurvige-treppe.html",
    "https://zuhausebleiben-kompass.de/",
]
payload = json.dumps({
    "host": HOST,
    "key": KEY,
    "keyLocation": f"https://{HOST}/indexnow-key.txt",
    "urlList": URLS,
}).encode("utf-8")
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=payload,
    headers={"Content-Type": "application/json; charset=utf-8"},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow: HTTP {r.status} ({len(URLS)} URLs)")
except urllib.error.HTTPError as e:
    print(f"IndexNow HTTP-Fehler: {e.code} {e.read()[:200]!r}")
    raise SystemExit(1)
