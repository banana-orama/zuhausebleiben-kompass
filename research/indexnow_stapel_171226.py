"""IndexNow-Nachreichung nach Push des Stapels (Deploy-Readback 17.12.2026, c4581aa live).

URLs = alle 5 Content-Commits des Stapels + Homepage:
- c4581aa Geraetekosten-Spalte hausnotruf-kosten-anbieter-vergleich
- 08fa2ba EStRG-Status treppenlift-steuerlich-absetzen
- 0f252b2 PNOG verhinderungspflege-tagespflege-ueberblick + treppenlift-foerderung-ohne-pflegegrad
- 7dd1d20 Briefing 47 hausnotruf-uebernahme-pflegekasse
"""
import json
import pathlib
import urllib.error
import urllib.request

BASE = "https://zuhausebleiben-kompass.de"
KEY = pathlib.Path("dist/indexnow-key.txt").read_text().strip()
URLS = [
    BASE + "/hausnotruf-kosten-anbieter-vergleich.html",
    BASE + "/treppenlift-steuerlich-absetzen.html",
    BASE + "/verhinderungspflege-tagespflege-ueberblick.html",
    BASE + "/treppenlift-foerderung-ohne-pflegegrad.html",
    BASE + "/hausnotruf-uebernahme-pflegekasse.html",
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
