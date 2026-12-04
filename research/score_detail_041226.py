#!/usr/bin/env python3
"""Detail-Scorer (04.12.2026): gleiche Extraktion wie score_local_file.py, aber je Block
mit vollen Breakdown-Komponenten fuer gezielte Iteration auf dem +10-Gate."""
import sys
import json

sys.path.insert(0, "research")
from geo_citability_scorer import score_passage
from bs4 import BeautifulSoup


def blocks_of(path):
    html = open(path, encoding="utf-8").read()
    soup = BeautifulSoup(html, "lxml")
    for element in soup.find_all(["script", "style", "nav", "footer", "header", "aside", "form"]):
        element.decompose()
    blocks = []
    heading = "Introduction"
    paras = []
    for el in soup.find_all(["h1", "h2", "h3", "h4", "p", "ul", "ol", "table"]):
        if el.name.startswith("h"):
            if paras:
                combined = " ".join(paras)
                if len(combined.split()) >= 20:
                    blocks.append((heading, combined))
            heading = el.get_text(strip=True)
            paras = []
        else:
            text = el.get_text(strip=True)
            if text and len(text.split()) >= 5:
                paras.append(text)
    if paras:
        combined = " ".join(paras)
        if len(combined.split()) >= 20:
            blocks.append((heading, combined))
    return blocks


if __name__ == "__main__":
    for h, c in blocks_of(sys.argv[1]):
        r = score_passage(c, h)
        print(f"{r['grade']} {r['total_score']:>3} {r['word_count']:>3}w | {h[:58]}")
        print(f"      {r['breakdown']}")
