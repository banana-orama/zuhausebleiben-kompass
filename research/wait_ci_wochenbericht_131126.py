#!/usr/bin/env python3
"""CI-Wait für Commit ba7ae97 (Wochenbericht-Lauf 13.11.2026). SHA-Literal = git rev-parse HEAD."""
import subprocess
import sys
import time
import json

SHA = "ba7ae978f918b2a986af6c92cb53881fc9c26191"
DEADLINE = time.time() + 20 * 60

while time.time() < DEADLINE:
    out = subprocess.run(
        ["gh", "run", "list", "--commit", SHA, "--limit", "5",
         "--json", "databaseId,status,conclusion,name,headSha"],
        capture_output=True, text=True)
    if out.returncode != 0:
        print("gh error:", out.stderr[:200])
        time.sleep(20)
        continue
    runs = json.loads(out.stdout or "[]")
    runs = [r for r in runs if r["headSha"].startswith(SHA)]
    if not runs:
        print("no runs yet for SHA, retrying...")
        time.sleep(20)
        continue
    for r in runs:
        print(r["databaseId"], r["name"][:40], r["status"], r.get("conclusion"))
    if all(r["status"] == "completed" for r in runs):
        bad = [r for r in runs if r.get("conclusion") != "success"]
        print("CI DONE", "OK" if not bad else f"FAILED: {bad}")
        sys.exit(0 if not bad else 1)
    time.sleep(20)
print("TIMEOUT waiting for CI")
sys.exit(1)
