#!/usr/bin/env python3
"""Content-Gate: ueberbrueckungsbetrag-pflegekasse.json vs LAUNCH-dist HTML.

Läuft NACH `npm run build:launch`. Prüft: alle JSON-Keys im gebauten HTML
(intro, sections.paragraphs/bullets/table.headers/rows/note/paragraphs_after,
faqs, image.alt/caption), Related-Links (3, Config-Reihenfolge), Early-CTA
(specialMap-Label + absoluter Ziel-Link), Inline-Link §7, JSON-LD, robots
index,follow, Sitemap-Eintrag, llms-full-Fragmente, Kernzahlen live, Absenzen
(Partner-Marker 0x, alte Zahlen 0x, Em-Dash im Artikelkörper 0x).
"""
import html as html_mod
import json
import pathlib
import re
import sys
from html import unescape

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SLUG = "ueberbrueckungsbetrag-pflegekasse"
ART = ROOT / f"content-ready/{SLUG}.json"
CL = json.loads((ROOT / "data/cross-links.json").read_text(encoding="utf-8"))

passed, fails = 0, []


def check(name, ok, extra=""):
    global passed
    if ok:
        passed += 1
        print(f"PASS {name}")
    else:
        fails.append(f"{name}: {extra}")
        print(f"FAIL {name}" + (f" — {extra}" if extra else ""))


def strip_html(h):
    h = re.sub(r"<sup[^>]*>.*?</sup>", " ", h, flags=re.S)  # citation sup incl. anchor
    h = re.sub(r"<[^>]+>", " ", h)
    h = unescape(h)
    h = re.sub(r"\s+", " ", h)
    h = re.sub(r"\s+([.,;:!?])", r"\1", h)  # renderer leaves space before punctuation
    return h


def norm_json(s):
    s = re.sub(r"\[(\d+)\]", " ", s)  # citations gone on the HTML side
    s = re.sub(r"\[([^]]+)\]\(([^)]+)\)", r"\1", s)  # markdown link -> link text
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([.,;:!?])", r"\1", s)
    return s.strip()


a = json.loads(ART.read_text(encoding="utf-8"))
raw = (DIST / f"{SLUG}.html").read_text(encoding="utf-8")
text = strip_html(raw)

# 1) JSON-vs-HTML über alle Keys
for i, p in enumerate(a["intro"]):
    check(f"intro[{i}] im HTML", norm_json(p) in text)
for si, s in enumerate(a["sections"], 1):
    check(f"abschnitt-{si} heading im HTML", norm_json(s["heading"]) in text)
    for pi, p in enumerate(s.get("paragraphs", [])):
        check(f"abschnitt-{si}.p{pi} im HTML", norm_json(p) in text)
    for bi, b in enumerate(s.get("bullets", [])):
        check(f"abschnitt-{si}.b{bi} im HTML", norm_json(b) in text)
    for pi, p in enumerate(s.get("paragraphs_after", [])):
        check(f"abschnitt-{si}.pa{pi} im HTML", norm_json(p) in text)
    t = s.get("table")
    if t:
        for h in t["headers"]:
            check(f"abschnitt-{si} th im HTML", norm_json(h) in text)
        for ri, row in enumerate(t["rows"]):
            for ci, cell in enumerate(row):
                check(f"abschnitt-{si} r{ri}c{ci} im HTML", norm_json(cell) in text)
        if "note" in t:
            check(f"abschnitt-{si} table.note im HTML (tbl-cap)", norm_json(t["note"]) in text and "tbl-cap" in raw)
for fi, f in enumerate(a["faqs"]):
    check(f"faq[{fi}] Frage im HTML", norm_json(f["question"]) in text)
    check(f"faq[{fi}] Antwort im HTML", norm_json(f["answer"]) in text)
check("image.alt im HTML", norm_json(a["image"]["alt"]) in raw)
check("image.caption im HTML", norm_json(a["image"]["caption"]) in text)

# 2) Related-Links: 3, Config-Reihenfolge (Segment NON-greedy bis zum ersten </section> — Footer-Falle)
cfg = CL["links"].get(SLUG, [])
m = re.search(r'class="related">(.*?)</section>', raw, re.S)
check("related section vorhanden", bool(m))
if m:
    seg = m.group(1)
    hrefs = re.findall(r'href="([^"]+)"', seg)
    want = [f"https://zuhausebleiben-kompass.de/{t}.html" for t in cfg]
    check("related count == 3", len(hrefs) == 3, str(len(hrefs)))
    check("related order == config", hrefs[:len(want)] == want, f"{hrefs} vs {want}")

# 3) Early-CTA (specialMap)
check("Early-CTA Label", "Verhinderungspflege und Tagespflege im Überblick" in raw)
check("Early-CTA Ziel absolut", f'href="https://zuhausebleiben-kompass.de/verhinderungspflege-tagespflege-ueberblick.html"' in raw)

# 4) Inline-Link §7 (Whitelist-Ziel)
check("inline link hausnotruf-uebernahme", "/hausnotruf-uebernahme-pflegekasse.html" in raw)

# 5) JSON-LD
ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
ok_types = False
for block in ld:
    try:
        g = json.loads(block).get("@graph", [])
        types = [n.get("@type") for n in g]
        if "Article" in types and "BreadcrumbList" in types:
            ok_types = True
    except Exception:
        pass
check("JSON-LD Article+Breadcrumb parse", ok_types)

# 6) robots + Sitemap + llms-full
check("robots index,follow", '<meta name="robots" content="index,follow"' in raw)
sm = (DIST / "sitemap.xml").read_text(encoding="utf-8")
check("sitemap enthält Slug", f"/{SLUG}.html" in sm)
lf = (DIST / "llms-full.txt").read_text(encoding="utf-8")
check("llms-full: erster Abschnitt", norm_json(a["sections"][0]["heading"]) in lf)
check("llms-full: erster Absatz", norm_json(re.sub(r"\[(\d+)\]", " ", a["intro"][0]))[:80] in lf)
check("llms-full: Tabelle im Korpus", norm_json(a["sections"][1]["table"]["headers"][0]) in lf)
check("llms-full: erste FAQ", norm_json(a["faqs"][0]["question"]) in lf)

# 7) Kernzahlen live im HTML
for needle in ["3.539 Euro", "1.100", "1.650", "2.375", "3.000",
               "1. Januar 2027", "1. Januar 2028", "30. Juni 2028",
               "Gemeinsamer Jahresbetrag"]:
    check(f"HTML needle: {needle}", needle in text)

# 8) Absenzen — scope: Artikelkörper BIS zur Related-Sektion (Renderer-Chrome: ' — geprüft'-Zeilen
#    der Quellenliste + Title-Suffix nutzen U+2014 sitewide; Artikel-JSON-Gate prüft 0x em-dash)
sec_start = raw.find('<main')
rel_start = raw.find('class="related"')
src_start = raw.find('id="source-1"')
end = min(x for x in (rel_start, src_start, len(raw)) if x > sec_start)
scope = raw[sec_start:end] if sec_start >= 0 else raw
body_txt = strip_html(scope)
for absent in ["Kurzzeitpflege-Zuschlag", "2.137", "1.612", "4.180", "awin1.com", "rel=\"sponsored\"", "\u2014"]:
    check(f"HTML absence 0x: {absent!r}", absent not in body_txt)

print(f"\nCONTENT: {passed} PASS / {len(fails)} FAIL")
sys.exit(1 if fails else 0)
