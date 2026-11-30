#!/bin/bash
# Region-Screen 271126 — Runde 8: Senat Neubaufoerderung + §554 BGB (gesetze-im-internet, ISO-8859-1)
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

fetch "https://www.berlin.de/sen/bauen/neubau/neubaufoerderung/" berlin/senbauen-neubaufoerderung.html
fetch "https://www.gesetze-im-internet.de/bgb/__554.html" shared/bgb-554.html
mkdir -p shared

for f in berlin/senbauen-neubaufoerderung.html shared/bgb-554.html; do
  python3 extract_txt.py "$f" "${f%.html}.txt"
done
