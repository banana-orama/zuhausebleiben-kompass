#!/usr/bin/env python3
"""Key-Nutzung in content-ready/*.json + Status-Verteilung (fuer llms-full-Fix)."""
import json
import pathlib
from collections import Counter

crd = pathlib.Path("content-ready")
keys = Counter()
sec_keys = Counter()
table_keys = Counter()
faq_keys = Counter()
status_vals = Counter()
n_files = 0
for f in sorted(crd.glob("*.json")):
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        print("PARSE-FAIL", f.name, e)
        continue
    n_files += 1
    for k in d:
        keys[k] += 1
    status_vals[str(d.get("status"))] += 1
    for sec in d.get("sections", []) or []:
        for k in sec:
            sec_keys[k] += 1
        t = sec.get("table")
        if isinstance(t, dict):
            for k in t:
                table_keys[k] += 1
    for fq in d.get("faqs", []) or []:
        for k in fq:
            faq_keys[k] += 1

print("Dateien:", n_files)
print("\nTop-Level-Keys:", dict(keys))
print("\nSections-Keys:", dict(sec_keys))
print("\nTable-Keys:", dict(table_keys))
print("\nFAQ-Keys:", dict(faq_keys))
print("\nStatus-Verteilung:", dict(status_vals))
