#!/bin/bash
# Batch: Region BW — Recherche Runde 3 (25.11.2026)
# Landesprogramm-Rechtsgrundlage VwV Wohnungsbau BW 2022, MLW-Programmseite,
# Pflegestützpunkte BW (Sozialministerium + Portal), § 40 SGB XI
set -u
D="research/evidence/region-bw-251126"
mkdir -p "$D"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch() {
  code=$(curl -sL -A "$UA" -o "$D/$2" -w "%{http_code}" --max-time 90 "$1")
  size=$(wc -c < "$D/$2" | tr -d ' ')
  echo "$2  HTTP $code  ${size}B"
}

fetch "https://mlw.baden-wuerttemberg.de/fileadmin/redaktion/m-mlw/intern/Dateien/03_Bauen-Wohnen/Wohnungsbau/Wohnungsbau_2022/VwV-Wohnungsbau_BW_2022_-_Redaktionelle_Neufassung.pdf" mlw-vwv-wohnungsbau-bw-2022-neufassung.pdf
fetch "https://mlw.baden-wuerttemberg.de/de/bauen-wohnen/wohnungsbau/wohnungsbau-bw/" mlw-wohnungsbau-bw.html
fetch "https://sozialministerium.baden-wuerttemberg.de/de/gesundheit-pflege/pflege/beratung" smbw-pflege-beratung.html
fetch "https://www.bw-pflegestuetzpunkt.de/" bw-pflegestuetzpunkt.html
fetch "https://www.gesetze-im-internet.de/sgb_11/__40.html" sgb11-40.html

pdftotext -enc UTF-8 "$D/mlw-vwv-wohnungsbau-bw-2022-neufassung.pdf" "$D/mlw-vwv-wohnungsbau-bw-2022-neufassung.txt" 2>/dev/null && echo "vwv.txt $(wc -c < "$D/mlw-vwv-wohnungsbau-bw-2022-neufassung.txt" | tr -d ' ')B"
