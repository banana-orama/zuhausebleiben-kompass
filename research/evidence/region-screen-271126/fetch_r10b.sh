#!/bin/bash
# Region-Screen 271126 — Runde 10b: pflege.de Bundesland-Übersicht als SEKUNDAER (Berlin-Umfeld)
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "https://www.pflege.de/barrierefreies-wohnen/foerderprogramme-zur-wohnraumanpassung/" -o berlin/SEKUNDAER-pflegede-foerderprogramme.html)
echo "[$code] $(wc -c < berlin/SEKUNDAER-pflegede-foerderprogramme.html | tr -d ' ') B"
python3 extract_txt.py berlin/SEKUNDAER-pflegede-foerderprogramme.html berlin/SEKUNDAER-pflegede-foerderprogramme.txt
# rm useless 404 file
rm -f berlin/SEKUNDAER-regional-treppenlift-ibb-berlin.html berlin/SEKUNDAER-regional-treppenlift-ibb-berlin.txt
