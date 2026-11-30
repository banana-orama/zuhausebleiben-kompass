#!/usr/bin/env python3
"""Quote-Verify-Gate treppenlift-mieten-oder-kaufen 30.11.2026.

Prüft:
1. JEDES Zitat aus dem Ledger erscheint VERBATIM in der zugeordneten
   Evidenz-Extraktdatei (30.11.2026 frisch abgerufen; pflege.net als
   Wayback-Snapshot 09.08.2026, ehrlich datiert).
2. JEDES „…“-Fragment im Artikel-JSON erscheint im Verein der Extrakte.
3. Zitier-Integrität: [n] <= 12 Quellen, checked_at alle 2026-11-30.
4. Zeichen-Hygiene: kein U+2014 / U+00AD, Absenz 16.720 / awin / sponsored.
5. Title+Suffix <= 65, Desc <= 160.
6. Modell-Arithmetik: Break-even 23,6 Monate, Tabellenzeilen, Mindestlaufzeit.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EV = ROOT / "research/evidence/treppenlift-mietkauf-301126"
LEDGER = json.loads((ROOT / "research/treppenlift-mietkauf-301126-ledger.json").read_text(encoding="utf-8"))
ART = json.loads((ROOT / "content-ready/treppenlift-mieten-oder-kaufen.json").read_text(encoding="utf-8"))

fails = []


def check(label, ok, *info):
    print(("OK  " if ok else "FAIL"), label, *info)
    if not ok:
        fails.append((label, *info))


def norm(s):
    s = s.replace("\u00ad", "").replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


srcs = {f: norm((EV / f).read_text(encoding="utf-8")) for f in LEDGER["quotes_by_source"]}
union = "\n".join(srcs.values())

# 1) Ledger-Quotes verbatim je Quelle
n_total = 0
for fname, quotes in LEDGER["quotes_by_source"].items():
    hay = srcs[fname]
    for q in quotes:
        n_total += 1
        check(f"verbatim[{fname[:16]}] {q[:56]}…", q in hay)

# 2) Alle Artikel-Zitat-Fragmente verbatim im Quellen-Gesamttext
json_txt = json.dumps(ART, ensure_ascii=False)
frag_quoted = re.findall(r"„([^„”]+)“", json_txt)
missing = [f for f in frag_quoted if f not in union and len(f) > 3]
check(f"alle {len(frag_quoted)} JSON-Zitat-Fragmente verbatim", not missing, missing[:4])

# 3) Zitier-Integrität
n_src = len(ART["sources"])
check("12 Quellen", n_src == 12, n_src)
cites = sorted({int(n) for n in re.findall(r"\[(\d+)\]", json_txt)})
check("Zitatnummern 1..12, kein Overflow", cites and max(cites) <= n_src and min(cites) >= 1, cites)
check("checked_at alle 2026-11-30", all(s["checked_at"] == "2026-11-30" for s in ART["sources"]))

# 4) Hygiene
check("kein Em-Dash (U+2014) im Artikel-JSON", "\u2014" not in json_txt)
check("kein Soft-Hyphen (U+00AD) im Artikel-JSON", "\u00ad" not in json_txt)
check("16.720 nicht im Artikel", "16.720" not in json_txt)
check("kein awin-Marker", "awin" not in json_txt.lower())
check("kein sponsored-Marker", "sponsored" not in json_txt.lower())

# 5) Titel/Desc
t_len = len(ART["title"]) + len(" — ZuhauseBleiben Kompass")
check(f"title+suffix {t_len} <= 65", t_len <= 65)
check(f"desc {len(ART['description'])} <= 160", len(ART["description"]) <= 160)

# 6) Modell-Arithmetik
m = LEDGER["model_arithmetic"]
be = (m["assumptions"]["kauf_einmal"] - m["assumptions"]["miete_einmal"]) / (
    m["assumptions"]["miete_monat"] - m["assumptions"]["kauf_wartung_jahr"] / 12
)
check(f"Break-even {round(be, 1)} == 23,6 (Modell)", round(be, 1) == 23.6, round(be, 3))
for row in m["table_rows"]:
    mo = row["months"]
    mi = round(m["assumptions"]["miete_einmal"] + m["assumptions"]["miete_monat"] * mo)
    ka = round(m["assumptions"]["kauf_einmal"] + m["assumptions"]["kauf_wartung_jahr"] * mo / 12)
    check(f"Tabellenzeile {mo}M: Miete {mi} Kauf {ka}", mi == row["miete"] and ka == row["kauf"], (row, mi, ka))
ml = m["mindestlaufzeit_check"]
check("Mindestlaufzeit 6M = 870 / 2M = 290 / Rest 580",
      ml["6_monate_raten"] == 6 * 145 and ml["2_monate_gezahlt"] == 2 * 145 and ml["pflicht_rest"] == 4 * 145)
check("23,6 im Artikeltext genannt", "23,6" in json_txt)

print(f"\n{n_total} Ledger-Verbatim + {len(frag_quoted)} Artikel-Fragmente + Integrität + Hygiene + Arithmetik geprüft")
if fails:
    print("FAILS:", len(fails))
    sys.exit(1)
print("ALL PASS")
