#!/usr/bin/env python3
"""CI-Wait für Commit 05871ef (Wochenbericht/Liftstar-ops). Assert SHA == HEAD."""
import subprocess
import time
import urllib.request
import json
import sys

EXPECTED_SHA = "05871ef5333cc3d348a7ab2b4822cd2f0114ed88"
REPO = "banana-orama/zuhausebleiben-kompass"

head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if head != EXPECTED_SHA:
    print(f"FAIL: HEAD {head} != expected {EXPECTED_SHA}")
    sys.exit(1)

url = f"https://api.github.com/repos/{REPO}/commits/{EXPECTED_SHA}/check-runs"
for attempt in range(40):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "ops-wait"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
    runs = data.get("check_runs", [])
    if runs:
        summary = [(r["name"], r["status"], r.get("conclusion")) for r in runs]
        done = all(r["status"] == "completed" for r in runs)
        print(f"[{attempt}] {summary}")
        if done:
            failed = [s for s in summary if s[2] not in ("success", "skipped", None)]
            print("ALL COMPLETED; failed:", failed if failed else "none")
            sys.exit(1 if failed else 0)
    else:
        print(f"[{attempt}] no check runs yet")
    time.sleep(15)
print("TIMEOUT waiting for CI")
sys.exit(1)
