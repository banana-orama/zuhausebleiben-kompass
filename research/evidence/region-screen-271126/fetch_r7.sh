#!/bin/bash
# Region-Screen 271126 — Runde 7: Bremen EGH/PSP-Seiten + Berlin Senat-Bauen-Root
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

# Bremen EGH
fetch "https://www.soziales.bremen.de/soziales/menschen-mit-behinderung-60135" bremen/soziales-bremen-egh-60135.html
fetch "https://www.service.bremen.de/dienstleistungen/eingliederungshilfe-fuer-erwachsene-mit-behinderungen-minderjaehrige-mit-koerperlichen-geistigen-behinderungen-oder-sinnesbeeintraechtigungen-beantragen-11348" bremen/service-bremen-egh-11348.html
fetch "https://www.bremerhaven.de/de/verwaltung-politik-sicherheit/buergerservice/adressen-oeffnungszeiten/sozialamt-eingliederungshilfe-fuer-menschen-mit-behinderung.27752.html" bremen/bremerhaven-sozialamt-egh.html
# Bremen PSP
fetch "https://www.gesundheit.bremen.de/gesundheit/pflege-heimrecht-wohn-und-betreuungsaufsicht/hilfreiche-links-und-informationen-55092" bremen/gesundheit-bremen-hilfreiche-links-55092.html
fetch "https://www.amtfuersozialedienste.bremen.de/dienststelle/dl-pflegestuetzpunkt-bremen-nord-18862" bremen/afsd-pflegestuetzpunkt-bremen-nord-18862.html
fetch "https://bremen-pflegestuetzpunkt.de/ueber-uns/" bremen/bremen-pflegestuetzpunkt-ueber-uns.html
# Berlin: Senat Bauen Root + Wohnraumfoerderung-Gliederung
fetch "https://www.berlin.de/sen/bauen/" berlin/senbauen-root.html

for f in bremen/soziales-bremen-egh-60135.html bremen/service-bremen-egh-11348.html bremen/bremerhaven-sozialamt-egh.html bremen/gesundheit-bremen-hilfreiche-links-55092.html bremen/afsd-pflegestuetzpunkt-bremen-nord-18862.html bremen/bremen-pflegestuetzpunkt-ueber-uns.html berlin/senbauen-root.html; do
  python3 extract_txt.py "$f" "${f%.html}.txt"
done
