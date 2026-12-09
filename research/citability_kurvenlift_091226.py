#!/usr/bin/env python3
# Citability-Baseline fuer dist/treppenlift-kurvige-treppe.html (09.12.2026).
# Nutzt score_passage aus research/geo_citability_scorer.py (MIT, zubair-trabzada/geo-seo-claude),
# umgeht den defekten `requests`-Import in dieser Umgebung (stub), und extrahiert die
# Bloecke genau nach der Logik von analyze_page_citability (h1-h4/p/ul/ol/table, >=5 Worte
# je Element, Block >=20 Worte; nav/footer/header/aside/form/script/style entfernt).
import sys, types, importlib.util, re
from html.parser import HTMLParser

# requests stub, damit der Scorer-Import in der venv (kaputtes urllib3 auf Py3.14) nicht abortet
fake = types.ModuleType("requests")
fake.get = None
sys.modules.setdefault("requests", fake)

spec = importlib.util.spec_from_file_location("scorer", "research/geo_citability_scorer.py")
scorer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scorer)

RAW = open("dist/treppenlift-kurvige-treppe.html", encoding="utf-8").read()
RAW = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", RAW, flags=re.I)
RAW = re.sub(r"<(nav|footer|header|aside|form)[\s\S]*?</\1>", " ", RAW, flags=re.I)

class Blocks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out = []
        self.stack = []
        self.cur_heading = "Introduction"
        self.paras = []
        self.buf = []
        self.mode = None
    def handle_starttag(self, tag, attrs):
        self.stack.append(tag)
        if tag in ("h1","h2","h3","h4"):
            if self.paras:
                self._emit()
            self.cur_heading = ""
            self.mode = "h"
            self.buf = []
        elif tag in ("p","ul","ol","table"):
            if self.mode != "h":
                if self.paras:
                    self._emit()
            self.mode = tag
            self.buf = []
        elif tag in ("li","td","th") and self.mode in ("ul","ol","table"):
            self.buf.append(" ")
    def handle_endtag(self, tag):
        while self.stack and self.stack.pop() != tag:
            pass
        if tag in ("h1","h2","h3","h4"):
            self.cur_heading = " ".join("".join(self.buf).split())
            self.buf = []
            self.mode = None
        elif tag in ("p","ul","ol","table"):
            txt = " ".join("".join(self.buf).split())
            if txt and len(txt.split()) >= 5:
                self.paras.append(txt)
            self.buf = []
            if tag in ("ul","ol","table"):
                self._emit()
                self.mode = None
    def handle_data(self, data):
        if self.mode in ("p","ul","ol","table") or self.mode in ("h1","h2","h3","h4"):
            self.buf.append(data)
    def _emit(self):
        combined = " ".join(self.paras)
        if combined and len(combined.split()) >= 20:
            self.out.append({"heading": self.cur_heading, "content": combined})
        self.paras = []

b = Blocks()
b.feed(RAW)
if b.paras:
    combined = " ".join(b.paras)
    if combined.split() and len(combined.split()) >= 20:
        b.out.append({"heading": b.cur_heading, "content": combined})

scored = [scorer.score_passage(x["content"], x["heading"]) for x in b.out]
print(f"Bloecke: {len(scored)}")
if scored:
    avg = sum(x["total_score"] for x in scored) / len(scored)
    print(f"Ø-Score: {avg:.1f}")
    from collections import Counter
    print("Noten:", dict(Counter(x["grade"] for x in scored)))
    print("Optimal (134-167 W):", sum(1 for x in scored if 134 <= x["word_count"] <= 167))
    print("--- Blöcke ---")
    for x in scored:
        print(f"{x['total_score']:5.1f} {x['grade']} {x['word_count']:4d}W | {x['heading'][:60]} | {x['preview'][:70]}")
