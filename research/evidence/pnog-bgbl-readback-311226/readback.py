# 31.12.2026 (Cron 14:23): PNOG-Verkuendungs-Readback #10 (Fall-B-Entscheid) + Ein-Tages-Vorlauf auf die 01.01-Einheit
# Methodik identisch zu ../pnog-bgbl-readback-301226/fetch_check.py (#9) + ../0101-vorcheck-301226/vorcheck.py (§61/MV-RL/KfW).
# Erwartungen laut operations/ready-to-fire-010127.md (Fall B): Header weiter NotfVRG I Nr. 383, §39b 404, §61 5/10-Altstand.
# 01.01-Flip KOMMT NUR bei tatsaechlichem gii-Flip — dieses Script ist der Vorlauf-Evidenzgeber, keine Edit-Freigabe.
import html, re, pathlib, urllib.request, ssl

D = pathlib.Path(__file__).parent
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15"}
ctx = ssl.create_default_context()

def fetch(url, dest):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
            data = r.read()
            (D / dest).write_bytes(data)
            return r.status, len(data)
    except Exception as e:
        return None, str(e)

def strip_tags(txt):
    txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt)
    return txt

def clean_latin1(name):
    raw = (D / name).read_bytes().decode("latin-1")
    return strip_tags(html.unescape(raw).replace("\u00ad", ""))

def clean_utf8(name):
    raw = (D / name).read_bytes().decode("utf-8", "replace")
    return strip_tags(html.unescape(raw).replace("\u00ad", ""))

print("=== A. PNOG-Verkuendungs-Readback #10 (gii SGB XI, latin-1) ===")
BASE = "https://www.gesetze-im-internet.de/sgb_11/"
FILES = {
    "gii_sgb11_gesamtausgabe.html": "BJNR101500994.html",
    "gii_39.html": "__39.html",
    "gii_39b.html": "__39b.html",
    "gii_42a.html": "__42a.html",
    "gii_45b.html": "__45b.html",
}
res = {}
for dest, path in FILES.items():
    res[dest] = fetch(BASE + path, dest)
    print("FETCH", path, "->", res[dest][0], res[dest][1] if res[dest][0] is None else res[dest][1])

if res["gii_sgb11_gesamtausgabe.html"][0] == 200:
    g = clean_latin1("gii_sgb11_gesamtausgabe.html")
    print("-- Gesamtausgabe: len", len(g))
    hdr = re.findall(r"Zuletzt ge.{0,3}ndert durch[^()]*", g)
    print("Header:", hdr[:1])
    print("'Neuordnung der Pflegeversicherung':", g.count("Neuordnung der Pflegeversicherung"))
    print("'I Nr. 383':", g.count("I Nr. 383"))
if res["gii_39.html"][0] == 200:
    p = clean_latin1("gii_39.html")
    print("-- __39: Verhinderungspflege", p.count("Verhinderungspflege"), "| Ueberbrueckung", p.count("berbrueckungsbetrag"))
if res["gii_39b.html"][0] == 200:
    p = clean_latin1("gii_39b.html")
    print("-- __39b 200(!): len", len(p), "| Ueberbrueckung", p.count("berbrueckungsbetrag"), "| 1 100:", p.count("1 100"))
elif res["gii_39b.html"][0] is None and "HTTP Error 404" in str(res["gii_39b.html"][1]):
    print("-- __39b: 404 (Alt-Stand weiter; Fall-B-Signal)")
else:
    print("-- __39b:", res["gii_39b.html"])
if res["gii_42a.html"][0] == 200:
    p = clean_latin1("gii_42a.html")
    print("-- __42a: 200 (existiert weiter), len", len(p), "| 3 539:", p.count("3 539"))
if res["gii_45b.html"][0] == 200:
    p = clean_latin1("gii_45b.html")
    print("-- __45b: '131':", p.count("131"), "| '125':", p.count("125"))

print()
print("=== B. § 61 SGB V (gii sgb_5, latin-1) — Flip-Trigger '7,50/15' ===")
st, info = fetch("https://www.gesetze-im-internet.de/sgb_5/__61.html", "gii_sgb5_61.html")
print("status:", st, "bytes:", info if st is None else info)
if st == 200:
    t = clean_latin1("gii_sgb5_61.html")
    for needle in ["mindestens jedoch 5 Euro", "höchstens 10 Euro", "mindestens jedoch 7,50 Euro", "höchstens 15 Euro", "zehn vom Hundert"]:
        print(f"  {needle!r}:", t.count(needle))
    m = re.search(r"Die Zuzahlung betr.{0,3}gt[^.]{0,200}\.", t)
    print("Satz:", m.group(0) if m else "—")

print()
print("=== C. MV-RL / LFI-MV (Produktseite + RL-PDF) — Fall-b-Vorlauf ===")
st, info = fetch("https://www.lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen/", "lfi_mv_produktseite_311226.html")
print("Produktseite status:", st, "bytes:", info if st is None else info)
if st == 200:
    raw = (D / "lfi_mv_produktseite_311226.html").read_bytes()
    try:
        raw_txt = raw.decode("utf-8"); enc = "utf-8"
    except UnicodeDecodeError:
        raw_txt = raw.decode("latin-1"); enc = "latin-1"
    t = strip_tags(html.unescape(raw_txt).replace("\u00ad", ""))
    print("enc:", enc, "len:", len(t))
    for needle in ["31. Dezember 2026", "außer Kraft", "2027", "Richtlinie"]:
        print(f"  {needle!r}:", t.count(needle))
st, info = fetch("https://www.lfi-mv.de/export/sites/lfi/.galleries/personenaufzuege-und-lifte-barrierearmes-wohnen/lesefassung-richtlinie-inkl-aenderungserlasse.pdf", "lfi_rl_pdf_311226.pdf")
print("RL-PDF status:", st, "bytes:", info if st is None else info)

print()
print("=== D. KfW-455-B (UTF-8; unescape VOR U+00AD-Strip) — Betraege-Vorlauf ===")
st, info = fetch("https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/", "kfw_455b_311226.html")
print("status:", st, "bytes:", info if st is None else info)
if st == 200:
    t = clean_utf8("kfw_455b_311226.html")
    for needle in ["wieder möglich", "in 2027", "erst im Verlauf des Jahres 2027", "4.000", "Wohneinheit", "Haushaltsmittel"]:
        print(f"  {needle!r}:", t.count(needle))
    m = re.search(r"[^.]{0,120}wieder möglich[^.]{0,200}\.", t)
    print("2027-Satz:", (m.group(0)[:320] if m else "—"))

print()
print("=== FALL-ENTSCHEID #10 ===")
ga = res["gii_sgb11_gesamtausgabe.html"][0] == 200
flip = False
if ga:
    g = clean_latin1("gii_sgb11_gesamtausgabe.html")
    hdr = re.findall(r"Zuletzt ge.{0,3}ndert durch[^()]*", g)
    h = hdr[0] if hdr else ""
    print("Header-komplett:", h.strip())
    if ("383" not in h) or (g.count("Neuordnung der Pflegeversicherung") > 0) or res["gii_39b.html"][0] == 200:
        flip = True
print("PNOG-Flip-Signal:", "JA — Fall A vorziehen!" if flip else "NEIN — Fall B bleibt (keine Edits an PNOG-Zeitformen heute)")
print("§61-Flip-Signal: siehe B-Ausgabe (7,50/15 > 0x = Flip morgen faellig)")
