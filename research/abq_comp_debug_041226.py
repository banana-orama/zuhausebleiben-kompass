#!/usr/bin/env python3
"""ABQ-Komponenten-Debug (04.12.): welcher +15-Baustein geht bei NEU verloren?"""
import sys, re
sys.path.insert(0, "research")
from bs4 import BeautifulSoup

def section_block(path, heading_key):
    html = open(path, encoding="utf-8").read()
    soup = BeautifulSoup(html, "lxml")
    for element in soup.find_all(["script", "style", "nav", "footer", "header", "aside", "form"]):
        element.decompose()
    blocks = []
    heading = "Introduction"
    paras = []
    for el in soup.find_all(["h1", "h2", "h3", "h4", "p", "ul", "ol", "table"]):
        if el.name in ("h1", "h2", "h3", "h4"):
            if paras:
                blocks.append((heading, " ".join(paras)))
            heading = el.get_text(" ", strip=True)
            paras = []
        else:
            paras.append(el.get_text(" ", strip=True))
    if paras:
        blocks.append((heading, " ".join(paras)))
    for h, t in blocks:
        if heading_key in h:
            return h, t
    return None, None

NEW = "dist/hausnotruf-kosten-anbieter-vergleich.html"
HEAD = "/tmp/cit_delta/head_hausnotruf_vergleich.html"
_, t_head = section_block(HEAD, "Pflegekasse: 27 Euro")
_, t_new = section_block(NEW, "Hausnotruf-Kostenübernahme")

definition_patterns = [
    r"\b\w+\s+is\s+(?:a|an|the)\s",
    r"\b\w+\s+refers?\s+to\s",
    r"\b\w+\s+means?\s",
    r"\b\w+\s+(?:can be |are )?defined\s+as\s",
    r"\bin\s+(?:simple|other)\s+(?:terms|words)\s*,",
]
early_patterns = [
    r"\b(?:is|are|was|were|means?|refers?)\b",
    r"\d+%",
    r"\$[\d,]+",
    r"\d+\s+(?:million|billion|thousand)",
]

for label, t in [("HEAD", t_head), ("NEU", t_new)]:
    words = t.split()
    first60 = " ".join(words[:60])
    print(f"=== {label} ===")
    for p in definition_patterns:
        m = re.search(p, t, re.I)
        if m:
            print("  DEF-HIT:", p, "->", repr(m.group(0)[:60]))
    for p in early_patterns:
        m = re.search(p, first60, re.I)
        if m:
            print("  EARLY-HIT:", p, "->", repr(m.group(0)[:40]), "pos", m.start())
    sents = [s for s in re.split(r"[.!?]+", t) if s.strip()]
    short = sum(1 for s in sents if 5 <= len(s.split()) <= 25)
    print(f"  sentences={len(sents)} short_clear={short} ratio={short/len(sents):.2f} clarity_pts={int(short/len(sents)*10)}")
    print("  first60 tail:", repr(" ".join(first60.split()[-15:])))
