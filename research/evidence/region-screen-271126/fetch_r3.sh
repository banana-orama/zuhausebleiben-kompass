#!/bin/bash
# Region-Screen Berlin 271126 — Runde 3: IBB-Produktseiten (Barrierere-relevant)
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

fetch "https://www.ibb.de/de/foerderprogramme/kfw-altersgerecht-umbauen.html" berlin/ibb-kfw-altersgerecht-umbauen.html
fetch "https://www.ibb.de/de/foerderprogramme/ibb-altersgerecht-wohnen.html" berlin/ibb-altersgerecht-wohnen.html
fetch "https://www.ibb.de/de/foerderprogramme/ibb-wohnraum-modernisieren.html" berlin/ibb-wohnraum-modernisieren.html
fetch "https://www.ibb.de/de/foerderprogramme/ibb-weg-finanzierung.html" berlin/ibb-weg-finanzierung.html

for f in berlin/ibb-kfw-altersgerecht-umbauen.html berlin/ibb-altersgerecht-wohnen.html berlin/ibb-wohnraum-modernisieren.html berlin/ibb-weg-finanzierung.html; do
  python3 extract_txt.py "$f" "${f%.html}.txt"
done
