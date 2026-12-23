#!/usr/bin/env python3
"""IndexNow nachreichung 23.12: 22.12-Stack (48. Ratgeber UeBB + steuerlich-absetzen [11])
+ bad-umbau Antrag-vor-Umbaubeginn (dc5d399, 23.12) + Homepage. Key live von /indexnow-key.txt."""
import json
import urllib.request
import urllib.error

HOST = "zuhausebleiben-kompass.de"
URLS = [
    f"https://{HOST}/ueberbrueckungsbetrag-pflegekasse.html",
    f"https://{HOST}/treppenlift-steuerlich-absetzen.html",
    f"https://{HOST}/bad-umbau-barrierefrei.html",
    f"https://{HOST}/",
]

req = urllib.request.Request(
    "https://api.indexnow.org/IndexNow",
    data=json.dumps({
        "host": HOST,
        "key": "0197401362e43b3733658ba62885d702",
        "keyLocation": f"https://{HOST}/indexnow-key.txt",
        "urlList": URLS,
    }).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8"},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("HTTP", r.status, r.read(200).decode("utf-8", "replace"))
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read(200).decode("utf-8", "replace"))
