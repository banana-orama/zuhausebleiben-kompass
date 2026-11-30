#!/usr/bin/env python3
"""Verbatim-Check: alle „…“-Zitate aus QUOTES.md gegen die Evidenz-Dateien prüfen.
Normalisierung: Soft-Hyphen (U+00AD), U+200b, U+2060, Backslash-Escapes entfernt;
NBSP/narrow-NBSP -> Leerzeichen. Exit-Code 1 bei Fehlschlägen."""
import pathlib, re, sys

BASE = pathlib.Path("research/evidence/region-bw-251126")
QUOTES = BASE / "QUOTES.md"

# Reihenfolge der Abschnitte -> zugeordnete Evidenz-Datei(en)
SECTION_FILES = [
    ("Weg 2 (Kern): L-Bank", ["lbank-barrierefreiheit.txt"]),
    ("L-Bank Produktinformationsblatt", ["lbank-produktblatt-barrierefreiheit.txt"]),
    ("L-Bank Konditionenübersicht", ["lbank-konditionen-eigentum-20261120.txt"]),
    ("Z15-Darlehen für schwerbehinderte", ["lbank-z15-schwerbehinderte.txt"]),
    ("service-bw Wohnraumförderung (Förderung von selbst genutztem Wohneigentum beantragen)", ["live-servicebw-wohneigentum-553-rendered.txt"]),
    ("MLW — Förderprogramm", ["mlw-wohnungsbau-bw.txt"]),
    ("MLW-Erlass \u201eEinkommensgrenzen", ["mlw-erlass-einkommensgrenzen-20251201.txt", "mlw-erlass-einkommensgrenzen-anlage-20251201.txt"]),
    ("Stadt Friedrichshafen", ["live-servicebw-kommunal-friedrichshafen-531-rendered.txt"]),
    ("Weg 3: Eingliederungshilfe — Bundesrecht", ["sgb9-113.txt", "sgb9-77.txt"]),
    ("Sozialministerium BW — \u201eEingliederungshilfe", ["smbw-egh.txt"]),
    ("service-bw \u201eEingliederungshilfe", ["live-servicebw-egh-1179-rendered.txt"]),
    ("§ 40 SGB XI", ["sgb11-40.txt", "bmg-wohnanp.txt"]),
    ("Weg 1: Pflegestützpunkte / Beratung BW", ["smbw-pflege-beratung.txt", "bw-pflegestuetzpunkt.txt"]),
    ("Weg 4: KfW-Stand", ["kfw-455b.txt", "kfw-159.txt"]),
]

# Reihenfolge-Invarianz: längster Key-Match gewinnt

def norm(s: str) -> str:
    s = s.replace("\\", "")
    s = re.sub(r"[\u0000-\u001f\u007f]", " ", s.replace("\n", "\n"))
    s = (s.replace("\u00ad", "").replace("\u200b", "").replace("\u2060", "")
           .replace("\u202f", " ").replace("\u00a0", " "))
    s = re.sub(r"\s+", " ", s)
    return s.strip()

def main() -> int:
    md = QUOTES.read_text(encoding="utf-8")
    # Abschnitte splitten
    parts = re.split(r"(?m)^## ", md)[1:]
    total, fails = 0, 0
    for part in parts:
        header = part.split("\n", 1)[0].strip()
        files = None
        best = ""
        for key, f in SECTION_FILES:
            if key in header and len(key) > len(best):
                best, files = key, f
        if files is None:
            print(f"WARNUNG: Abschnitt ohne Mapping uebersprungen: {header[:70]}")
            continue
        texts = []
        for f in files:
            p = BASE / f
            if not p.exists():
                print(f"FEHLT: {f}")
                fails += 1
                continue
            texts.append(norm(p.read_text(encoding="utf-8", errors="replace")))
        hay = "\n".join(texts)
        # Zitate: „…“ — inkl. Fortsetzungen über / … / Trenner; nicht-gierig je Fragment
        quotes = re.findall(r"\u201e(.*?)\u201c", part, flags=re.S)
        for q in quotes:
            qn = norm(q)
            if len(qn) < 3:
                continue
            total += 1
            if qn in hay:
                print(f"PASS [{files[0]}] {qn[:72]}")
            else:
                fails += 1
                print(f"FAIL [{files[0]}] {qn[:110]}")
    print(f"\n=== {total} Zitate geprüft, {fails} FAILS ===")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
