#!/bin/bash
# Region-Screen 271126 — Runde 4: Produkt-PDFs (Berlin IBB + Bremen Senatorin-Richtlinie)
cd /Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch () {
  code=$(curl -sL -w "%{http_code}" -A "$UA" --max-time 90 "$1" -o "$2")
  size=$(wc -c < "$2" | tr -d ' ')
  echo "[$code] [$size B] $2"
}

# Berlin IBB Vorvertragliche Informationen (= Produktinfo-PDFs)
fetch "https://www.ibb.de/media/dokumente/foerderprogramme/immobilienfoerderung/kfw-altersgerecht-umbauen/kfwaltersgerechtumbauen_g_vvi.pdf" berlin/ibb-kfw-altersgerecht-vvi.pdf
fetch "https://www.ibb.de/media/dokumente/foerderprogramme/immobilienfoerderung/ibb-altersgerecht-wohnen/ibbaltersgerechtwohnen_b_vvi.pdf" berlin/ibb-altersgerecht-wohnen-vvi.pdf
fetch "https://www.ibb.de/media/dokumente/foerderprogramme/immobilienfoerderung/ibb-wohnraum-modernisieren/ibbwohnraummodernisieren_c_vvi.pdf" berlin/ibb-wohnraum-modernisieren-vvi.pdf

# Bremen: Senatorin-Richtlinie Modernisierung ab WRP 2026 (Mieter-Topf)
fetch "https://bau.bremen.de/sixcms/media.php/13/01b_Richtlinie%20Modernisierung%20ab%20WRP%202026.pdf" bremen/bau-bremen-rl-modernisierung-wrp2026.pdf

# pdftotext in 2 Modi je PDF
for p in berlin/ibb-kfw-altersgerecht-vvi.pdf berlin/ibb-altersgerecht-wohnen-vvi.pdf berlin/ibb-wohnraum-modernisieren-vvi.pdf bremen/bau-bremen-rl-modernisierung-wrp2026.pdf; do
  if command -v pdftotext >/dev/null; then
    pdftotext "$p" "${p%.pdf}.txt"
    pdftotext -layout "$p" "${p%.pdf}.layout.txt"
    pdftotext -raw "$p" "${p%.pdf}.raw.txt"
    echo "pdftotext ok: $p"
  else
    echo "KEIN pdftotext fuer $p"
  fi
done
