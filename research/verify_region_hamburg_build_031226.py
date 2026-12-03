#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Content-Gate Region Hamburg (03.12.2026) — gegen LAUNCH-dist.

Checks:
1. Struktur: robots index,follow, canonical, title/h1/desc + og-Spiegel, Quellenstand,
   14x geprüft 2026-12-03, 6 FAQs, 14 Quellen-URLs, Related/CTA-Targets absolut, print-button.
2. JSON-vs-HTML-Vollständigkeit: JEDE Content-Zeichenkette aus dem Region-JSON
   (leads, sections[].p, bullets, table head/rows/note, faqs, standLine, cta-Labels,
   teaser) muss im gebauten HTML auftreten (Renderer-Drop-Fehlerklasse).
3. Kern-Verbatim-Needles (Prosa-Schreibweise) inkl. aller Baustein-Beträge.
4. Absenzen: Pflegekassen-Beträge, fremde Landesprogramm-Zahlen, Partner-Marker,
   U+00AD, CJK-Zeichen, Entwurfs-Artefakte ([wird], Bausteinpärchen, "two Stufen").
5. Hub: noindex, 8-Regionen-Prosa + Hamburg-Karte + Teaser, alte 7-Regionen-Prosa 0x.
6. Sitemap exakt 8 Region-URLs inkl. hamburg, kein Hub, Platzhalter draußen.
7. RSS unverändert (44 Items).
Exit != 0 bei FAIL.
"""
import html as html_mod
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
BASE = "https://zuhausebleiben-kompass.de"

PASSED = 0
FAILED = 0


def ok(label, cond, detail=""):
    global PASSED, FAILED
    if cond:
        PASSED += 1
        print("PASS", label)
    else:
        FAILED += 1
        print("FAIL", label, str(detail)[:160])


def read(path):
    with open(os.path.join(DIST, path), encoding="utf-8") as f:
        return f.read()


def clean(s):
    s = html_mod.unescape(s)
    s = re.sub(r"<script[\s\S]*?</script>", " ", s, flags=re.I)
    s = re.sub(r"<style[\s\S]*?</style>", " ", s, flags=re.I)
    s = re.sub(r"<sup[^>]*>.*?</sup>", " ", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("\u00ad", "").replace("\u00a0", " ").replace("\u202f", " ")
    s = re.sub(r"\s+", " ", s)
    return s


page_raw = read("region/hamburg.html")
page = clean(page_raw)
page = re.sub(r"\s+([.,;:!?])", r"\1", page)
pn = page.lower()
d = json.load(open(os.path.join(ROOT, "data", "region-hamburg.json"), encoding="utf-8"))

# --- 1. Struktur ---
ok("robots index,follow", '<meta name="robots" content="index,follow"' in page_raw)
ok("canonical", 'href="%s/region/hamburg.html"' % BASE in page_raw.replace("&amp;", "&"))
ok("title", "<title>%s — ZuhauseBleiben Kompass</title>" % d["title"] in page_raw)
ok("title-len<=65", len(d["title"] + " — ZuhauseBleiben Kompass") <= 65, len(d["title"] + " — ZuhauseBleiben Kompass"))
ok("desc-len<=160", len(d["description"]) <= 160, len(d["description"]))
ok("desc meta", 'name="description" content="%s"' % d["description"] in page_raw)
ok("og:title Spiegel", 'property="og:title" content="%s — ZuhauseBleiben Kompass"' % d["title"] in page_raw)
ok("h1", "<h1>%s</h1>" % d["h1"] in page_raw)
ok("quellenstand", "Quellenstand: 2026-12-03" in page)
ok("geprueft 14x", page.count("geprüft 2026-12-03") == 14, str(page.count("geprüft 2026-12-03")))
ok("print-button", "Diese Seite drucken" in page_raw)
ok("ki-kennzeichnung", "Mit KI-Unterstützung erstellt" in page)
ok("10 sections", len(d["sections"]) == 10, len(d["sections"]))
ok("h2 count 18 (10 Sektionen + Early + 3 CTA + FAQ/Quellen/Related + Form)", page_raw.count("<h2") == 18, page_raw.count("<h2"))

# --- 2. JSON-vs-HTML-Vollständigkeit ---
def walk(x, skip_keys=()):
    if isinstance(x, dict):
        for k, i in x.items():
            if k not in skip_keys:
                yield from walk(i, skip_keys)
    elif isinstance(x, list):
        for i in x:
            yield from walk(i, skip_keys)
    elif isinstance(x, str):
        yield x

missing = []
all_strings = list(walk(d, skip_keys=("teaser", "slug", "url", "description", "title")))
for s in all_strings:
    c = clean(s).strip()
    c = re.sub(r"\s+([.,;:!?])", r"\1", c)
    if c and c not in page:
        missing.append(s)
ok("json-keys-in-html (%d Strings)" % len(all_strings), not missing, missing[:3])
hub_pre = clean(read("regional.html"))
ok("hub-teaser-json", clean(d["teaser"]) in hub_pre)

# --- 3. Kern-Verbatim-Needles ---
NEEDLES = [
    "Barrierefreier Umbau von selbstgenutzten Eigenheimen",
    "Zuschüsse für verschiedene Einzel-Maßnahmen zwischen 3.000 € und 20.000 €",
    "Gültig ab 1. Januar 2026",
    "Förderanträge sind vor Baubeginn einzureichen. Eine Förderung ist ausgeschlossen, wenn vor einer schriftlichen Zustimmung der IFB Hamburg mit Baumaßnahmen begonnen worden ist.",
    "Der Zuschuss wird ausgezahlt, wenn die Maßnahme abgeschlossen ist",
    "Bei diesem Förderprogramm wird keine Verwaltungsgebühr für die Bewilligung und Amtshandlungen im Rahmen der Verwaltung der Fördermittel gemäß der Gebührenordnung für die Hamburgische Investitions- und Förderbank erhoben",
    "Es gibt keinen Rechtsanspruch auf Gewährung von Fördermitteln.",
    "Anträge können vom Eigentümer oder Erbbauberechtigten gestellt werden.",
    "Zusätzlich zur Förderung nach diesen Grundsätzen kann eine Kostenerstattung Dritter, z. B. der Pflegekasse, in Anspruch genommen werden.",
    "für ein Geschoss mit Sitz für eine gerade Treppe im Innenbereich des Gebäudes",
    "für ein Geschoss mit Sitz für eine gewendelte Treppe im Innenbereich des Gebäudes",
    "für jedes weitere Geschoss bei gerader Treppe",
    "für jedes weitere Geschoss bei gewendelter Treppe",
    "Treppenlift mit Plattform",
    "Erstmalige barrierefreie Erschließung einer Eigentumswohnung durch eine Aufzugsanlage",
    "Das Gesamteinkommen des Haushalts darf die Einkommensgrenze nach § 8 HmbWoFG um bis zu 70 % (1. Förderstufe) oder bis zu 100 % (2. Förderstufe) überschreiten.",
    "beträgt die Förderhöhe maximal 70 % der Förderhöhen für die 1. Stufe.",
    "Mieter können den Zuschuss nicht beantragen.",
    "Einbau eines Treppenliftes",
    "Mietpreis- und Belegungsbindung bei voller Zuschusshöhe oder Mietpreisbindung bei halbierter Zuschusshöhe.",
    "Die Laufzeit der Bindung/en beträgt in beiden Fällen 10 Jahre.",
    "Für die Gewährung von Leistungen der Eingliederungshilfe sind in Hamburg unterschiedliche Stellen zuständig",
    "Antragsfrist: Keine",
    "Die Pflegestützpunkte sind die zentralen Beratungsstellen rund um das Thema Pflege.",
    "Leistungen für Wohnraum",
    "Die Leistungen umfassen Leistungen für die Beschaffung, den Umbau, die Ausstattung und die Erhaltung von Wohnraum",
    "Barrierereduzierung, E-Mobilität, Einbruchsschutz und Steckersolargeräte",
    "nicht zugemutet werden kann",
    "Eine zum Nachteil des Mieters abweichende Vereinbarung ist unwirksam.",
    "Diesen Zuschuss können Sie nicht mehr beantragen.",
    "Sollten im Jahr 2027 erneut Bundesmittel für barrierereduzierende Maßnahmen bereitgestellt werden, wird eine Antragstellung wieder möglich sein.",
    "bis zu 50.000 Euro je Wohneinheit",
    "Treppenlifte, Senkrecht-, Hebe- oder Plattformlifte installieren",
    "vor dem Abschluss von Lieferungs- oder Leistungsverträgen",
    "mit dem Kredit der KfW gefördert werden.",
    "6.230 €",
    "16.480 €",
    "3.100 €",
    "6.110 €",
    "12.360 €",
    "8.750 €",
    "12.000 €",
    "20.400 €",
    "4.000 Euro",
    "Freibetrag von 4.000 Euro abgesetzt",
    "geprüft am 03.12.2026",
]
for n in NEEDLES:
    ok("needle: " + n[:52], n.lower() in pn)

# Ehrlichkeit: Bausteine = keine Auszahlungszusage
ok("ehrk: bausteine-keine-zusage", "Die Tabellenbeträge sind keine Auszahlungszusage" in page)
ok("ehrk: mieter-ausschluss", "Mieter können den Zuschuss nicht beantragen." in page)

# --- 4. Absenzen ---
for bad in ["4.180", "16.720", "17.500", "12.500", "6.250", "220.000", "23.540", "198.000",
            "Niedersachsenbüro", "WIBank", "L-Bank", "Friedrichshafen", "RLPaBaWo", "NBank",
            "awin1.com", 'rel="sponsored"', ">Anzeige<", "\u00ad",
            "措施", "Bausteinpärchen", "[wird]", "two Stufen", "als的措施liste"]:
    ok("absenz: " + repr(bad[:22]), bad not in page_raw)

# --- 5. Hub ---
hub_raw = read("regional.html")
hub = clean(hub_raw)
ok("hub noindex", 'content="noindex,follow"' in hub_raw)
ok("hub prose 8 regionen", "Mecklenburg-Vorpommern und Hamburg sind als erste Regionen vollständig recherchiert" in hub)
ok("hub desc 8 regionen", "NRW, Bayern, Sachsen, Baden-Württemberg, Hessen, Niedersachsen, Mecklenburg-Vorpommern und Hamburg sind ausgebaut; weitere folgen." in hub_raw)
ok("hub card hamburg", "/region/hamburg.html" in hub_raw)
ok("hub teaser hamburg", "Achte ausführlich recherchierte Region" in hub)
ok("hub alte 7-prosa 0x", "Niedersachsen und Mecklenburg-Vorpommern sind als erste Regionen vollständig recherchiert" not in hub)
ok("hub alte desc 0x", "Niedersachsen und Mecklenburg-Vorpommern sind ausgebaut; weitere folgen." not in hub_raw)

# --- 6. Sitemap ---
sm = read("sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
regions = [u for u in locs if "/region/" in u]
ok("sitemap 8 regionen", len(regions) == 8, str(regions))
ok("sitemap hamburg drin", any(u.endswith("/region/hamburg.html") for u in locs))
ok("sitemap ohne hub", not any("/regional.html" in u for u in locs))
ok("sitemap ohne platzhalter", not any(h in u for u in regions for h in ["berlin", "rheinland-pfalz", "schleswig-holstein", "thueringen", "brandenburg", "bremen", "saarland"]))
robots_berlin = read("region/berlin.html")
ok("platzhalter berlin noindex", 'content="noindex,follow"' in robots_berlin)

# --- 7. RSS unverändert (44 Artikel) ---
rss = read("rss.xml")
items = len(re.findall(r"<item>", rss))
ok("rss item count 44", items == 44, str(items))

# --- 8. Keine Partner-Marker auf der neuen Seite ---
ok("0 partner marker hamburg", "data-partner-placement" not in page_raw)

# --- 9. CTA-/Related-Ziele (absolute URLs) ---
for target in ["/treppenlift-zuschuss.html", "/wohnumfeldverbesserung-beantragen.html",
               "/treppenlift-mietwohnung.html", "/treppenlift-foerderung-ohne-pflegegrad.html",
               "/treppenlift-kosten.html"]:
    ok("ziel: " + target, ('href="%s%s"' % (BASE, target)) in page_raw)

print("\nERGEBNIS: %d PASS / %d FAIL" % (PASSED, FAILED))
sys.exit(1 if FAILED else 0)
