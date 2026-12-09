#!/usr/bin/env python3
# Content-Gate: Kurvenlift Citability-Rewrite + 16-Sektionen-Restrukturierung (09.12.2026).
# Prueft LAUNCH-dist gegen content-ready/treppenlift-kurvige-treppe.json:
# JSON-vs-HTML-Vollstaendigkeit (16 Sektionen, Absaetze, Tabelle+Bullets+Note, 6 FAQs),
# Frage-H2s, FAQ-h4-in-summary, Kernzahlen, Early-CTA-Anker, robots/canonical,
# Korpus-Aktualitaet. Lektionen eingebaut: sup-Strip attribut-agnostisch,
# Satzzeichen-Cleanup nach Tag-Strip, html.unescape auf beiden Seiten, [n]-Strip
# auf der Needle-Seite.
import json, re, io, os, sys
from html import unescape

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIST = "dist/treppenlift-kurvige-treppe.html"
raw = io.open(DIST, encoding="utf-8").read()
page = unescape(raw)

doc = json.loads(io.open("content-ready/treppenlift-kurvige-treppe.json", encoding="utf-8").read())

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)

def clean_html_fragment():
    t = page
    t = re.sub(r"<sup[^>]*>.*?</sup>", " ", t, flags=re.S)          # Zitat-Sups attribut-agnostisch
    t = re.sub(r"<script[\s\S]*?</script>", " ", t, flags=re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\[\d+\]", " ", t)                                  # nackte [n]-Marker (tbl-cap notiert Zitate als Text)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"\s+([.,;:!?])", r"\1", t)                          # Renderer-Leerzeichen vor Satzzeichen
    return t

def clean_json_text(s):
    s = re.sub(r"\[\d+\]", "", s)                                   # [n]-Marker auf der Needle-Seite
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([.,;:!?])", r"\1", s)
    return s.strip()

flat = clean_html_fragment()

# 1) Struktur: 16 Sektionen als <h2 id="abschnitt-n">
for i in range(1, 17):
    check(f'id="abschnitt-{i}"' in raw, f"Anker abschnitt-{i} fehlt")
check(raw.count("<h2") >= 19, f"zu wenige h2: {raw.count('<h2')}")  # 16 Sektionen + FAQ + Quellen + Related + EndCTA
check(len(doc["sections"]) == 16, "JSON-Sektionen != 16")

# 2) Headings + Absaetze JSON-vs-HTML
for i, s in enumerate(doc["sections"], 1):
    h = clean_json_text(s["heading"])
    check(h in flat, f"S{i} Heading fehlt: {h[:50]}")
    for p in s.get("paragraphs", []):
        check(clean_json_text(p) in flat, f"S{i} Absatz fehlt: {clean_json_text(p)[:60]}")
    t = s.get("table")
    if t:
        for cell in t["headers"] + [c for r in t["rows"] for c in r]:
            check(clean_json_text(cell) in flat, f"S{i} Tabellenzelle fehlt: {cell[:40]}")
        if t.get("note"):
            check(clean_json_text(t["note"]) in flat, f"S{i} table.note fehlt")
    for b in s.get("bullets", []):
        check(clean_json_text(b) in flat, f"S{i} Bullet fehlt: {clean_json_text(b)[:50]}")
    for p in s.get("paragraphs_after", []):
        check(clean_json_text(p) in flat, f"S{i} paragraphs_after fehlt")

# 3) Frage-H2s (Scorer-Designeigenschaft: Question-Heading-Bonus)
q_heads = ["Was heißt die Kurve für den Treppenlift?", "Was heißt das für Ihren Eigenanteil?",
           "Wo liegt die Grenze bei sehr engen Wendeltreppen?", "Warum bestimmt die Schiene den Preis und die Lieferzeit?",
           "Was sagen die Ab-Preise konkret — und was nicht?", "Warum ist die Miete bei kurvigen Treppen die Ausnahme?",
           "Warum passt eine gebrauchte kurvige Schiene nicht auf Ihre Treppe?", "Was klärt das Aufmaß vor Ort?",
           "Warum zählt der Festpreis gerade bei der kurvigen Schiene?", "Warum ändert die Treppenform nichts am Pflegekassen-Zuschuss?",
           "Was tun, wenn ein Sitzlift nicht passt?", "Lift oder kleinere Maßnahme — was zuerst prüfen?"]
for h in q_heads:
    check(h in flat, f"Frage-H2 fehlt: {h}")

# Alte Struktur-Spuren müssen weg (eindeutige alte H2-Strings; „Die kurze Antwort" steht legitim im Intro)
old_heads = ["Grenze: die sehr enge Wendeltreppe", "Was die Ab-Preise konkret sagen — und was nicht",
             "Mieten bei kurviger Treppe: die Ausnahme", "Gebraucht kaufen: die Schiene passt nicht",
             "Der Pflegekassen-Zuschuss gilt unabhängig von der Treppenform", "Alternativen, wenn ein Sitzlift nicht passt",
             "Warum die Schiene den Preis und die Lieferzeit bestimmt", "Was das Aufmaß vor Ort klärt",
             "Warum der Festpreis bei der kurvigen Schiene zählt"]
for oh in old_heads:
    check(oh not in flat, f"alte H2-Spur: {oh}")

# 4) FAQ: 6 × <summary><h4>…</h4></summary> + Antworten
check(page.count("<summary><h4>") == 6, f"summary-h4 count: {page.count('<summary><h4>')}")
check(len(re.findall(r"</h4></summary>", page)) == 6, "h4-close-in-summary count != 6")
for f in doc["faqs"]:
    check(clean_json_text(f["question"]) in flat, f"FAQ-Frage fehlt: {f['question'][:40]}")
    check(clean_json_text(f["answer"]) in flat, f"FAQ-Antwort fehlt: {clean_json_text(f['answer'])[:50]}")

# 5) Kernzahlen (nur Ledger-Figuren) + Datierung
for needle in ["ab 5.300 Euro", "ab 10.000 Euro", "ab 5.800 Euro", "4.180 Euro", "16.720 Euro",
               "20 Prozent", "2.000 Euro oder mehr", "5.820 Euro", "drei Wochen", "09.12.2026",
               "inklusive aller Biegungen", "kein Treppenhaus gleiche dem anderen"]:
    check(needle in flat, f"Kernzahl/Needle fehlt: {needle}")

# 6) Early-CTA auf Checklisten-Sektion 15
m = re.search(r'data-cta-id="checklist_top"[^>]*', raw)
check(m is not None, "checklist_top-CTA fehlt")
cta_a = re.search(r'<a class="button" href="(#[^"]+)" data-cta-id="checklist_top"', raw)
check(cta_a is not None and cta_a.group(1) == "#abschnitt-15", f"Early-CTA-Anker falsch: {cta_a and cta_a.group(1)}")
check('id="abschnitt-15"' in raw and "Checkliste: das Aufmaß-Gespräch" in flat, "Checklisten-Sektion 15 fehlt")

# 7) Meta: robots/canonical/title/desc unverändert
check('name="robots" content="index,follow"' in raw, "robots != index,follow")
check('<link rel="canonical" href="https://zuhausebleiben-kompass.de/treppenlift-kurvige-treppe.html">' in raw, "canonical falsch")
check("Treppenlift für kurvige Treppen — ZuhauseBleiben Kompass" in raw, "title fehlt")
check('<meta name="description" content="' + doc["description"] + '">' in raw, "description-meta fehlt/abweichend")

# 8) Related/CTA-Kontext + Partnernullstand (keine Marker auf dieser Seite)
check(raw.count('class="related"') == 1, "related-Sektion fehlt")
check("awinmid" not in raw and "data-partner-placement" not in raw, "Partner-Marker auf kurvenlift (0 erwartet)")

# 9) Korpus-Aktualität (llms-full enthält neue Headings)
corpus = io.open("dist/llms-full.txt", encoding="utf-8").read()
for h in q_heads[:4]:
    check(h in corpus, f"Korpus ohne neues H2: {h}")
check(corpus.count("treppenlift-kurvige-treppe") >= 1, "Korpus ohne kurvenlift-Eintrag")

# 10) Sitemap/Robots der Site unverändert (keine neuen Seiten)
sm = io.open("dist/sitemap.xml", encoding="utf-8").read()
check(sm.count("<loc>") == 66, f"Sitemap locs: {sm.count('<loc>')} (66 erwartet)")
check(sm.count("kurvige-treppe") == 1, "kurvenlift nicht genau 1× in Sitemap")

print(f"Checks: {30 + len(q_heads)*2 + sum(len(s.get('paragraphs',[])) + len(s.get('bullets',[])) + len(s.get('paragraphs_after',[])) for s in doc['sections'])}+")
if fails:
    print("FAILS:", len(fails))
    for f in fails:
        print(" FAIL:", f)
    sys.exit(1)
print("ALL PASS")
