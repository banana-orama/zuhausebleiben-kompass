#!/usr/bin/env python3
"""Bereinigte Volltexte aller Quellen erzeugen (Tag-Strip, Entities, Whitespace)."""
import html as H
import pathlib
import re

OUT = pathlib.Path("research/evidence/wohnberatung-301126")

def clean(raw: bytes, iso: bool = False) -> str:
    t = raw.decode("cp1252", errors="replace") if iso else raw.decode("utf-8", errors="replace")
    t = re.sub(r"<script[^>]*>.*?</script>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<style[^>]*>.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = H.unescape(t)
    t = t.replace("\u00ad", "")
    t = re.sub(r"[ \t\r\f\v]+", " ", t)
    t = re.sub(r" ?\n ?", "\n", t)
    t = re.sub(r"\n{2,}", "\n", t)
    t = re.sub(r" +([,.;:!?])", r"\1", t)
    return t.strip()

ISO = {"sgb11-7a.html", "sgb11-7b.html", "sgb11-7c.html"}
for f in sorted(OUT.glob("*.html")):
    dest = OUT / (f.stem + ".txt")
    if dest.exists() and not f.name.startswith(("bag-home", "caritas")):
        continue  # nur neu gezogene erzeugen (Wayback-Abrufe brauchen eigenen Lauf)
    dest.write_text(clean(f.read_bytes(), iso=f.name in ISO), encoding="utf-8")
    print(f"{dest.name}: {dest.stat().st_size} chars")
