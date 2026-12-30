# 30.12.2026: Vorcheck der 01.01.2027-Einheit (read-only) — §61 SGB V (gii, latin-1) + MV-RL (LFI-MV live) + KfW-455-B (UTF-8, &shy;-Entity-Trap)
# §61: heute ALTER Stand erwartet (5/10 €; Neufassung 7,50/15 € erst zum 01.01. in der gii-Konsolidierung) -> tomorrow's flip needs this before-picture.
# KfW-Trap dokumentiert: html.unescape VOR dem U+00AD-Strip (Seite trägt &shy; als Entity), Needles nur auf gereinigtem Text.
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
            return r.status, len(data), dict(r.headers)
    except Exception as e:
        return None, str(e), {}

def strip_tags(txt):
    txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt)
    return txt

print("=== 1. § 61 SGB V (gii, latin-1) ===")
st, info, _ = fetch("https://www.gesetze-im-internet.de/sgb_5/__61.html", "gii_sgb5_61.html")
print("status:", st, "bytes:", info if st is None else f"{info}")
if st == 200:
    raw = (D / "gii_sgb5_61.html").read_bytes().decode("latin-1")
    t = html.unescape(raw).replace("\u00ad", "")
    t = strip_tags(t)
    print("len:", len(t))
    for needle in ["zehn vom Hundert", "mindestens jedoch 5 Euro", "mindestens jedoch 7,50 Euro", "höchstens 10 Euro", "höchstens jedoch 10 Euro", "höchstens 15 Euro", "höchstens jedoch 15 Euro", "Abgabepreis", "Versicherte, die das 18."]:
        print(f"  {needle!r}:", t.count(needle))
    m = re.search(r"Die Zuzahlung betr.{0,3}gt[^.]{0,200}\.", t)
    print("Satz:", m.group(0) if m else "—")

print()
print("=== 2. MV-RL / LFI-MV (Produktseite + RL-PDF-Route) ===")
st, info, hdrs = fetch("https://www.lfi-mv.de/foerderfinder/personenaufzuege-und-lifte-barrierearmes-wohnen/", "lfi_mv_produktseite_301226.html")
print("Produktseite status:", st, "bytes:", info if st is None else f"{info}")
if st == 200:
    raw = (D / "lfi_mv_produktseite_301226.html").read_bytes()
    try:
        raw_txt = raw.decode("utf-8")
        enc = "utf-8"
    except UnicodeDecodeError:
        raw_txt = raw.decode("latin-1")
        enc = "latin-1"
    t = html.unescape(raw_txt).replace("\u00ad", "")
    t = strip_tags(t)
    print("enc:", enc, "len:", len(t))
    for needle in ["31. Dezember 2026", "außer Kraft", "2027", "Richtlinie"]:
        print(f"  {needle!r}:", t.count(needle))
st, info, hdrs = fetch("https://www.lfi-mv.de/export/sites/lfi/.galleries/personenaufzuege-und-lifte-barrierearmes-wohnen/lesefassung-richtlinie-inkl-aenderungserlasse.pdf", "lfi_rl_pdf_301226.pdf")
print("RL-PDF status:", st, "bytes:", info if st is None else f"{info}")

print()
print("=== 3. KfW-455-B (UTF-8; unescape VOR U+00AD-Strip) ===")
st, info, hdrs = fetch("https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/", "kfw_455b_301226.html")
print("status:", st, "bytes:", info if st is None else f"{info}")
if st == 200:
    raw = (D / "kfw_455b_301226.html").read_bytes().decode("utf-8", "replace")
    t = html.unescape(raw)
    t = t.replace("\u00ad", "")
    t = strip_tags(t)
    print("len:", len(t))
    for needle in ["wieder möglich", "in 2027", "erst im Verlauf des Jahres 2027", "4.000", "Wohneinheit", "Haushaltsmittel"]:
        print(f"  {needle!r}:", t.count(needle))
    m = re.search(r"[^.]{0,120}wieder möglich[^.]{0,200}\.", t)
    print("2027-Satz:", (m.group(0)[:320] if m else "—"))
