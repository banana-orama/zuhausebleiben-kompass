#!/usr/bin/env python3
"""Live-Readback + IndexNow fuer bad-umbau-barrierefrei Empf.5-Update (03.12.2026, Commit 18ba446)."""
import json, re, sys, time, pathlib, urllib.request

BASE = "https://zuhausebleiben-kompass.de"
PAGE = BASE + "/bad-umbau-barrierefrei.html"

ok = True
def check(name, cond, detail=""):
    global ok
    print(("PASS" if cond else "FAIL"), "|", name, ("| " + str(detail)[:80] if detail else ""))
    if not cond: ok = False

def fetch(url, timeout=45):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", errors="replace")

# 1) poll until Pages deploy carries the new content (CI success lags deploy)
html = None
status = 0
for attempt in range(24):
    try:
        status, html = fetch(PAGE)
        if status == 200 and "abschnitt 5.5.2" in html.lower():
            print(f"attempt {attempt}: new content live (200)")
            break
    except Exception as e:
        pass
    print(f"attempt {attempt}: waiting for deploy ({status if html else 'fetch error'})")
    time.sleep(15)
if html is None:
    print("FAIL | page never fetched")
    sys.exit(1)

t = re.sub(r"<sup[^>]*>.*?</sup>", "", html, flags=re.S)
t = re.sub(r"<[^>]+>", " ", t)
import html as h
t = h.unescape(t)
t = re.sub(r"\s+", " ", t).lower()
t = re.sub(r"\s+([.,;:!?])", r"\1", t)

check("robots index,follow", 'name="robots" content="index,follow"' in html)
check("door rule live", "drehflügeltüren dürfen nicht ins bad hinein schlagen" in t)
check("2%-Gefälle-Dusche live", "zugleich als bewegungsfläche für das wc" in t)
check("3-Fragen-FAQ live", "prüfen sie drei fragen, bevor sie ein angebot anfordern" in t)
check("official norm text live (5.5.2/2011-09)", "abschnitt 5.5.2 der fassung 2011-09" in t)
check("table note upgraded live", "planungsgrundlagen des bayerischen staatsministeriums" in t)
check("12 sources live", len(re.findall(r'<li id="source-\d+"', html)) == 12)
check("new source URLs live", "barrierefreie-immobilie.de/barrierefreies-wohnen/innenraeume/bad/barrierefreie-badplanung" in html and "nullbarriere.de/din18040-2-bad.htm" in html and "stmb.bayern.de/assets/stmi/buw/baurechtundtechnik/planungsgrundlagen_barrierefreies_bauen.pdf" in html)
check("canonical absolute", 'rel="canonical" href="' + PAGE + '"' in html)
check("exactly one h1", len(re.findall(r"<h1[ >]", html)) == 1)

s_status, sm = fetch(BASE + "/sitemap.xml")
check("sitemap 200 + page listed", s_status == 200 and "bad-umbau-barrierefrei.html" in sm)
h_status, home = fetch(BASE + "/")
check("homepage 200", h_status == 200)
svg_status, _ = fetch(BASE + "/assets/images/bad-planung.svg")
check("svg 200", svg_status == 200)
kf_status, _ = fetch(BASE + "/indexnow-key.txt")
check("indexnow key 200", kf_status == 200)

# 2) IndexNow resubmit (this page + homepage)
if "--no-indexnow" not in sys.argv:
    KEY = pathlib.Path("dist/indexnow-key.txt").read_text().strip()
    payload = {
        "host": "zuhausebleiben-kompass.de",
        "key": KEY,
        "keyLocation": BASE + "/indexnow-key.txt",
        "urlList": [PAGE, BASE + "/"],
    }
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            check("indexnow submit", r.status in (200, 202), f"HTTP {r.status}")
    except Exception as e:
        check("indexnow submit", False, str(e)[:80])

print("\nRESULT:", "ALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
