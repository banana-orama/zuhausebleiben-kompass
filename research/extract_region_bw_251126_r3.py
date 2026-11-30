#!/usr/bin/env python3
"""Runde 3: Extraktion MLW/Pflegestützpunkte + Link-Harvest MLW-Downloads — Region BW."""
import html, re, pathlib

D = pathlib.Path("research/evidence/region-bw-251126")

def strip_html(raw: bytes) -> str:
    txt = raw.decode("utf-8", errors="replace")
    txt = re.sub(r"(?is)<script.*?</script>", " ", txt)
    txt = re.sub(r"(?is)<style.*?</style>", " ", txt)
    txt = re.sub(r"(?is)<noscript.*?</noscript>", " ", txt)
    txt = re.sub(r"(?is)<!--.*?-->", " ", txt)
    txt = re.sub(r"(?i)<br\s*/?>", "\n", txt)
    txt = re.sub(r"(?i)</(p|div|li|h[1-6]|tr|section)>", "\n", txt)
    txt = re.sub(r"(?s)<[^>]+>", " ", txt)
    txt = html.unescape(txt)
    txt = re.sub(r"[ \t\r\xa0]+", " ", txt)
    txt = re.sub(r"\n\s*\n+", "\n", txt)
    return txt.strip()

for name in ("mlw-wohnungsbau-bw", "smbw-pflege-beratung", "bw-pflegestuetzpunkt", "sgb11-40", "smbw-egh"):
    src = D / f"{name}.html"
    if src.exists():
        txt = strip_html(src.read_bytes())
        (D / f"{name}.txt").write_text(txt, encoding="utf-8")
        print(f"extract {name}.txt {len(txt)}B")

raw = (D / "mlw-wohnungsbau-bw.html").read_text(errors="replace")
print("\n--- MLW PDF-Links (VwV/Erlasse) ---")
seen = set()
for m in re.finditer(r'href="([^"]+\.pdf[^"]*)"', raw, flags=re.I):
    url = html.unescape(m.group(1))
    if url in seen:
        continue
    seen.add(url)
    s = max(0, m.start() - 300)
    ctx = re.sub(r"<[^>]+>", " ", raw[s:m.start()])
    ctx = re.sub(r"\s+", " ", html.unescape(ctx)).strip()[-160:]
    print(url, "  |  ctx:", ctx)
