#!/usr/bin/env python3
"""Iterate-Helfer (04.12.2026): lokalen File-Scorer per Block mit Breakdown ausgeben."""
import json
import subprocess
import sys

out = subprocess.run(
    ["python3", "research/score_local_file.py", sys.argv[1]],
    capture_output=True, text=True, check=True,
).stdout
d = json.loads(out)
print("AVG", d.get("average_citability_score"), "| Noten:", d.get("grade_distribution"))
blocks = d.get("all_blocks") or d.get("blocks") or []
for b in blocks:
    print(
        b.get("grade"), b.get("total_score"), b.get("word_count"), "|",
        str(b.get("heading"))[:60], "|", b.get("breakdown"),
    )
