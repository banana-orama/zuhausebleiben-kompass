#!/usr/bin/env python3
"""Verify-Gate: Verhinderungspflege-Refresh + PNOG-Aktualisierung (15.12.2026).

Prueft gegen LAUNCH-dist (npm run build:launch VOR diesem Script):
1. JSON-vs-HTML Coverage aller Prosa-Absaetze (inkl. neue Sektion-5-Absaetze)
2. PNOG-Needles (Betraege 1.100/1.650/2.375/3.000, 3.539, 356/608/809/999, 39b, Daten)
3. Absenzen: alte Stale-Formulierungen 0x
4. Quellenblock: 12 Quellen, alle checked_at 2026-12-15, neue URLs live im HTML
5. Sups [9]-[12] neu, [1]-[8] erhalten
6. robots/canonical, llms-full, RSS, Sitemap
"""
import json, re, sys
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
ART = DIST / "verhinderungspflege-tagespflege-ueberblick.html"
JS = ROOT / "content-ready" / "verhinderungspflege-tagespflege-ueberblick.json"

fails, checks = [], 0

def ok(cond, label):
    global checks
    checks += 1
    if not cond:
        fails.append(label)
    print(("PASS  " if cond else "FAIL  ") + label)

def clean_html(raw):
    raw = re.sub(r"<sup[^>]*>.*?</sup>", " ", raw, flags=re.S)
    raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = unescape(raw)
    raw = re.sub(r"\s+", " ", raw)
    raw = re.sub(r"\s+([.,;:!?])", r"\1", raw)
    return raw

def norm_json(s):
    s = re.sub(r"\[([0-9]+)\]", " ", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"\[(.+?)\]\((.+?)\)", r"\1", s)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([.,;:!?])", r"\1", s)
    return s.strip()

raw = ART.read_text(encoding="utf-8")
page = clean_html(raw)
d = json.loads(JS.read_text(encoding="utf-8"))

ok(len(d["sources"]) == 12, f"12 Quellen im JSON (ist {len(d['sources'])})")
ok(all(s["checked_at"] == "2026-12-15" for s in d["sources"]), "alle checked_at 2026-12-15")

# 1) Coverage: jeder Absatz im HTML
missing = []
for si, sec in enumerate(d["sections"]):
    for pi, p in enumerate(sec.get("paragraphs", [])):
        n = norm_json(p)
        if n[:80] not in page:
            missing.append(f"sec{si}.p{pi}")
    for bi, b in enumerate(sec.get("bullets", [])):
        n = norm_json(b if isinstance(b, str) else " ".join(b) if isinstance(b, list) else str(b))
        if n[:80] not in page:
            missing.append(f"sec{si}.bullet{bi}")
for fi, f in enumerate(d.get("faqs", [])):
    q = norm_json(f["question"])
    a = norm_json(f["answer"])
    if q not in page:
        missing.append(f"faq{fi}.q")
    if a[:80] not in page:
        missing.append(f"faq{fi}.a")
ok(not missing, f"JSON-vs-HTML Coverage (fehlt: {missing})")

# 2) PNOG-Needles
pnog_needles = [
    "Pflegeneuordnungsgesetz (PNOG)",
    "11. Dezember 2026",
    "18. Dezember 2026",
    "1. Januar 2027",
    "Überbrückungsbetrag",
    "1.100 Euro (Pflegegrad 2)",
    "1.650 Euro (Pflegegrad 3)",
    "2.375 Euro (Pflegegrad 4)",
    "3.000 Euro (Pflegegrad 5)",
    "39b SGB XI",
    "1. Januar 2028",
    "356 Euro bei Pflegegrad 2",
    "608 Euro bei Pflegegrad 3",
    "809 Euro bei Pflegegrad 4",
    "999 Euro bei Pflegegrad 5",
    "2029",
]
for n in pnog_needles:
    ok(n in page, f"PNOG-Needle: {n}")
ok("3.539 Euro je Kalenderjahr" in page, "geltende Rechtslage 3.539 Euro je Kalenderjahr")
ok("721 Euro bei Pflegegrad 2" in page, "Tagespflege-Höchstbetrag PG2 721 Euro")
ok("2.085 Euro bei Pflegegrad 5" in page, "Tagespflege-Höchstbetrag PG5 2.085 Euro")

# 3) Absenzen
for a in [
    "Referentenentwurf",
    "Portale berichten über Pläne der Bundesregierung",
    "16. Oktober 2026",
    "19.10.2026",
    "weitere-leistungen-und-angebote-zur-unterstuetzung-im-alltag",
]:
    ok(a.lower() not in page.lower(), f"Absenz: {a}")

# 4) Quellenblock im HTML
src_urls = [
    "https://www.gesetze-im-internet.de/sgb_11/__45b.html",
    "https://www.bundesgesundheitsministerium.de/presse/pressemitteilungen/das-aendert-sich-zum-1-juli-in-der-pflege",
    "https://dip21.bundestag.de/dip21/btd/21/096/2109687.pdf",
    "https://www.bundestag.de/dokumente/textarchiv/2026/kw50-de-pflegeneuordnung-1243524",
    "https://www.pflege.de/pflegekasse-pflegefinanzierung/pflegeleistungen/pflege-2027/",
    "https://www.gesetze-im-internet.de/sgb_11/__39.html",
    "https://www.gesetze-im-internet.de/sgb_11/__42a.html",
]
for u in src_urls:
    ok(u in raw or u in unescape(raw), f"Quellen-URL im HTML: {u}")
ok(page.count("2026-12-15") >= 12, f"checked_at-Datierung >= 12x im HTML (ist {page.count('2026-12-15')})")

# 5) Sups
for s in ["[1]", "[5]", "[7]", "[8]", "[9]", "[10]", "[11]", "[12]"]:
    ok(s in raw, f"Sup {s} im HTML")

# 6) Meta/Derivate
ok('name="robots" content="index,follow"' in raw or 'name="robots" content="index, follow"' in raw, "robots index,follow")
ok('rel="canonical" href="https://zuhausebleiben-kompass.de/verhinderungspflege-tagespflege-ueberblick.html"' in raw, "canonical")
llms = (DIST / "llms-full.txt").read_text(encoding="utf-8")
# Corpus-Eintrag des Artikels extrahieren (bis zum nächsten Eintrag) und Absenz dort scopen
mi = llms.find("verhinderungspflege-tagespflege-ueberblick")
mi2 = llms.find("verhinderungspflege-tagespflege-ueberblick", mi + 1)
seg_start = mi2 if mi2 >= 0 else mi
nxt = llms.find("\n### https://", seg_start + 10)
vp_entry = llms[seg_start: nxt if nxt > 0 else len(llms)]
ok(len(vp_entry) > 2000, f"llms-full: VP-Korpus-Eintrag gefunden ({len(vp_entry)} chars)")
ok("Pflegeneuordnungsgesetz" in vp_entry, "llms-full (VP-Eintrag) trägt PNOG-Text")
ok("1.100 Euro (Pflegegrad 2)" in vp_entry, "llms-full (VP-Eintrag) trägt PNOG-Beträge")
ok("Überbrückungsbetrag" in vp_entry, "llms-full (VP-Eintrag) trägt Überbrückungsbetrag")
ok("Referentenentwurf" not in vp_entry, "llms-full (VP-Eintrag) Absenz Referentenentwurf")
rss = (DIST / "rss.xml").read_text(encoding="utf-8")
ok(rss.count("<item>") == 47, f"RSS 47 Items (ist {rss.count('<item>')})")
sm = (DIST / "sitemap.xml").read_text(encoding="utf-8")
ok("verhinderungspflege-tagespflege-ueberblick.html" in sm, "Sitemap trägt Artikel")
img = DIST / "assets" / "images" / "verhinderung-tagespflege-matrix.svg"
ok(img.exists(), "SVG-Asset vorhanden")

# ---- Artikel 2: treppenlift-foerderung-ohne-pflegegrad (PNOG-Status-Update) ----
ART2 = DIST / "treppenlift-foerderung-ohne-pflegegrad.html"
JS2 = ROOT / "content-ready" / "treppenlift-foerderung-ohne-pflegegrad.json"
raw2 = ART2.read_text(encoding="utf-8")
page2 = clean_html(raw2)
d2 = json.loads(JS2.read_text(encoding="utf-8"))
ok(len(d2["sources"]) == 30, f"Artikel 2: 30 Quellen (ist {len(d2['sources'])})")
ok(d2["sources"][26]["url"] == "https://dip21.bundestag.de/dip21/btd/21/096/2109687.pdf", "Artikel 2: [27] zeigt auf 21/9687")
ok("https://www.bundestag.de/dokumente/textarchiv/2026/kw50-de-pflegeneuordnung-1243524" in raw2, "Artikel 2: Textarchiv-URL im HTML")
ok("https://www.pflege.de/pflegekasse-pflegefinanzierung/pflegeleistungen/pflege-2027/" in raw2, "Artikel 2: pflege.de-2027-URL im HTML")
for n2 in [
    "Pflegeneuordnungsgesetz",
    "11. Dezember 2026 beschlossen",
    "305 Abgeordnete",
    "Drucksache 21/9687",
    "18. Dezember 2026",
    "die Pflegegrad-Schwelle im Pflegeneuordnungsgesetz",
    "15 bis unter 30 Gesamtpunkten",
    "am 15.12.2026 geprüft und aktualisiert",
    "Bestandsschutz",
]:
    ok(n2 in page2, f"Artikel 2 Needle: {n2}")
for a2 in ["Der Bundestag berät aktuell", "nicht beschlossen", "2108869", "der Entwurf zur Pflegegrad-Schwelle"]:
    ok(a2 not in page2, f"Artikel 2 Absenz: {a2}")
# Coverage der geänderten Absätze
sec1 = d2["sections"][1]
for pi, p in enumerate(sec1.get("paragraphs", [])):
    ok(norm_json(p)[:80] in page2, f"Artikel 2 Coverage sec1.p{pi}")
ok(d2["sources"][26]["checked_at"] == "2026-12-15", "Artikel 2: [27] checked_at 2026-12-15")
llms_entry2_start = llms.find("treppenlift-foerderung-ohne-pflegegrad")
llms_entry2_start2 = llms.find("treppenlift-foerderung-ohne-pflegegrad", llms_entry2_start + 1)
s2 = llms_entry2_start2 if llms_entry2_start2 >= 0 else llms_entry2_start
e2 = llms.find("\n### https://", s2 + 10)
vp2_entry = llms[s2: e2 if e2 > 0 else len(llms)]
ok("Pflegeneuordnungsgesetz" in vp2_entry and "21/9687" in vp2_entry, "llms-full (Artikel-2-Eintrag) trägt PNOG-Update")

print(f"\n{checks - len(fails)}/{checks} PASS")
sys.exit(1 if fails else 0)
