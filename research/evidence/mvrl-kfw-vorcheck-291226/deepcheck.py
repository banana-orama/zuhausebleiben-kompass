# 29.12.2026: Vertiefung — LFI-Live-Inhalt + Snapshot-Diff + RL-PDF-Geltung + MV-Landesportal-Kontexte
import html, re, pathlib, subprocess, urllib.request, ssl

D = pathlib.Path(__file__).parent
G = pathlib.Path(__file__).parent.parent / "pnog-bgbl-readback-291226"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15"}
ctx = ssl.create_default_context()

def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
        return r.read()

def clean(data, enc="utf-8"):
    txt = data.decode(enc, errors="replace")
    txt = html.unescape(txt)
    txt = txt.replace("\u00ad", "")
    txt = re.sub(r"<[^>]+>", " ", txt)
    return re.sub(r"\s+", " ", txt)

print("=== 1. gii Voll-Header (aus roher Gesamtausgabe) ===")
raw = (G / "gii_sgb11_gesamtausgabe.html").read_bytes().decode("latin-1")
t = html.unescape(raw); t = re.sub(r"<[^>]+>", " ", t); t = re.sub(r"\s+", " ", t)
m = re.search(r"Zuletzt geändert durch.{0,90}", t)
print("Header:", m.group(0) if m else "NICHT GEFUNDEN")

print()
print("=== 2. LFI-MV Produktseite LIVE (gerade geladen, 24 KB) ===")
liv = clean((D / "lfi_mv_produktseite_291226.html").read_bytes())
print("len:", len(liv))
for n in ["2026", "2027", "Geltungsjahr", "außer Kraft", "4.500", "30 %", "nicht mehr", "Antrag"]:
    print(f"  '{n}':", liv.count(n))
for m in re.finditer(r"[^.]*2027[^.]*\.", liv):
    print("  2027-Satz:", m.group(0).strip()[:280])
for m in re.finditer(r"[^.]*Geltungsjahr[^.]*\.", liv):
    print("  Geltungsjahr-Satz:", m.group(0).strip()[:280])

print()
print("=== 3. Wayback-Snapshot 08.12. vs LIVE (geändert?) ===")
try:
    snap = fetch("http://web.archive.org/web/20261208143514/https://www.lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen/")
    (D / "lfi_mv_snapshot_081226.html").write_bytes(snap)
    s = clean(snap)
    print("snapshot len:", len(s), "| live len:", len(liv))
    # Kern-Needle-Vergleich (Archive-Toolbar rausfiltern: needle-basiert statt byte-diff)
    for n in ["2026", "2027", "4.500", "Geltungsjahr"]:
        print(f"  snapshot '{n}':", s.count(n))
    print("  needle-identisch:", all(liv.count(n) == s.count(n) for n in ["2026", "2027", "4.500", "Geltungsjahr"]))
    print("  live-Text 1. Programmabschnitt:", liv[200:800])
except Exception as e:
    print("snapshot-FeHLER:", e)

print()
print("=== 4. mv_wohnraumfoerderung 'Personenaufzüge'-Kontexte ===")
t4 = clean((D / "mv_wohnraumfoerderung_291226.html").read_bytes())
hits = [m.start() for m in re.finditer("Personenaufzüge", t4)]
print("hits:", len(hits))
for i in hits[:6]:
    print("  …", t4[max(0, i-160):i+160].strip(), "…")

print()
print("=== 5. regierung-mv.de RL-PDF (338 KB) — Geltungs-Stand ===")
pdf = D / "regierung_mv_rl_291226.pdf"
try:
    out = subprocess.run(["pdftotext", "-layout", str(pdf), str(D / "regierung_mv_rl_291226.txt")], capture_output=True, timeout=60)
    print("pdftotext rc:", out.returncode, out.stderr.decode()[:200])
    txt = (D / "regierung_mv_rl_291226.txt").read_text("utf-8", errors="replace")
    txt = re.sub(r"\s+", " ", txt)
    for n in ["31. Dezember 2026", "außer Kraft", "01. Januar 2026", "1. Januar 2027", "2027", "Treppenlift", "Treppensitzlift"]:
        print(f"  '{n}':", txt.count(n))
    for m in re.finditer(r"[^.]*außer Kraft[^.]*\.", txt):
        print("  außer-Kraft-Satz:", m.group(0).strip()[:300])
    for m in re.finditer(r"[^.]*2027[^.]*\.", txt):
        print("  2027-Satz:", m.group(0).strip()[:200])
except Exception as e:
    print("pdftotext-Fehler:", e)
