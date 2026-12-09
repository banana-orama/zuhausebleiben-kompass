#!/usr/bin/env python3
# Component-Breakdown fuer die Kurvenlift-Blocks (nach dem Rewrite, 09.12.2026).
# Gleiche Extraktionslogik wie citability_kurvenlift_091226.py, druckt aber die
# Scorer-Komponenten je Block (answer_block_quality, self_containment,
# structural_readability, statistical_density, uniqueness_signals).
import sys, types, importlib.util, re
from html.parser import HTMLParser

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

for x in b.out:
    r = scorer.score_passage(x["content"], x["heading"])
    bd = r["breakdown"]
    print(f"{r['total_score']:5.1f} {r['grade']} {r['word_count']:4d}W | abq {bd['answer_block_quality']:2d} sc {bd['self_containment']:2d} sr {bd['structural_readability']:2d} sd {bd['statistical_density']:2d} us {bd['uniqueness_signals']:2d} | {x['heading'][:42]:42s} | {r['preview'][:55]}")
