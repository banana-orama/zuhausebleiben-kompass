#!/usr/bin/env python3
"""File-based citability measurement — same logic as research/geo_citability_scorer.py,
but reads a local dist HTML file instead of fetching a URL (sandbox has no local listener).
Usage: python3 research/score_local_file.py dist/bad-umbau-barrierefrei.html [out.json]
"""
import sys, json, re
sys.path.insert(0, 'research')
from geo_citability_scorer import score_passage
from bs4 import BeautifulSoup


def analyze_file(path: str) -> dict:
    html = open(path, encoding='utf-8').read()
    soup = BeautifulSoup(html, 'lxml')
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
    scored = [score_passage(b["content"], b["heading"]) for b in blocks]
    avg = round(sum(b["total_score"] for b in scored) / len(scored), 1) if scored else 0
    optimal = sum(1 for b in scored if 134 <= b["word_count"] <= 167)
    grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for b in scored:
        grades[b["grade"]] += 1
    ranked = sorted(scored, key=lambda x: x["total_score"], reverse=True)
    return {
        "file": path,
        "total_blocks_analyzed": len(scored),
        "average_citability_score": avg,
        "optimal_length_passages": optimal,
        "grade_distribution": grades,
        "blocks": [
            {"heading": b.get("heading", ""), "score": b["total_score"],
             "words": b["word_count"], "grade": b["grade"]}
            for b in ranked
        ],
    }


if __name__ == "__main__":
    result = analyze_file(sys.argv[1])
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: result[k] for k in
                      ("file", "total_blocks_analyzed", "average_citability_score",
                       "optimal_length_passages", "grade_distribution")}, ensure_ascii=False))
