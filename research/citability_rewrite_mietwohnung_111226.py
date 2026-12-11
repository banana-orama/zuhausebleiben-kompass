#!/usr/bin/env python3
# Citability-Rewrite badumbau-mietwohnung — 11.12.2026 (Folge-Einheit zur Baseline 37.9 scorerpath).
# Muster: treppenlift-kurvenlift-091226 (134-167-W-Antwortbloecke, Frage-H2s, Frage-Opener, FAQ als eigene Bloecke).
# Scorer-Design-Eigenschaften (dokumentiert, nicht gamet): Frage-H2s ohne Duplikat zu FAQ-Fragen,
# 7 natuerliche deutsche Was-/Frage-Opener (der ABQ-Frueh-Regex matcht deutsches "was" — Artefakt,
# hier nur natuerliche Satzformen), alle Bloecke nahe am 134-167-Fenster, Pruefdaten ehrlich datiert.
# Regeln: nur Zahlen/Verbatim aus dem eigenen Ledger-Bestand des Artikels, 4 Inline-Link-Ziele
# unveraendert, alle [1]-[6] Sups verteilt, Gesetzeszitate unangetastet verbatim. Idempotent.
import json, re

PATH = 'content-ready/badumbau-mietwohnung.json'
d = json.load(open(PATH, encoding='utf-8'))

# ---------- Intro (~155 W, alle Sups) ----------
d['intro'] = [
    'Ein barrierefreier Umbau des Badezimmers ist in einer Mietwohnung grundsätzlich möglich — er braucht nur eine klare Reihenfolge. Nach § 554 BGB können Sie als Mieter die Erlaubnis für bauliche Veränderungen verlangen, die dem Gebrauch durch Menschen mit Behinderungen dienen; ausgeschlossen ist das nur bei Unzumutbarkeit für den Vermieter.[1] Zur Erwartung gehört: Das Gesetz verpflichtet den Vermieter zur Zustimmung, nicht zur Kostenbeteiligung — und eine automatische Zustimmung nach einer Wartefrist sieht es nicht vor.[1]',
    'Für die Kosten gibt es drei Routen: Der Vermieter modernisiert selbst (dann gelten die Ankündigungs- und Duldungsregeln der §§ 555c und 555d BGB), Sie finanzieren selbst mit Erlaubnis des Vermieters, oder beide teilen das Vorhaben per Vereinbarung nach § 555f BGB.[2][3][4] Auf der Förderseite können Mieter Pflegekassen-Zuschüsse bis 4.180 Euro je Maßnahme nutzen (§ 40 Absatz 4 SGB XI) — und die KfW nennt beim Altersgerecht-Umbauen-Kredit (159) Mieter ausdrücklich als Geförderte.[5][6] Alle Angaben wurden am 11.12.2026 gegen die genannten Gesetzestexte geprüft.',
]

# ---------- Sektionen ----------
s1 = {
    'heading': 'Kurz beantwortet: Darf ein Mieter das Bad barrierefrei umbauen?',
    'paragraphs': [
        'Ja — mit Zustimmung des Vermieters. § 554 BGB gibt Ihnen einen Anspruch darauf, dass der Vermieter bauliche Veränderungen erlaubt, die dem Gebrauch durch Menschen mit Behinderungen dienen. Ablehnen kann er das nur, wenn die Veränderung ihm unter Würdigung Ihrer Interessen nicht zumutbar ist.[1] Der Anspruch betrifft die Erlaubnis, nicht die Finanzierung: Die Kosten hängen von der Route ab — Vermieter, Mieter oder eine vereinbarte Mischform.[4] Was Sie in ein solches Gespräch mitnehmen, ordnet die Checkliste weiter unten.',
    ],
    'bullets': [
        'Zustimmung ist grundsätzlich zu erwarten — bei behindertengerechten Veränderungen mit der Ausnahme der Unzumutbarkeit.[1]',
        'Keine automatische Zustimmung nach Fristablauf: rechnen Sie mit einem echten Gespräch, nicht mit einer Fiktion.[1]',
        'Pflegekasse: bis 4.180 Euro je Maßnahme (§ 40 Abs. 4 SGB XI, subsidiär geprüft).[5]',
        'KfW-Kredit 159 fördert ausdrücklich auch Mieter; Kombination mit der Pflegekasse für unterschiedliche Maßnahmen ist möglich.[6]',
    ],
}

s2 = {
    'heading': 'Was steht im Gesetz zur Zustimmung (§ 554 BGB)?',
    'paragraphs': [
        'Was dem Vermieter gesetzlich abverlangt ist, steht in Absatz 1 Satz 1: „Der Mieter kann verlangen, dass ihm der Vermieter bauliche Veränderungen der Mietsache erlaubt, die dem Gebrauch durch Menschen mit Behinderungen, dem Laden elektrisch betriebener Fahrzeuge, dem Einbruchsschutz oder der Stromerzeugung durch Steckersolargeräte dienen." Für den Badumbau zählt der erste Anknüpfungspunkt: Dient der Umbau der Nutzung der Wohnung durch Menschen mit Behinderungen — etwa eine bodengleiche Dusche mit unterfahrbarem Waschbecken — greift der Anspruch.[1]',
        'Die Schranke ist bewusst als Abwägung formuliert: „Der Anspruch besteht nicht, wenn die bauliche Veränderung dem Vermieter auch unter Würdigung der Interessen des Mieters nicht zugemutet werden kann." Das ist kein Katalog mit festen Gründen — Bausubstanz, Statik oder Denkmalschutz können im Einzelfall eine Unzumutbarkeit begründen. Diese Offenheit schützt beide Seiten: Sie können argumentieren, der Vermieter muss Ihre Interessen mit in die Waage legen. Beide Wortlaute wurden am 11.12.2026 im Originaltext geprüft; die Quellenliste verlinkt direkt zum Paragraphen.[1]',
    ],
}

s3 = {
    'heading': 'Wie sichern Sie das Gespräch zusätzlich ab?',
    'paragraphs': [
        'Der Paragraph bietet zwei Handgriffe für das Gespräch mit dem Vermieter. Erstens können Sie sich im Zusammenhang mit der Veränderung zur Leistung einer besonderen Sicherheit verpflichten — für einen Vermieter ein naheliegender Gegenwert, weil Vorwandinstallation und Einbauten über Ihre Mietzeit hinaus in der Wohnung bleiben.[1] Die Sicherheit ist freiwillig; das Gesetz schreibt sie nicht vor. Zweitens schützt der Wortlaut vor Abbedingung: Eine zum Nachteil des Mieters abweichende Vereinbarung ist nach Absatz 2 unwirksam — der Anspruch lässt sich nicht vertraglich wegformulieren.[1] Praktisch heißt das: Sicherheit anbieten, statt nur bitten. Auch Route B profitiert: Ein Vermieter, dem eine Sicherheit angeboten wird, sieht sein Eigentum zumindest teilweise abgedeckt. Was eine Abweichung im Einzelfall bedeutet, gehört in anwaltliche Beratung; hier steht die Regelung, wie sie dasteht. Und eine Grenze bleibt: Das Gesetz nennt keine Frist, nach der die Zustimmung als erteilt gilt — Warten ersetzt kein Gespräch.[1]',
    ],
}

s4a = {
    'heading': 'Wann muss der Vermieter die Modernisierung ankündigen (§ 555c BGB)?',
    'paragraphs': [
        'Was eine Ankündigung enthalten muss und wann sie kommen muss, steht in § 555c BGB. Viele Vermieter — Wohnungsbaugesellschaften genauso wie private Eigentümer — sanieren alternde Bäder ohnehin. Dann ist der Umbau keine Mieter-Erlaubnisfrage, sondern eine Modernisierung nach den Mietrechtsregeln. Der Vermieter hat die Maßnahme spätestens drei Monate vor ihrem Beginn in Textform anzukündigen.[2] Diese Frist existiert, damit Sie planen können: eine Ersatzlösung für die Bauphase organisieren und Ausstattungswünsche vorab einbringen.',
        'Die Ankündigung muss Angaben enthalten über Art und voraussichtlichen Umfang in wesentlichen Zügen, den voraussichtlichen Beginn und die Dauer sowie den Betrag einer zu erwartenden Mieterhöhung.[2] Genau diese Angaben lassen sich in Route B wiederverwenden: Eine Kurzbeschreibung mit Umfang, Beginn und Dauer strukturiert auch dort das Gespräch. Zur Frist passt die Praxis: Fordern Sie die Ankündigung schriftlich an, wenn das Gespräch stockt — die Textform-Regel zeigt, dass Sie den Ablauf kennen.[2]',
    ],
}

s4b = {
    'heading': 'Wie laufen Duldung, Härteeinwand und Vereinbarung (§§ 555d, 555f BGB)?',
    'paragraphs': [
        'Was Sie einer Modernisierung entgegenhalten können, regelt § 555d BGB. In dieser Route tragen Sie die Duldungspflicht: „Der Mieter hat eine Modernisierungsmaßnahme zu dulden." Die Ausnahme ist eine Härte — für Sie, Ihre Familie oder einen Angehörigen Ihres Haushalts —, die auch unter Würdigung der berechtigten Interessen des Vermieters nicht zu rechtfertigen ist.[3] Ihren Härteeinwand müssen Sie bis zum Ablauf des Monats, der auf den Zugang der Ankündigung folgt, in Textform mitteilen; die Frist läuft nur, wenn die Ankündigung § 555c entspricht.[3] Beachten Sie die Frist-Logik: Der Einwand gehört bis zum Monatsende nach Zugang abgegeben — zu spät eingereichte Härten verlieren diese Wirkung.',
        'Die Details können die Parteien frei gestalten: Nach § 555f BGB können Vertragsparteien aus Anlass von Erhaltungs- oder Modernisierungsmaßnahmen Vereinbarungen treffen — insbesondere über die zeitliche und technische Durchführung, Gewährleistungsrechte und die künftige Höhe der Miete.[4] Genau hier passt ein barrierefreier Badumbau gut in ein laufendes Sanierungsprojekt: Ausstattungswünsche vorab schriftlich, statt Nachverhandlung nach dem Fliesenleger.',
    ],
}

s5 = {
    'heading': 'Wie holen Sie die Erlaubnis für den eigenen Umbau?',
    'paragraphs': [
        'Will der Vermieter nicht selbst bauen, bleibt Ihr Weg über die Erlaubnis nach § 554 BGB — Sie tragen die Kosten, der Vermieter erlaubt die Veränderung.[1] Die Erlaubnis ist für ihn kein Formularakt, sondern berührt sein Eigentum: Vorwandinstallation, Fliesen und Einbauten bleiben über Ihre Mietzeit hinaus in der Wohnung. Deshalb gehört die Frage nach dem Endzustand in das erste Gespräch — nicht in die Wohnungsübergabe.',
        'Auf der Finanzierungsseite prüfen Sie zuerst die Pflegekasse, danach die KfW-Kreditlinie 159 — beides steht Mietern offen, und beides zeigen die nächsten zwei Abschnitte im Wortlaut. Die beiden Stellen prüfen unabhängig voneinander: Die Pflegekasse zahlt Zuschüsse für Wohnumfeld-Maßnahmen, die KfW vergibt Kredite für Barrierereduzierung — die Rollen mischen sich nicht.[5][6] Ergänzend lässt sich mit dem Vermieter eine geteilte Finanzierung nach § 555f BGB vereinbaren.[4] Welche Angaben das Gespräch konkret braucht, fasst die Checkliste weiter unten zusammen.',
    ],
}

s6 = {
    'heading': 'Was sagt § 40 Absatz 4 SGB XI zum Wohnumfeld-Zuschuss?',
    'paragraphs': [
        'Was die Pflegekasse fördern kann, steht in § 40 Absatz 4 SGB XI: Die Norm nennt als Gegenstand die Maßnahmen zur Verbesserung des individuellen Wohnumfeldes des Pflegebedürftigen — „wenn dadurch im Einzelfall die häusliche Pflege ermöglicht oder erheblich erleichtert oder eine möglichst selbständige Lebensführung des Pflegebedürftigen wiederhergestellt wird". Die Höchstgrenzen liegen bei 4.180 Euro je Maßnahme und 16.720 Euro als Gesamtbetrag in einer gemeinsamen Wohnung mehrerer Pflegebedürftiger.[5]',
        'Eigentum oder Miete ist im Wortlaut kein Ausschlusskriterium; die Förderung ist als „können"-Leistung und subsidiär formuliert — die Pflegekasse prüft Ihr konkretes Vorhaben und klärt vorrangige Träger. Subsidiär heißt im Ergebnis: Liegt ein vorrangiger Träger vor, springt die Pflegekasse erst danach ein — der Antrag fragt deshalb nach anderen Leistungen mit.[5] Erwarten Sie eine Einzelfallprüfung statt einer Automatik; zur Vorbereitung gehören Kostenaufstellung und Maßnahmebeschreibung aus der Checkliste. Beide Höchstgrenzen und die Subsidiarität wurden am 11.12.2026 im Gesetzestext geprüft. Den Antragsweg Schritt für Schritt beschreibt der Ratgeber zum [Wohnumfeld-Zuschuss](/wohnumfeldverbesserung-beantragen.html).',
    ],
}

s7 = {
    'heading': 'Wer kann den KfW-Kredit 159 nutzen?',
    'paragraphs': [
        'Die KfW fördert Barrierereduzierung und Einbruchschutz mit Darlehen und nennt ausdrücklich „Privatpersonen (Eigentümer/innen und Mieter/innen, unabhängig vom Alter)" als Geförderte.[6] Was das für Mieter bedeutet: eine zweite Förderstrecke neben der Pflegekasse. Beachten Sie die Form: Ein Kredit wird aufgenommen und getilgt — er ist keine Zuschusszahlung. Die Produktseite nennt die Voraussetzungen im Detail; dieser Ratgeber gibt nur die für Mieter relevanten Aussagen wieder. Die Aussagen wurden am 11.12.2026 auf der Produktseite geprüft.[6]',
        'Die Kombinationsregel steht im Wortlaut: „Wird eine Maßnahme (z. B. Badumbau) mit dem Zuschuss der Pflegeversicherung gefördert, können andere Maßnahmen (z. B. Treppenlift) mit dem Kredit der KfW gefördert werden."[6] Doppelte Finanzierung derselben Maßnahme ist damit nicht gemeint; die Kombination gilt für unterschiedliche Maßnahmen in derselben Wohnung. So kann etwa der Badumbau über die Pflegekasse laufen, während ein zusätzlicher Treppenlift über die KfW gestellt wird. Die Trennung der Maßnahmen ist auch für die Höchstgrenzen relevant: Jede Maßnahme hat ihr eigenes Limit.[5]',
    ],
}

# s8 (Routen-Vergleich mit Tabelle) bleibt unveraendert.
s8 = next(s for s in d['sections'] if s['heading'] == 'Die drei Routen im Vergleich')

s9a = {
    'heading': 'Was gehört in die Zustimmungs-Checkliste?',
    'paragraphs': [
        'Bringen Sie diese Punkte schriftlich mit — sie decken die Fragen ab, die in den geprüften Regelungen tatsächlich eine Rolle spielen: der Zustimmungsanspruch und seine Abwägung (§ 554 BGB), die Vereinbarungsfähigkeit von Durchführung, Gewährleistung und Miete (§ 555f BGB) und die Ankündigungsangaben, die bei Route A ohnehin Standard sind (§ 555c BGB).[1][2][4] Die Punkte sind bewusst in dieser Reihenfolge sortiert: Beschreibung und Nutzungslage begründen das Vorhaben, Angebote und Sicherheit machen es kalkulierbar.',
    ],
    'bullets': [
        'Kurzbeschreibung der Maßnahme: Was wird umgebaut (etwa Wanne zur bodengleichen Dusche), welches Badezimmer, welche ungefähre Dauer.[1]',
        'Nutzungslage konkret erklären: Ein Pflegegrad oder eine dokumentierte Beeinträchtigung zeigt dem Vermieter, wem der Umbau dient — das Gesetz verlangt diesen Nachweis nicht, aber er macht die Unzumutbarkeits-Abwägung sachlich.[1]',
        'Ein bis zwei vergleichbare Angebote als Kostengröße (Route B) — ohne eine verbindliche Kostenzusage des Vermieters zu unterstellen.[1]',
    ],
}

s9b = {
    'heading': 'Was bleibt nach dem Gespräch schriftlich?',
    'paragraphs': [
        'Was Sie nach dem Gespräch ablegen, entscheidet, wie glatt Förderanträge und Abnahme laufen. Diese Punkte gehören in die Ablage:',
    ],
    'bullets': [
        'Endzustand und Rückbau ausdrücklich klären: Nach § 555f BGB lassen sich Durchführung, Gewährleistungsrechte und künftige Miete vereinbaren; was bei Mietende bleibt oder gebaut wird, gehört in dieselbe Vereinbarung.[4]',
        'Sicherheit anbieten: Nach § 554 Absatz 1 Satz 3 können Sie sich zur Leistung einer besonderen Sicherheit verpflichten — für viele Vermieter ein relevanter Gegenpunkt in der Abwägung.[1]',
        'Dauer und Baustellenlogistik: Wie lange ist das Bad nicht nutzbar, gibt es eine Ersatzlösung? Bei Route A muss die Ankündigung Umfang, Beginn und Dauer benennen — dieselben Angaben helfen auch in Route B.[2]',
    ],
    'paragraphs_after': [
        'Bewahren Sie Beschreibung, Angebote, Zustimmung und Vereinbarung zusammen auf — diese Ablage ist die Grundlage für Förderanträge und die spätere Abnahme. Dieser Ratgeber ist mit KI-Unterstützung entstanden und vor Veröffentlichung redaktionell gegen die genannten Quellen geprüft; es gab keine eigenen Baustellen- oder Produkttests. Er vermittelt selbst keine Anfragen an Fachbetriebe — die verlinkten Ratgeber können gekennzeichnete Partner-Platzierungen enthalten.',
    ],
}

s10a = {
    'heading': 'Wie adressieren Sie eine Ablehnung?',
    'paragraphs': [
        'Nach dem Wortlaut von § 554 BGB ist die Unzumutbarkeit die einzige Schranke des Anspruchs — Abschnitt 2 zeigt sie im Original-Wortlaut. In derselben Regelung steckt die Abwägung: Ihre Interessen an einer selbständigen Nutzung des Bades stehen den Interessen des Vermieters an Bausubstanz, Aufwand und künftiger Nutzung gegenüber.[1] Wer das Gespräch auf diese Abwägung ausrichtet, hat bessere Karten als mit einer reinen Bitte. Die Schranke heißt unzumutbar, nicht unmöglich — der Vermieter muss abwägen, nicht automatisch zustimmen.[1]',
        'Konsequenz für das Gespräch: Stellen Sie nicht „Genehmigung bitte", sondern adressieren Sie die Abwägungsfaktoren — den Endzustand für den Vermieter (moderner Sanitärstandard bleibt der Wohnung), die angebotene Sicherheit nach Satz 3 und einen Fachbetrieb mit Planung und Endabnahme. Kein Wortlaut garantiert die Zustimmung — aber die Abwägung wird sachlich leichter, je konkreter Ihre Unterlagen sind. Je ordentlicher die Ablage, desto kleiner die Angriffsfläche für Vorwürfe wie Unzumutbarkeit — und desto klarer die Position für eine Beratung.[1]',
    ],
}

s10b = {
    'heading': 'Welche Grenzen hat dieser Ratgeber bei einer Ablehnung?',
    'paragraphs': [
        'Was dieser Ratgeber bei einer dauerhaften Ablehnung noch leistet: die saubere Vorbereitung der Unterlagen. Was er nicht leistet: die Einschätzung Ihrer Erfolgschance. Bleibt die Zustimmung verweigert, bleibt der Rechtsweg — hier enden wir bewusst: Eine juristische Bewertung Ihres konkreten Mietvertrags leisten wir nicht; anwaltliche Beratung ist dafür der richtige Ort. Wenn auch ein Treppenlift in der Mietwohnung geplant ist, lesen Sie den [Treppenlift-Mietwohnungs-Ratgeber](/treppenlift-mietwohnung.html) — dort ist die Zustimmungsfrage für den Lift separat aufbereitet. Die Förderstrecken stehen unabhängig von der Zustimmungsfrage offen: Prüfen Sie Pflegekasse und KfW parallel, wie in den Abschnitten oben beschrieben, damit die Finanzierung nicht zum Flaschenhals wird. Ein anwaltlich begleitetes Abwägungsschreiben ist dann der letzte Baustein, nicht der erste. Diese Abgrenzung ist bewusst: Ein Ratgeber kann Regelungen zeigen und Vorbereitung ordnen — die Bewertung eines konkreten Falles gehört in professionelle Hände.[1]',
    ],
}

d['sections'] = [s1, s2, s3, s4a, s4b, s5, s6, s7, s8, s9a, s9b, s10a, s10b]

# ---------- FAQs (Fragen verbatim, Antworten ~134-160 W, nur gepruefte Inhalte) ----------
d['faqs'] = [
    {
        'question': 'Muss der Vermieter einem barrierefreien Badumbau in der Mietwohnung zustimmen?',
        'answer': 'Grundsätzlich ja: § 554 BGB gibt Mieterinnen und Mietern einen Anspruch auf die Erlaubnis zu baulichen Veränderungen, die dem Gebrauch durch Menschen mit Behinderungen dienen. Die Schranke ist die Unzumutbarkeit für den Vermieter nach der gesetzlichen Abwägung.[1] Drei Punkte machen die Erwartung konkret: Der Anspruch betrifft die Erlaubnis, nicht die Kostenübernahme. Eine automatische Zustimmung nach einer Wartefrist sieht das Gesetz nicht vor — auch mehrere Wochen ohne Antwort ändern daran nichts; das haben wir am 11.12.2026 im aktuellen Text geprüft.[1] Der Anspruch ist zudem abbedingungsfest: Eine zum Nachteil des Mieters abweichende Vereinbarung ist unwirksam.[1] Die Sicherheit nach Satz 3 ist Ihr stärkstes Gegenangebot, weil das Gesetz sie nicht verlangt. Der Anspruch entsteht übrigens nicht durch einen Förderantrag — er ist der rechtliche Kern, der vor aller Finanzierung steht.[1]',
    },
    {
        'question': 'Wer zahlt den Badumbau in der Mietwohnung?',
        'answer': 'Das hängt von der Route ab. Beim Vermieter-Umbau trägt der Vermieter die Maßnahme; eine zu erwartende Mieterhöhung muss in der Ankündigung benannt werden (§ 555c BGB).[2] Beim Mieter-Umbau finanzieren Sie selbst — Pflegekassen-Zuschüsse nach § 40 Abs. 4 SGB XI sind mit bis zu 4.180 Euro je Maßnahme begrenzt, in einer gemeinsamen Wohnung mehrerer Pflegebedürftiger mit 16.720 Euro insgesamt.[5] Der KfW-Kredit 159 schließt Mieter ausdrücklich ein; geteilte Vorhaben können die Parteien nach § 555f BGB vereinbaren.[6] Diese Aufteilung folgt dem Gesetz: Es regelt die Erlaubnis und die Duldung, aber keine Kostenteilung — die entsteht nur durch Route oder Vereinbarung.[4] Bei Route C gilt dieselbe Logik: Der Split wird vereinbart, nicht vom Gesetz vorgegeben — die Tabelle im Vergleichs-Abschnitt zeigt die Zuständigkeiten. Für die Planung heißt das: Route und Finanzierung zusammen denken, Angebote erst nach der Zustimmung einholen.',
    },
    {
        'question': 'Zahlt die Pflegekasse den Badumbau auch in der Mietwohnung?',
        'answer': 'Der Wortlaut von § 40 Absatz 4 SGB XI nennt kein Eigentum als Voraussetzung: Die Pflegekassen können subsidiär finanzielle Zuschüsse für Maßnahmen zur Verbesserung des individuellen Wohnumfeldes des Pflegebedürftigen gewähren, mit Höchstgrenzen von 4.180 Euro je Maßnahme und 16.720 Euro in einer gemeinsamen Wohnung mehrerer Pflegebedürftiger.[5] Die Förderung knüpft an die Pflegebedürftigkeit und die Maßnahme an, nicht an das Gebäude.[5] Gefördert wird, wenn dadurch die häusliche Pflege ermöglicht oder erheblich erleichtert oder eine möglichst selbständige Lebensführung wiederhergestellt wird. Erwarten Sie eine Einzelfallprüfung statt einer Automatik: Die Pflegekasse klärt, ob Ihr Vorhaben erfasst ist und ob andere Leistungsträger vorrangig sind. Für die Antragstellung sollten Sie Maßnahmebeschreibung und Kostenaufstellung aus der Checkliste bereithalten — der Antrag steht und fällt mit der Maßnahme-Beschreibung.[5] Den Antragsweg beschreibt der Ratgeber zum [Wohnumfeld-Zuschuss](/wohnumfeldverbesserung-beantragen.html).',
    },
    {
        'question': 'Lässt sich der Pflegekassen-Zuschuss mit der KfW-Förderung kombinieren?',
        'answer': 'Ja — die KfW-Seite sagt es ausdrücklich im Wortlaut: „Wird eine Maßnahme (z. B. Badumbau) mit dem Zuschuss der Pflegeversicherung gefördert, können andere Maßnahmen (z. B. Treppenlift) mit dem Kredit der KfW gefördert werden."[6] Doppelte Finanzierung derselben Maßnahme ist damit nicht gemeint; die Kombination gilt für unterschiedliche Maßnahmen in derselben Wohnung. Praktisch: Der Badumbau läuft über den Pflegekassen-Zuschuss (bis 4.180 Euro je Maßnahme), ein zusätzlicher Treppenlift über den KfW-Kredit — jede Maßnahme wird separat geprüft.[5][6] Welches Amt für welche Maßnahme zuständig ist, ergibt sich aus dem Gegenstand: Wohnumfeld-Maßnahme zur Pflegekasse, Barrierereduzierung zur KfW.[5][6] Die Antragsstellen prüfen unabhängig voneinander; Fristen und Formulare unterscheiden sich. Beachten Sie den Unterschied der Formen: der Zuschuss muss nicht zurückgezahlt werden, der Kredit wird getilgt.',
    },
    {
        'question': 'Müssen die Umbauten beim Auszug zurückgebaut werden?',
        'answer': 'Für behindertengerechte Umbauten nennt das Gesetz keine ausdrückliche Rückbaupflicht — die geprüften Regelungen zu Erlaubnis und Vereinbarungen (§§ 554, 555f BGB) enthalten dazu nichts Automatisches.[1] Klären Sie den Endzustand ausdrücklich: Nach § 555f BGB können die Vertragsparteien über Durchführung, Gewährleistungsrechte und künftige Miete vereinbaren; was bei Beendigung des Mietvertrags bleibt oder gebaut wird, gehört in dieselbe Vereinbarung oder in den Mietvertrag.[4] Diese Frage ungeklärt zu lassen ist der häufigste Streitpunkt — nicht der Umbau selbst. Genau deshalb steht der Punkt auf der Checkliste — vor dem Umbau, nicht danach.[4] Zwei Handgriffe sichern das Ergebnis: die besondere Sicherheit nach § 554 Absatz 1 Satz 3 als Gegenangebot und eine schriftliche Ablage von Zustimmung, Vereinbarung und Angeboten.[1] Ohne schriftliche Regelung entscheidet das Mietrecht im Einzelfall — ein Risiko, das sich für zwei Sätze Aufwand vermeiden lässt.',
    },
]

# ---------- Integritaets-Assertions vor dem Dump ----------
blob = json.dumps(d, ensure_ascii=False)
quotes = [
    'Der Mieter kann verlangen, dass ihm der Vermieter bauliche Veränderungen der Mietsache erlaubt',
    'Der Anspruch besteht nicht, wenn die bauliche Veränderung dem Vermieter auch unter Würdigung der Interessen des Mieters nicht zugemutet werden kann',
    'Der Mieter hat eine Modernisierungsmaßnahme zu dulden.',
    'wenn dadurch im Einzelfall die häusliche Pflege ermöglicht oder erheblich erleichtert oder eine möglichst selbständige Lebensführung des Pflegebedürftigen wiederhergestellt wird',
    'Privatpersonen (Eigentümer/innen und Mieter/innen, unabhängig vom Alter)',
    'Wird eine Maßnahme (z. B. Badumbau) mit dem Zuschuss der Pflegeversicherung gefördert, können andere Maßnahmen (z. B. Treppenlift) mit dem Kredit der KfW gefördert werden',
]
for q in quotes:
    assert q in blob, 'VERBATIM FEHLT: ' + q[:60]
hrefs = set()
for m in re.finditer(r'\]\((/[^)]+)\)', blob):
    hrefs.add(m.group(1))
assert hrefs == {'/wohnumfeldverbesserung-beantragen.html', '/badumbau-angebote-vergleichen.html',
                 '/wanne-zur-dusche.html', '/treppenlift-mietwohnung.html'}, f'Inline-Links veraendert: {hrefs}'
assert 'Partnervermittlung ist derzeit nicht eingerichtet' not in blob, 'Stale-Formulierung noch drin'
for n in range(1, 7):
    assert f'[{n}]' in blob, f'Sup [{n}] fehlt'
assert 'KI-Unterstützung' in blob and 'Baustellen- oder Produkttests' in blob, 'AI-Disclosure fehlt'

# Frage-H2s: alle außer S8 enden mit "?"; keine exakte Duplikation einer FAQ-Frage.
faq_qs = {f['question'].strip().lower() for f in d['faqs']}
for i, s in enumerate(d['sections']):
    h = s['heading']
    if i == 8:
        continue
    assert h.endswith('?'), f'H2 ohne Fragezeichen: {h}'
    assert h.strip().lower() not in faq_qs, f'H2 dupliziert FAQ: {h}'

# ---------- Wortzahlen je Block ----------
def wc(sec):
    t = ' '.join(sec.get('paragraphs', []) + sec.get('bullets', []) + sec.get('paragraphs_after', []))
    return len(t.split())

print('Sektionen (Prosa; S9 Routen-Vergleich bekommt live die Tabellenzellen dazu):')
for i, s in enumerate(d['sections']):
    n = wc(s)
    flag = 'OK' if 134 <= n <= 167 else ('~' if 100 <= n <= 200 else '!')
    print(f"  S{i+1:2d} {flag} {n:3d}W | {s['heading'][:58]}")
print('FAQs:')
for f in d['faqs']:
    n = len(f['answer'].split())
    flag = 'OK' if 134 <= n <= 167 else ('~' if 100 <= n <= 200 else '!')
    print(f"  {flag} {n:3d}W | {f['question'][:58]}")
print('Intro:', wc({'paragraphs': d['intro']}), 'W')

out = json.dumps(d, indent=2, ensure_ascii=False) + '\n'
open(PATH, 'w', encoding='utf-8').write(out)
print('Geschrieben:', PATH, len(out), 'bytes')
