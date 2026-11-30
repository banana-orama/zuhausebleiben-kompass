#!/usr/bin/env python3
"""Needle-Check: Kernzitate/Zahlen gegen die gesicherten Roh-Extrakte (Region BW, 25.11.2026)."""
import pathlib, sys

D = pathlib.Path("research/evidence/region-bw-251126")

CHECKS = [
    # (Datei, [Needles — alle müssen vorkommen])
    ("lbank-barrierefreiheit.txt", [
        "Kredithöhe: bis zu 50.000 €",
        "Sollzinssatz: 1,00 %",
        "Sollzinsverbilligung und -bindung: 10 Jahre",
        "Ergänzender Tilgungszuschuss bei Herstellung von Barrierefreiheit eines altersgerechten Hauses durch die vollständige Umsetzung der DIN 18040-2: 3 % der förderfähigen Kosten, maximal 1.500 €",
        "Überwindung von Treppen und Stufen",
        "Anpassungsförderung",
        "Wohnraumförderungsstelle",
        "mindestens einem Jahr bis zur Bewilligung",
    ]),
    ("lbank-produktblatt-barrierefreiheit.txt", [
        "Kredithöhe: bis zu 50 TEUR",
        "Tilgungssatz: 3 %",
        "Tilgungsfreie Anlaufjahre: 2",
        "Ergänzender Tilgungszuschuss: bis zu 1.500 EUR",
        "Wohnraumförderungsstelle",
    ]),
    ("lbank-konditionen-eigentum-20261120.txt", [
        "Zusatzförderung – Barrierefreiheit nach DIN 18040-2",
        "Vollständige Barrierefreiheit (bis max. 50.000 Euro)",
        "Stand:",
        "20.11.2026",
    ]),
    ("mlw-erlass-einkommensgrenzen-20251201.txt", [
        "Die Bezugsgröße beträgt jetzt 71 000 Euro (bislang: 68 000 Euro)",
        "Anlage 3 zur Verwaltungsvorschrift VwV-Wohnungsbau BW 2022",
        "Landeswohnraumförderungsgesetz – LWoFG",
    ]),
    ("mlw-erlass-einkommensgrenzen-anlage-20251201.txt", [
        "71.000 €",
        "74.550 €",
        "Eigentumsför",
        "schwerbehinderte",
    ]),
    ("mlw-wohnungsbau-bw.txt", [
        "Wohnungsbau BW 2022",
        "einkommensschwächeren Haushalten",
        "Erlass Änderung Einkommensgrenzen vom 1. Dezember 2025",
    ]),
    ("live-servicebw-wohneigentum-553-rendered.txt", [
        'altersgerechter Umbau selbst genutzten Wohnraums (eigenständige sogenannte "Anpassungsförderung"; auch als zusätzliche Förderung möglich)',
        "Herstellung von Barrierefreiheit des selbstgenutzten Wohnraums",
        "in Landkreisen: die Wohnraumförderungsstelle im Landratsamt",
        "in Stadtkreisen: die Wohnraumförderungsstelle im Bürgermeisteramt des Bauortes",
        "Grad der Behinderung von wenigstens 50",
        "Ein vorzeitiger Vorhabenbeginn führt zur Ablehnung der Förderung",
        "Es besteht grundsätzlich keine Antragsfrist",
        "Die Förderung erfolgt durch zinsverbilligte Darlehen und durch Zuschüsse",
    ]),
    ("live-servicebw-egh-1179-rendered.txt", [
        "Ihr Sozialamt",
        "wenn Sie in einem Stadtkreis wohnen: die Stadtverwaltung (Rathaus)",
        "wenn Sie in einem Landkreis wohnen: das Landratsamt",
        "Gesamtplan",
        "Vermögensnachweise",
    ]),
    ("live-servicebw-kommunal-friedrichshafen-531-rendered.txt", [
        "Aufzug / Treppenlift – Maximale Förderung 2.500 Euro",
        "Sanitär – Maximale Förderung 1.500 Euro",
        "freiwillige Sozialleistung, auf die kein Rechtsanspruch besteht",
        "Sie sind keine öffentlichen Mittel im Sinne des Landeswohnraumförderungsgesetzes (LWoFG)",
    ]),
    ("smbw-egh.txt", [
        "Das Land Baden-Württemberg hat die 44 Stadt- und Landeskreise als Träger der Eingliederungshilfe bestimmt",
    ]),
    ("smbw-pflege-beratung.txt", [
        "Pflegestützpunkte in Baden-Württemberg leisten koordinierte Hilfe",
        "berät unabhängig, neutral und kostenlos",
    ]),
    ("bw-pflegestuetzpunkt.txt", [
        "Alle Stadt- und Landkreise in Baden-Württemberg haben Pflegestützpunkte",
        "Wir beraten individuell, trägerneutral und kostenfrei",
    ]),
    ("bmg-wohnanp.txt", [
        "4.180",
        "Treppenlifte",
        "16.720",
    ]),
    ("sgb9-113.txt", ["Leistungen für Wohnraum"]),
    ("sgb9-77.txt", [
        "Beschaffung, den Umbau, die Ausstattung und die Erhaltung von Wohnraum",
    ]),
    ("sgb11-40.txt", ["wohnumfeldverbessernde Maßnahmen", "4 180 Euro", "16 720 Euro"]),
    ("kfw-455b.txt", [
        "keine Anträge mehr",
        "Altersgerecht Umbauen",
    ]),
    ("kfw-159.txt", ["50.000"]),
]

fails = 0
for fname, needles in CHECKS:
    p = D / fname
    if not p.exists():
        print(f"MISSING FILE: {fname}")
        fails += 1
        continue
    txt = p.read_text(encoding="utf-8", errors="replace")
    for n in needles:
        if n in txt:
            print(f"PASS  {fname} :: {n[:80]}")
        else:
            print(f"FAIL  {fname} :: {n[:80]}")
            fails += 1
print(f"\n=== {fails} FAILURES ===")
sys.exit(0)
