#!/usr/bin/env python3
"""Dry-count final memory edits (budget 2200, current 2171)."""
KOMPASS_OLD = "ZuhauseBleiben Kompass (barrierefrei-leads): Stand 19.11.: 39 Ratgeber live; Money-Page treppenlift-zuschuss mit Foerderstatus-Tabelle (blitz p1/p2 done, Rest GSC-blockiert)."
KOMPASS_NEW = "ZuhauseBleiben Kompass (barrierefrei-leads): Stand 20.11.: 40 Ratgeber live; 40. hausnotruf-fuer-paare via Adoption (Quelle fehlte im Repo, nur dist-Orphan live; 2fafb93; 35/35 Zitate); CI leert dist NICHT -> nie dist committen (stales HTML bleibt sonst live); Money-Page treppenlift-zuschuss mit Foerderstatus-Tabelle (blitz p1/p2 done, Rest GSC-blockiert)."
AH_OLD = "Aroundhome 68536: Bewerbung offen, Agency zurueck ab 23.11. — AKTIVIERUNG 19.11. VORTESTET (Dry-Run 22/22 research/verify_aroundhome_activation_dryrun_191126.py; Tracker OHNE Deeplink bewiesen: cread.php mid+affid → 302+awc; DSE-URL nur /datenschutzerklaerung/ 200; Playbook operations/aroundhome-activation-prep.md → Freischalttag = 1 Commit: partner-links.json + DSE_META Zeile 58 generate.mjs; Textlink-Start, 30% RevShare, kein iFrame/PII/SEM)"
AH_NEW = "Aroundhome 68536: Bewerbung ABGELEHNT (Impressum ohne USt-IdNr) -> USt-IdNr live, Invite angefragt, Reapply ab 20.12; Dry-Run+Playbook (operations/aroundhome-activation-prep.md) stehen: Tracker/DSE bewiesen; Aktivierung = 1 Commit (partner-links.json + DSE_META Zeile 58) erst nach Zulassung; 30% RevShare, kein iFrame/PII/SEM"
delta = (len(KOMPASS_NEW) - len(KOMPASS_OLD)) + (len(AH_NEW) - len(AH_OLD))
print("K delta:", len(KOMPASS_NEW) - len(KOMPASS_OLD), "| AH delta:", len(AH_NEW) - len(AH_OLD))
print("delta:", delta, "| projected total:", 2171 + delta, "/ 2200")
