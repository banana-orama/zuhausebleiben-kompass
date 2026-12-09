# IndexNow: geaenderte URLs des Kurvenlift-Batches (09.12.2026)
import json, ssl, urllib.request

BASE = "https://zuhausebleiben-kompass.de"
KEY = open("dist/indexnow-key.txt").read().strip() if __import__("pathlib").Path("dist/indexnow-key.txt").exists() else None
if not KEY:
    raise SystemExit("key file missing — deploy first")
urls = [BASE + p for p in [
    "/treppenlift-kurvige-treppe.html",
    "/treppenlift-kosten.html",
    "/treppenlift-gebraucht-oder-neu.html",
    "/treppenlift-mieten.html",
    "/treppenlift-angebote-vergleichen.html",
    "/treppenlift-aufmass-termin.html",
    "/treppenlift-aussentreppen-aussenlift.html",
    "/",
]]
payload = json.dumps({
    "host": "zuhausebleiben-kompass.de",
    "key": KEY,
    "keyLocation": BASE + "/indexnow-key.txt",
    "urlList": urls,
})
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=payload.encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "Mozilla/5.0"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=45, context=ssl.create_default_context()) as r:
    print("HTTP", r.status, "urls:", len(urls))
    assert r.status == 200
