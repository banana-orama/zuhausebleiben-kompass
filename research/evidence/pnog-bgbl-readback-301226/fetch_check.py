# 30.12.2026: PNOG-Verkuendungs-Readback #9 — gii-Live-Fetch + Signale (latin-1, Entities, U+00AD)
# Methodik identisch zu ../pnog-bgbl-readback-291226/fetch_check.py (Readback #8; Fall-B-Erwartungen laut operations/ready-to-fire-010127.md)
import html, re, pathlib, urllib.request, ssl

D = pathlib.Path(__file__).parent
BASE = "https://www.gesetze-im-internet.de/sgb_11/"
FILES = {
    "gii_sgb11_gesamtausgabe.html": "BJNR101500994.html",
    "gii_39.html": "__39.html",
    "gii_39b.html": "__39b.html",
    "gii_42a.html": "__42a.html",
    "gii_45b.html": "__45b.html",
}
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15"}
ctx = ssl.create_default_context()

def fetch(url, dest):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
            data = r.read()
            (D / dest).write_bytes(data)
            return r.status, len(data)
    except Exception as e:
        return None, str(e)

def clean(name):
    raw = (D / name).read_bytes().decode("latin-1")
    txt = html.unescape(raw)
    txt = txt.replace("\u00ad", "")
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt)
    return txt

results = {}
for dest, path in FILES.items():
    status, info = fetch(BASE + path, dest)
    results[dest] = (status, info)
    print("FETCH", path, "->", status, info if status is None else info)

print()
if results["gii_sgb11_gesamtausgabe.html"][0] == 200:
    g = clean("gii_sgb11_gesamtausgabe.html")
    print("=== Gesamtausgabe SGB XI ===")
    print("len:", len(g))
    hdr = re.findall(r"Zuletzt ge.{0,3}ndert durch[^.(]*", g)
    print("Header:", hdr[:1])
    print("'Neuordnung der Pflegeversicherung':", g.count("Neuordnung der Pflegeversicherung"))
    print("'I Nr. 383':", g.count("I Nr. 383"))

if results["gii_39.html"][0] == 200:
    p39 = clean("gii_39.html")
    print("=== __39 ===")
    print("len:", len(p39))
    print("Verhinderungspflege:", p39.count("Verhinderungspflege"))
    print("Überbrückungsbetrag:", p39.count("Überbrückungsbetrag"), "| Ueberbrueckung:", p39.count("berbrueckungsbetrag"))
    print("3 539:", p39.count("3 539"), "| 3.539:", p39.count("3.539"))

if results["gii_39b.html"][0] == 200:
    p39b = clean("gii_39b.html")
    print("=== __39b (200 — NEU-Verkündigungs-Signal!) ===")
    print("len:", len(p39b))
    print("body:", p39b[:300])
else:
    print("=== __39b ===")
    print("status:", results["gii_39b.html"][0], "info:", results["gii_39b.html"][1])

if results["gii_42a.html"][0] == 200:
    p42a = clean("gii_42a.html")
    print("=== __42a ===")
    print("len:", len(p42a), "| Beratungsbesuch:", p42a.count("Beratungsbesuch"))

if results["gii_45b.html"][0] == 200:
    p45b = clean("gii_45b.html")
    print("=== __45b ===")
    print("len:", len(p45b))
    print("Entlastungsbetrag:", p45b.count("Entlastungsbetrag"), "| 131:", p45b.count("131"), "| 125:", p45b.count("125"))
