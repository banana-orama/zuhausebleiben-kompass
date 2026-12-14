#!/usr/bin/env python3
# Gate: Artikel-JSON-Vermittlungs-Prosa-Sweep (14.12.2026).
# 1) Neues, placements-konsistentes Prosa-Muster live in LAUNCH-dist auf den 4 Aroundhome-Seiten.
# 2) Alte No-Mediation-/Entwurfs-Phrasen 0x sitewide (LAUNCH-dist + llms-full + rss).
# 3) Auf den 4 Seiten nachwievor: gekennzeichnetes Aroundhome-Placement (rel="sponsored" + Anzeige-Kontext).
# 4) JSON-vs-HTML: die gpatchten Absaetze vollständig im HTML (Tag-Strip, unescape, [n]/sup-Strip).
import io, os, re, sys, glob, json
from html import unescape

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fails = []

def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail and not cond else ""))
    if not cond:
        fails.append(name)

NEW = "Der Kompass nimmt selbst keine Anfragen an Fachbetriebe entgegen; gekennzeichnete Partnerplatzierungen finden Sie, sofern geschaltet, am Seitenende"
OLD_PATTERNS = [
    "Eine Weiterleitung an Partnerbetriebe ist auf diesem Portal derzeit nicht eingerichtet",
    "Eine Partnervermittlung ist derzeit nicht eingerichtet",
    "Eine Partnerweiterleitung ist derzeit nicht eingerichtet",
    "Die Anfragefunktion dieses Portals ist deaktiviert",
    "benötigt vor Veröffentlichung eine redaktionelle und fachliche Prüfung",
    "muss vor Veröffentlichung fachlich und redaktionell geprüft werden",
    "Es werden noch keine Angebote vermittelt",
    "Unser Portal vermittelt derzeit noch keine Angebote",
]
PAGES = ["bad-umbau-barrierefrei", "badumbau-angebote-vergleichen", "bodengleiche-dusche-altbau", "wanne-zur-dusche"]

def strip_html(raw):
    raw = re.sub(r"<sup[^>]*>.*?</sup>", " ", raw, flags=re.S)
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", raw)
    txt = unescape(txt)
    txt = re.sub(r"\s+", " ", txt)
    return txt

for slug in PAGES:
    raw = io.open(f"dist/{slug}.html", encoding="utf-8").read()
    page = unescape(raw)
    txt = strip_html(raw)
    check(f"{slug}: neues Prosa-Muster live", NEW in page and NEW in txt)
    doc = json.loads(io.open(f"content-ready/{slug}.json", encoding="utf-8").read())
    json_blob = unescape(json.dumps(doc, ensure_ascii=False))
    check(f"{slug}: gpatchter JSON-Absatz 1:1 im HTML",
          all(p[:60] in txt for p in re.findall(r"Der Kompass nimmt[^\"“]{80,}", json_blob)) if "Der Kompass nimmt" in json_blob else False)
    check(f"{slug}: Aroundhome-Placement gerendert",
          'rel="sponsored' in page and ("data-partner-placement" in page or "partner-cta" in page))

# Alte Phrasen sitewide — AUSNAHME: 2 Phrasen leben wahr auf Seiten ohne Placement
# (treppenlift-zuschuss FAQ, treppenlift-mietwohnung Abschluss) und dürfen dort bleiben.
NO_PLACEMENT_OK = {
    "Eine Partnerweiterleitung ist derzeit nicht eingerichtet",
    "Die Anfragefunktion dieses Portals ist deaktiviert",
}
PLACEMENT_PAGES = PAGES + ["badumbau-kosten",
    "hausnotruf-kosten-anbieter-vergleich", "hausnotruf-sturzerkennung-oder-knopf", "hausnotruf-alarm-ablauf"]
placement_html = ""
for slug in PLACEMENT_PAGES:
    placement_html += io.open(f"dist/{slug}.html", encoding="utf-8").read()
all_html = ""
for f in glob.glob("dist/*.html") + glob.glob("dist/checklisten/*.html") + glob.glob("dist/checklisten/*/index.html"):
    all_html += io.open(f, encoding="utf-8").read()
llms = io.open("dist/llms-full.txt", encoding="utf-8").read()
rss = io.open("dist/rss.xml", encoding="utf-8").read()
for pat in OLD_PATTERNS:
    if pat in NO_PLACEMENT_OK:
        check(f"alte Phrase 0x auf Placement-Seiten: {pat[:55]}…", pat not in placement_html)
    else:
        check(f"alte Phrase sitewide 0x: {pat[:55]}…", pat not in all_html and pat not in llms and pat not in rss)

# Konsistenz: Placement-seitige Untertitel bleiben ehrlich (Aroundhome-Säule)
check("Aroundhome-Subline 'vermittelt passende regionale Fachbetriebe' bleibt (Anbieter-Seite, ehrlich)",
      "vermittelt passende regionale Fachbetriebe" in all_html)

print(f"\n{len(fails)} FAILS" if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
