#!/usr/bin/env bash
# Fetch-Skript treppenlift-mietkauf-301126: alle Quellen des Ledgers reproduzierbar abrufen.
# Raw-HTML bleibt uncommitted; Extrakte via research/verify_mietkauf_quotes_301126.py-Extraktion.
# pflege.net antwortet curl-seitig 403 (WAF) -> Wayback-Snapshot 09.08.2026 als Belegbasis.
set -u
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
DIR="$(cd "$(dirname "$0")" && pwd)/evidence/treppenlift-mietkauf-301126"
mkdir -p "$DIR"
fetch() { code=$(curl -sSL -A "$UA" -o "$DIR/$2" -w '%{http_code}' --max-time 40 "$1"); echo "$code $2"; }
fetch "https://www.gesetze-im-internet.de/sgb_11/__40.html" gii-sgb11-40.html
fetch "https://www.gesetze-im-internet.de/bgb/__312g.html" gii-bgb-312g.html
fetch "https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/" kfw-455.html
fetch "https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestehende-Immobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-(159)/" kfw-159.html
fetch "https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/pflege-zu-hause/treppenlifte-das-muessen-sie-ueber-planung-und-umsetzung-wissen-10711" vz-treppenlifte.html
fetch "https://www.tke-homesolutions.de/" tke-home.html
fetch "https://www.tke-homesolutions.de/preise/treppenlift-finanzierung/" tke-finanzierung.html
fetch "https://hiro.de/treppenlift-mieten/" hiro-mieten.html
fetch "https://treppenlift.io/miete/" treppenlift-io.html
fetch "https://pflege-panorama.de/ratgeber/treppenlift-mieten-lohnt-sich-die-miete-oder-kauf" pflege-panorama.html
fetch "https://www.siemer-treppenlifte.de/ratgeber/treppenlift-finanzierung/mieten-oder-kaufen" siemer.html
fetch "http://web.archive.org/web/20260809072348/https://www.pflege.net/ratgeber/treppenlift-mieten-oder-kaufen/" pflege-net-wayback-090826.html
fetch "https://pflege.net/ratgeber/treppenlift-mieten-oder-kaufen" pflege-net-live-status-probe.html
