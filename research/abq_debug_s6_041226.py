#!/usr/bin/env python3
"""ABQ-Debug (04.12.): Warum faellt Sektion 6 von C57 auf D41? Komponenten je Variante testen."""
import sys, re
sys.path.insert(0, "research")
from geo_citability_scorer import score_passage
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

h_head, t_head = section_block(HEAD, "Pflegekasse: 27 Euro")
h_new, t_new = section_block(NEW, "Hausnotruf-Kostenübernahme")

for label, h, t in [("HEAD", h_head, t_head), ("NEU", h_new, t_new)]:
    d = score_passage(t, h)
    print(label, "| words:", len(t.split()), "|", d)

# Variante A: langer Erstersatz-Satz in zwei kurze Sätze gesplittet
t_a = t_new.replace(
    "Eine vollständige Kostenübernahme für den Hausnotruf gibt es nicht: Die Pflegekasse beteiligt sich unter Voraussetzungen mit bis zu 27 Euro monatlich netto (April 2026) am Basistarif, nach Angaben der Verbraucherzentrale.",
    "Eine vollständige Kostenübernahme für den Hausnotruf gibt es nicht. Die Pflegekasse beteiligt sich unter Voraussetzungen mit bis zu 27 Euro monatlich netto am Basistarif (April 2026), nach Angaben der Verbraucherzentrale.")
d_a = score_passage(t_a, h_new)
print("VAR-A (Satzsplit)", "| words:", len(t_a.split()), "|", d_a)
