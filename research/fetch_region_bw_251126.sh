#!/bin/bash
# Batch: Region BW (Baden-Württemberg) — Recherche Runde 1 (25.11.2026)
# Offizielle Primärquellen: L-Bank (Landesförderbank BW), BMG, KfW
# Belege nach research/evidence/region-bw-251126/
set -u
D="research/evidence/region-bw-251126"
mkdir -p "$D"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

fetch() { # fetch <url> <outfile>
  code=$(curl -sL -A "$UA" -o "$D/$2" -w "%{http_code}" --max-time 60 "$1")
  size=$(wc -c < "$D/$2" | tr -d ' ')
  echo "$2  HTTP $code  ${size}B"
}

# Weg 2: Landesprogramm — L-Bank Zusatzfinanzierung Barrierefreiheit
fetch "https://www.l-bank.de/produkte/wohnimmobilien/eigentumsfinanzierung-bw-zusatzfinanzierung-barrierefreiheit.html" lbank-barrierefreiheit.html
# Weg 1: Pflegekasse (bundesweit) — BMG
fetch "https://www.bundesgesundheitsministerium.de/pflege-zu-hause/zuschuesse-zur-wohnungsanpassung" bmg-wohnanp.html
# Weg 4: KfW-Stand
fetch "https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/" kfw-455b.html
fetch "https://www.kfw.de/159" kfw-159.html
fetch "https://public.kfw.de/zuschussportal-web/" kfw-zuschussportal.html

# Schnelle Sichtprüfung: Kernzahlen im L-Bank-HTML
echo "--- grep L-Bank (Zahlen/Bedingungen) ---"
python3 research/extract_region_bw_251126_r1.py || true
