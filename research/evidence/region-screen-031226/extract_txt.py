#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTML -> Rohtext-Extraktion fuer den Region-Screen 031226 (SH + Hamburg).

Nimmt HTML-Dateien aus den Unterordnern und schreibt je Datei eine .txt
(nur sichtbarer Text, <script>/<style>/<nav>-Klartext entfernt, Tags weg,
Entity-Dekodierung, Whitespace pro Zeile kollabiert, Leerzeilen gefiltert).
Aufruf:  python3 extract_txt.py            (verarbeitet alles Neue)
         python3 extract_txt.py file.html  (eine Datei)
"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

BLOCK_TAGS = re.compile(
    r"<(script|style|noscript|svg|template)\b[^>]*>.*?</\1>",
    re.IGNORECASE | re.DOTALL,
)
TAG = re.compile(r"<[^>]+>")
SPACES = {"\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2007": " ", "\u2008": " "}


def extract(html_path: Path) -> str:
    raw = html_path.read_text(encoding="utf-8", errors="replace")
    raw = BLOCK_TAGS.sub(" ", raw)
    raw = re.sub(r"<!--.*?-->", " ", raw, flags=re.DOTALL)
    # Block-Elemente -> Zeilengrenzen
    raw = re.sub(r"<(br|/p|/div|/li|/h[1-6]|/tr|/section|/article|/header|/footer)[^>]*>", "\n", raw, flags=re.IGNORECASE)
    text = TAG.sub(" ", raw)
    text = html.unescape(text)
    for k, v in SPACES.items():
        text = text.replace(k, v)
    text = text.replace("\u00ad", "")
    lines = []
    for line in text.splitlines():
        line = re.sub(r"[ \t]+", " ", line).strip()
        if line:
            lines.append(line)
    return "\n".join(lines) + "\n"


def main() -> int:
    targets = sys.argv[1:]
    if not targets:
        for sub in ("schleswig-holstein", "hamburg", "shared"):
            d = HERE / sub
            if not d.exists():
                continue
            for f in sorted(d.glob("*.html")):
                out = f.with_suffix(".txt")
                if not out.exists() or out.stat().st_mtime < f.stat().st_mtime:
                    out.write_text(extract(f), encoding="utf-8")
                    print(f"{sub}/{f.name} -> {out.name} ({len(out.read_text(encoding='utf-8'))} chars)")
        return 0
    for t in targets:
        f = Path(t)
        if not f.is_absolute():
            for sub in ("schleswig-holstein", "hamburg", "shared"):
                cand = HERE / sub / f
                if cand.exists():
                    f = cand
                    break
        out = f.with_suffix(".txt")
        out.write_text(extract(f), encoding="utf-8")
        print(f"{f.name} -> {out.name} ({len(out.read_text(encoding='utf-8'))} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
