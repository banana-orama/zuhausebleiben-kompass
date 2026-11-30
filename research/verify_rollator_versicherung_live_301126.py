# Wartet auf CI-Run f576a30 und macht das Live-Readback auf der oeffentlichen URL.
import json, pathlib, re, subprocess, sys, time, urllib.request

SHA = "f576a30a66343f6db0b539d7a22ec63e2586ab72"
BASE = "https://zuhausebleiben-kompass.de"
SLUG = "rollator-versicherung-haftpflicht"
D = pathlib.Path(__file__).resolve().parent / "evidence" / "rollator-versicherung-301126"


def gh(*args):
    return subprocess.run(["gh"] + list(args), capture_output=True, text=True)


# 1. CI abwarten (max 12 min)
run_id = None
for _ in range(72):
    out = gh("run", "list", "--limit", "5", "--json", "databaseId,status,conclusion,headSha")
    runs = json.loads(out.stdout)
    mine = [r for r in runs if r["headSha"] == SHA]
    if mine and mine[0]["status"] == "completed":
        run_id, conclusion = mine[0]["databaseId"], mine[0]["conclusion"]
        break
    time.sleep(10)
else:
    print("CI-TIMEOUT")
    sys.exit(1)
print(f"CI-Run {run_id}: {conclusion}")
if conclusion != "success":
    sys.exit(1)

# 2. Deploy-Lag abfangen: Artikel-URL pollen bis 200 (max 5 min)
url = f"{BASE}/{SLUG}.html"
status = None
for _ in range(30):
    try:
        with urllib.request.urlopen(url, timeout=15) as r:
            status = r.status
            raw = r.read().decode("utf-8", errors="replace")
        if status == 200:
            break
    except urllib.error.HTTPError as e:
        status = e.code
    except Exception:
        status = None
    time.sleep(10)
print("Artikel-HTTP:", status)
if status != 200:
    sys.exit(1)
(D / "live_readback_raw.html").write_text(raw, encoding="utf-8")


def clean(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&amp;", "&").replace("&quot;", '"')
    return re.sub(r"\s+", " ", s)


page = clean(raw)
passed, fails = 0, []


def check(name, ok, extra=""):
    global passed
    if ok:
        passed += 1
    else:
        fails.append(f"{name}: {extra}")


# 3. Kernwortlaute live (Stichprobe aus dem Content-Gate)
for n in [
    "keine Versicherungspflicht",
    "6 Kilometer pro Stunde übersteigt",
    "mindestens jedoch 5 Euro und höchstens 10 Euro",
    "mindestens jedoch 7,50 Euro und höchstens 15 Euro",
    "treten am 1. Januar 2027 in Kraft",
    "Versicherungskennzeichen",
    "Schuldeingeständnis",
    "geliehene Sachen beziehungsweise Hilfsmittel im Tarif eingeschlossen",
    "Rollator richtig auswählen",
    "KI-Illustration",
    "geprüft 2026-11-30",
]:
    check(f"live [{n[:34]}...]", n in page)

# 4. robots/meta/title
check("robots live", "index,follow" in raw)
check("title live", "Rollator: Versicherung" in raw)
# 5. Related + CTA live
check("related rollator-auswahl live", "/rollator-auswahl-passform-kosten.html" in raw)
check("related hilfsmittel live", "/hilfsmittel-pflegekasse-uebernahme.html" in raw)
check("related pflegegrad live", "/pflegegrad-antrag-ablauf-fristen.html" in raw)
check("compare_top live", 'data-cta-id="compare_top"' in raw)
check("quellen live 16", raw.count('id="source-') == 16, str(raw.count('id="source-')))
check("faq live 6", raw.count("<details>") == 6, str(raw.count("<details>")))

# 6. SVG live 200
try:
    with urllib.request.urlopen(f"{BASE}/assets/images/rollator-versicherung-entscheidung.svg", timeout=15) as r:
        check("svg live 200", r.status == 200)
except Exception as e:
    check("svg live 200", False, str(e))

# 7. Sitemap / RSS / llms / robots.txt / Homepage
def fetch(path):
    try:
        with urllib.request.urlopen(BASE + path, timeout=15) as r:
            return r.status, r.read().decode("utf-8", errors="replace")
    except Exception as e:
        return None, str(e)

s_map, sitemap = fetch("/sitemap.xml")
check("sitemap 200 + slug", s_map == 200 and SLUG in sitemap)
s_rss, rss = fetch("/rss.xml")
check("rss 200", s_rss == 200)
check("rss 44 items live", rss.count("<item>") == 44, str(rss.count("<item>")))
s_llms, llms = fetch("/llms.txt")
check("llms 200 + slug", s_llms == 200 and SLUG in llms)
s_home, home = fetch("/")
check("homepage 200 + Link", s_home == 200 and f"{SLUG}.html" in home)
s_robots, robots = fetch("/robots.txt")
check("robots.txt 200", s_robots == 200)

# 8. Absenzen live
for needle in ["awin", 'rel="sponsored', "data-partner-placement", "Allianz", "HUK", "4.180", "KfW"]:
    check(f"live absenz [{needle}]", needle not in page)

print(f"Live-Readback: {passed} PASS, {len(fails)} FAIL")
for f in fails:
    print("FAIL", f)

# 9. IndexNow (2 URLs: Artikel + Homepage)
try:
    key = (pathlib.Path(__file__).resolve().parent.parent / "indexnow-key.txt").read_text().strip()
    payload = json.dumps({
        "host": "zuhausebleiben-kompass.de",
        "key": key,
        "keyLocation": f"{BASE}/{key}.txt",
        "urlList": [url, f"{BASE}/"],
    }).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=payload, headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=20) as r:
        print("IndexNow HTTP:", r.status)
except Exception as e:
    print("IndexNow ERROR:", e)

sys.exit(1 if fails else 0)
