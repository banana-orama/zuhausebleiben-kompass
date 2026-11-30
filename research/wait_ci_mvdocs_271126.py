#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Wartet auf CI-Run der vollen SHA 80d8a356 (docs-commit) und gibt das Ergebnis aus."""
import json
import sys
import time
import urllib.request

SHA = "80d8a356"
REPO = "banana-orama/zuhausebleiben-kompass"
UA = {"User-Agent": "ci-wait", "Accept": "application/vnd.github+json"}

# volle SHA bestimmen
import subprocess
full = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
assert full.startswith(SHA), f"HEAD {full} != {SHA}"

deadline = time.time() + 12 * 60
while time.time() < deadline:
    try:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{REPO}/commits/{full}/check-runs", headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read())
        runs = data.get("check_runs", [])
        done = [c for c in runs if c["status"] == "completed"]
        if runs and len(done) == len(runs):
            fails = [c["name"] for c in done if c.get("conclusion") != "success"]
            if fails:
                print("CI FAILED:", fails)
                sys.exit(1)
            print("CI SUCCESS auf", full, "(%d runs)" % len(done))
            sys.exit(0)
    except Exception as e:
        print("poll-err", e, flush=True)
    time.sleep(20)
print("TIMEOUT ohne abgeschlossene CI")
sys.exit(2)
