#!/bin/bash
# Region-Screen Bremen 271126 — Runde 2: BAB-Produktseiten + Senatorin-Seiten
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

fetch "https://www.bab-bremen.de/de/page/programm/rund-ums-haus" bremen/bab-rund-ums-haus.html
fetch "https://www.bab-bremen.de/de/page/programm/weg-finanzierungen" bremen/bab-weg-finanzierungen.html
fetch "https://www.bab-bremen.de/de/page/programm/modernisierungsfoerderung-mietwohnungen" bremen/bab-modernisierung-mietwohnungen.html
fetch "https://www.bab-bremen.de/de/page/programm/foerderlotse" bremen/bab-foerderlotse.html

for f in bremen/bab-rund-ums-haus.html bremen/bab-weg-finanzierungen.html bremen/bab-modernisierung-mietwohnungen.html bremen/bab-foerderlotse.html; do
  python3 extract_txt.py "$f" "${f%.html}.txt"
done
