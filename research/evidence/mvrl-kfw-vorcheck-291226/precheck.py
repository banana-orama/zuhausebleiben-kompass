# 29.12.2026: Vorcheck 01.01-Einheit — KfW-455-B-Konditionen live + MV-RL-Nachfolger-Signale
# (Read-only; Content-Flips bleiben gemäß operations/ready-to-fire-010127.md im 01.01-Fenster)
import html, re, pathlib, urllib.request, ssl

D = pathlib.Path(__file__).parent
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15"}
ctx = ssl.create_default_context()

def fetch(url, dest):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
            data = r.read()
            if dest:
                (D / dest).write_bytes(data)
            return r.status, data
    except Exception as e:
        return None, str(e).encode()

def clean_utf8(data):
    txt = data.decode("utf-8", errors="replace")
    txt = html.unescape(txt)          # KfW-Trap: &shy;-ENTITY vor U+00AD-Strip entpacken
    txt = txt.replace("\u00ad", "")
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt)
    return txt

print("=== KfW 455-B Produktseite ===")
st, data = fetch("https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/", "kfw_455b_291226.html")
print("status:", st, "| bytes:", len(data))
if st == 200:
    t = clean_utf8(data)
    for needle in ["nicht mehr beantragen", "2027 wieder möglich", "wieder möglich", "4.000", "Wohneinheit", "2027", "Bundesmittel"]:
        # case-normalized search (KfW-Seiten vermischen Groß/Kleinschreibung)
        print(f"  '{needle}':", t.lower().count(needle.lower()))
    # Kontext-Sätze
    for m in re.finditer(r"[^.]*2027[^.]*\.", t):
        s = m.group(0).strip()
        if len(s) < 400:
            print("  2027-Satz:", s[:300])

print()
print("=== LFI-MV Produktseite (Erwartung: automatisierter Abruf blockiert) ===")
st, data = fetch("https://www.lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen/", "lfi_mv_produktseite_291226.html")
print("status:", st, "| bytes:", len(data))

print()
print("=== regierung-mv.de RL-Download id=1602564 (Erwartung: aktuelles RLPaBaWo-Lesefassung-PDF) ===")
st, data = fetch("https://www.regierung-mv.de/serviceassistent/download?id=1602564", "regierung_mv_rl_291226.pdf")
print("status:", st, "| bytes:", len(data))

print()
print("=== Wayback CDX: LFI-MV Produktseite (Snapshots Nov/Dez 2026) ===")
st, data = fetch("http://web.archive.org/cdx/search/cdx?url=lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen&output=text&from=20261101&to=20261230&limit=30", None)
print("status:", st)
print(data.decode("utf-8", errors="replace") if st else data)

print()
print("=== Wayback CDX: RL-Lesefassung-PDF (Snapshots Nov/Dez 2026) ===")
st, data = fetch("http://web.archive.org/cdx/search/cdx?url=lfi-mv.de/export/sites/lfi/.galleries/personenaufzuege-und-lifte-barrierearmes-wohnen/lesefassung-richtlinie-inkl-aenderungserlasse.pdf&output=text&from=20261101&to=20261230&limit=30", None)
print("status:", st)
print(data.decode("utf-8", errors="replace") if st else data)

print()
print("=== mecklenburg-vorpommern.de Wohnraumförderung-Seite (Nachfolger-Signal-Pfad) ===")
st, data = fetch("https://mecklenburg-vorpommern.de/seite/wohnraumfoerderung", "mv_wohnraumfoerderung_291226.html")
print("status:", st, "| bytes:", len(data))
if st == 200:
    t = clean_utf8(data)
    for needle in ["RLPaBaWo", "Personenaufzüge", "2027", "Modernisierungsrichtlinie", "außer Kraft"]:
        print(f"  '{needle}':", t.lower().count(needle.lower()))
    idx = t.lower().find("modernisierungsrichtlinie")
    if idx >= 0:
        print("  Kontext:", t[max(0, idx-250):idx+350])
