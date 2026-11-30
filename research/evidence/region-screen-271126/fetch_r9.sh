#!/bin/bash
# Region-Screen Bremen 271126 — Runde 9: BAB-Kern-PDFs + bgb-554 ISO-8859-1-Neuextrakt
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 90 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

fetch "https://www.bab-bremen.de/sixcms/media.php/163/74908/KfW_159_Merkblatt_2023_10.pdf" bremen/bab-kfw159-merkblatt-2023-10.pdf
fetch "https://www.bab-bremen.de/sixcms/media.php/163/74906/Konditionentableau_RuH_BIK-WEG_261109.pdf" bremen/bab-konditionentableau-ruh-261109.pdf
fetch "https://www.bab-bremen.de/sixcms/media.php/163/75759/6000003991_M_159_AU_Anlage_TMA_ff_Ma%C3%9Fnahmen_2021_09.pdf" bremen/bab-kfw159-tma-anlage-2021-09.pdf

for p in bremen/bab-kfw159-merkblatt-2023-10.pdf bremen/bab-konditionentableau-ruh-261109.pdf bremen/bab-kfw159-tma-anlage-2021-09.pdf; do
  pdftotext "$p" "${p%.pdf}.txt"
  pdftotext -layout "$p" "${p%.pdf}.layout.txt"
  pdftotext -raw "$p" "${p%.pdf}.raw.txt"
  echo "pdftotext ok: $p"
done
