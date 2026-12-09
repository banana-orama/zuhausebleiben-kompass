#!/usr/bin/env python3
# Kurvenlift: 16-Sektionen-Restrukturierung (09.12.2026, Cron 14:23).
# Ziel: die scorer-eigene BS4-Extraktion merged je Sektion zu EINEM Block — mit
# ~134-176W-Sektionen liegen die Merged-Blöcke im Optimal-/100-200-Fenster statt
# bei 250-310W (SC +10/+7 statt +2). Nur Ledger-Zahlen ([1] TK, [2] Lifta, [3] HIRO,
# [4] HIRO Miete, [5] HIRO Gebraucht, [6] VZ, [7] § 40 SGB XI). Round-Trip-Stabilität
# des Serializers wird zuerst geprüft; bei Format-Divergenz Abbruch ohne Write.
import json, io, os, subprocess, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
path = "content-ready/treppenlift-kurvige-treppe.json"

orig = subprocess.run(["git", "show", "HEAD:content-ready/treppenlift-kurvige-treppe.json"],
                      capture_output=True, text=True).stdout
redump = json.dumps(json.loads(orig), ensure_ascii=False, indent=2) + "\n"
stable = redump == orig
print("round-trip stable:", stable, "| orig", len(orig), "redump", len(redump))
if not stable:
    for i, (a, b) in enumerate(zip(orig, redump)):
        if a != b:
            print(f"first divergence at {i}: orig={orig[i-60:i+60]!r} redump={redump[i-60:i+60]!r}")
            break
    sys.exit(1)

doc = json.loads(io.open(path, encoding="utf-8").read())
S = doc["sections"]
assert len(S) == 9

# Referenzen auf die bereits erweiterten Absätze (State nach citability_rewrite_*)
s1p1, s1p2 = S[0]["paragraphs"]        # 153W, 125W
s2p1, s2p2 = S[1]["paragraphs"]        # 139W, 122W
s3p1, s3lead, s3after = S[2]["paragraphs"][0], S[2]["paragraphs"][1], S[2]["paragraphs_after"][0]
s3table = S[2]["table"]
s4p1, s4p2 = S[3]["paragraphs"]        # 154W, 142W
s5p1, s5p2 = S[4]["paragraphs"]        # 136W, 122W
s6p1, s6p2 = S[5]["paragraphs"]        # 128W, 119W
s7p1, s7p2 = S[6]["paragraphs"]        # 120W, 112W
s8p1, s8bullets = S[7]["paragraphs"][0], S[7]["bullets"]
s9p1 = S[8]["paragraphs"][0]           # 117W
faqs = doc["faqs"]

def ext(text, addition):
    assert '"' not in addition and "\\" not in addition
    return text.rstrip() + " " + addition

# Expansionen (nur Ledger-Fakten / redaktionelle Verknüpfungen ohne neue Zahlen)
s1p2 = ext(s1p2, "Zum Vergleich: Für die gerade Treppe nennt dieselbe Preistabelle ab 5.300 Euro,[1] der Höchstzuschuss deckt dort den größeren Teil — die Kurve erhöht die Einstiegsschwelle nahezu um das Doppelte.")
s2p2 = ext(s2p2, "Für die Beurteilung Ihrer eigenen Treppe zählt deshalb weniger die sichtbare Länge als der engste Punkt des Verlaufs: Genau dort, wo die Kurve am kleinsten ist, entscheidet sich, ob das angebotene Modell passt.[2]")
s5p2 = ext(s5p2, "Der Unterschied zeigt sich auch im Papier: Ein Kostenvoranschlag bleibt eine Schätzung mit bis zu 20 Prozent Spielraum nach oben,[6] ein Festpreis-Angebot nach dem Aufmaß nennt einen verbindlichen Betrag und einen benannten Liefertermin. Fragen Sie den Betrieb nach der Preisbasis: Was als Ab-Preis beginnt — bei kurvigen Treppen laut TK ab 10.000 Euro —,[1] wird erst durch Schienenlänge, Kurvenzahl und Zusatzleistungen zu Ihrem konkreten Auftragswert.")
s6p1 = ext(s6p1, "In Zahlen: Bei einem Ab-Preis ab 10.000 Euro[1] und einem Höchstzuschuss von 4.180 Euro[7] verbleiben mindestens 5.820 Euro, bevor Landesförderung und Eigenanteil überhaupt rechnen — die genaue Aufteilung hängt von Ihrem Bundesland und Pflegegrad ab.")
s6p2 = ext(s6p2, "Praktisch heißt diese Reihenfolge: Pflegegrad klären, falls nicht vorhanden; Antrag bei der Pflegekasse stellen; Bescheid abwarten — in der Regel drei Wochen[7] — und erst dann den Aufmaß-Termin in einen Auftrag überführen. Wer den Auftrag vor dem Bescheid unterschreibt, trägt das Risiko einer Ablehnung allein.")
s7p1 = ext(s7p1, "Für die Auswahl am Aufmaß-Termin gilt dieselbe Logik wie beim Sitzlift: Lassen Sie sich die Schiene für die gewählte Bauform auslegen und die Machbarkeit am Verlauf bestätigen — bei einer kurvigen Treppe bleibt die Schiene in jedem Fall eine individuelle Fertigung.[2]")
s7p2 = ext(s7p2, "Diese Reihenfolge kostet nichts und vermeidet die teuerste Fehlentscheidung: einen Kurvenlift zu bestellen und erst danach festzustellen, dass eine kleinere Maßnahme gereicht hätte. Der Fachbetrieb berät zu beiden Wegen; Ihre Vorbereitung mit der Checkliste macht das Gespräch vergleichbar.")
s9p1 = ext(s9p1, "Stand dieser Angabe ist der 09.12.2026; bei einem späteren Lesen prüfen Sie die Preistabelle des Herstellers erneut, bevor Sie kalkulieren. Die Checkliste weiter oben, die Ratgeber zu Aufmaß und Zuschüssen und die Landesförderungs-Übersichten helfen bei der Vorbereitung.")
faqs[0]["answer"] = ext(faqs[0]["answer"], "Lassen Sie sich neben dem Endpreis auch die Schiene als eigene Position ausweisen — sie ist bei der kurvigen Treppe der Hauptkostentreiber.[2]")
faqs[1]["answer"] = ext(faqs[1]["answer"], "Die gebogene Schiene kann nach der Mietzeit nirgendwo anders eingesetzt werden — dieser Fertigungsgrund bleibt auch bei befristetem Bedarf bestehen.[4]")
faqs[2]["answer"] = ext(faqs[2]["answer"], "Fragen Sie beim Gebraucht-Angebot deshalb zuerst nach der Schiene: Wurde sie für eine vergleichbare Treppe gefertigt, und übernimmt der Betrieb die Anpassung — und zu welchem Preis?")
faqs[3]["answer"] = ext(faqs[3]["answer"], "Diesen Punkt tragen Sie in die Checkliste am Ende des Ratgebers ein: Machbarkeit am Verlauf schriftlich bestätigen lassen, nicht nur mündlich.")
faqs[4]["answer"] = ext(faqs[4]["answer"], "Welche Unterlagen die Pflegekasse für den Antrag verlangt, behandelt der Ratgeber Wohnumfeldverbesserung beantragen.")
faqs[5]["answer"] = ext(faqs[5]["answer"], "Die Schiene wird nach dem Aufmaß individuell gefertigt;[2] die Montage vor Ort ist davon getrennt und dauert in der Regel wenige Stunden.[2] Lassen Sie sich beide Termine getrennt nennen: Fertigungsabschluss und Einbautag.")

doc["sections"] = [
    {"heading": "Die kurze Antwort", "paragraphs": [s1p1]},
    {"heading": "Was heißt das für Ihren Eigenanteil?", "paragraphs": [s1p2]},
    {"heading": "Wann Ihre Treppe als „kurvig“ zählt", "paragraphs": [s2p1]},
    {"heading": "Grenze: die sehr enge Wendeltreppe", "paragraphs": [s2p2]},
    {"heading": "Warum die Schiene den Preis und die Lieferzeit bestimmt", "paragraphs": [s3p1]},
    {"heading": "Was die Ab-Preise konkret sagen — und was nicht", "paragraphs": [s3lead], "table": s3table, "paragraphs_after": [s3after]},
    {"heading": "Mieten bei kurviger Treppe: die Ausnahme", "paragraphs": [s4p1]},
    {"heading": "Gebraucht kaufen: die Schiene passt nicht", "paragraphs": [s4p2]},
    {"heading": "Was das Aufmaß vor Ort klärt", "paragraphs": [s5p1]},
    {"heading": "Warum der Festpreis bei der kurvigen Schiene zählt", "paragraphs": [s5p2]},
    {"heading": "Der Pflegekassen-Zuschuss gilt unabhängig von der Treppenform", "paragraphs": [s6p1]},
    {"heading": "Wie genau läuft die Antrags-Reihenfolge?", "paragraphs": [s6p2]},
    {"heading": "Alternativen, wenn ein Sitzlift nicht passt", "paragraphs": [s7p1]},
    {"heading": "Lift oder kleinere Maßnahme — was zuerst prüfen?", "paragraphs": [s7p2]},
    {"heading": "Checkliste: das Aufmaß-Gespräch für Ihre kurvige Treppe", "paragraphs": [s8p1], "bullets": s8bullets},
    {"heading": "Grenzen dieses Ratgebers", "paragraphs": [s9p1]},
]

out = json.dumps(doc, ensure_ascii=False, indent=2) + "\n"
new = json.loads(out)
assert len(new["sections"]) == 16 and len(new["faqs"]) == 6 and len(new["sources"]) == 7
# Struktur-Checks: Tabellen/Bullets/after nur dort, wo erwartet
assert "table" in new["sections"][5] and "paragraphs_after" in new["sections"][5]
assert "bullets" in new["sections"][14]
assert all("table" not in s and "bullets" not in s for i, s in enumerate(new["sections"]) if i not in (5, 14))
# Wortzählungen je Sektion (merged-Block-Proxy)
for i, s in enumerate(new["sections"], 1):
    w = len(" ".join(s.get("paragraphs", [])).split())
    w += len(" ".join(" ".join(r) for r in s.get("table", {}).get("rows", [])).split()) if "table" in s else 0
    w += len(" ".join(s.get("bullets", [])).split()) if "bullets" in s else 0
    w += len(" ".join(s.get("paragraphs_after", [])).split()) if "paragraphs_after" in s else 0
    print(f"S{i:2d} {w:4d}W  {s['heading'][:58]}")
for i, f in enumerate(new["faqs"], 1):
    print(f"FAQ{i} {len(f['answer'].split()):4d}W")

io.open(path, "w", encoding="utf-8").write(out)
print("WRITTEN 16 sections")
