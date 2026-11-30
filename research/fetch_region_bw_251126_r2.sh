#!/bin/bash
# Batch: Region BW — Recherche Runde 2 (25.11.2026)
# L-Bank PDFs, Eingliederungshilfe (service-bw, Sozialministerium), Bundesrecht, KfW-Zuschussportal-Text
set -u
D="research/evidence/region-bw-251126"
mkdir -p "$D"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch() {
  code=$(curl -sL -A "$UA" -o "$D/$2" -w "%{http_code}" --max-time 60 "$1")
  size=$(wc -c < "$D/$2" | tr -d ' ')
  echo "$2  HTTP $code  ${size}B"
}

# L-Bank PDFs (direkt verlinkt)
fetch "https://www.l-bank.de/download/version/c839977e-52f9-4d92-aece-a672d24ad3f9/20250205_zusatzfinanzierung-barrierefreiheit_05-02-2025.pdf" lbank-produktblatt-barrierefreiheit.pdf
fetch "https://www.l-bank.de/download/version/d1992237-d9e0-41ca-8ed8-193d8301acbe/wi-konditionen_eigentum20112026_20-11-2026.pdf" lbank-konditionen-eigentum-20261120.pdf

# Weg 3: Eingliederungshilfe BW
fetch "https://www.service-bw.de/zufi/leistungen/1179" servicebw-egh-1179.html
fetch "https://sozialministerium.baden-wuerttemberg.de/de/soziales/bundesteilhabegesetz/eingliederungshilfe/" smbw-egh.html

# Bundesrecht (fresh)
fetch "https://www.gesetze-im-internet.de/sgb_9_2018/__113.html" sgb9-113.html
fetch "https://www.gesetze-im-internet.de/sgb_9_2018/__77.html" sgb9-77.html

# PDF-Textextraktion
for f in lbank-produktblatt-barrierefreiheit lbank-konditionen-eigentum-20261120; do
  pdftotext -enc UTF-8 "$D/$f.pdf" "$D/$f.txt" 2>/dev/null && echo "$f.txt $(wc -c < "$D/$f.txt" | tr -d ' ')B"
done
