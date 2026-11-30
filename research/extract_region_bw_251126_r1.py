#!/usr/bin/env python3
"""Runde 1: Text-Extraktion + Link-Harvest (L-Bank, BMG, KfW) — Region BW 25.11.2026."""
import html, re, sys, pathlib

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

def main():
    for src in sorted(D.glob("*.html")):
        out = D / (src.stem + ".txt")
        txt = strip_html(src.read_bytes())
        out.write_text(txt, encoding="utf-8")
        print(f"extract {src.name} -> {out.name} {len(txt)}B")

    # Links aus L-Bank-Seite harvesten (PDFs, Merkblaetter, Measures catalog)
    lb = D / "lbank-barrierefreiheit.html"
    if lb.exists():
        raw = lb.read_bytes().decode("utf-8", errors="replace")
        links = re.findall(r'href="([^"]+)"[^>]*>([^<]{0,120})', raw)
        keep = []
        for url, label in links:
            if any(k in url.lower() for k in (".pdf", "merkblatt", "massnahme", "dokument", "formular",
                                               "antrag", "wohnraumfoerder", "barrierefrei")):
                keep.append((url, label.strip()))
        seen = set()
        print("\n--- L-Bank Links (gefiltert) ---")
        for url, label in keep:
            if url in seen:
                continue
            seen.add(url)
            print(f"{url}  |  {label[:90]}")

if __name__ == "__main__":
    main()
