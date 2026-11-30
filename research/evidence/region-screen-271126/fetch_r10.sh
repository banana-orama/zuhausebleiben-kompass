#!/bin/bash
# Region-Screen 271126 — Runde 10: SEKUNDAER-Quellen (Treppenlift-Anbieter-Umfeld, gekennzeichnet)
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

fetch "https://www.regional-treppenlift.de/bab-wohnraumfoerderung-bremen/" bremen/SEKUNDAER-regional-treppenlift-bab-bremen.html
fetch "https://www.regional-treppenlift.de/ibb-foerderung-berlin/" berlin/SEKUNDAER-regional-treppenlift-ibb-berlin.html

for f in bremen/SEKUNDAER-regional-treppenlift-bab-bremen.html berlin/SEKUNDAER-regional-treppenlift-ibb-berlin.html; do
  python3 extract_txt.py "$f" "${f%.html}.txt"
done
