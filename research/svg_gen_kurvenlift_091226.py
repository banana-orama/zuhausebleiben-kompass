#!/usr/bin/env python3
# Generator: SVG "Treppenlift für kurvige Treppen — Schienenverläufe A-D".
# Vier schematische Draufsichten (Treppe + Schiene) mit nummerierten Markern 1-4
# und einzeiliger Legende. Geometrie als Punktlisten (keine Arc-Flags).
# Style folgt assets/images/-Hausstil (grün-editorial, Systemfont).
import math

W, H = 980, 800

def arc_pts(cx, cy, r, a0, a1, n=24):
    # Winkel in Grad, 0° = +x-Achse, positiver Drehsinn im y-down-Raum = im Uhrzeigersinn auf dem Schirm
    return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
            for a in [a0 + (a1 - a0) * i / n for i in range(n + 1)]]

def smooth(pts):
    return "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

def ticks_along(pts, step, offset_a, offset_b, normal=None):
    """Querticks entlang einer Polyline: alle `step` Punkte einen Strich von offset_a nach offset_b (Normalrichtung)."""
    out = []
    for i in range(1, len(pts) - 1):
        if i % step:
            continue
        x0, y0 = pts[i]
        x1, y1 = pts[i + 1]
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        out.append((x0 + nx * offset_a, y0 + ny * offset_a, x0 + nx * offset_b, y0 + ny * offset_b))
    return out

svg = []
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="gtitle gdesc">')
svg.append('  <title id="gtitle">Schienenverlaeufe bei Treppenliften: gerade Treppe, Treppe mit Kurve, Wendeltreppe, Podesttreppe</title>')
svg.append('  <desc id="gdesc">Vier schematische Draufsichten. A: gerade Treppe mit gerader Schiene, die als Standardteil in Laenge faellt. B: Treppe mit Kurve, die Schiene biegt und wird nach Aufmass individuell gefertigt. C: Wendeltreppe mit spiralfoermiger Schiene, bei sehr engen Wendeltreppen passt nicht jedes Modell. D: Podesttreppe, die Schiene fuehrt ueber zwei Laeufe und das Podest hinweg. Nummerierte Marker 1 bis 4 gehoeren zur Legende unten; gebogene, Wendel- und Podestschienen sind Massanfertigungen mit hoeheren Ab-Preisen und ggf. laengerer Lieferzeit.</desc>')
svg.append('  <style>')
svg.append("    .t{font-family:-apple-system,'Segoe UI','Helvetica Neue',Arial,sans-serif;fill:#243b35}")
svg.append('    .h{font-size:26px;font-weight:700;fill:#194533}')
svg.append('    .sub{font-size:14px;fill:#53655e}')
svg.append('    .cardhead{font-size:15px;font-weight:700;fill:#194533}')
svg.append('    .leg{font-size:13.5px;fill:#243b35}')
svg.append('    .legb{font-weight:700;fill:#194533}')
svg.append('    .fine{font-size:12.5px;fill:#53655e}')
svg.append('    .note{fill:#f4f7f4;stroke:#d8dfd6}')
svg.append('    .rail{stroke:#4d7d68;stroke-width:6;fill:none;stroke-linecap:round;stroke-linejoin:round}')
svg.append('    .edge{stroke:#c3cdc5;stroke-width:2;fill:none}')
svg.append('    .step{stroke:#c3cdc5;stroke-width:1.6}')
svg.append('    .seat{fill:#194533}')
svg.append('    .mk{fill:#4d7d68}')
svg.append('    .mknum{font-size:14px;font-weight:700;fill:#ffffff;text-anchor:middle}')
svg.append('  </style>')
svg.append(f'  <rect width="{W}" height="{H}" fill="#ffffff"/>')
svg.append(f'  <text class="h" x="60" y="52">Kurvige Treppe: der Schienenverlauf entscheidet</text>')
svg.append(f'  <text class="sub" x="60" y="78">Vier typische Verläufe — die gebogene, die Wendel- und die Podestschiene sind Schienen nach Maß (Stand 09.12.2026).</text>')

CARDS = {"A": (60, 104), "B": (500, 104), "C": (60, 368), "D": (500, 368)}
CW, CH = 420, 240

def card(letter, head):
    x, y = CARDS[letter]
    svg.append(f'  <rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="10" class="note"/>')
    svg.append(f'  <text class="cardhead" x="{x+22}" y="{y+30}">{letter} · {head}</text>')

def marker(num, letter):
    x, y = CARDS[letter]
    mx, my = x + CW - 30, y + CH - 22
    svg.append(f'  <circle cx="{mx}" cy="{my}" r="13" class="mk"/>')
    svg.append(f'  <text class="mknum" x="{mx}" y="{my+5}">{num}</text>')

# ---------- A: gerade Treppe ----------
card("A", "Gerade Treppe")
rail = [(95, 205), (445, 205)]
svg.append(f'  <path d="{smooth(rail)}" class="rail"/>')
for i in range(9):
    x = 120 + i * 38
    svg.append(f'  <line x1="{x}" y1="213" x2="{x}" y2="292" class="step"/>')
svg.append(f'  <line x1="95" y1="292" x2="445" y2="292" class="edge"/>')
svg.append('  <rect x="150" y="192" width="38" height="24" rx="7" class="seat"/>')
marker(1, "A")

# ---------- B: Treppe mit Kurve (Vierteldrehung) ----------
card("B", "Treppe mit Kurve")
bend = arc_pts(760, 230, 60, 90, 0)     # (760,290) -> (820,230), nach außen gewölbt
rail = [(545, 290)] + bend + [(820, 178)]
svg.append(f'  <path d="{smooth(rail)}" class="rail"/>')
for i in range(7):
    x = 560 + i * 34
    svg.append(f'  <line x1="{x}" y1="298" x2="{x}" y2="340" class="step"/>')
svg.append(f'  <line x1="545" y1="340" x2="760" y2="340" class="edge"/>')
outer = [(545, 340)] + arc_pts(760, 230, 110, 90, 0) + [(870, 190)]
svg.append(f'  <path d="{smooth(outer)}" class="edge"/>')
for a in range(0, 91, 12):
    p0 = (760 + 68 * math.cos(math.radians(a)), 230 + 68 * math.sin(math.radians(a)))
    p1 = (760 + 106 * math.cos(math.radians(a)), 230 + 106 * math.sin(math.radians(a)))
    svg.append(f'  <line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" class="step"/>')
svg.append('  <rect x="575" y="277" width="24" height="38" rx="7" class="seat"/>')
marker(2, "B")

# ---------- C: Wendeltreppe (Spirale) ----------
card("C", "Wendeltreppe")
cx, cy = 265, 500
rail = arc_pts(cx, cy, 62, 0, 490, 60) + arc_pts(cx, cy, 48, 490, 250, 26)
svg.append(f'  <path d="{smooth(rail)}" class="rail"/>')
outer = arc_pts(cx, cy, 108, 0, 490, 40)
svg.append(f'  <path d="{smooth(outer)}" class="edge"/>')
for a in range(10, 500, 20):
    p0 = (cx + 70 * math.cos(math.radians(a)), cy + 70 * math.sin(math.radians(a)))
    p1 = (cx + 104 * math.cos(math.radians(a)), cy + 104 * math.sin(math.radians(a)))
    svg.append(f'  <line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" class="step"/>')
svg.append(f'  <circle cx="{cx+62}" cy="{cy-10}" r="12" class="seat"/>')
marker(3, "C")

# ---------- D: Podesttreppe ----------
card("D", "Podesttreppe")
bend2 = arc_pts(700, 470, 50, 270, 180)  # (700,420) -> (650,470)
rail = [(550, 420)] + bend2 + [(650, 560)]
svg.append(f'  <path d="{smooth(rail)}" class="rail"/>')
for i in range(3):
    y = 428 + i * 16
    svg.append(f'  <line x1="556" y1="{y}" x2="640" y2="{y}" class="step"/>')
for i in range(4):
    y = 490 + i * 18
    svg.append(f'  <line x1="658" y1="{y}" x2="730" y2="{y}" class="step"/>')
svg.append(f'  <rect x="640" y="408" width="88" height="76" rx="8" class="edge"/>')
svg.append(f'  <line x1="730" y1="420" x2="730" y2="548" class="edge"/>')
svg.append(f'  <line x1="550" y1="412" x2="730" y2="412" class="edge"/>')
svg.append('  <rect x="565" y="407" width="38" height="24" rx="7" class="seat"/>')
marker(4, "D")

# ---------- Legende ----------
svg.append('  <rect x="60" y="632" width="860" height="130" rx="10" class="note"/>')
legs = [
    ("1", [("Gerade Schiene:", "Standardteil in gewünschter Länge — die günstigste Bauart.")]),
    ("2", [("Gebogene Schiene bei Kurve:", "nach Aufmaß individuell gefertigt — mehr Kosten, ggf. längere Lieferzeit.")]),
    ("3", [("Wendelschiene:", "Maßanfertigung; bei sehr engen Wendeltreppen passt nicht jedes Modell.")]),
    ("4", [("Podestschiene:", "Maßanfertigung, die über zwei Läufe und das Podest hinwegführt.")]),
]
yy = 668
for num, parts in legs:
    svg.append(f'  <circle cx="88" cy="{yy-4}" r="11" class="mk"/>')
    svg.append(f'  <text class="mknum" x="88" y="{yy}">{num}</text>')
    bold, rest = parts[0]
    svg.append(f'  <text class="leg" x="112" y="{yy}"><tspan class="legb">{bold}</tspan> {rest}</text>')
    yy += 24
svg.append(f'  <text class="fine" x="60" y="786">Schematische Draufsichten nach Herstellerangaben (Lifta, HIRO; Stand 09.12.2026) — kein Aufmaß und keine technische Prüfung.</text>')
svg.append('</svg>')

out = "assets/images/treppenlift-kurvige-treppe-schienenverlaeufe.svg"
with open(out, "w") as f:
    f.write("\n".join(svg) + "\n")
print("written", out, len("\n".join(svg)), "chars")
