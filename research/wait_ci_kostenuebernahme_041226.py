#!/usr/bin/env python3
"""Wait for CI run of commit 188f2a4 (gh CLI, head-sha match, volle SHA)."""
import subprocess
import sys
import time

SHA = "188f2a4ff55526da2646312096c4912ee34199fb"
# SHA-Assertion gegen HEAD (Lektion: abgeleitete CI-Waits erben stale SHA-Literale)
head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
assert head == SHA, f"SHA-DRIFT: HEAD={head} != script SHA={SHA}"
print("SHA-Assertion OK:", head)

DEADLINE = time.time() + 540
last = None
while time.time() < DEADLINE:
    out = subprocess.run(
        ["gh", "run", "list", "--repo", "banana-orama/zuhausebleiben-kompass",
         "--commit", SHA, "--json", "databaseId,status,conclusion,name", "--limit", "3"],
        capture_output=True, text=True)
    rows = out.stdout.strip()
    if rows and rows != last:
        print(rows, flush=True)
        last = rows
    if '"status":"completed"' in rows.replace("\\", ""):
        if '"conclusion":"success"' in rows:
            print("CI SUCCESS")
            sys.exit(0)
        if '"conclusion":"failure"' in rows or '"conclusion":"failed"' in rows:
            print("CI FAILED")
            sys.exit(2)
    time.sleep(20)
print("CI TIMEOUT nach 540s")
sys.exit(3)
