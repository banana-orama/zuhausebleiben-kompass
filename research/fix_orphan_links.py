#!/usr/bin/env python3
"""Fix orphan articles: add related-links from established cluster pages.
Run AFTER parallel content subagents finish (they build in the same workdir).
Idempotent: skips pairs already linked. Deterministic mapping below.
Usage: python3 research/fix_orphan_links.py [--dry]"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CRD = ROOT / "content-ready"

# orphan -> list of (host_article, label) — thematisch passende Hosts
MAP = {
    "hausnotruf-kuendigen": [
        ("hausnotruf-kosten-anbieter-vergleich", "Hausnotruf kündigen: Regeln und Vorlage"),
        ("hausnotruf-sturzerkennung-oder-knopf", "Hausnotruf kündigen"),
    ],
    "hausnotruf-schluesselhinterlegung": [
        ("hausnotruf-kosten-anbieter-vergleich", "Schlüsselhinterlegung beim Hausnotruf"),
        ("hausnotruf-alarm-ablauf", "Schlüsselhinterlegung"),
    ],
    "hausnotruf-smartwatch-als-ersatz": [
        ("hausnotruf-sturzerkennung-oder-knopf", "Smartwatch als Hausnotruf-Ersatz?"),
        ("hausnotruf-kosten-anbieter-vergleich", "Hausnotruf per Smartwatch"),
    ],
    "hausnotruf-fuer-paare": [
        ("hausnotruf-kosten-anbieter-vergleich", "Hausnotruf für Paare: Kosten"),
        ("hausnotruf-alarm-ablauf", "Hausnotruf für Paare"),
    ],
    "hilfsmittel-dusch-wc-uebernahme": [
        ("badumbau-kosten", "Dusch-WC: Kostenübernahme"),
        ("bad-umbau-barrierefrei", "Dusch-WC über die Pflegekasse"),
    ],
    "rollator-auswahl-passform-kosten": [
        ("hilfsmittel-pflegekasse-uebernahme", "Rollator: Passform und Kosten"),
        ("pflegegrad-beantragen", "Rollator über die Pflegekasse"),
    ],
    "treppenlift-maximalgewicht": [
        ("treppenlift-kosten", "Treppenlift-Maximalgewicht"),
        ("treppenlift-firmen-vergleich", "Maximalgewicht bei Treppenliften"),
    ],
    "treppenlift-plattformlift-rollstuhllift": [
        ("treppenlift-sitzlift-oder-stehlift", "Plattformlift statt Sitzlift"),
        ("treppenlift-schmale-treppe", "Plattformlift und Rollstuhllift"),
    ],
    "treppenlift-schmale-treppe": [
        ("treppenlift-kosten", "Treppenlift für schmale Treppen"),
        ("treppenlift-firmen-vergleich", "Lift für schmale Treppen"),
    ],
    "treppenlift-foerderung-ohne-pflegegrad": [
        ("treppenlift-zuschuss", "Förderung ohne Pflegegrad"),
        ("treppenlift-finanzierung", "Treppenlift-Förderung ohne Pflegegrad"),
    ],
    "treppenlift-mieten-oder-kaufen": [
        ("treppenlift-mieten", "Mieten oder kaufen?"),
        ("treppenlift-kosten", "Treppenlift mieten oder kaufen"),
    ],
    "pflegegrad-beantragen": [],  # noindex-Fold existiert bereits (Audit #9)
}

def main():
    dry = "--dry" in sys.argv
    changed = 0
    for orphan, hosts in MAP.items():
        if not hosts:
            continue
        for host, label in hosts:
            f = CRD / (host + ".json")
            if not f.exists():
                print("FEHLT:", host); continue
            d = json.loads(f.read_text(encoding="utf-8"))
            rel = d.get("related") or []
            if any(orphan in str(r.get("slug", "")) for r in rel):
                continue
            orphan_d = {}
            of = CRD / (orphan + ".json")
            if of.exists():
                orphan_d = json.loads(of.read_text(encoding="utf-8"))
            oh1 = orphan_d.get("h1") or label
            if not dry:
                rel.insert(min(1, len(rel)), {"slug": orphan, "h1": oh1})
                d["related"] = rel[:3]
                f.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            changed += 1
            print(("DRY " if dry else "") + f"{host} -> {orphan} ({label})")
    print("Link-Additions:", changed)

if __name__ == "__main__":
    main()
