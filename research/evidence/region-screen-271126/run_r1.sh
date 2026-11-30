#!/bin/bash
# Region-Screen 271126: dirs + Runde-1-Fetches + Extrakte
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
mkdir -p berlin bremen
bash fetch_r1.sh
for f in bremen/*.html berlin/*.html; do
  python3 extract_txt.py "$f" "${f%.html}.txt"
done
echo "--- sizes ---"
wc -c bremen/*.txt berlin/*.txt
