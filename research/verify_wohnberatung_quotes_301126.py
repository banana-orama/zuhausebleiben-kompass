#!/usr/bin/env python3
"""Quote-Verify-Gate Briefing 11 (Wohnberatung) 30.11.2026.

Prüft:
1. JEDES „…"-Zitat im Artikel-JSON erscheint VERBATIM in der zugeordneten
   Evidenzdatei (heute frisch abgerufen; gii ISO-dekodiert, U+00AD gestrippt).
2. Zitier-Integrität: [n] <= Quellenzahl, alle checked_at = 2026-11-30, 7 Quellen.
3. Zeichen-Hygiene: kein U+2014 (Em-Dash) und kein U+00AD im Artikel-JSON.
4. Title/Desc-Längen (Title+Suffix <= 65, Desc <= 160).
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EV = ROOT / "research/evidence/wohnberatung-301126"
ART = json.loads((ROOT / "content-ready/wohnberatung-anlaufstellen.json").read_text(encoding="utf-8"))

fails = []


def check(label, ok, *info):
    print(("OK  " if ok else "FAIL"), label, *info)
    if not ok:
        fails.append((label, *info))


def norm(s):
    s = html.unescape(s)
    s = s.replace("\u00ad", "").replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


srcs = {
    "sgb11-7a.txt": norm((EV / "sgb11-7a.txt").read_text(encoding="utf-8")),
    "sgb11-7b.txt": norm((EV / "sgb11-7b.txt").read_text(encoding="utf-8")),
    "sgb11-7c.txt": norm((EV / "sgb11-7c.txt").read_text(encoding="utf-8")),
    "bfb-wohnberatung.txt": norm((EV / "bfb-wohnberatung.txt").read_text(encoding="utf-8")),
    "vz-beratung-angehoerige.txt": norm((EV / "vz-beratung-angehoerige.txt").read_text(encoding="utf-8")),
    "wohnberatung-nrw.txt": norm((EV / "wohnberatung-nrw.txt").read_text(encoding="utf-8")),
    "dwb-bayern.txt": norm((EV / "dwb-bayern.txt").read_text(encoding="utf-8")),
}

# Zitat -> Evidenzdatei (eindeutig je Quelle)
QUOTES = {
    "sgb11-7a.txt": [
        "Personen, die Leistungen nach diesem Buch erhalten, haben Anspruch auf individuelle Beratung und Hilfestellung durch einen Pflegeberater oder eine Pflegeberaterin bei der Auswahl und Inanspruchnahme von bundes- oder landesrechtlich vorgesehenen Sozialleistungen",
        "einen individuellen Versorgungsplan mit den im Einzelfall erforderlichen Sozialleistungen und gesundheitsfördernden, präventiven, kurativen, rehabilitativen oder sonstigen medizinischen sowie pflegerischen und sozialen Hilfen zu erstellen",
        "in der häuslichen Umgebung oder in der Einrichtung, in der diese Person lebt",
    ],
    "sgb11-7b.txt": [
        "Pflicht zum Beratungsangebot und Beratungsgutscheine",
        "spätestens innerhalb von zwei Wochen nach Antragseingang durchzuführen ist",
        "einen Beratungsgutschein auszustellen, in dem Beratungsstellen benannt sind, bei denen er zu Lasten der Pflegekasse innerhalb von zwei Wochen nach Antragseingang eingelöst werden kann",
    ],
    "sgb11-7c.txt": [
        "Zur wohnortnahen Beratung, Versorgung und Betreuung der Versicherten richten die Pflegekassen und Krankenkassen Pflegestützpunkte ein, sofern die zuständige oberste Landesbehörde dies bestimmt",
        "umfassende sowie unabhängige Auskunft und Beratung zu den Rechten und Pflichten nach dem Sozialgesetzbuch",
    ],
    "bfb-wohnberatung.txt": [
        "Wenn die Wohnung aufgrund von Alter, Krankheit oder Behinderung nicht oder nicht mehr zu den eigenen Bedürfnissen passt, ist eine Wohnraumanpassung nötig. Beratungsstellen informieren über die verschiedenen Möglichkeiten, den Wohnraum an die jeweiligen Bedürfnisse anzupassen.",
        "Bei einer Wohnberatung werden die individuellen Lebens- und Wohnbedingungen berücksichtigt. Themen sind zum Beispiel die Wohnungsanpassung, Wohnalternativen vor Ort, Hilfsmittel und deren Beschaffung, hilfreiche Technik im Haushalt und für unterwegs, Finanzierungshilfen, Beratung zu Verhandlungen und Abstimmungen mit Vermietern sowie Beratung zur Beauftragung von Handwerkern.",
        "Es gibt unterschiedliche Institutionen, die Wohnberatungen anbieten.",
        "Auf der Website der Bundesarbeitsgemeinschaft Wohnraumanpassung sind zu allen 16 Bundesländern die jeweiligen Landesarbeitsgemeinschaften und/oder die regionalen Ansprechpartner mit Kontaktdaten gelistet.",
        "Der Verein Barrierefrei Leben bietet in Ergänzung zu den Wohnberatungsstellen vor Ort eine bundesweit tätige Online-Wohnberatung zu Hilfsmittelberatung, Wohnraumanpassung und baulicher Barrierefreiheit, einschließlich Finanzierungsberatung.",
    ],
    "vz-beratung-angehoerige.txt": [
        "Die Beratung ist für Sie kostenlos und freiwillig. Sie können sie entweder bei Ihrer Pflegekasse in Anspruch nehmen oder bei einer unabhängigen Beratungsstelle, zum Beispiel einem Pflegestützpunkt.",
        "Pflegestützpunkte, kommunale Beratungsstellen und Beratungsangebote der kirchlichen Anbieter und Wohlfahrtsverbände.",
        "Auch pflegende Angehörige und ehrenamtliche Pflegepersonen haben Anspruch auf Pflegeberatung, vorausgesetzt, die pflegebedürftige Person stimmt zu.",
        "Die Beratung findet normalerweise in der eigenen Wohnung statt.",
        "Nutzen Sie das Beratungsangebot so früh wie möglich, um die Pflege von Anfang an gut zu organisieren.",
    ],
    "wohnberatung-nrw.txt": [
        "Die Wohnberatungsstelle des Kompetenzzentrums Barrierefreiheit (KBV) berät alle Bürgerinnen und Bürger, die im nördlichen Ennepe-Ruhr-Kreis wohnen.",
        "Die Beratung ist unabhängig vom Einkommen, Pflegegrad und Schwerbehinderung immer kostenlos und anbieterneutral.",
        "Eine anerkannte Schwerbehinderung oder ein Pflegegrad sind dafür nicht erforderlich.",
        "Ein Unternehmen der Evangelischen Stiftung Volmarstein",
    ],
    "dwb-bayern.txt": [
        "Das digitale Beratungsangebot zur Wohnungsanpassung www.digitale-wohnberatung.bayern wird gefördert durch das Bayerische Ministerium für Familie, Arbeit und Soziales.",
        "Finden Sie schnell und einfach Wohnberatungsstellen und Ausstellungen in Ihrer Nähe über eine Postleitzahlensuche und nehmen Sie direkt Kontakt auf.",
    ],
}

n_total = 0
for fname, quotes in QUOTES.items():
    hay = srcs[fname]
    for q in quotes:
        n_total += 1
        check(f"verbatim[{fname[:14]}] {q[:52]}…", q in hay)

# Jedes im JSON tatsächlich zitierte Fragment muss ebenfalls verbatim sein
json_txt = json.dumps(ART, ensure_ascii=False)
frag_quoted = re.findall(r"„([^„”]+)“", json_txt)
src_union = "\n".join(srcs.values())
missing = [f for f in frag_quoted if norm(f) not in src_union and len(f) > 8]
check(f"alle {len(frag_quoted)} JSON-Zitate verbatim in Quellen-Gesamttext", not missing, missing[:3])

# 2) Zitier-Integrität
n_src = len(ART["sources"])
check("7 Quellen", n_src == 7, n_src)
cites = sorted({int(n) for n in re.findall(r"\[(\d+)\]", json_txt)})
check("Zitatnummern 1..7 verwendet, kein Overflow", cites and max(cites) <= n_src and min(cites) >= 1, cites)
check("checked_at alle 2026-11-30", all(s["checked_at"] == "2026-11-30" for s in ART["sources"]))

# URLs verbatim in Evidenz-URLs prüfen: gii-URLs müssen die gefetchten sein
check("gii-URLs korrekt", all(s["url"].startswith("https://www.gesetze-im-internet.de/sgb_11/__7") for s in ART["sources"][:3]))

# 3) Zeichen-Hygiene
check("kein Em-Dash (U+2014) im Artikel-JSON", "\u2014" not in json_txt)
check("kein Soft-Hyphen (U+00AD) im Artikel-JSON", "\u00ad" not in json_txt)

# 4) Title/Desc
t_len = len(ART["title"]) + len(" — ZuhauseBleiben Kompass")
check(f"title+suffix {t_len} <= 65", t_len <= 65)
check(f"desc {len(ART['description'])} <= 160", len(ART["description"]) <= 160)

# Absenz-Gate: keine Förderbeträge (4.180/16.720) und keine Partner-Marker
check("keine Pflegekassen-Beträge im Artikel", "4.180" not in json_txt and "16.720" not in json_txt)
check("keine awin/sponsored-Marker im Artikel-JSON", "awin" not in json_txt.lower() and "sponsored" not in json_txt.lower())

print(f"\n{n_total} Verbatim-Quotes + Integrität + Hygiene geprüft")
if fails:
    print("FAILS:", len(fails))
    sys.exit(1)
print("ALL PASS")
