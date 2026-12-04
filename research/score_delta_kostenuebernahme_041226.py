#!/usr/bin/env python3
"""Fair-Delta: Citability HEAD-Version vs. neue Version der hausnotruf-vergleich Seite (04.12.)."""
import subprocess, json, sys, os

os.makedirs("/tmp/cit_delta", exist_ok=True)
head_path = "/tmp/cit_delta/head_hausnotruf_vergleich.html"
with open(head_path, "w") as f:
    blob = subprocess.run(
        ["git", "show", "HEAD:dist/hausnotruf-kosten-anbieter-vergleich.html"],
        capture_output=True, text=True, check=True).stdout
    f.write(blob)

def score(p):
    out = subprocess.run(
        ["python3", "research/score_local_file.py", p],
        capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    return d.get("average_citability_score"), d.get("grade_distribution")

s_head, g_head = score(head_path)
s_new, g_new = score("dist/hausnotruf-kosten-anbieter-vergleich.html")
print("HEAD (c697f71-Stand):", s_head, g_head)
print("NEU  (Kostenuebernahme):", s_new, g_new)
try:
    delta = round(s_new - s_head, 1)
    print("Delta:", delta)
except TypeError:
    pass
