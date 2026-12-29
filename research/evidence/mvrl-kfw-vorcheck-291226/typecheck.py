# 29.12.2026: Typ-Check regierung-mv-Download + 2026/2027-Kontexte LFI live/snapshot
import re, zipfile, pathlib, html

D = pathlib.Path(__file__).parent

print("=== 1. Dateityp regierung_mv_rl_291226.pdf ===")
blob = (D / "regierung_mv_rl_291226.pdf").read_bytes()
print("size:", len(blob), "| head 16:", blob[:16])
print("magic:", "ZIP/DOCX" if blob[:2] == b"PK" else ("PDF" if blob[:4] == b"%PDF" else "anderes"))

print()
print("=== 2. LFI live: alle 2026/Antrag-Fenster + erster Absatz nach Programmkopf ===")
liv = (D / "lfi_mv_produktseite_291226.html").read_bytes().decode("utf-8", errors="replace")
liv = html.unescape(liv).replace("\u00ad", "")
liv = re.sub(r"<[^>]+>", " ", liv); liv = re.sub(r"\s+", " ", liv)
for m in re.finditer("2026", liv):
    print("  2026-Kontext:", liv[max(0, m.start()-140):m.start()+140])
i = liv.find("Gewährung von Zuwendungen")
print("  Programm-Block:", liv[i:i+1200] if i >= 0 else "kopf nicht gefunden")

print()
print("=== 3. Wayback-Snapshot 08.12: 2027-/2026-Kontexte (Toolbar separat auswerten) ===")
sn = (D / "lfi_mv_snapshot_081226.html").read_bytes().decode("utf-8", errors="replace")
sn = html.unescape(sn).replace("\u00ad", "")
sn = re.sub(r"<[^>]+>", " ", sn); sn = re.sub(r"\s+", " ", sn)
for m in re.finditer("2027", sn):
    print("  2027-Kontext:", sn[max(0, m.start()-160):m.start()+160])
for m in re.finditer("2026", sn):
    print("  2026-Kontext:", sn[max(0, m.start()-100):m.start()+100])

print()
print("=== 4. DOCX-Lesefassung: Textextraktion + Geltungs-Needles (falls ZIP) ===")
if blob[:2] == b"PK":
    try:
        with zipfile.ZipFile(D / "regierung_mv_rl_291226.pdf") as z:
            names = z.namelist()
            print("zip-Einträge (Auszug):", [n for n in names if "document" in n.lower() or "core.xml" in n][:6])
            xml = z.read("word/document.xml").decode("utf-8", errors="replace")
            txt = re.sub(r"<[^>]+>", " ", xml)
            txt = html.unescape(txt)
            txt = re.sub(r"\s+", " ", txt)
            print("text len:", len(txt))
            for n in ["31. Dezember 2026", "außer Kraft", "01. Januar 2026", "2027", "Treppenlift", "Treppensitzlift", "4.500"]:
                print(f"  '{n}':", txt.count(n))
            for m in re.finditer(r"[^.]*außer Kraft[^.]*\.", txt):
                print("  außer-Kraft-Satz:", m.group(0).strip()[:320])
            (D / "regierung_mv_rl_text.txt").write_text(txt[:20000], "utf-8")
    except Exception as e:
        print("zip-Fehler:", e)
