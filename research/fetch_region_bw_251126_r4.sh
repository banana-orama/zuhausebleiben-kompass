#!/bin/bash
# Batch: Region BW — Runde 4: VwV-Wohnungsbau BW 2022 (landesrecht-bw.de), Einkommensgrenzen-Erlass,
# Wohnraumförderstellen-Liste, landesrecht-Extraktion
set -u
D="research/evidence/region-bw-251126"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch() {
  code=$(curl -sL -A "$UA" -o "$D/$2" -w "%{http_code}" --max-time 90 "$1")
  size=$(wc -c < "$D/$2" | tr -d ' ')
  echo "$2  HTTP $code  ${size}B"
}

fetch "https://www.landesrecht-bw.de/bsbw?aiz=1&docId=VVBW-VVBW000044164" landesrecht-vwv-wohnungsbau-bw.html
fetch "https://mlw.baden-wuerttemberg.de/fileadmin/redaktion/m-mlw/intern/Dateien/03_Bauen-Wohnen/Wohnungsbau/Wohnraumfoerderung/2025_12_VwV-Wohnungsbau_BW_2022_-_Erlass_Aenderung_Einkommensgrenzen.pdf" mlw-erlass-einkommensgrenzen-20251201.pdf
fetch "https://mlw.baden-wuerttemberg.de/fileadmin/redaktion/m-mlw/intern/Dateien/03_Bauen-Wohnen/Wohnungsbau/Wohnraumfoerderung/2025_12_VwV-Wohnungsbau_BW_2022_Anlage_zum_Erlass_vom_01.12.2025_ge.pdf" mlw-erlass-einkommensgrenzen-anlage-20251201.pdf
fetch "https://mlw.baden-wuerttemberg.de/fileadmin/redaktion/m-mlw/intern/Dateien/03_Bauen-Wohnen/Wohnungsbau/Wohnraumfoerstellen_Stand_April_2026_.pdf" mlw-wohnraumfoerderstellen-202604.pdf

for f in mlw-erlass-einkommensgrenzen-20251201 mlw-erlass-einkommensgrenzen-anlage-20251201 mlw-wohnraumfoerderstellen-202604; do
  pdftotext -enc UTF-8 "$D/$f.pdf" "$D/$f.txt" 2>/dev/null && echo "$f.txt $(wc -c < "$D/$f.txt" | tr -d ' ')B"
done
