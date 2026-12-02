# Live-Readback: Bad-Umbau Kosten-Modul auf der OEFFENTLICHEN URL (Commit 7dafbfe, 02.12.2026)
import re, sys, time, ssl, urllib.request
from html import unescape

BASE = "https://zuhausebleiben-kompass.de"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
CTX = ssl.create_default_context()
fails = []
def check(name, cond, detail=""):
    if not cond: fails.append(name + (" | " + detail if detail else ""))
    print(("PASS " if cond else "FAIL ") + name + (f" | {detail}" if detail else ""))

def get(path, timeout=45):
    req = urllib.request.Request(BASE + path, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        return r.read().decode("utf-8", errors="replace"), r.status

# Deploy-Poll: neuer Modul-Needle muss live erscheinen
deadline = time.time() + 600
art, status = "", 0
while time.time() < deadline:
    try:
        art, status = get("/bad-umbau-barrierefrei.html")
        if "Kosten und Zuschüsse im Überblick" in unescape(re.sub(r"<[^>]+>", " ", art)):
            print(f"Deploy sichtbar nach Poll (HTTP {status})")
            break
    except Exception as e:
        print("Poll:", repr(e))
    time.sleep(20)
check("deploy-poll: Modul live", "Badezimmer barrierefrei umbauen: Kosten und Zuschüsse im Überblick" in art)

clean = lambda t: re.sub(r"\s+", " ", re.sub(r"\s+([,.;:!?])", r"\1", unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<sup[^>]*>.*?</sup>", " ", t, flags=re.S))))).strip()
c = clean(art)

check("artikel: HTTP 200", status == 200, str(status))
check("artikel: robots index,follow", '<meta name="robots" content="index,follow">' in art)
check("artikel: canonical", 'rel="canonical" href="https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html"' in art)
for n in ["4.180 Euro je Maßnahme", "16.720 Euro je gemeinsamer Maßnahme", "50.000 Euro je Wohneinheit",
          "geprüft am 2. Dezember 2026", "Quellen 1 bis 3 am 2. Dezember 2026 erneut geprüft",
          "Fördermittel-Seiten im Netz nennen Umbau und Zuschuss oft in einem Atemzug",
          "Angebotsbetrag laut schriftlichen Angeboten minus bewilligte Zuschüsse"]:
    check("modul-needle: " + n[:44], n in c)
check("datum: Stand vom 2. Dezember 2026", "geprüfte Stand vom 2. Dezember 2026" in c and "hier zuletzt am 2. Dezember 2026" in c and "Beim direkten Abruf am 2. Dezember 2026" in c)
check("datum: Quellenstand 2. Dezember 2026", "Quellenstand: 2. Dezember 2026" in c)
check("quellen: 3x geprüft 2026-12-02 + 1x 2026-11-30", art.count("geprüft 2026-12-02") == 3 and art.count("geprüft 2026-11-30") == 1, f"{art.count('geprüft 2026-12-02')}/{art.count('geprüft 2026-11-30')}")
# Die 30.11.-Datierung darf NUR noch an der Marktpreis-Absenz stehen (diese Claim-Basis heute nicht re-geprüft)
occ = [m.start() for m in re.finditer(r"30\. November 2026", c)]
legit = len(occ) == 1 and "belastbaren Marktpreisdaten vor" in c[max(0, occ[0] - 300):occ[0]]
check("datum-ehrlichkeit: 30.11. nur an der Marktpreis-Absenz", legit, f"{len(occ)} Treffer")
i3, i4 = art.find('id="abschnitt-3"'), art.find('id="abschnitt-4"')
sups = re.findall(r'<sup class="cite"><a href="#source-(\d+)"', art[i3:i4])
check("modul: Zitate 1/2/3 als Sups", set(sups) >= {"1", "2", "3"}, str(sorted(set(sups))))
check("absenz: keine Marktpreisdaten im Modul", not re.search(r"\b8\.000|\b13\.000|\b30\.000", clean(art[i3:i4])))

# Related-Umbau wohnumfeld
wo, s2 = get("/wohnumfeldverbesserung-beantragen.html")
seg = wo[wo.index('class="related">'):wo.index("</section>", wo.index('class="related">'))]
rel = re.findall(r'href="(?:https://zuhausebleiben-kompass\.de/)?([a-z0-9-]+)\.html"', seg)
check("wohnumfeld-live: 3 Related, bad-umbau vorne", rel[:3] == ["bad-umbau-barrierefrei", "hilfsmittel-pflegekasse-uebernahme", "pflegegrad-antrag-ablauf-fristen"], str(rel[:4]))

# Inline-Anker badumbau-kosten
bk, s3 = get("/badumbau-kosten.html")
check("badumbau-kosten-live: Inline-Anker exakt", bool(re.search(r'<a href="https://zuhausebleiben-kompass\.de/bad-umbau-barrierefrei\.html">barrierefreies Bad umbauen</a>', bk)))

# check-related live auf genau 3 Checklisten
for slug, expect in [("badumbau-kosten", 1), ("badumbau-angebote-vergleichen", 1), ("tuerbreiten-schwellen-schnellcheck", 1), ("pflegegrad-antrag-ablauf-fristen", 0)]:
    t, s4 = get("/checklisten/" + slug + ".html")
    n = t.count('class="check-related"')
    check(f"checkliste-live: {slug} markup={expect}", n == expect, f"ist {n}")
lbl = '<a href="https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html">barrierefreies Bad umbauen: Planung vor dem Auftrag</a>'
t, _ = get("/checklisten/badumbau-kosten.html")
check("checkliste-live: Label+Href badumbau-kosten", lbl in t)

# Sitemap/RSS/llms unverändert im Umfang
sm, s5 = get("/sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check("sitemap: 63 locs", len(locs) == 63, str(len(locs)))
rss, _ = get("/rss.xml")
check("rss: 44 items", rss.count("<item>") == 44, str(rss.count("<item>")))
ll, _ = get("/llms.txt")
check("llms: 200 + bad-umbau", "/bad-umbau-barrierefrei.html" in ll)
lfull, _ = get("/llms-full.txt")
check("llms-full: Modul-H2 im Korpus", "Badezimmer barrierefrei umbauen: Kosten und Zuschüsse im Überblick" in lfull)
check("llms-full: Tabellen-Header im Korpus", "Förderweg" in lfull and "Vor einer Entscheidung beachten" in lfull)

print(f"\n--- SUMME: {len(fails)} FAIL ---")
for f in fails: print("  FAIL:", f)
sys.exit(1 if fails else 0)
