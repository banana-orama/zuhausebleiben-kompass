# 30.12.2026: Verbatim-Extraktion fuer notes.md (Header gii, §61-Satz, LFI-Kontexte)
import html, re, pathlib

D = pathlib.Path(__file__).parent.parent / "pnog-bgbl-readback-301226"
raw = (D / "gii_sgb11_gesamtausgabe.html").read_bytes().decode("latin-1")
t = re.sub(r"\s+", " ", html.unescape(raw))
m = re.search(r"Zuletzt geändert durch Art\. \d+ G v\. [\d.]+ (?:II |I )?Nr\. \d+", t)
print("Header verbatim:", m.group(0) if m else "REGEX MISS")

D2 = pathlib.Path(__file__).parent
raw2 = (D2 / "gii_sgb5_61.html").read_bytes().decode("latin-1")
t2 = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw2)))
i = t2.find("mindestens jedoch 5 Euro")
print("§61-Kontext:", t2[max(0, i - 160):i + 120] if i >= 0 else "MISS")

raw3 = (D2 / "lfi_mv_produktseite_301226.html").read_bytes().decode("utf-8")
t3 = re.sub(r"\s+", " ", html.unescape(re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw3, flags=re.S | re.I)))
t3 = re.sub(r"<[^>]+>", " ", t3)
t3 = re.sub(r"\s+", " ", t3)
for m3 in re.finditer("Richtlinie", t3):
    print("LFI-Kontext:", t3[max(0, m3.start() - 100):m3.start() + 120].strip()[:230])
