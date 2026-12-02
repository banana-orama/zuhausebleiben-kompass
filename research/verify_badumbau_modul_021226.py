# Build-Gate: Bad-Umbau Kosten-und-Zuschuss-Modul (GSC-Empf. 4, 02.12.2026)
# Läuft gegen LAUNCH-dist. Pinned: JSON-vs-HTML-Vollständigkeit des Artikels,
# neue Sektion + Tabelle live, Related-Umbau wohnumfeld, Inline-Anker badumbau-kosten,
# check-related-Markup nur auf den 3 konfigurierten Checklisten.
import json, re, sys
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
fails = []

def check(name, cond, detail=""):
    if not cond:
        fails.append(f"{name}" + (f" | {detail}" if detail else ""))
    print(("PASS " if cond else "FAIL ") + name + (f" | {detail}" if detail else ""))

def clean(html):
    t = re.sub(r"<sup[^>]*>.*?</sup>", " ", html, flags=re.S)
    t = re.sub(r"<script[^>]*>.*?</script>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = unescape(t).replace("\u201e", "\u201e")
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"\s+([,.;:!?])", r"\1", t)   # Tag-Strip hinterlässt Leerzeichen vor Satzzeichen
    return t

# ---------- 1) Artikel: JSON-vs-HTML Vollständigkeit ----------
art = json.loads((ROOT / "content-ready" / "bad-umbau-barrierefrei.json").read_text(encoding="utf-8"))
page = (DIST / "bad-umbau-barrierefrei.html").read_text(encoding="utf-8")
raw_body = page

missing = []
def want(needle, label):
    n = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", needle)   # Inline-Link-Markdown -> Labeltext
    n = re.sub(r"\[(\d+)\]", "", n)
    n = re.sub(r"\s+", " ", unescape(n)).strip()
    if n and n not in clean(raw_body):
        missing.append(label + " :: " + n[:90])

want(art["h1"], "h1")
for p in art["intro"]:
    want(p, "intro")
for i, s in enumerate(art["sections"]):
    want(s["heading"], f"sec{i}.heading")
    for p in s.get("paragraphs", []):
        want(p, f"sec{i}.p")
    for p in s.get("paragraphs_after", []):
        want(p, f"sec{i}.pa")
    for b in s.get("bullets", []):
        want(b, f"sec{i}.bullet")
    t = s.get("table")
    if t:
        for h in t["headers"]:
            want(h, f"sec{i}.th")
        for row in t["rows"]:
            for c in row:
                want(c, f"sec{i}.td")
        if t.get("note"):
            want(t["note"], f"sec{i}.table.note")
for f in art["faqs"]:
    want(f["question"], "faq.q")
    want(f["answer"], "faq.a")
check("bad-umbau: JSON-vs-HTML Vollständigkeit", not missing, f"{len(missing)} fehlend: {missing[:3]}")

# ---------- 2) Neue Sektion: Struktur + Zahlen + Zitate ----------
check("bad-umbau: neue Sektion in TOC", "Badezimmer barrierefrei umbauen: Kosten und Zuschüsse im Überblick" in raw_body)
check("bad-umbau: abschnitt-3 verweist auf Modul", 'id="abschnitt-3"' in raw_body)
for needle, label in [
    ("4.180 Euro je Maßnahme", "Modul 4.180"),
    ("16.720 Euro je gemeinsamer Maßnahme", "Modul 16.720"),
    ("50.000 Euro je Wohneinheit", "Modul 50.000"),
    ("geprüft am 2. Dezember 2026", "Modul Prüfdatum"),
    ("Fördermittel-Seiten im Netz nennen Umbau und Zuschuss oft in einem Atemzug", "Modul Trennungs-Prosa"),
    ("Angebotsbetrag laut schriftlichen Angeboten minus bewilligte Zuschüsse", "Modul Eigenanteil-Zeile"),
    ("Quellen 1 bis 3 am 2. Dezember 2026 erneut geprüft", "Modul table.note"),
]:
    check(f"bad-umbau: {label}", needle in clean(raw_body), needle[:60])
check("bad-umbau: 4 Tabellenzeilen im Modul", clean(raw_body).count("KfW 455-B (Investitionszuschuss)") >= 1 and clean(raw_body).count("KfW 159 (Kredit)") >= 1 and clean(raw_body).count("Pflegekasse — § 40 Absatz 4 SGB XI") >= 1 and clean(raw_body).count("Eigenanteil") >= 1)
check("bad-umbau: Datum-Bumps Prosa", "geprüfte Stand vom 2. Dezember 2026" in clean(raw_body) and "hier zuletzt am 2. Dezember 2026" in clean(raw_body) and "Beim direkten Abruf am 2. Dezember 2026" in clean(raw_body) and "Quellenstand: 2. Dezember 2026" in clean(raw_body))
check("bad-umbau: checked_at Quellenliste", raw_body.count("geprüft 2026-12-02") == 3 and raw_body.count("geprüft 2026-11-30") == 1, f"12-02={raw_body.count('geprüft 2026-12-02')} 11-30={raw_body.count('geprüft 2026-11-30')}")
# Modulquellen-Zitate: [1][2][3] als Sups im Modulbereich (Fenster um die neue Sektion)
i3 = raw_body.find('id="abschnitt-3"')
i4 = raw_body.find('id="abschnitt-4"')
modul = raw_body[i3:i4] if i3 >= 0 and i4 > i3 else raw_body
sups = re.findall(r'<sup class="cite"><a href="#source-(\d+)"', modul)
check("bad-umbau: Modul-Zitate [1][2][3] als Sups", set(sups) >= {"1", "2", "3"}, str(sorted(set(sups))))
check("bad-umbau: KEINE Marktpreisdaten im Modul", not re.search(r"\b8\.000|\b13\.000|\b30\.000", clean(modul)))

# ---------- 3) Related-Umbau wohnumfeld (Cross-Whitelist, Bad-Cluster vorne) ----------
wo = (DIST / "wohnumfeldverbesserung-beantragen.html").read_text(encoding="utf-8")
start = wo.index('class="related">')
seg = wo[start:wo.index("</section>", start)]
rel = re.findall(r'href="(?:https://zuhausebleiben-kompass\.de/)?([a-z0-9-]+)\.html"', seg)
check("wohnumfeld: genau 3 Related", len(rel) == 3, str(rel))
check("wohnumfeld: bad-umbau vorne", rel[:1] == ["bad-umbau-barrierefrei"], str(rel))
anchor_bad = re.search(r'<a href="(?:https://zuhausebleiben-kompass\.de/)?bad-umbau-barrierefrei\.html">([^<]+)</a>', seg)
check("wohnumfeld: Anker = Ziel-H1 mit Query-Wortform", bool(anchor_bad) and "Barrierefreies Bad umbauen" in anchor_bad.group(1), anchor_bad.group(1) if anchor_bad else "kein Anker")

# ---------- 4) Inline-Anker badumbau-kosten (exakte Query-Wortform) ----------
bk = (DIST / "badumbau-kosten.html").read_text(encoding="utf-8")
inline = re.search(r'<a href="https://zuhausebleiben-kompass\.de/bad-umbau-barrierefrei\.html">barrierefreies Bad umbauen</a>', bk)
check("badumbau-kosten: Inline-Anker exakt", bool(inline))

# ---------- 5) check-related-Markup nur auf den 3 konfigurierten Checklisten ----------
with_markup, without_markup = [], []
for p in sorted((DIST / "checklisten").glob("*.html")):
    n = p.read_text(encoding="utf-8").count('class="check-related"')
    (with_markup if n else without_markup).append(p.name)
expected = {"badumbau-kosten.html", "badumbau-angebote-vergleichen.html", "tuerbreiten-schwellen-schnellcheck.html"}
check("checklisten: Markup-Set exakt", set(with_markup) == expected, f"mit={sorted(with_markup)} ohne={len(with_markup)}")
lbl = '<a href="https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html">barrierefreies Bad umbauen: Planung vor dem Auftrag</a>'
for slug in ["badumbau-kosten", "badumbau-angebote-vergleichen", "tuerbreiten-schwellen-schnellcheck"]:
    t = (DIST / "checklisten" / f"{slug}.html").read_text(encoding="utf-8")
    check(f"checklisten/{slug}: Label+Href", lbl in t and t.count('class="check-related"') == 1)

# ---------- 6) robots/canonical intakt (LAUNCH) ----------
check("bad-umbau: robots index,follow", '<meta name="robots" content="index,follow">' in page)
check("bad-umbau: canonical", 'rel="canonical" href="https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html"' in page)

print(f"\n--- SUMME: {len(fails)} FAIL ---")
for f in fails:
    print("  FAIL:", f)
sys.exit(1 if fails else 0)
