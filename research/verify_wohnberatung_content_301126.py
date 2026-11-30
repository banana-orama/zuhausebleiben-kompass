#!/usr/bin/env python3
"""Content-Support-Gate Briefing 11 (Wohnberatung) — LAUNCH-dist 30.11.2026.

Prüft gegen dist/wohnberatung-anlaufstellen.html:
1. ROBOTS/CANONICAL: index,follow (Launch-Modus), Canonical, kein noindex.
2. TITLE/DESC: Längen, Eindeutigkeit der Meta-Struktur.
3. JSON-vs-HTML-VOLLSTÄNDIGKEIT (Renderer-Drop-Klasse):
   h1, intro-Absätze, je Section heading/paragraphs/bullets/table headers+cells+note/
   paragraphs_after, FAQ question+answer, sources (Titel+URL, geprüft-Datum), image alt+caption.
   Tag-Strip + Sup-Strip + Unescape + Whitespace-Normalisierung.
4. RELATED/CTA (Cluster-Korrektheit): Related-Sektion via <section class="related">,
   3 Links, alle care-intern (is_care inkl. wohnberatung); Early-CTA: Zur Checkliste
   (#abschnitt-6) + specialMap-Ziel wohnumfeldverbesserung.
5. ZITATIONEN: #source-1..7 Anker, sup-Zitate im Text.
6. SVG: eingebunden, Dimensionen, alt.
7. JSON-LD: Article + FAQPage parse.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
ART = json.loads((ROOT / "content-ready/wohnberatung-anlaufstellen.json").read_text(encoding="utf-8"))
raw = (DIST / "wohnberatung-anlaufstellen.html").read_text(encoding="utf-8")

fails = []


def check(label, ok, *info):
    print(("OK  " if ok else "FAIL"), label, *info)
    if not ok:
        fails.append((label, *info))


def clean_html(h):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S | re.I)
    t = re.sub(r"<sup[^>]*>.*?</sup>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t).replace("\xa0", " ").replace("\u00ad", "")
    t = re.sub(r" +([,.;:!?])", r"\1", t)  # Sup-Strip hinterlässt Leerzeichen vor Satzzeichen
    return re.sub(r"\s+", " ", t)


def norm(s):
    return re.sub(r"\s+", " ", html.unescape(s).replace("\xa0", " ").replace("\u00ad", "")).strip()


page = clean_html(raw)

# 1) Robots/Canonical
m = re.search(r'<meta name="robots" content="([^"]*)"', raw)
check("robots index,follow", bool(m) and m.group(1) == "index,follow", m.group(1) if m else None)
check("kein noindex", "noindex" not in raw)
canon = re.search(r'<link rel="canonical" href="([^"]*)"', raw)
check("canonical auf Artikel-URL", bool(canon) and canon.group(1).endswith("/wohnberatung-anlaufstellen.html"), canon.group(1) if canon else None)

# 2) Title/Desc
t = re.search(r"<title>(.*?)</title>", raw, re.S)
d = re.search(r'<meta name="description" content="([^"]*)"', raw)
title = html.unescape(t.group(1)) if t else ""
check("title == JSON.title + Suffix", title == ART["title"] + " — ZuhauseBleiben Kompass", title[:60])
check(f"title {len(title)} <= 65", len(title) <= 65)
check(f"desc {len(html.unescape(d.group(1)))} <= 160", d and len(html.unescape(d.group(1))) <= 160)

# 3) JSON-vs-HTML Vollständigkeit
def strip_cites(s):
    s = re.sub(r"\[([^\[\]]+)\]\(/[a-z0-9/\-]+\.html\)", r"\1", s)  # Inline-Links -> Label
    return re.sub(r"\[\d+\]", "", s)


missing = []
if norm(ART["h1"]) not in page:
    missing.append("h1")
for p in (ART["intro"] if isinstance(ART["intro"], list) else [ART["intro"]]):
    if norm(strip_cites(p)) not in page:
        missing.append("intro")
for i, s in enumerate(ART["sections"], 1):
    if norm(s["heading"]) not in page:
        missing.append(f"sec{i}.heading")
    for p in s.get("paragraphs", []):
        if norm(strip_cites(p)) not in page:
            missing.append(f"sec{i}.paragraph:{p[:30]}")
    for b in s.get("bullets", []):
        if norm(strip_cites(b)) not in page:
            missing.append(f"sec{i}.bullet:{b[:30]}")
    tb = s.get("table")
    if tb:
        for h in tb["headers"]:
            if norm(h) not in page:
                missing.append(f"sec{i}.th:{h[:20]}")
        for r in tb["rows"]:
            for c in r:
                if norm(strip_cites(c)) not in page:
                    missing.append(f"sec{i}.td:{c[:24]}")
        if "note" in tb and norm(tb["note"]) not in page:
            missing.append(f"sec{i}.table-note")
    for p in s.get("paragraphs_after", []):
        if norm(strip_cites(p)) not in page:
            missing.append(f"sec{i}.paragraphs_after")
for f in ART["faqs"]:
    if norm(f["question"]) not in page:
        missing.append(f"faq.q:{f['question'][:26]}")
    if norm(strip_cites(f["answer"])) not in page:
        missing.append(f"faq.a:{f['answer'][:26]}")
for s in ART["sources"]:
    if norm(s["title"]) not in page:
        missing.append(f"source.title:{s['title'][:30]}")
    check_src_url = s["url"] in raw or html.escape(s["url"], quote=True) in raw
    if not check_src_url:
        missing.append(f"source.url:{s['url'][:40]}")
    if f"geprüft {s['checked_at']}" not in page:
        missing.append(f"source.date:{s['title'][:20]}")
check(f"JSON-vs-HTML Vollständigkeit ({len(missing)} fehlend)", not missing, missing[:6])

# Zitat-Sups im Text (Renderer: <sup class="cite">)
check("zitierte Sups im HTML", len(re.findall(r'<sup class="cite">', raw)) >= 20, len(re.findall(r'<sup class="cite">', raw)))
anchors = [f'id="source-{n}"' for n in range(1, 8)]
check("source-Anker 1..7", all(a in raw for a in anchors))

# 4) Related/CTA
rel_m = re.search(r'<section class="related">(.*?)</section>', raw, re.S)
check("related-Sektion vorhanden", bool(rel_m))
if rel_m:
    rels = re.findall(r'href="(https://zuhausebleiben-kompass\.de/([a-z0-9-]+)\.html)"', rel_m.group(1))
    slugs = [r[1] for r in rels]
    care_prefix = r"^(hausnotruf|pflegegrad|hilfsmittel|rollator|verhinderungspflege|tuerbreiten|beleuchtung|wohnumfeld|wohnung-anpassen|wohnberatung)"
    check("genau 3 Related-Links", len(slugs) == 3, slugs)
    check("alle Related care-intern", all(re.match(care_prefix, s) for s in slugs), slugs)
    check("wohnumfeld im Related (Cross-Config)", "wohnumfeldverbesserung-beantragen" in slugs, slugs)

cta = {}
for anchor in re.findall(r"<a [^>]*>", raw):
    cid = re.search(r'data-cta-id="(checklist_top|compare_top)"', anchor)
    href = re.search(r'href="([^"]*)"', anchor)
    if cid and href:
        cta[cid.group(1)] = href.group(1)
check("Early-CTA 2 Ziele", len(cta) == 2, cta)
if len(cta) == 2:
    ids = dict(cta)
    check("Checkliste-Anker sec6", ids.get("checklist_top", "").endswith("#abschnitt-6"), ids.get("checklist_top"))
    check("specialMap: wohnumfeld-Zuschuss", "wohnumfeldverbesserung-beantragen" in ids.get("compare_top", ""), ids.get("compare_top"))
check("CTA-Label 'Zur Checkliste'", "Zur Checkliste" in raw)

# 5) Inline-Link wohnumfeld
inline = re.search(r'href="https://zuhausebleiben-kompass\.de/wohnumfeldverbesserung-beantragen\.html"[^>]*>Wohnumfeld-Zuschuss beantragen</a>', raw)
check("Inline-Link im Fließtext", bool(inline))

# 6) SVG
svg_m = re.search(r'<img src="https://zuhausebleiben-kompass\.de/assets/images/wohnberatung-stellen-weg\.svg" alt="([^"]{20,})" width="(\d+)" height="(\d+)"', raw)
check("SVG eingebunden mit Dimensionen", bool(svg_m), (svg_m.group(2), svg_m.group(3)) if svg_m else None)
check("SVG alt == JSON.alt", svg_m and html.unescape(svg_m.group(1)) == ART["image"]["alt"])
check("KI-Kennzeichnung im Caption", "KI-unterstützt erstellte Schema-Grafik" in page)

# 7) JSON-LD
ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
ok_ld = False
types = []
for block in ld:
    try:
        obj = json.loads(block.replace("\\u003c", "<"))
        types += [n.get("@type") for n in obj.get("@graph", [])]
        ok_ld = True
    except Exception as e:
        check("JSON-LD parse", False, str(e))
check("JSON-LD Article+Breadcrumb+FAQPage", ok_ld and set(types) >= {"Article", "BreadcrumbList", "FAQPage"}, types)

# Absenzen
for bad in ["awin1.com", "rel=\"sponsored\"", "Anzeige · Kooperation", "4.180"]:
    check(f"Absenz: {bad} 0x", bad not in raw)

print()
if fails:
    print("FAILS:", len(fails))
    sys.exit(1)
print("ALL PASS")
