# 29.12.2026: RLPaBaWo-Lesefassung DOCX + Vierte-VwV-PDF vom Landesportal ziehen + Geltungs-Needles; LFI-Dokumente direkt fetchen
import re, html, pathlib, urllib.request, ssl, subprocess, zipfile

D = pathlib.Path(__file__).parent
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15"}
ctx = ssl.create_default_context()

def fetch(url, dest=None):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
            data = r.read()
            if dest:
                (D / dest).write_bytes(data)
            return r.status, data
    except Exception as e:
        return None, str(e).encode()

# 1. Dokument-URIs aus der gespeicherten Landesportal-Seite
page = (D / "mv_wohnraumfoerderung_291226.html").read_bytes().decode("utf-8", errors="replace")
uris = re.findall(r'"uri":\{"value":"(public://[^"]+)"\}', page)
labels = re.findall(r'"name":"([^"]*(?:Lesefassung|Verwaltungsvorschrift|Personenaufzüge)[^"]*)"', page)
print("=== 1. Dokument-URIs auf der Landesportal-Seite ===")
for u in uris:
    print("  uri:", u)
for l in set(labels):
    print("  label:", l)

# 2. Voll-URLs bauen und ziehen (public:// → sites/default/files/)
base = "https://mecklenburg-vorpommern.de/sites/default/files/"
targets = {}
for u in uris:
    fname = u.split("/")[-1]
    if "Personenaufz" in fname or "Lesefassung" in fname or "Verwaltungsvorschrift" in fname:
        targets[fname] = u.replace("public://", base).replace(" ", "%20")
print("\n=== 2. Download der Landes-Dokumente ===")
for fname, url in targets.items():
    st, data = fetch(url, "mv_" + re.sub(r"[^A-Za-z0-9._-]", "_", fname))
    print(f"  {fname}: status {st}, bytes {len(data)}")

# 3. LFI-Dokumente DIREKT (Bot-Wall heute offen?)
print("\n=== 3. LFI-Dokumente direkt ===")
for name, url in [
    ("lfi_rl_pdf", "https://www.lfi-mv.de/export/sites/lfi/.galleries/personenaufzuege-und-lifte-barrierearmes-wohnen/lesefassung-richtlinie-inkl-aenderungserlasse.pdf"),
    ("lfi_merkblatt_pdf", "https://www.lfi-mv.de/export/sites/lfi/.galleries/personenaufzuege-und-lifte-barrierearmes-wohnen/merkblatt-personenaufzuege-lifte-barrierearmes-wohnen.pdf"),
]:
    st, data = fetch(url, name + "_291226.pdf")
    print(f"  {name}: status {st}, bytes {len(data)}")

# 4. Geltungs-Needles je Dokument
def needles_from_text(txt, label):
    txt = re.sub(r"\s+", " ", txt)
    print(f"\n=== 4. Needles: {label} (len {len(txt)}) ===")
    for n in ["31. Dezember 2026", "außer Kraft", "01. Januar 2026", "2027", "Treppenlift", "Treppensitzlift", "4.500", "15.000"]:
        print(f"  '{n}':", txt.count(n))
    for m in re.finditer(r"[^.]*außer Kraft[^.]*\.", txt):
        s = m.group(0).strip()
        if len(s) < 400:
            print("  außer-Kraft-Satz:", s[:340])

for f in sorted(D.glob("mv_*.pdf")) + sorted(D.glob("lfi_*_291226.pdf")):
    if not f.name.endswith(".pdf"):
        continue
    out = f.with_suffix(".txt")
    r = subprocess.run(["pdftotext", "-layout", str(f), str(out)], capture_output=True, timeout=60)
    if r.returncode == 0 and out.exists():
        needles_from_text(out.read_text("utf-8", errors="replace"), f.name)
    else:
        print(f"\n=== 4. {f.name}: pdftotext rc {r.returncode}: {r.stderr.decode()[:120]}")

for f in D.glob("mv_*.docx"):
    try:
        with zipfile.ZipFile(f) as z:
            xml = z.read("word/document.xml").decode("utf-8", errors="replace")
            txt = html.unescape(re.sub(r"<[^>]+>", " ", xml))
            needles_from_text(txt, f.name)
    except Exception as e:
        print(f"\n=== 4. {f.name}: zip-Fehler {e}")
