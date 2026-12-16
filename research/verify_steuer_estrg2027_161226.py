#!/usr/bin/env python3
"""Content-Gate: EStRG-2027-Status-Refresh 16.12.2026 auf treppenlift-steuerlich-absetzen.

Prüft den LAUNCH-Built (dist/treppenlift-steuerlich-absetzen.html) gegen die
editierte Article-JSON: Status-Needles, Absenzen der alten Referentenentwurf-
Fassung, 8 Quellen mit heutigem checked_at, Citation-Anker [5]-[8], FAQ im
<details> via Roh-HTML (nicht innerText), Entities/Citations-Strip auf beiden
Seiten (Renderer-Lektionen: `<sup ...>[n]</sup>`, `[n]`-Remnants, &-Escapes,
Renderer-Leerzeichen vor Satzzeichen)."""

import html as html_mod
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist" / "treppenlift-steuerlich-absetzen.html"
JSON_PATH = ROOT / "content-ready" / "treppenlift-steuerlich-absetzen.json"

fails = []


def norm_built(raw):
    raw = re.sub(r"<sup[^>]*>.*?</sup>", " ", raw, flags=re.S)
    raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = html_mod.unescape(raw)
    raw = re.sub(r"\s+", " ", raw)
    raw = re.sub(r"\s+([.,;:!?])", r"\1", raw)
    return raw


def norm_json(text):
    text = re.sub(r"\[\d+\]", " ", text)
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"\s+([.,;:!?])", r"\1", text)
    return text.strip()


built_raw = DIST.read_text(encoding="utf-8")
built = norm_built(built_raw)
data = json.loads(JSON_PATH.read_text(encoding="utf-8"))

# 1) Prose-Needles (JSON-Text → Citation-Strip → built-HTML-Membership)
prose_needles = [
    "Für 2027 plant die Bundesregierung eine Absenkung auf 15 Prozent und einen Höchstbetrag von 900 Euro.",
    "„… auf Antrag um 15 Prozent der Aufwendungen des Steuerpflichtigen, höchstens jedoch um 900 Euro.“",
    "Danach wären von Kosten bis zu maximal 6.000 Euro nur noch 900 Euro abzugsfähig.",
    "Verabschiedet ist das Gesetz damit noch nicht (Stand: 16. Dezember 2026): Der Gesetzentwurf der Bundesregierung (Drucksache 21/8235) hat die erste Beratung im Bundestag am 8. Oktober 2026 und eine Anhörung im Finanzausschuss am 4. November 2026 hinter sich.",
    "Danach liegen weder eine Beschlussempfehlung des Ausschusses noch die zweite und dritte Lesung vor; die Parlamentssuche des Bundestags führt das Vorhaben weiter als „überwiesen“.",
    "Weil das Vorhaben laut Gesetzentwurf zustimmungsbedürftig ist, müsste nach dem Bundestag auch der Bundesrat zustimmen – am 16. Oktober 2026 hat er zunächst seine Stellungnahme abgegeben.",
    "Die Werte gelten für den Veranlagungszeitraum 2026; für 2027 liegt ein noch nicht verabschiedeter Gesetzentwurf vor (Stand: 16. Dezember 2026).",
    "nach der Anhörung im Finanzausschuss am 4. November 2026 liegen weder Beschlussempfehlung noch Lesungen vor.",
    "erstellt und zuletzt am 16. Dezember 2026 gegen die unten genannten Quellen geprüft",
    "nach dem Gesetzestext (Stand 16.12.2026), keine Steuerberatung.",
]
for needle in prose_needles:
    n = norm_json(needle)
    if n not in built:
        fails.append(f"NEEDLE fehlt im Built: {needle[:80]!r}")

# 2) Absenzen (alte Referentenentwurf-Fassung komplett raus)
for bad in ("Referentenentwurf", "18. August 2026", "erfahrungsgemäß", "Ende des Jahres zu rechnen"):
    c = built.count(bad)
    if c:
        fails.append(f"ABSENZ verletzt: {bad!r} {c}x im Built")

# 3) Quellen: 8 Einträge, heutiger checked_at, neue Prozess-URLs
srcs = data["sources"]
if len(srcs) != 8:
    fails.append(f"sources={len(srcs)} != 8")
for i, s in enumerate(srcs, start=1):
    if s["checked_at"] != "2026-12-16":
        fails.append(f"Quelle [{i}] checked_at={s['checked_at']} != 2026-12-16")
    if s["url"] not in built_raw:
        fails.append(f"Quelle [{i}] URL fehlt im Built: {s['url']}")
    if f'id="source-{i}"' not in built_raw:
        fails.append(f"Anker source-{i} fehlt im Built")
if built_raw.count("geprüft 2026-12-16") != 8:
    fails.append(f"geprüft-2026-12-16: {built_raw.count('geprüft 2026-12-16')} != 8")
if "Quellenstand: 2026-12-16" not in built_raw:
    fails.append("article-meta Quellenstand nicht 2026-12-16")

# 4) Citation-Anker [1] bleibt, [5]-[8] neu, href-Anker vorhanden
sups = re.findall(r'<sup class="cite"><a href="#source-(\d+)"', built_raw)
if len(sups) < 10:
    fails.append(f"nur {len(sups)} Sups im Built")
for n in ("5", "6", "7", "8"):
    if n not in sups:
        fails.append(f"Sup auf source-{n} fehlt")

# 5) Kernwerte 2026 unverändert (20 Prozent / 1.200 Euro bleiben tragend)
for needle in ("20 Prozent der Aufwendungen", "höchstens jedoch um 1.200 Euro", "höchstens 1.200 Euro"):
    if norm_json(needle) not in built:
        fails.append(f"Kernwert 2026 fehlt: {needle!r}")

# 6) robots im LAUNCH-Built
if 'name="robots" content="index,follow"' not in built_raw:
    fails.append("robots != index,follow im LAUNCH-Built")

# 7) JSON-Schema-Schlüssel der Sektion unverändert gerendert (Coverage über alle Keys)
all_json_prose = []
for sec in data["sections"]:
    all_json_prose += sec.get("paragraphs", []) + sec.get("bullets", [])
    if sec.get("table"):
        all_json_prose += [" ".join(sec["table"]["headers"])]
        all_json_prose += [" ".join(r) for r in sec["table"]["rows"]]
        if sec["table"].get("note"):
            all_json_prose.append(sec["table"]["note"])
    all_json_prose += sec.get("paragraphs_after", [])
all_json_prose += [f["answer"] for f in data["faqs"]]
for text in all_json_prose:
    t = norm_json(text)
    if t and t not in built:
        fails.append(f"COVERAGE-LÜCKE: {t[:90]!r}")

if fails:
    print(f"FAIL ({len(fails)}):")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"ALL PASS: {len(prose_needles)} Status-Needles live, Absenzen 0x, 8 Quellen @16.12., Sups {len(sups)}, Coverage {len(all_json_prose)} Blöcke")
