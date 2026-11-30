#!/bin/bash
# Region-Screen 271126 — Runde 8b: §554 BGB (gesetze-im-internet, ISO-8859-1 + Entities)
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
mkdir -p shared
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "https://www.gesetze-im-internet.de/bgb/__554.html" -o shared/bgb-554.html)
echo "[$code] $(wc -c < shared/bgb-554.html | tr -d ' ') B shared/bgb-554.html"
python3 extract_txt.py shared/bgb-554.html shared/bgb-554.txt
head -40 shared/bgb-554.txt
