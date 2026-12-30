#!/usr/bin/env python3
"""Ready-to-Fire: Live-Readback des 49. Ratgebers treppenlift-wartung-kosten (e186361)
NACH Betreiber-Push + Deploy.

Lauf nach `git push origin main`: pollt /treppenlift-wartung-kosten.html bis der
Artikel 200 liefert (GitHub-Pages-Lag ~2-10 min), prueft Positive (H1, Kern-Needles,
Early-CTA, Related-Front-Slot auf treppenlift-kosten), Absenzen (Partner-Marker 0x,
alte Formulierungen 0x), robots/canonical, Sitemap 71 locs, llms-full-Eintrag,
RSS 49 und reicht IndexNow x2 nach (Artikel + Homepage).
Exit 0 = ALL PASS.

Modus:
  python3 research/verify_wartung_live_251226.py
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request

BASE = "https://zuhausebleiben-kompass.de"
ART = "/treppenlift-wartung-kosten.html"

POSITIVE_ART = [
    "Treppenlift-Wartung: Kosten, Intervall und Pflichten",
    "am Markt üblich sind 150 – 300 € im Jahr",
    "Die Verbraucherzentrale nennt jährliche Wartungs- und Servicekosten von 200 bis 300 Euro",
    "je nach Paket zwischen 30 und 130 Euro monatlich",
    "keine gesetzliche Prüfung durch TÜV oder DEKRA",
    "Angebote mit Wartungskosten vergleichen",
    "Renovierungs-, Erhaltungs- und Modernisierungsmaßnahmen",
    "4 180 Euro je Maßnahme",
    "Wartungsverträge wurden als „Abzocke“ und Ersatzteile als überteuert bezeichnet",
    'href="https://zuhausebleiben-kompass.de/assets/images/treppenlift-wartung-jahr.svg"',
]
POSITIVE_HOST = [
    "treppenlift-wartung-kosten.html",   # Related-Front-Slot auf treppenlift-kosten
]
ABSENCE_ART = [
    "data-partner-placement",
    "Testsieger",
    "Referentenentwurf",
    "etwa 150–300 €) ist Pflichtprogramm",  # alte treppenliftwissen-Form, die auf der Quelle entfallen ist
]

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15"}


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")


def poll_article(timeout_s=600):
    deadline = time.time() + timeout_s
    attempt = 0
    while time.time() < deadline:
        attempt += 1
        try:
            html = fetch(BASE + ART)
            if all(p in html for p in POSITIVE_ART):
                print(f"poll {attempt}: Artikel live (alle {len(POSITIVE_ART)} Positive gefunden)")
                return html
            print(f"poll {attempt}: Artikel erreichbar, Positive unvollständig")
        except urllib.error.HTTPError as e:
            print(f"poll {attempt}: HTTP {e.code}")
        time.sleep(20)
    raise SystemExit("TIMEOUT: Artikel nicht live geworden")


def indexnow(urls):
    key = fetch(f"{BASE}/indexnow-key.txt").strip()
    payload = json.dumps({
        "host": "zuhausebleiben-kompass.de",
        "key": key,
        "keyLocation": f"{BASE}/indexnow-key.txt",
        "urlList": urls,
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.indexnow.org/IndexNow",
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow HTTP {r.status} ({len(urls)} URLs)")
        return r.status


def main():
    html = poll_article()

    fails = []
    for p in POSITIVE_ART:
        if p not in html:
            fails.append(f"Positive fehlt: {p[:60]}")
    for p in POSITIVE_HOST:
        host_html = fetch(BASE + "/treppenlift-kosten.html")
        rel = re.search(r'<section class="related">(.*?)</section>', host_html, re.S)
        links = re.findall(r'href="https://zuhausebleiben-kompass\.de/([a-z-]+)\.html"', rel.group(1)) if rel else []
        slug = p[:-5] if p.endswith(".html") else p   # Regex-Gruppe ist der Slug OHNE .html (25.12-Bug: Dateiname vs. Slug)
        if slug not in links[:3]:
            fails.append(f"Related-Front-Slot auf treppenlift-kosten fehlt: {links}")
    for a in ABSENCE_ART:
        if a in html:
            fails.append(f"Absenz verletzt: {a[:60]}")
    if 'name="robots" content="index,follow"' not in html:
        fails.append("robots nicht index,follow")
    if 'href="https://zuhausebleiben-kompass.de/treppenlift-wartung-kosten.html"' not in html:
        fails.append("canonical falsch")
    sm = fetch(BASE + "/sitemap.xml")
    n = sm.count("<loc>")
    if "treppenlift-wartung-kosten.html" not in sm:
        fails.append("Artikel fehlt in Sitemap")
    if n != 72:
        fails.append(f"Sitemap {n} locs, erwartet 72")
    llms = fetch(BASE + "/llms-full.txt")
    if "treppenlift-wartung-kosten.html" not in llms or "# Treppenlift-Wartung: Kosten, Intervall und Pflichten" not in llms:
        fails.append("llms-full Eintrag unvollständig")
    rss = fetch(BASE + "/rss.xml")
    if rss.count("<item>") != 50:   # 28.12: wc-hoeher-setzen ist der 50. Ratgeber; Konstante nachgezogen (Nachricht sagte 50, Vergleich pruefte 49)
        fails.append(f"RSS {rss.count('<item>')} items, erwartet 50")

    if fails:
        print(f"{len(fails)} FAILS:")
        for f in fails:
            print("  FAIL", f)
        sys.exit(1)

    print("robots: index,follow, canonical ok")
    print(f"sitemap locs: {n}")
    print("llms-full/RSS ok")
    print("ALL PASS — Deploy live, Readback vollständig.")
    indexnow([BASE + ART, BASE + "/"])
    print("IndexNow nachgereicht.")


if __name__ == "__main__":
    main()
