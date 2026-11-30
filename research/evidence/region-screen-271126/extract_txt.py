#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTML -> Text Extraktor für Region-Screen-Evidenz.
Usage: extract_txt.py <in.html> <out.txt>
Strippt script/style, dekodiert Entities, NBSP->Leerzeichen, Whitespace-Collapse pro Zeile.
"""
import html
import re
import sys


def main() -> None:
    src, dst = sys.argv[1], sys.argv[2]
    raw = open(src, encoding="utf-8", errors="replace").read()
    txt = re.sub(r"<script.*?</script>", "", raw, flags=re.S | re.I)
    txt = re.sub(r"<style.*?</style>", "", txt, flags=re.S | re.I)
    txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
    # Blockende-Marken für Absätze
    txt = re.sub(r"</(p|div|li|h1|h2|h3|h4|h5|tr|section|article|td|th)>", "\n", txt, flags=re.I)
    txt = re.sub(r"<br\s*/?>", "\n", txt, flags=re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(txt)
    txt = txt.replace("\u00a0", " ").replace("\u202f", " ")
    txt = "\n".join(re.sub(r"[ \t]+", " ", line).strip() for line in txt.splitlines())
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    open(dst, "w", encoding="utf-8").write(txt)
    print(f"extracted {len(txt)} chars -> {dst}")


if __name__ == "__main__":
    main()
