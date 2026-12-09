#!/usr/bin/env python3
# Citability nach der OFFIZIELLEN Scorer-Extraktion (analyze_page_citability-Logik,
# BeautifulSoup statt requests) auf der lokalen dist-Datei — 09.12.2026.
# Hintergrund: citability_kurvenlift_091226.py extrahiert mit HTMLParser je-Paragraph,
# die scorer-eigene BS4-Logik merged alle Elemente zwischen zwei Headings zu EINEM
# Block. Dieses Script rechnet Baseline/Delta auf der scorer-eigenen Logik.
import sys, types, importlib.util, json

fake = types.ModuleType("requests")
fake.get = None
sys.modules.setdefault("requests", fake)

spec = importlib.util.spec_from_file_location("scorer", "research/geo_citability_scorer.py")
scorer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scorer)

from bs4 import BeautifulSoup

RAW = open("dist/treppenlift-kurvige-treppe.html", encoding="utf-8").read()
soup = BeautifulSoup(RAW, "html.parser")

for element in soup.find_all(["script", "style", "nav", "footer", "header", "aside", "form"]):
    element.decompose()

blocks = []
current_heading = "Introduction"
current_paragraphs = []
for element in soup.find_all(["h1", "h2", "h3", "h4", "p", "ul", "ol", "table"]):
    if element.name.startswith("h"):
        if current_paragraphs:
            combined = " ".join(current_paragraphs)
            if len(combined.split()) >= 20:
                blocks.append({"heading": current_heading, "content": combined})
        current_heading = element.get_text(strip=True)
        current_paragraphs = []
    else:
        text = element.get_text(strip=True)
        if text and len(text.split()) >= 5:
            current_paragraphs.append(text)
if current_paragraphs:
    combined = " ".join(current_paragraphs)
    if len(combined.split()) >= 20:
        blocks.append({"heading": current_heading, "content": combined})

scored = [scorer.score_passage(x["content"], x["heading"]) for x in blocks]
avg = sum(r["total_score"] for r in scored) / len(scored) if scored else 0.0
print(f"Bloecke: {len(scored)}  Ø-Score: {avg:.1f}")
from collections import Counter
print("Noten:", dict(Counter(r["grade"] for r in scored)))
print("Optimal (134-167 W):", sum(1 for r in scored if 134 <= r["word_count"] <= 167))
print("--- Blöcke (scorer-eigene BS4-Extraktion) ---")
for x, r in zip(blocks, scored):
    bd = r["breakdown"]
    print(f"{r['total_score']:5.1f} {r['grade']} {r['word_count']:4d}W | abq {bd['answer_block_quality']:2d} sc {bd['self_containment']:2d} sr {bd['structural_readability']:2d} sd {bd['statistical_density']:2d} us {bd['uniqueness_signals']:2d} | {x['heading'][:48]:48s} | {r['preview'][:48]}")
