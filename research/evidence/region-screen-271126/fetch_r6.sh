#!/bin/bash
# Region-Screen 271126 — Runde 6: korrekte EGH-/PSP-URLs (Berlin)
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

fetch "https://www.berlin.de/sen/pflege/pflege-und-rehabilitation/pflegestuetzpunkte/" berlin/berlin-pflegestuetzpunkte.html
fetch "https://service.berlin.de/dienstleistung/324484/" berlin/service-berlin-egh-324484.html
fetch "https://www.pflegestuetzpunkteberlin.de/" berlin/pflegestuetzpunkteberlin-start.html

for f in berlin/berlin-pflegestuetzpunkte.html berlin/service-berlin-egh-324484.html berlin/pflegestuetzpunkteberlin-start.html; do
  python3 extract_txt.py "$f" "${f%.html}.txt"
done
