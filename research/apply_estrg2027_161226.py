#!/usr/bin/env python3
"""EStRG-2027 Status-Check 16.12.2026: treppenlift-steuerlich-absetzen von
'Referentenentwurf' auf den realen Prozessstand (Gesetzentwurf 21/8235,
1. Beratung 08.10., Anhörung FA 04.11., BR-Stellungnahme 16.10., nicht
verabschiedet, zustimmungsbedürftig) heben. String-Replace mit Asserts,
kein json.dumps Round-Trip (Format-Diff-Gefahr)."""

import json
import pathlib
import sys

PATH = pathlib.Path(__file__).resolve().parent.parent / "content-ready" / "treppenlift-steuerlich-absetzen.json"

REPLACEMENTS = [
    # 1) Reform-Sektion, Absatz 1
    (
        "Nach den Plänen der Bundesregierung sollen Handwerkerleistungen ab 2027 jedoch nur noch mit 15 statt bisher 20 Prozent steuerlich geltend gemacht werden können – das sieht der Referentenentwurf des Einkommensteuerreformgesetzes 2027 vom 18. August 2026 vor; danach wären von Kosten bis zu maximal 6.000 Euro nur noch 900 Euro abzugsfähig.[3]",
        "Für 2027 plant die Bundesregierung eine Absenkung auf 15 Prozent und einen Höchstbetrag von 900 Euro. Der Gesetzentwurf des Einkommensteuerreformgesetzes 2027 sagt dazu wörtlich: „… auf Antrag um 15 Prozent der Aufwendungen des Steuerpflichtigen, höchstens jedoch um 900 Euro.“ [5] Danach wären von Kosten bis zu maximal 6.000 Euro nur noch 900 Euro abzugsfähig.[5]",
    ),
    # 2) Reform-Sektion, Absatz 2 (Status)
    (
        "Ein Referentenentwurf ist kein Gesetz: Mit einer Verabschiedung ist erfahrungsgemäß erst Ende des Jahres zu rechnen.[3] Rechnen Sie deshalb",
        "Verabschiedet ist das Gesetz damit noch nicht (Stand: 16. Dezember 2026): Der Gesetzentwurf der Bundesregierung (Drucksache 21/8235) hat die erste Beratung im Bundestag am 8. Oktober 2026 und eine Anhörung im Finanzausschuss am 4. November 2026 hinter sich.[6][8] Danach liegen weder eine Beschlussempfehlung des Ausschusses noch die zweite und dritte Lesung vor; die Parlamentssuche des Bundestags führt das Vorhaben weiter als „überwiesen“.[6] Weil das Vorhaben laut Gesetzentwurf zustimmungsbedürftig ist, müsste nach dem Bundestag auch der Bundesrat zustimmen – am 16. Oktober 2026 hat er zunächst seine Stellungnahme abgegeben.[7] Rechnen Sie deshalb",
    ),
    # 3) Grenzen-Bullet
    (
        "Die Werte gelten für Veranlagungszeitraum 2026; für 2027 liegt nur ein Referentenentwurf vor, kein Gesetz.[3]",
        "Die Werte gelten für den Veranlagungszeitraum 2026; für 2027 liegt ein noch nicht verabschiedeter Gesetzentwurf vor (Stand: 16. Dezember 2026).[6]",
    ),
    # 4) FAQ 6
    (
        "Bisher nur ein Plan: Der Referentenentwurf des Einkommensteuerreformgesetzes 2027 vom 18. August 2026 sieht vor, den Satz von 20 auf 15 Prozent zu senken – der Höchstbetrag fiele damit von 1.200 auf 900 Euro.[3] Verabschiedet ist das Gesetz damit noch nicht.[3] Für die Steuererklärung 2026",
        "Der Gesetzentwurf des Einkommensteuerreformgesetzes 2027 sieht vor, den Satz von 20 auf 15 Prozent zu senken – der Höchstbetrag fiele damit von 1.200 auf 900 Euro.[5] Verabschiedet ist das Gesetz damit noch nicht (Stand: 16. Dezember 2026); nach der Anhörung im Finanzausschuss am 4. November 2026 liegen weder Beschlussempfehlung noch Lesungen vor.[6] Für die Steuererklärung 2026",
    ),
    # 5) Transparenz-Datierung
    (
        "erstellt und am 26. Oktober 2026 gegen die unten genannten Quellen geprüft",
        "erstellt und zuletzt am 16. Dezember 2026 gegen die unten genannten Quellen geprüft",
    ),
    # 6) checked_at-Bumps (nur nach heutiger Live-Re-Verifikation: gii 35a, gii 33, Finanztip ×2)
    (
        '"url": "https://www.gesetze-im-internet.de/estg/__35a.html",\n      "checked_at": "2026-12-14"',
        '"url": "https://www.gesetze-im-internet.de/estg/__35a.html",\n      "checked_at": "2026-12-16"',
    ),
    (
        '"url": "https://www.gesetze-im-internet.de/estg/__33.html",\n      "checked_at": "2026-10-26"',
        '"url": "https://www.gesetze-im-internet.de/estg/__33.html",\n      "checked_at": "2026-12-16"',
    ),
    (
        '"url": "https://www.finanztip.de/handwerkerkosten/",\n      "checked_at": "2026-10-26"',
        '"url": "https://www.finanztip.de/handwerkerkosten/",\n      "checked_at": "2026-12-16"',
    ),
    # 7) Bild-Caption-Datierung (Gesetzestext-Basis heute re-verifiziert, Werte unverändert)
    (
        "KI-unterstützt erstellte Schema-Grafik nach dem Gesetzestext (Stand 26.10.2026), keine Steuerberatung.",
        "KI-unterstützt erstellte Schema-Grafik nach dem Gesetzestext (Stand 16.12.2026), keine Steuerberatung.",
    ),
]

NEW_SOURCES = '''    {
      "title": "Gesetzentwurf der Bundesregierung: Entwurf eines Einkommensteuerreformgesetzes 2027 (Bundestags-Drucksache 21/8235)",
      "url": "https://dserver.bundestag.de/btd/21/082/2108235.pdf",
      "checked_at": "2026-12-16"
    },
    {
      "title": "DIP-Parlamentssuche des Deutschen Bundestages: Vorgang Einkommensteuerreformgesetz 2027 (Beratungsstand, Vorgangsablauf)",
      "url": "https://dip.bundestag.de/vorgang/einkommensteuerreformgesetz-2027/338787",
      "checked_at": "2026-12-16"
    },
    {
      "title": "Bundesrat: Beratungsvorgang 507/26 — Entwurf eines Einkommensteuerreformgesetzes 2027 (Plenarberatung und Stellungnahme 16.10.2026)",
      "url": "https://www.bundesrat.de/SharedDocs/beratungsvorgaenge/2026/0501-0600/0507-26.html",
      "checked_at": "2026-12-16"
    },
    {
      "title": "Deutscher Bundestag, Finanzausschuss: Anhörung zum Einkommensteuerreformgesetz 2027 (4. November 2026)",
      "url": "https://www.bundestag.de/ausschuesse/a07_finanzen/wp21_a07_Anhoerungen/1225284-1225284",
      "checked_at": "2026-12-16"
    }
  ],'''

APPEND_ANCHOR = '''      "url": "https://www.finanztip.de/aussergewoehnliche-belastungen/",
      "checked_at": "2026-12-16"
    }
  ],
  "image": {'''


def main():
    raw = PATH.read_text(encoding="utf-8")
    for old, new in REPLACEMENTS:
        count = raw.count(old)
        if count != 1:
            sys.exit(f"ANCHOR-COUNT {count} != 1: {old[:70]!r}…")
        raw = raw.replace(old, new)

    # 4. Quelle erst auf 16.12 heben (Anker nutzt den bereits gebumpten Wert),
    #    dann die vier neuen Prozessquellen anhängen.
    anchor_after = APPEND_ANCHOR.replace("2026-12-16", "2026-10-26")
    if raw.count(anchor_after) == 1 and APPEND_ANCHOR not in raw:
        raw = raw.replace(anchor_after, APPEND_ANCHOR.replace('"checked_at": "2026-12-16"\n    }\n  ],', '"checked_at": "2026-12-16"\n    },\n' + NEW_SOURCES))
    else:
        sys.exit("Append-Anker nicht eindeutig")

    data = json.loads(raw)
    src = data["sources"]
    assert len(src) == 8, f"sources={len(src)}"
    assert all(s["checked_at"] == "2026-12-16" for s in src), [s["checked_at"] for s in src]
    body = raw
    for bad in ("Referentenentwurf",):
        c = body.count(bad)
        assert c == 0, f"{bad} noch {c}x im Artikel"
    for needle, min_c in (("[5]", 2), ("[6]", 2), ("[7]", 1), ("[8]", 1)):
        assert body.count(needle) >= min_c, (needle, body.count(needle))
    assert "Stand: 16. Dezember 2026" in body
    assert "Drucksache 21/8235" in body
    assert "zustimmungsbedürftig" in body
    PATH.write_text(raw, encoding="utf-8")
    print("OK: alle Ersetzungen angewendet; sources=8, alle checked_at 2026-12-16, 0x Referentenentwurf")


if __name__ == "__main__":
    main()
