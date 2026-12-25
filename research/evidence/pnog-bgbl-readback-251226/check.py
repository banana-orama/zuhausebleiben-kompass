# PNOG-Verkuendungs-Readback #6 (25.12.2026) — gii-Signale (latin-1, Entities, U+00AD)
import html, re, pathlib

D = pathlib.Path(__file__).parent

def clean(name):
    raw = (D / name).read_bytes().decode("latin-1")
    txt = html.unescape(raw)
    txt = txt.replace("\u00ad", "")
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = re.sub(r"\s+", " ", txt)
    return txt

g = clean("gii_sgb11_gesamtausgabe.html")
print("=== Gesamtausgabe SGB XI ===")
print("len:", len(g))
hdr = re.findall(r"Zuletzt ge.{0,3}ndert durch[^.(]*", g)
print("Header:", hdr[:1])
print("'Neuordnung der Pflegeversicherung':", g.count("Neuordnung der Pflegeversicherung"))

p39 = clean("gii_39.html")
print("=== __39 ===")
print("len:", len(p39))
print("Verhinderungspflege:", p39.count("Verhinderungspflege"))
print("Überbrückungsbetrag:", p39.count("Überbrückungsbetrag"), "| Ueberbrueckung:", p39.count("berbrueckungsbetrag"))

p39b = clean("gii_39b.html")
print("=== __39b ===")
print("len:", len(p39b))
print("body:", p39b[:220])

p42a = clean("gii_42a.html")
print("=== __42a ===")
print("len:", len(p42a))
print("Beratungsbesuch:", p42a.count("Beratungsbesuch"))

p45b = clean("gii_45b.html")
print("=== __45b ===")
print("len:", len(p45b))
print("Entlastungsbetrag:", p45b.count("Entlastungsbetrag"))
print("131:", p45b.count("131"), "| 125:", p45b.count("125"))
