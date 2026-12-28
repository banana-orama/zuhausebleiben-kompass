#!/usr/bin/env python3
"""llms.txt generator for zuhausebleiben-kompass.de.

Usage:
    python3 research/llms-txt.py                     # writes dist/llms.txt
    python3 research/llms-txt.py --check             # exit 1 if dist/llms.txt stale
    python3 research/llms-txt.py --out /tmp/l.txt    # custom output path

Output follows the llmstxt.org spec: H1 title, blockquote summary, sections as
H2 with markdown links "title: 1-sentence summary". Plain static file, no SPOF
(the site works unchanged when the file is absent), honest content only — every
line derives from content-ready/*.json. Nothing invented.

Integration: wired into the build — generate.mjs calls write_llms_txt(dist_dir) after its
page writes; the file is regenerated on every `npm run build` / `build:launch`. Idempotent.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BASE = "https://zuhausebleiben-kompass.de"

# slug -> one-sentence summary (German, Sie-form, factual, no superlatives).
# Kept here (not scraped from articles) so the file only states what we verified.
SUMMARIES = {
    "treppenlift-kosten": "Welche Kosten in ein Treppenlift-Angebot gehören, mit Modellrechnung, Folgekosten und Fragenliste für den Fachbetrieb-Termin.",
    "treppenlift-angebote-vergleichen": "Treppenlift-Angebote Position für Position vergleichbar machen: Pflichtangaben-Checkliste, Beispielrechnung mit erfundenen Werten, typische Kostenfallen und Widerrufsrecht vor der Unterschrift.",
    "treppenlift-firmen-vergleich": "Treppenlift-Anbieter anhand von Modellwahl, Service und konkreten Vertragsfragen sachlich vergleichen, ohne Testsieger-Empfehlung.",
    "treppenlift-gebraucht-oder-neu": "Wann ein gebrauchter Treppenlift infrage kommt: Passform, Aufbereitung, Ersatzteile und Vertragsumfang prüfen.",
    "treppenlift-mieten": "Einmal- und Monatskosten, Mindestmietdauer und Pflegekassen-Zuschuss beim Treppenlift-Mieten mit Beispielrechnung.",
    "treppenlift-mietwohnung": "Wer beim Treppenlift-Einbau in der Mietwohnung zustimmen muss (§ 554 BGB, § 20 WEG) und wie Rückbau und Kosten geregelt werden.",
    "treppenlift-zuschuss": "Voraussetzungen und Unterlagen für Pflegekassen-Zuschuss und KfW-Programme inklusive aktuellem KfW-455-B-Antragstatus prüfen.",
    "treppenlift-steuerlich-absetzen": "Treppenlift und Badumbau steuerlich geltend machen: Handwerkerleistung (20 % der Arbeitskosten, max. 1.200 €) oder außergewöhnliche Belastung, Nachweise und Förderfalle § 35a Abs. 3.",
    "treppenlift-wartung-kosten": "Treppenlift-Wartung verstehen: Richtwert-Spannen der Portale und eines Händlers im Wortlaut, Intervall (einmal im Jahr innen, zweimal außen oder viel Betrieb), Garantie statt gesetzlicher Pflicht, Wartungsvertrags-Prüfliste, Akku- und Stromposten und der § 35a-Weg für die Arbeitskosten.",
    "treppenlift-schmale-treppe": "Treppenlift auf schmaler Treppe: Gerätemindestbreiten ab 61 cm und Gebäudemaße 70–100 cm unterscheiden, richtig messen, Alternativen prüfen und das Aufmaß vorbereiten.",
    "treppenlift-maximalgewicht": "Tragkraft verstehen: die Grenze gilt für Person plus Zuladung, belegte Herstellerwerte von 125 bis 200 kg, Ausführung statt Modellpauschale fragen und das Angebot prüfen.",
    "treppenlift-kurvige-treppe": "Treppenlift bei kurviger Treppe: gebogene Schiene nach Aufmaß als Maßanfertigung, TK-Ab-Preise gerade/kurvig im Vergleich (5.300/10.000 Euro), Miete und Gebraucht-Kauf mit Herstellerbegründung als Grenzfälle, Aufmaß-Gespräch und formunabhängiger Pflegekassen-Zuschuss.",
    "treppenlift-aussentreppen-aussenlift": "Treppenlift für die Außentreppe: was einen Außenlift wetterfest macht, Preisspannen von Herstellern und Fachportalen mit dokumentierter Streuung, Winter-Praxis und Angebots-Checkliste.",
    "treppenlift-plattformlift-rollstuhllift": "Plattformlift für Rollstuhlfahrer: vier Bauarten getrennt (Hublift, gerade/kurvig, Homelift), Portal-Spannen und Herstellerpreise nebeneinander, Maße und Tragkraft mit dokumentierten Widersprüchen, Angebots-Checkliste.",
    "treppenlift-sitzlift-oder-stehlift": "Sitzlift oder Stehlift: drei Fragen zur Bauform, Rollstuhl-Grenze des Stehlifts, belegte 80-cm-Basis mit dokumentierter 55-cm-Portalstreuung, Absenz-Checks bei HIRO/TKE und die Fragen für das Aufmaß-Angebot.",
    "bad-umbau-barrierefrei": "Badumbau nach tatsächlichem Bedarf planen: Entscheidungsmatrix, Angebotscheckliste und geprüfte Förderorientierung.",
    "badumbau-angebote-vergleichen": "Badumbau-Angebote anhand von Umfang, Abdichtung, Zusatzarbeiten und Zahlungsregeln Position für Position vergleichen.",
    "bodengleiche-dusche-altbau": "Prüfpunkte, ob die bodengleiche Dusche im Altbau machbar ist: Aufbauhöhe, Fallrohrweg, Decke und Konstruktion.",
    "wanne-zur-dusche": "Varianten des Wannentauschs vergleichen, offene Baufragen klären und Angebote prüfen, inklusive Förderorientierung.",
    "badumbau-mietwohnung": "Badumbau in der Mietwohnung: Zustimmungsanspruch nach § 554 BGB mit Unzumutbarkeits-Grenze, drei Kosten-Routen (Vermieter modernisiert nach §§ 555c/555d, Mieter finanziert, geteilt per § 555f), Pflegekassen-Zuschüsse bis 4.180 Euro und KfW-Kredit 159 mit ausdrücklicher Mieter-Elegibilität, Zustimmungs-Checkliste — alle Zitate gegen Gesetzestexte geprüft, keine Zustimmungsfiktion.",
    "pflegegrad-antrag-ablauf-fristen": "Pflegegrad beantragen: formloser Antrag, Begutachtung, Bescheidfrist 25 Arbeitstage, Widerspruch und Klage in Fristen.",
    "hilfsmittel-pflegekasse-uebernahme": "Pflegehilfsmittel über die Pflegekasse nach §§ 33/40 SGB XI: Hilfsmittelverzeichnis, Eigenanteil 10 % max. 25 €, 42-€-Pauschale.",
    "hilfsmittel-dusch-wc-uebernahme": "Dusch-WC über die Kasse: gelistete Toilettenaufsätze mit Wascheinrichtung (Produktgruppe 33.40.05) mit enger Arm- und Hand-Indikation über die Krankenkasse, komplette Anlagen als Wohnumfeld-Einzelfall der Pflegekasse, plus Antrags-Checkliste.",
    "rollator-auswahl-passform-kosten": "Rollator-Typen für drinnen und draußen, Griffhöhe messen, Bremsen verstehen und Kostenübernahme der Kassen prüfen.",
    "hausnotruf-kosten-anbieter-vergleich": "Hausnotruf-Kosten und Basistarif-Inhalte verstehen und mit Pflegekasse, Vertrag und Kündigung abgleichen.",
    "hausnotruf-uebernahme-pflegekasse": "Hausnotruf-Kostenübernahme durch die Pflegekasse: ab Pflegegrad 1 bis zu 27 Euro monatlich, Voraussetzungen, Antragsweg und Eigenanteil bei Zusatzpaketen.",
    "hausnotruf-sturzerkennung-oder-knopf": "Wie automatische Sturzerkennung funktioniert, welche Grenzen und Fehlalarme bleiben und für wen sich der Aufpreis lohnt.",
    "tuerbreiten-schwellen-schnellcheck": "Türbreite und Schwellenhöhe selbst messen und mit Rampe oder Umbau planen, inklusive Messprotokoll und Checkliste.",
    "beleuchtung-orientierung-im-alter": "Lichtplanung im Alter: Grundhelligkeit, Blendung vermeiden, Nachtlicht und Bewegungsmelder gezielt einsetzen.",
    "verhinderungspflege-tagespflege-ueberblick": "Verhinderungspflege (§ 39 SGB XI) und Tagespflege (§ 41): Ansprüche, Budgets und Entscheidungsmatrix.",
    "wohnumfeldverbesserung-beantragen": "Wohnumfeld-Zuschuss der Pflegekasse (§ 40 Abs. 4 SGB XI): bis 4.180 Euro je Maßnahme, Antrag vor dem Umbau, 3/5-Wochen-Frist mit Genehmigungsfiktion, Unterlagen-Checkliste und typische Ablehnungsgründe.",
    "wohnung-anpassen-nach-krankenhausentlassung": "Wohnung nach der Krankenhausentlassung: Entlassmanagement (§ 39 Abs. 1a SGB V), Pflegebegutachtung im Krankenhaus binnen fünf Arbeitstagen (§ 18a Abs. 5 SGB XI), Bescheidfrist 25 Arbeitstage (§ 18c), Sozialdienst/Pflegeberatung/EUTB, Überbrückung mit Kurzzeitpflege (§ 42) und die Wohnumfeld-Antragsroute mit 3/5-Wochen-Frist — drei Zeithorizonte mit Checkliste.",
    "ueberbrueckungsbetrag-pflegekasse": "Überbrückungsbetrag ab 1. Januar 2027 (§ 39 SGB XI neu): 3.539 Euro je Kalenderjahr statt des Gemeinsamen Jahresbetrags, Staffel für Verhinderungspflege je Pflegegrad (1.100/1.650/2.375/3.000 Euro), Kurzzeitpflege bleibt, Akut-Notdienst erst ab 1. Januar 2028, Nachweise und Abrechnungsübersicht.",
    "treppenlift-aufmass-termin": "Treppenlift-Aufmaß-Termin: was beim Vermessen passiert, wie das Festpreis-Angebot danach aufgebaut ist, Vorbereitungs-Checkliste für Unterlagen und Fragen und die Verbraucherschutz-Lage (keine Unterschrift am Termin, 14-tägiges Widerrufsrecht mit Maßanfertigungs-Ausnahme).",
    "hausnotruf-mobil-gps-unterwegs": "Mobiler Hausnotruf mit GPS für unterwegs und ohne Festnetz: Funktionsweise, dokumentierte Kosten-Spannen, Pflegekasse (Basistarif vs. GPS-Aufpreis vs. Hilfsmittel-Weg 52.40.01), Laden-Routine und Zustimmungspflicht bei Ortung.",
    "hausnotruf-schluesselhinterlegung": "Die Schlüsselfrage beim Hausnotruf: vier Wege (Zweitschlüssel, Dienst-Verwahrung, Pflegedienst, Tresor) mit belegten, streuenden Kostenangaben, Notfall-Ablauf ohne Schlüssel (Feuerwehr-Faustregel, Schlüsseldienst-Abzocke, Urteilsberichte) und den Fragen fürs Einrichtungsgespräch.",
    "treppenlift-finanzierung": "Treppenlift finanzieren: belegte Herstellermodelle (50/50 zinsfrei in 12 Monaten, easyCredit-Raten 2 bis 60 Monate, individuelle Vereinbarungen mit dokumentierten Widersprüchen), Verbraucherdarlehen-Rechte im Gesetzestext (Widerruf, Sondertilgung, Vorfälligkeit), die Null-Prozent-Nuance und die Kredit-Reform ab 20.11.2026.",
    "hausnotruf-kuendigen": "Hausnotruf kündigen nach BGB-Wortlaut: Widerruf (14 Tage), gesetzliche Grenzen für Laufzeit und Frist (§ 309 Nr. 9), Kündigungsbutton beim Online-Abschluss (§ 312k), Todesfall (§ 1922), Pflegekassen-Vertragspartner-Falle beim Wechsel und Geräte-Rückgabe.",
    "hausnotruf-angehoerige-einrichten": "Hausnotruf für Angehörige einrichten: Bedarf ohne Diagnose erkennen, das Gespräch ohne Druck führen, klären wer unterschreibt (Vollmacht-Typen), die Pflegekassen-Route mit echten Voraussetzungen einschätzen und die Einrichtung samt Testalarm und Notfallplan begleiten.",
    "hausnotruf-alarm-ablauf": "Was nach dem Hausnotruf-Knopfdruck passiert: Alarmkette vom Sprechkontakt bis zur organisierten Hilfe, stiller Alarm, wer kommt — und wer nicht, Fehlalarm-Zahlen frisch vom DRK-Zentrum, Maßnahmenplan und das BGH-Urteil III ZR 92/16 als Qualitätsfrage beim Anbieter.",
    "hausnotruf-fuer-paare": "Ein Hausnotruf fuer Paare: was der GKV-Bundesvertrag seit 1. April 2026 regelt (mehrkostenfrei 27 Euro netto, ein Geraet plus ein Sender), wann die Pflegekasse bei Paaren je Person zahlt, was ein zweiter Knopf kostet und drei Prueffragen vor dem Antrag.",
    "hausnotruf-smartwatch-als-ersatz": "Smartwatch oder Handy statt Hausnotruf? Die drei Wege im belegten Vergleich: wer nimmt im Notfall ab, Sturzerkennung und ihre Kosten, Basistarif 27 bis 40 Euro gegen einmaligen Kauf ab 50 Euro, Pflegekassen-Stand seit 1. April 2026, Demenz-Grenze und die acht Fragen für das Familiengespräch.",
    "badumbau-kosten": "Badumbau-Kosten verstehen: Warum die Portal-Zahlen zwischen 8.000 und über 40.000 Euro auseinanderliegen, welche Kostenbausteine in Angeboten stehen, wie der Eigenanteil mit Pflegekasse (Ermessen, bis 4.180 Euro je Maßnahme), Steuerermäßigung (20 Prozent der Arbeitskosten, Förder-Ausnahme) und KfW (Kredit 159 aktiv, Zuschuss 455-B gestoppt) entsteht — mit fiktiver Beispielrechnung und Budget-Checkliste.",
    "treppenlift-unserioese-anbieter": "Unseriöse Treppenlift-Anbieter erkennen: die dokumentierten Verkaufs-Tricks (Zeitdruck, unterschobener Widerrufs-Verzicht, Anzahlung ohne Voranschlag, Kaltakquise, intransparente Portale), die VZ-Betroffenen-Umfrage, die Verbandsklage gegen 18 Vertragsklauseln (I-13 UKl 17/26) und Ihre Rechte aus §§ 4a/5a/7 UWG und § 312g BGB.",
    "treppenlift-foerderung-ohne-pflegegrad": "Treppenlift-Förderung ohne Pflegegrad: die drei realen Wege mit gesetzlicher Grundlage — Eingliederungshilfe (Leistungen für Wohnraum, §§ 113/77 SGB IX), Unfallversicherung (§ 26 SGB VII), Sozialamt/Hilfe zur Pflege (§ 64e SGB XII) — plus Einkommens- und Vermögensregeln (§§ 135 ff.), Antragsweg und die Grenzen von Rentenversicherung und Krankenkasse.",
    "treppenlift-eigentumswohnung-weg": "Treppenlift in der Eigentumswohnung: der Weg zum Beschluss nach § 20 WEG (privilegierter Anspruch, einfache Stimmenmehrheit), die beiden BGH-Urteile vom 9. Februar 2024 (V ZR 244/22 und V ZR 33/23, kein ärztliches Attest nötig), Kosten und Nutzungen nach § 21 WEG, der Weg über Verwaltung und Versammlung inkl. Beschlussersetzungsklage (§ 44 WEG) und eine Beschlussantrag-Checkliste.",
    "wohnberatung-anlaufstellen": "Wer bei Wohnraumanpassung kostenlos und unabhängig berät: Beratungsanspruch nach §§ 7a-7c SGB XI, Pflegestützpunkte, kommunale Stellen, Wohlfahrtsverbände und Online-Wohnberatung, mit Ablauf, Fundstellen-Tabelle und Vorbereitungs-Checkliste.",
    "rollator-versicherung-haftpflicht": "Rollator versichern? Für gewöhnliche Rollatoren ohne Motor gibt es keine Versicherungspflicht (6-km/h-Grenze des Pflichtversicherungsgesetzes). Was die private Haftpflicht bei Schäden an Dritte leistet, wie die Tariffrage bei geliehenen Kassen-Geräten aussieht, wann Hausrat mit Außenversicherung bei Diebstahl greift und warum motorisierte Modelle über 6 km/h eine Kfz-Haftpflicht mit Versicherungskennzeichen brauchen.",
    "treppenlift-mieten-oder-kaufen": "Treppenlift mieten oder kaufen: die widersprüchlichen Faustregeln der Anbieter datiert und mit Interessenlage, eigene Modellrechnung mit Break-even bei 23,6 Monaten, die gegenteiligen Portal-Antworten zur Zuschuss-Anrechnung bei Miete, KfW-Stand (159 vor Vertrag, 455-B gestoppt) und der Prüfpfad in vier Schritten.",
    "wc-hoeher-setzen": "WC höher setzen: Sitzerhöhung als Hilfsmittel der Krankenkasse (Verzeichnis PG 33, Zuzahlung 10 Prozent, 5 bis 10 Euro) gegen bauliche Routen (Stand-WC 250 bis 600 Euro Material, Wand-WC ab 1.500 Euro inklusive Montage, höhenverstellbar 800 bis 1.300 bzw. 2.500 bis 6.000 Euro), Pflegekassen-Zuschuss bis 4.180 Euro je Maßnahme ab Pflegegrad 1 mit Antrag vor dem Umbau, Höhen-Zahlen aus Portal-Darstellungen der DIN 18040-2 mit dokumentierten Widersprüchen und Checkliste vor dem Auftrag.",
}

# NOTE (2026-11-03, audit #9): the legacy entry page pflegegrad-beantragen was folded
# into the Antrag guide (pflegegrad-antrag-ablauf-fristen) — it is a noindex redirect
# page now and must NOT appear in llms.txt.

SECTION_MAP = [
    ("Treppenlift", ["treppenlift-kosten", "treppenlift-angebote-vergleichen", "treppenlift-firmen-vergleich", "treppenlift-gebraucht-oder-neu",
                     "treppenlift-mieten", "treppenlift-mieten-oder-kaufen", "treppenlift-mietwohnung", "treppenlift-zuschuss", "treppenlift-steuerlich-absetzen",
                     "treppenlift-schmale-treppe", "treppenlift-kurvige-treppe", "treppenlift-maximalgewicht", "treppenlift-aussentreppen-aussenlift", "treppenlift-plattformlift-rollstuhllift", "treppenlift-sitzlift-oder-stehlift", "treppenlift-finanzierung", "treppenlift-unserioese-anbieter", "treppenlift-foerderung-ohne-pflegegrad", "treppenlift-aufmass-termin", "treppenlift-eigentumswohnung-weg", "treppenlift-wartung-kosten"]),
    ("Bad barrierefrei umbauen", ["bad-umbau-barrierefrei", "badumbau-kosten", "badumbau-angebote-vergleichen",
                                  "badumbau-mietwohnung", "bodengleiche-dusche-altbau", "wanne-zur-dusche", "wc-hoeher-setzen"]),
    # pflegegrad-beantragen is NOT listed: the thin legacy stub was folded into the
    # Antrag guide on 2026-11-03 (audit #9) — it is a noindex redirect page now.
    ("Pflegegrad, Hilfsmittel und Sicherheit", ["pflegegrad-antrag-ablauf-fristen",
                                                "ueberbrueckungsbetrag-pflegekasse",
                                                "hilfsmittel-pflegekasse-uebernahme", "hilfsmittel-dusch-wc-uebernahme",
                                                "wohnumfeldverbesserung-beantragen",
                                                "rollator-auswahl-passform-kosten", "rollator-versicherung-haftpflicht",
                                                "hausnotruf-kosten-anbieter-vergleich", "hausnotruf-sturzerkennung-oder-knopf",
                                                "hausnotruf-mobil-gps-unterwegs", "hausnotruf-schluesselhinterlegung", "hausnotruf-kuendigen",
                                                "hausnotruf-angehoerige-einrichten", "hausnotruf-alarm-ablauf",
                                                "hausnotruf-smartwatch-als-ersatz", "hausnotruf-fuer-paare",
                                                "hausnotruf-uebernahme-pflegekasse",
                                                "wohnung-anpassen-nach-krankenhausentlassung"]),
    ("Wohnen im Alltag", ["tuerbreiten-schwellen-schnellcheck", "beleuchtung-orientierung-im-alter",
                          "verhinderungspflege-tagespflege-ueberblick", "wohnberatung-anlaufstellen"]),
]


def clean(text: str) -> str:
    text = unicodedata.normalize("NFC", text or "")
    return re.sub(r"\s+", " ", text).strip()


def load_articles(content_ready: Path) -> list:
    arts = []
    for f in sorted(content_ready.glob("*.json")):
        j = json.loads(f.read_text(encoding="utf-8"))
        slug = j["slug"]
        if slug not in SUMMARIES:
            raise SystemExit(
                f"ERROR: no hand-written summary for slug '{slug}' — add it to SUMMARIES "
                "(honest-content policy: no auto-generated sentences)")
        arts.append({
            "slug": slug,
            "title": clean(j.get("title") or slug),
            "summary": SUMMARIES[slug],
            "status": j.get("status"),
        })
    return arts


def build_llms_txt(dist_dir: Path) -> str:
    arts = load_articles(REPO / "content-ready")
    indexed = {a["slug"]: a for a in arts if a["status"] != "draft"}

    lines = [
        "# Zuhausebleiben-Kompass.de",
        "",
        "> Ratgeber für ältere Menschen und ihre Angehörigen zu Treppenlift, barrierefreiem Badumbau, "
        "Pflegegrad, Hilfsmittel und sicherem Wohnen zu Hause. Alle Artikel mit Quellenangaben "
        "(Gesetze, KfW, Verbraucherzentrale), Sie-Ansprache, ohne Produkttests und ohne individuelle Beratung.",
        "",
        f"Der Überblick steht auch als [Sitemap]({BASE}/sitemap.xml) und [RSS-Feed]({BASE}/rss.xml) bereit.",
        "",
    ]
    covered = set()
    for h2, slugs in SECTION_MAP:
        lines += [f"## {h2}", ""]
        for slug in slugs:
            a = indexed.get(slug)
            if not a:
                print(f"WARN: slug '{slug}' not found/indexed, skipped", file=sys.stderr)
                continue
            covered.add(slug)
            lines.append(f"- [{a['title']}]({BASE}/{slug}.html): {a['summary']}")
        lines.append("")
    missing = sorted(set(indexed) - covered)
    if missing:
        raise SystemExit(f"ERROR: articles missing from llms.txt sections: {missing}")
    lines += [
        "## Hinweise",
        "",
        "- Alle Inhalte sind allgemeine Orientierung, keine individuelle technische, medizinische oder Rechtsberatung.",
        "- Zahlen zu Leistungen und Förderung sind mit Abrufdatum belegt (siehe jeweiliger Artikel, Abschnitt Quellen).",
        "- Kontakt: anfragen@zuhausebleiben-kompass.de · Rechtliches: [Impressum](https://zuhausebleiben-kompass.de/impressum.html)",
    ]
    return "\n".join(lines).rstrip() + "\n"


def write_llms_txt(dist_dir: Path, name: str = "llms.txt") -> Path:
    out = dist_dir / name
    out.write_text(build_llms_txt(dist_dir), encoding="utf-8")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate dist/llms.txt from content-ready data")
    ap.add_argument("--out", default=None, help="output file (default: dist/llms.txt)")
    ap.add_argument("--check", action="store_true", help="exit 1 if the file is missing or stale")
    args = ap.parse_args()

    dist = REPO / "dist"
    if args.check:
        target = Path(args.out) if args.out else dist / "llms.txt"
        if not target.exists():
            print(f"STALE: {target} missing", file=sys.stderr)
            return 1
        tmp = target.parent / (target.name + ".check.tmp")
        tmp.write_text(build_llms_txt(dist), encoding="utf-8")
        try:
            if tmp.read_text(encoding="utf-8") != target.read_text(encoding="utf-8"):
                print("STALE: file differs from freshly generated content (re-run the generator)", file=sys.stderr)
                return 1
        finally:
            tmp.unlink()
        print(f"OK: {target} matches current content-ready data")
        return 0

    target = Path(args.out) if args.out else dist / "llms.txt"
    write_llms_txt(target.parent, target.name)
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
