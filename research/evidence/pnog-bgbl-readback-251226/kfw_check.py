# KfW 455 Signal-Check 25.12.2026 (UTF-8, html.unescape VOR U+00AD-Strip, Needles auf gereinigtem Text)
import html, re, pathlib

D = pathlib.Path(__file__).parent
raw = (D / "kfw_455_251226.html").read_bytes().decode("utf-8", errors="replace")
txt = html.unescape(raw)
txt = txt.replace("\u00ad", "")
# Skript/CSS raus, dann Tags
txt = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", txt)
txt = re.sub(r"<[^>]+>", " ", txt)
txt = re.sub(r"\s+", " ", txt)
print("len:", len(txt))
for needle in ("Altersgerecht Umbauen", "Barrierefrei", "Stopp", "nicht mehr möglich",
               "wieder möglich", "2027", "2026", "Haushaltsmittel", "Voraussichtlich",
               "ab dem 1. Januar", "Pause"):
    print(f"'{needle}': {txt.count(needle)}")
print("--- Kontext-Sätze mit Stopp/Pause/2027/wieder ---")
seen = set()
for m in re.finditer(r"Stopp|Pause|wieder möglich|nicht mehr möglich|1\. Januar 2027", txt):
    s = max(0, m.start() - 160); e = min(len(txt), m.end() + 160)
    frag = txt[s:e].strip()
    key = frag[:60]
    if key not in seen:
        seen.add(key)
        print("•", frag, "\n")
