#!/usr/bin/env python3
"""Wo ist die 'Monate'-Stelle? Rohtext zeigen."""
import json

a = json.load(open("content-ready/hausnotruf-kuendigen.json"))
blob = json.dumps(a["sections"]) + json.dumps(a["faqs"]) + a["intro"]
for m in __import__("re").finditer(r".{60}Monate.{40}", blob):
    print(repr(m.group(0)))
