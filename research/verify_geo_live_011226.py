#!/usr/bin/env python3
"""Live-Readback der beiden Geo-Commits vom 01.12.2026 auf der öffentlichen URL.

Abgedeckte Commits (CI je success, Deploy 08:37/06:51 UTC):
  - 714ea0f  treppenlift-kosten: statischer Rechner-Block
  - e79c537  hausnotruf-kosten-anbieter-vergleich: per-Anbieter-Tabelle
             mit Abrufdatum + Pflegegrad-Tabelle PG1-5 + FAQ Zuschuss je Pflegegrad
Der IndexNow-Batch 8 (indexnow_badumbau_gsc_011226.py) hatte diese beiden URLs
NICHT abgedeckt → Nachreichung via research/indexnow_geo_011226.py.
"""
import json
import pathlib
import re
import sys
import urllib.request

BASE = "https://zuhausebleiben-kompass.de"
ROOT = pathlib.Path(__file__).resolve().parent.parent

PAGES = {
    "treppenlift-kosten": {
        "needles": [
            "Treppenlift-Kostenrechner: Was bleibt vom Ab-Preis nach dem Pflegekassen-Zuschuss?",
            "Dieser statische Kostenrechner zeigt an zwei Beispielrechnungen",
            "Es bleibt ein Beispielmodell: kein Angebot, kein Aufmaß und keine Förderzusage.",
            "5300 EUR",
            "10000 EUR",
            "minus 4180 EUR",
            "1120 EUR",
            "5820 EUR",
            "Rechenposition im Beispiel",
            "Statische Beispielrechnung auf Basis der im Artikel belegten Zahlen (Herstellerangaben vom 14.10.2026, § 40 Absatz 4 SGB XI); keine Preisangabe für Ihre Treppe und kein Angebot.",
            "Worauf es ankommt: 1) Ab-Preise gelten für beworbene Modellkonfigurationen",
            "die Pflegekasse entscheidet über Ihren Antrag.",
            "Reichen Sie den Kostenvoranschlag vor der Maßnahme ein und warten Sie die Bewilligung ab, wie die Verbraucherzentrale empfiehlt",
            "Wartung, Verbrauch und Zusatzarbeiten",
        ],
        "absences": [],
    },
    "hausnotruf-kosten-anbieter-vergleich": {
        "needles": [
            "Art der Angabe & Abrufdatum",
            "Malteser Hausnotruf",
            "Herstellerangabe, 04.11.2026.",
            "meist 27 bis 40 Euro monatlich",
            "Regionale Träger (DRK, Johanniter, ASB)",
            "Alle Angaben geprüft im November 2026; Herstellerangaben sind Marketing des jeweiligen Anbieters, kein Produkttest",
            "Pflegegrad 1",
            "Pflegegrad 2",
            "Pflegegrad 3",
            "Pflegegrad 4",
            "Pflegegrad 5",
            "nicht pauschal zugesichert",
            "bis zu 27 Euro monatlich netto",
            "Die Höhe ist pflegegrad-unabhängig: von Pflegegrad 2 bis 5 bleibt es bei bis zu 27 Euro monatlich netto, Stand seit dem 1. April 2026, geprüft am 04.11.2026.",
            "Hausnotruf: Gilt der Zuschuss bei jedem Pflegegrad?",
            "Rechtsgrundlage ist § 40 SGB XI, weil der Hausnotruf zu den technischen Pflegehilfsmitteln zählt.",
            "Anbieter muss Pflegekassen-Vertragspartner sein.",
            "Kündigung zum Monatsende, Frist ein Monat",
        ],
        "absences": [
            # Alt-Prosa, die e79c537 ersetzte (Absenz = Update wirklich live)
            "bewirbt der Malteser Hausnotruf mit monatlichem Fixpreis",
            "Ein Pflegegrad muss vorliegen",
        ],
    },
}


def fetch(url):
    with urllib.request.urlopen(url, timeout=15) as r:
        return r.status, r.read().decode("utf-8", errors="replace")


def clean(s):
    # Zitat-Anker komplett raus (<sup class="cite"><a …>[n]</a></sup>), dann Tags
    s = re.sub(r"<sup[^>]*>.*?</sup>", "", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = (
        s.replace("&amp;", "&")
        .replace("&quot;", '"')
        .replace("&#160;", " ")
        .replace("&nbsp;", " ")
    )
    return re.sub(r"\s+", " ", s)


passed, fails = 0, []


def check(name, ok, extra=""):
    global passed
    if ok:
        passed += 1
        print(f"  PASS {name}")
    else:
        fails.append(f"{name}: {extra}")
        print(f"  FAIL {name} {extra}")


for slug, spec in PAGES.items():
    print(f"\n== {slug}.html ==")
    try:
        status, raw = fetch(f"{BASE}/{slug}.html")
    except Exception as e:
        check("HTTP 200", False, str(e))
        continue
    check("HTTP 200", status == 200, str(status))
    check("robots index,follow", "index,follow" in raw)
    check("canonical vorhanden", 'rel="canonical"' in raw)
    page = clean(raw)
    for n in spec["needles"]:
        check(f"live [{n[:38]}...]", n in page)
    for n in spec["absences"]:
        check(f"Abwesenheit 0x [{n[:38]}...]", n not in page)

    # Struktur-Pins gegen das freigegebene JSON (Renderer-Drop-Guard)
    d = json.loads((ROOT / "content-ready" / f"{slug}.json").read_text(encoding="utf-8"))
    n_src = len(d.get("sources", []))
    got_src = raw.count('id="source-')
    check(f"source-Anker == JSON ({n_src})", got_src == n_src, str(got_src))
    n_faq = len(d.get("faqs", []))
    got_faq = raw.count("<details>")
    check(f"FAQ == JSON ({n_faq})", got_faq == n_faq, str(got_faq))
    n_tab = sum(1 for s in d.get("sections", []) if s.get("table"))
    got_tab = raw.count("<table")
    check(f"Tabellen == JSON ({n_tab})", got_tab == n_tab, str(got_tab))

    # IndexNow-Sichtbarkeit: Sitemap enthaelt beide Slugs (Live)
    try:
        _, sitemap = fetch(f"{BASE}/sitemap.xml")
        check("sitemap 200 + slug", slug in sitemap)
        got_locs = len(re.findall(r"<loc>", sitemap))
        check("sitemap 63 locs", got_locs == 63, str(got_locs))
    except Exception as e:
        check("sitemap", False, str(e))

# RSS-Pin: 44 Items (kein neuer Artikel heute, nur Updates)
_, rss = fetch(f"{BASE}/rss.xml")
got_rss = len(re.findall(r"<item>", rss))
check("rss 44 items", got_rss == 44, str(got_rss))

# llms-full.txt spiegelt den Rechner-Block (Geo-Commits touched llms-full)
_, llmsfull = fetch(f"{BASE}/llms-full.txt")
check("llms-full enthaelt Kostenrechner-Heading", "Treppenlift-Kostenrechner" in llmsfull)
check(
    "llms-full enthaelt PG-FAQ",
    "Hausnotruf: Gilt der Zuschuss bei jedem Pflegegrad?" in llmsfull,
)

print(f"\nERGEBNIS: {passed} PASS, {len(fails)} FAIL")
if fails:
    print("\n".join("  - " + f for f in fails))
    sys.exit(1)
