# -*- coding: utf-8 -*-
"""Coverage gate for badumbau-mietwohnung: EVERY supported content key of the
article JSON must appear in the built HTML (paragraphs, bullets, table headers/
rows, paragraphs_after, faqs, intro, title/desc/h1, image, sources).
Known traps applied: strip sup.cite (attribute-agnostic), unescape WHOLE html,
normalize '\s+([.,;:!?])', JSON markdown links -> link text, absolute URL check
for source hrefs (http vs https-relative), [n] stripped from BOTH sides."""
import html as html_mod
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
art = json.loads((ROOT / "content-ready/badumbau-mietwohnung.json").read_text(encoding="utf-8"))
dist = (ROOT / "dist" / "badumbau-mietwohnung.html").read_text(encoding="utf-8")

# --- clean built HTML ---
h = html_mod.unescape(dist)
h = re.sub(r"<sup[^>]*>.*?</sup>", " ", h, flags=re.S)
h = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S | re.I)
h = re.sub(r"<[^>]+>", " ", h)
h = re.sub(r"\s+", " ", h)
h = re.sub(r"\s+([.,;:!?])", r"\1", h)
h = h.replace("\u00ad", "")

def norm_json(s: str) -> str:
    s = re.sub(r"\[([^\[\]]+)\]\((\/[a-z0-9\/\-]+\.html)\)", r"\1", s)  # md links -> label
    s = re.sub(r"\[\d+\]", "", s)  # citation markers
    s = html_mod.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([.,;:!?])", r"\1", s)
    return s

fails = []

def need(label, needle):
    n = norm_json(needle)
    if len(n) < 12:
        return
    if n not in h:
        fails.append(f"{label}: MISSING -> {n[:110]}")

# intro (array or string)
intro = art["intro"] if isinstance(art["intro"], list) else [art["intro"]]
for i, p in enumerate(intro):
    need(f"intro[{i}]", p)

# sections
for si, sec in enumerate(art["sections"]):
    need(f"s{si}.heading", sec["heading"])
    for pi, p in enumerate(sec.get("paragraphs", [])):
        need(f"s{si}.p{pi}", p)
    for bi, b in enumerate(sec.get("bullets", [])):
        need(f"s{si}.b{bi}", b)
    t = sec.get("table")
    if t:
        for hi, hdr in enumerate(t["headers"]):
            need(f"s{si}.th{hi}", hdr)
        for ri, row in enumerate(t["rows"]):
            for ci, cell in enumerate(row):
                need(f"s{si}.r{ri}c{ci}", cell)
        if t.get("note"):
            need(f"s{si}.tnote", t["note"])
    for pa_i, p in enumerate(sec.get("paragraphs_after", [])):
        need(f"s{si}.pa{pa_i}", p)

# faqs
for fi, f in enumerate(art.get("faqs", [])):
    need(f"faq{fi}.q", f["question"])
    need(f"faq{fi}.a", f["answer"])

# meta + image + sources
need("h1", art["h1"])
if art["title"] not in dist:
    fails.append("title: missing in raw HTML")
if art["description"] not in dist:
    fails.append("description: missing in raw HTML")
img_src = art["image"]["src"]
if img_src not in dist:
    fails.append(f"image src missing in html: {img_src}")
svg_path = ROOT / "dist" / img_src
if not svg_path.exists():
    fails.append(f"svg file missing in dist: {svg_path}")
for si, s in enumerate(art["sources"]):
    u = s["url"]
    if u not in dist and html_mod.escape(u) not in dist:
        fails.append(f"source[{si}] URL missing: {u}")

print(f"checks done: {len(fails)} FAILS")
for f in fails:
    print("FAIL", f)
print("COVERAGE", "PASS" if not fails else "FAIL")
