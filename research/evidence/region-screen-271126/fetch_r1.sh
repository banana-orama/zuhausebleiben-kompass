#!/bin/bash
# Region-Screen Berlin+Bremen 271126 — Runde 1: Kernseiten fetchen
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  # $1 url  $2 outfile
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 60 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2  <- $1"
}

# --- Bremen ---
fetch "https://www.bab-bremen.de/de/page/wohnraumfoerderung" bremen/bab-wohnraumfoerderung.html
fetch "https://bau.bremen.de/bau/wohnen-und-foerdern/wohnraumfoerderung-3566" bremen/bau-bremen-wohnraumfoerderung.html

# --- Berlin: IBB Foerderungs-Übersicht + moegliche barriererelevante Produkte ---
fetch "https://www.ibb.de/de/foerderungen/foerderungen.html?level_1=23829" berlin/ibb-foerderungen-23829.html
fetch "https://www.ibb.de/de/foerderungen/foerderungen.html" berlin/ibb-foerderungen-root.html
