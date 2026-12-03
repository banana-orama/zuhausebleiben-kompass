#!/usr/bin/env python3
"""IndexNow resubmission after the Kriterien-/Testsiegel update (03.12.2026)."""
import json
import pathlib
import urllib.error
import urllib.request

KEY = pathlib.Path("dist/indexnow-key.txt").read_text().strip()
BASE = "https://zuhausebleiben-kompass.de"
URLS = [
    BASE + "/hausnotruf-kosten-anbieter-vergleich.html",
    BASE + "/checklisten/hausnotruf-kosten-anbieter-vergleich.html",
    BASE + "/",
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
    print("HTTPError", e.code, e.read().decode()[:300])
