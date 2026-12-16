# Outreach-Refresh 16.12.2026: Zielpersonen-Kontakte + Portal-Fakten live verifizieren
# Fuer jede URL: HTTP-Status, Emails, Redaktions-Kontext, Schluesssel-Woerter.
import re, html, urllib.request, ssl, json, sys

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
CTX = ssl.create_default_context()

TARGETS = [
    ("oberberg-impressum", "https://www.oberberg-nachrichten.de/impressum"),
    ("oberberg-home", "https://www.oberberg-nachrichten.de/"),
    ("senioren-nachrichten-impressum", "https://senioren-nachrichten.de/impressum/"),
    ("pflege-infoportal", "https://pflege-infoportal.com/kontakt/"),
    ("bag-ansprechpartner", "https://www.wohnungsanpassung-bag.de/seite/259750/regionale-ansprechpartner.html"),
    ("pressengers", "https://pressengers.de/"),
    ("portal-impressum", "https://zuhausebleiben-kompass.de/impressum.html"),
]

def clean(raw):
    t = re.sub(r'<script[^>]*>.*?</script>', ' ', raw, flags=re.S)
    t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
    return re.sub(r'\s+', ' ', t)

results = {}
for name, url in TARGETS:
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
            raw = r.read().decode("utf-8", "replace")
            status = r.getcode()
    except Exception as e:
        results[name] = {"url": url, "error": f"{type(e).__name__}: {e}"}
        continue
    text = clean(raw)
    emails = sorted(set(re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', text)))
    # mailto-Links direkt aus dem Roh-HTML (werden im Text oft gefiltert)
    mailtos = sorted(set(re.findall(r'mailto:([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})', raw)))
    entry = {"url": url, "status": status, "len": len(text), "emails": emails[:12], "mailtos": mailtos[:12]}
    for kw in ("redaktion", "mitwirken", "leserreporter", "gastbeitrag", "kooperation"):
        i = text.lower().find(kw)
        if i >= 0:
            entry[kw] = text[max(0, i - 80):i + 220]
    results[name] = entry

with open("/tmp/outreach_verify_161226.json", "w") as f:
    json.dump(results, f, ensure_ascii=False, indent=1)
for k, v in results.items():
    print("=====", k)
    print(json.dumps(v, ensure_ascii=False)[:1200])
