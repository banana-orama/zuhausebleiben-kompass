#!/usr/bin/env python3
"""Quote-Gate: ueberbrueckungsbetrag-pflegekasse.json gegen die Evidence-Texte.

Jedes „...“-Fragment im Artikel-JSON muss 1:1 (whitespace-normalisiert) in einem
der Evidence-Texte stehen:
  - research/evidence/pnog-ueberbrueckungsbetrag-221226/ds727.txt  (DS 727/26, pdftotext)
  - research/evidence/pnog-ueberbrueckungsbetrag-221226/gii-__39.html   (ISO-8859-1 + Entities)
  - research/evidence/pnog-ueberbrueckungsbetrag-221226/gii-__42.html
  - research/evidence/pnog-ueberbrueckungsbetrag-221226/gii-__42a.html
Dazu: Zitier-Integrität [1..7], Kernzahl-Needles (Prose-Schreibweise), Absenzen
(Kurzzeitpflege-Zuschlag-Historie 0x, alte KZP-Zahlen 0x, Förderbeträge 0x, Em-Dash 0x),
Title/Desc-Längen, Sources-Struktur.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EV = ROOT / "research/evidence/pnog-ueberbrueckungsbetrag-221226"
ART = ROOT / "content-ready/ueberbrueckungsbetrag-pflegekasse.json"

passed, fails = 0, []


def check(name, ok, extra=""):
    global passed
    if ok:
        passed += 1
        print(f"PASS {name}")
    else:
        fails.append(f"{name}: {extra}")
        print(f"FAIL {name}" + (f" — {extra}" if extra else ""))


def clean_gii(p):
    raw = p.read_bytes()
    t = raw.decode("iso-8859-1", errors="replace")
    t = html.unescape(t)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t)


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


ds = (EV / "ds727.txt").read_text(encoding="utf-8", errors="replace")
ds = re.sub(r"-\s", "", ds)  # dehyphen pdftotext artefacts — careful: only used for matching
ds = re.sub(r"\s*Drucksache 727/26\s*[–-]\s*\d+\s*[–-]\s*", " ", ds)  # laufender Seitenkopf aus dem PDF-Textlayout
ds = norm(ds)
sources = {
    "DS727": ds,
    "gii39": clean_gii(EV / "gii-__39.html"),
    "gii42": clean_gii(EV / "gii-__42.html"),
    "gii42a": clean_gii(EV / "gii-__42a.html"),
    "gii39a": clean_gii(EV / "gii-__39a.html"),
}

a = json.loads(ART.read_text(encoding="utf-8"))
full_text = json.dumps(a, ensure_ascii=False)

# 1) Jedes „...“-Fragment im Quellenkorpus
frags = re.findall(r"„([^“]+)“", full_text)
check("quote fragments found >= 12", len(frags) >= 12, str(len(frags)))
for f in frags:
    fn = norm(f)
    hit = [k for k, v in sources.items() if fn in v]
    check(f"verbatim in Korpus: „{fn[:58]}…“", bool(hit), "nicht gefunden" if not hit else ",".join(hit))

# 2) Zitier-Integrität: alle [n] im Fließtext innerhalb 1..7
n_src = len(a["sources"])
check("sources count == 7", n_src == 7, str(n_src))
cites = set(int(m) for m in re.findall(r"\[(\d+)\]", full_text))
check("citations within 1..7", all(1 <= c <= n_src for c in cites), str(sorted(cites)))
check("citations cover 1..7", cites == set(range(1, 8)), str(sorted(cites)))

# 3) Kernzahlen in Prose-Schreibweise (DS nutzt geschützte Leerzeichen: '1 100')
prose = norm(" ".join([a["h1"]] + a["intro"]
                      + [p for s in a["sections"] for p in s.get("paragraphs", []) + s.get("bullets", []) + s.get("paragraphs_after", [])]
                      + [fa["answer"] for fa in a["faqs"]]))
for needle in ["3.539", "1.100", "1.650", "2.375", "3.000",
               "1. Januar 2027", "1. Januar 2028", "30. Juni 2028",
               "Pflegegrade 2 bis 5", "acht Wochen"]:
    check(f"prose needle: {needle}", needle in prose)
# DS-Gegenstück der Staffel (geschützte Leerzeichen)
for ds_needle in ["bis zu 1 100 Euro", "bis zu 1 650 Euro", "bis zu 2 375 Euro", "bis zu 3 000 Euro"]:
    check(f"DS Staffel-Verbatim: {ds_needle}", norm(ds_needle) in ds)

# 4) Absenzen (Historie/kein Overclaim)
for absent in ["Kurzzeitpflege-Zuschlag", "2.137", "1.612", "4.180", "16.720", "KfW", "\u2014"]:
    check(f"absence 0x: {absent!r}", absent not in full_text)

# 5) Meta-Längen
check("title <= 39", len(a["title"]) <= 39, f"{len(a['title'])}")
check("description <= 155", len(a["description"]) <= 155, f"{len(a['description'])}")
check("description <= 160", len(a["description"]) <= 160, f"{len(a['description'])}")

# 6) Sources-Hygiene
today_max = "2026-12-22"
for s in a["sources"]:
    check(f"checked_at sane: {s['url'][-40:]}", s["checked_at"] <= today_max, s["checked_at"])
    check(f"url https: {s['url'][:44]}", s["url"].startswith("https://"))

print(f"\nQUOTES: {passed} PASS / {len(fails)} FAIL")
sys.exit(1 if fails else 0)
