#!/bin/bash
# Region-Screen 271126 — Runde 5: Senat/Senatsverwaltungs- + Behoerden-Seiten (Berlin & Bremen)
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

# Berlin: Senatsverwaltung Wohnen (Wohnraumfoerderung-Einstieg)
fetch "https://www.berlin.de/sen/bauen/wohnen/" berlin/senbauen-wohnen.html
# Berlin: Pflegestuetzpunkte (SenGPG / berlin.de)
fetch "https://www.berlin.de/sen/pflege/beratung-und-unterstuetzung/pflegestuetzpunkte/" berlin/berlin-pflegestuetzpunkte.html
# Berlin: EGH-Leistungsseite service.berlin.de (Suche via slug)
fetch "https://service.berlin.de/dienstleistung/327552/" berlin/service-berlin-egh-327552.html

# Bremen: Pflegestuetzpunkte (gesundheit.bremen.de)
fetch "https://www.gesundheit.bremen.de/pflege/pflegestuetzpunkte-19966" bremen/gesundheit-bremen-pflegestuetzpunkte-19966.html

for f in berlin/senbauen-wohnen.html berlin/berlin-pflegestuetzpunkte.html berlin/service-berlin-egh-327552.html bremen/gesundheit-bremen-pflegestuetzpunkte-19966.html; do
  python3 extract_txt.py "$f" "${f%.html}.txt"
done
