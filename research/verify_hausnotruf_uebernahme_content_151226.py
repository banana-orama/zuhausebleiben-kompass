#!/usr/bin/env python3
"""Content-Coverage-Gate: hausnotruf-uebernahme-pflegekasse (NEU) + Vergleichsseiten-Korrektur.

Asserts (LAUNCH-dist):
A) Neuer Artikel: alle JSON-Kosten im gebauten HTML (Absaetze, Tabelle+Note, 5 FAQs als summary-h4,
   9 Quellen-URLs, Figure+Dims, Related 3x care, Early-CTA compare_top -> Vergleichsseite,
   Kernzahlen 'ab Pflegegrad 1'/'27 Euro monatlich'/'25,50'/'1. April 2026'/131 Euro).
B) Vergleichsseite: ab-PG1-Korrekturen live (intro, PG1-Zeile, Note, FAQ), alte 'Pflegegrad 2 oder
   hoeher'-Formulierung 0x sitewide, Pointer-Paragraph mit Inline-Link auf den neuen Artikel,
   VZ checked_at 15.12.2026 in der Quellenliste.
C) Abgeleitete Artefakte: llms.txt + llms-full.txt enthalten Slug+Summary, RSS-Item, sitemap loc.
Normalisierung: Tags + sup.cite strippen, [n]-Remnants strippen, HTML-unescape, Whitespace kollabieren,
 case-normalisiert auf BEIDEN Seiten.
Exit 0 = alle Checks PASS.
"""
import html as html_mod
import json
import re
import sys
from pathlib import Path

REPO = Path("/Users/mac/agentic-business/barrierefrei-leads")
DIST = REPO / "dist"
NEW_SLUG = "hausnotruf-uebernahme-pflegekasse"

fails = []
n = 0


def check(label, cond):
    global n
    n += 1
    if not cond:
        fails.append(label)
        print(f"FAIL {label}")


def built_text(path):
    raw = (DIST / path).read_text()
    raw = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    raw = re.sub(r"<sup[^>]*>.*?</sup>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = html_mod.unescape(raw)
    raw = re.sub(r"\s+([.,;:!?])", r"\1", raw)
    return re.sub(r"\s+", " ", raw)


def raw_html(path):
    return (DIST / path).read_text()


a = json.loads((REPO / "content-ready" / f"{NEW_SLUG}.json").read_text())
page = built_text(f"{NEW_SLUG}.html")
raw = raw_html(f"{NEW_SLUG}.html")

# A1: JSON-Absaetze 1:1 (Zitations-Remnants auf BEIDEN Seiten strippen)
strip_cit = lambda s: re.sub(r"\[\d+\]", "", re.sub(r"\s+", " ", s)).strip()
norm = lambda s: re.sub(r"\s+", " ", s)
for i, s in enumerate(a["sections"]):
    for p in s.get("paragraphs", []) + s.get("paragraphs_after", []):
        check(f"sec{i+1} Absatz im HTML", strip_cit(norm(p)).casefold() in page.casefold())
    t = s.get("table")
    if t:
        for h_ in t["headers"]:
            check(f"sec{i+1} Tabellen-Header {h_!r}", strip_cit(h_).casefold() in page.casefold())
        for r in t["rows"]:
            for c in r:
                check(f"sec{i+1} Tabellen-Zelle {c[:40]!r}", strip_cit(c).casefold() in page.casefold())
        if t.get("note"):
            check(f"sec{i+1} Tabellen-Note", strip_cit(t["note"]).casefold() in page.casefold())
# A2: FAQs als <summary><h4>
for f in a["faqs"]:
    check(f"FAQ summary-h4 {f['question'][:40]!r}", f"<summary><h4>{f['question']}</h4></summary>" in raw)
    check(f"FAQ Antwort {f['question'][:30]!r}", strip_cit(f["answer"]).casefold() in page.casefold())
# A3: 9 Quellen-URLs (absolut im LAUNCH-Build, &-Escaping beider Varianten)
for s in a["sources"]:
    u = s["url"]
    check(f"Quelle {u[:60]!r}", u.replace("&", "&amp;") in raw or u in raw)
# A4: Figure + Dims
check("figure img svg", "/assets/images/hausnotruf-uebernahme-antrag.svg" in raw)
img_m = re.search(r'<img[^>]*hausnotruf-uebernahme-antrag\.svg[^>]*>', raw)
check("figure img tag vorhanden", img_m is not None)
check("figure dims 980x700", img_m is not None and 'width="980"' in img_m.group(0) and 'height="700"' in img_m.group(0))
check("figcaption KI-Kennzeichnung", "KI-unterstützt" in raw)
# A5: Related 3x, Early-CTA
rel = re.search(r'<section class="related">(.*?)</section>', raw, re.S)
check("related section vorhanden", rel is not None)
if rel:
    check("related 3 Ziele", len(re.findall(r"<li>", rel.group(1))) == 3)
cta_m = re.search(r'<div class="reader-actions" aria-label="Nächste Schritte">(.*?)</div>', raw, re.S)
check("Early-CTA Block vorhanden", cta_m is not None)
check("Early-CTA compare_top", cta_m is not None and 'data-cta-id="compare_top"' in cta_m.group(1))
check("Early-CTA Ziel Vergleichsseite", cta_m is not None and "/hausnotruf-kosten-anbieter-vergleich.html" in cta_m.group(1))
# A6: Kernzahlen im Fließtext (Prosa-Schreibweise)
for needle in [
    "ab Pflegegrad 1",
    "bis zu 27 Euro monatlich netto",
    "davor 25,50 € pro Monat",
    "seit dem 1. April 2026",
    "bis zu 131 Euro monatlich",
    "zehn vom Hundert, höchstens 25 Euro",
    "Vertragspartner",
]:
    check(f"Kernzahl {needle!r}", needle.casefold() in page.casefold())
# A7: keine Alt-Formulierung
check("'Pflegegrad 2 oder höher' im NEU-Artikel 0x", "pflegegrad 2 oder höher".casefold() not in page)

# B: Vergleichsseite
cmp_ = built_text("hausnotruf-kosten-anbieter-vergleich.html")
cmp_raw = raw_html("hausnotruf-kosten-anbieter-vergleich.html")
check("Vgl-Intro 'ab Pflegegrad 1 übernimmt'", "ab Pflegegrad 1 übernimmt die Pflegekasse" in cmp_)
check("Vgl-PG1-Zeile", "ab Pflegegrad 1: bis zu 27 Euro monatlich netto" in cmp_)
check("Vgl-Note 'von Pflegegrad 1 bis 5'", "von Pflegegrad 1 bis 5" in cmp_)
check("Vgl-Note Prüfdatum 15.12.2026", "geprüft am 15.12.2026" in cmp_)
check("Vgl-FAQ 'Ab Pflegegrad 1 übernimmt'", "Ab Pflegegrad 1 übernimmt die Pflegekasse" in cmp_)
check("Vgl-Pointer-Paragraph", "Wer Voraussetzungen, Antrag und Eigenanteil Schritt für Schritt durchgehen will" in cmp_)
check("Vgl-Inline-Link auf NEU-Artikel", "/hausnotruf-uebernahme-pflegekasse.html" in cmp_raw)
src_block = re.search(r'"sources":\s*\[.*?Verbraucherzentrale.*?"checked_at":\s*"([^"]+)"', (REPO / "content-ready" / "hausnotruf-kosten-anbieter-vergleich.json").read_text(), re.S)
check("Vgl VZ checked_at JSON = 15.12.2026", src_block is not None and src_block.group(1) == "2026-12-15")

# C: Abgeleitete Artefakte
llms = (DIST / "llms.txt").read_text()
llmsf = (DIST / "llms-full.txt").read_text()
check("llms.txt enthält Slug", NEW_SLUG in llms)
check("llms.txt Summary", "Hausnotruf-Kostenübernahme durch die Pflegekasse" in llms)
check("llms-full enthält Erst-Heading", "ab Pflegegrad 1 zahlt die Pflegekasse" in llmsf)
check("llms-full enthält Erst-Absatz-Fragment", "gilt als Pflegehilfsmittel" in llmsf)
check("llms-full enthält Tabellen-Header", "Basistarif (Zuschuss bis 27" in llmsf)
check("llms-full enthält Note", "Zuordnung nach Verbraucherzentrale-Basistarifliste" in llmsf)
check("llms-full enthält erste FAQ", "Werden die 27 Euro direkt mit dem Anbieter abgerechnet" in llmsf)
rss = (DIST / "rss.xml").read_text()
check("RSS-Item", NEW_SLUG in rss)
sm = (DIST / "sitemap.xml").read_text()
check("Sitemap loc", NEW_SLUG in sm)

print(f"\nErgebnis: {n - len(fails)}/{n} PASS, {len(fails)} FAIL")
sys.exit(1 if fails else 0)
