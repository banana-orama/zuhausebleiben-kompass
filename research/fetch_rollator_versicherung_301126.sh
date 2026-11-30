#!/bin/bash
# Fetch Quellen für Rollator-Versicherung/Haftpflicht (Ratgeber, Abruf 2026-11-30)
D=research/evidence/rollator-versicherung-301126
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
fetch(){ code=$(curl -sL --compressed -A "$UA" --max-time 45 -o "$D/$2" -w '%{http_code}' "$1"); size=$(wc -c < "$D/$2" | tr -d ' '); echo "$2 $code ${size}b"; }
fetch "https://www.gesetze-im-internet.de/sgb_5/__33.html" "gii_sgb5_33.html"
fetch "https://www.gesetze-im-internet.de/stvg/__1.html" "gii_stvg_1.html"
fetch "https://www.gesetze-im-internet.de/pflvg/__1.html" "gii_pflvg_1.html"
fetch "https://www.gesetze-im-internet.de/pflvg/__1a.html" "gii_pflvg_1a.html"
fetch "https://www.gesetze-im-internet.de/stvzo_2012/__50.html" "gii_stvzo_50.html"
fetch "https://www.gesetze-im-internet.de/fzv_2011/__4.html" "gii_fzv_4.html"
fetch "https://www.gesetze-im-internet.de/sgb_5/__61.html" "gii_sgb5_61.html"
fetch "https://www.recht.bund.de/bgbl/1/2026/228/VO.html" "bgbl_2026_228.html"
fetch "https://www.verbraucherzentrale.de/wissen/geld-versicherungen/weitere-versicherungen/private-haftpflichtversicherung-ein-absolutes-muss-fuer-alle-13891" "vz_phv_13891.html"
fetch "https://www.bundderversicherten.de/downloads/infoblaetter/haftpflicht-unfall-und-rechtsschutz/bdv-infoblatt-privathaftpflichtversicherung.pdf" "bdv_phv_infoblatt.pdf"
fetch "https://seniorenportal.de/ratgeber/vorsorge-finanzen/finanz-ratgeber/privathaftpflicht-50-plus" "seniorenportal_phv_50plus.html"
fetch "https://adac.de/verkehr/verkehrssicherheit/aeltere-autofahrer/elektromobile-fuer-senioren" "adac_elektromobile.html"
fetch "https://rehamed.me/magazin/versicherung-fuer-den-elektrorollstuhl" "rehamed_versicherung.html"
fetch "https://www.der-querschnitt.de/rollstuhl-oder-rollator-geklaut-wer-kommt-fuer-den-schaden-auf-79486" "querschnitt_geklaut.html"
fetch "https://inshared.de/haftpflichtversicherung/private-haftpflichtversicherung/senioren" "inshared_senioren.html"
fetch "https://www.ndr.de/ratgeber/gesundheit/Hilfsmittel-So-laeuft-die-Kostenuebernahme-fuer-Rollator-und-Co,hilfsmittel100.html" "ndr_hilfsmittel.html"
