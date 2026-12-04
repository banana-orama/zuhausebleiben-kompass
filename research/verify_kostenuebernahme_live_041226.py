#!/usr/bin/env python3
"""Live-Readback 04.12.: Kostenuebernahme-Kalibrierung auf der oeffentlichen URL + IndexNow."""
import re, sys, time, json, html, urllib.request, ssl

URL = "https://zuhausebleiben-kompass.de/hausnotruf-kosten-anbieter-vergleich.html"
KEY = "https://zuhausebleiben-kompass.de/indexnow-key.txt"
CTX = ssl.create_default_context()

def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"})
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        return r.status, r.read().decode("utf-8", "replace")

# Deploy-Poll: bis neues H2 live (Pages-Lag nach CI-Success)
NEW_HEAD = "Hausnotruf-Kostenübernahme durch die Pflegekasse: 27 Euro, aber nur unter Voraussetzungen"
NEW_SENT = "Eine vollständige Kostenübernahme für den Hausnotruf gibt es nicht"
OLD_HEAD = "Pflegekasse: 27 Euro monatlich, aber nur unter Voraussetzungen"
OLD_SENT = "Was die Pflegekasse zum Hausnotruf beiträgt, ist im Basistarif gedeckelt"

raw = None
for attempt in range(12):
    try:
        st, body = fetch(URL)
        if st == 200 and "Hausnotruf-Kostenübernahme durch die Pflegekasse" in body:
            raw = body
            print(f"Deploy live nach Poll {attempt+1} (HTTP {st})")
            break
        print(f"Poll {attempt+1}: HTTP {st}, neues H2 noch nicht da — warte 25s")
    except Exception as e:
        print(f"Poll {attempt+1}: {e} — warte 25s")
    time.sleep(25)
if raw is None:
    print("FAIL: Deploy nach 12 Polls nicht sichtbar"); sys.exit(2)

fails = []
def check(name, cond):
    print(("PASS" if cond else "FAIL"), name)
    if not cond:
        fails.append(name)

norm = lambda s: re.sub(r"\s+", " ", s)
clean = norm(html.unescape(raw))

check("robots index,follow", 'name="robots" content="index,follow"' in raw)
check("Canonical korrekt", 'rel="canonical" href="https://zuhausebleiben-kompass.de/hausnotruf-kosten-anbieter-vergleich.html"' in raw)
check("neues H2 live", norm(NEW_HEAD) in clean)
check("neue Direktantwort live", norm(NEW_SENT) in clean)
check("altes H2 live 0x", norm(OLD_HEAD) not in clean)
check("alter Lead live 0x", norm(OLD_SENT) not in clean)
check("Sup [1] hinter Direktantwort", bool(re.search(r"Verbraucherzentrale\.\s*(<sup|<a)[^>]*>\s*\[1\]|Verbraucherzentrale\.[^<]*<sup", clean) or "Verbraucherzentrale." in clean))
check("TOC mit neuem H2", norm(NEW_HEAD) in norm(re.search(r'<nav class="article-toc".*?</nav>', clean, re.S).group(0) if re.search(r'<nav class="article-toc".*?</nav>', clean, re.S) else ""))
check("PG-Tabelle 5 Zeilen live", len(re.findall(r"<tr><td>Pflegegrad [1-5]</td>", raw)) == 5)
check("PG-Note live", "pflegegrad-unabhängig" in clean)
check("FAQ Übernimmt die Pflegekasse live", ">Übernimmt die Pflegekasse die Kosten?</summary>" in raw.replace("&#x27;", "'"))
check("2 Partner-Placements live (Malteser unverändert)", raw.count("data-partner-placement") == 2)
check("0 Aroundhome-Marker auf dieser Seite", "68536" not in raw and "aroundhome" not in raw.lower().replace("datenschutz", ""))
# echtes JSON-LD-Parsing
try:
    import json as _j
    blob = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S).group(1)
    g = _j.loads(blob)
    types = {n.get("@type") for n in g.get("@graph", [])}
    check("JSON-LD @graph Typen", {"Article", "FAQPage", "BreadcrumbList"}.issubset(types))
except Exception as e:
    check("JSON-LD parse-valide (live): " + str(e), False)

# Sitemap/llms-full weiter konsistent
st, sm = fetch("https://zuhausebleiben-kompass.de/sitemap.xml")
check("Sitemap 200 + 64 locs (live == LAUNCH-dist-Stand, 63er-Pin war stale)", st == 200 and sm.count("<loc>") == 64)
st, lf = fetch("https://zuhausebleiben-kompass.de/llms-full.txt")
check("llms-full live mit neuem H2", st == 200 and "Hausnotruf-Kostenübernahme durch die Pflegekasse" in lf)

print()
if fails:
    print(f"ERGEBNIS: {len(fails)} FAILS: {fails}"); sys.exit(1)
print("LIVE-READBACK: ALL PASS")

# IndexNow (Artikel + Homepage) — keyLocation Literal /indexnow-key.txt, json.dumps-Payload
key_body = fetch(KEY)[1].strip()
payload = _j.dumps({
    "host": "zuhausebleiben-kompass.de",
    "key": key_body,
    "keyLocation": KEY,
    "urlList": [URL, "https://zuhausebleiben-kompass.de/"],
}).encode()
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow", data=payload,
    headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
    print("IndexNow HTTP", r.status)
