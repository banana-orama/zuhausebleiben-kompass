#!/usr/bin/env python3
"""Region-Screen 08.12.2026 Brandenburg — R1: HTML→Text-Extraktion (ILB + Förderdatenbank)."""
import re, html, os, sys

EV = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-081226/brandenburg"

def strip_tags(raw):
    raw = html.unescape(raw)
    raw = raw.replace("\u00ad", "")  # Soft-Hyphen (ILB-Pitfall)
    raw = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<!--.*?-->", " ", raw)
    raw = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</h[1-6]>|</li>|</tr>", "\n", raw)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    lines = []
    for ln in raw.split("\n"):
        ln = re.sub(r"[ \t\xa0\u202f]+", " ", ln).strip()
        if ln:
            lines.append(ln)
    return "\n".join(lines)

if __name__ == "__main__":
    for name in sys.argv[1:]:
        p = os.path.join(EV, name)
        raw = open(p, encoding="utf-8", errors="replace").read()
        txt = strip_tags(raw)
        out = p.rsplit(".", 1)[0] + ".txt"
        open(out, "w", encoding="utf-8").write(txt)
        low = txt.lower()
        print(f"=== {name} -> {os.path.basename(out)} ({len(txt)} chars)")
        for term in ["treppenlift", "treppenliften", "treppen", "lift", "aufzug", "zuschuss", "förderfähig",
                     "mieter", "einkommen", "anpassung", "din 18040", "richtlinie", "sechzehntausend",
                     "vierzehntausend", "zwölftausend", "26.000", "14.000", "12.000"]:
            c = low.count(term)
            if c:
                print(f"  {term}: {c}")
        print()
