#!/usr/bin/env python3
"""Mobile-Check Rollator-Versicherung 30.11.2026: 390px Overflow = 0, Tabelle im
Scroll-Container, CTA-/FAQ-/Quellen-/Related-Zähler, Screenshots (LAUNCH-dist)."""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "dist/rollator-versicherung-haftpflicht.html"
OUT = ROOT / "research/evidence/rollator-versicherung-301126"
OUT.mkdir(parents=True, exist_ok=True)

fails = []
m = None
with sync_playwright() as p:
    b = p.chromium.launch()
    # Neuer Artikel: Asset existiert auf der Live-Domain noch nicht -> Produktions-Asset-URLs
    # auf die lokale LAUNCH-dist mappen (Build-Artefakt unter Test, nie Produktion).
    ctx = b.new_context(viewport={"width": 390, "height": 844})
    ctx.route(
        "https://zuhausebleiben-kompass.de/assets/**",
        lambda route: route.fulfill(
            path=str(ROOT / route.request.url.split("zuhausebleiben-kompass.de/")[1]),
        ),
    )
    page = ctx.new_page()
    page.goto(PAGE.as_uri())
    page.wait_for_load_state("load")
    page.wait_for_timeout(400)
    m = page.evaluate("""() => {
      const d = document.documentElement;
      const overflow = Math.max(d.scrollWidth, document.body.scrollWidth) - d.clientWidth;
      const tables = [...document.querySelectorAll('.table-scroll')];
      const ctas = [...document.querySelectorAll('.reader-actions a')].map(a => [a.getAttribute('data-cta-id'), a.getAttribute('href')]);
      const faqs = [...document.querySelectorAll('details')].length;
      const sources = [...document.querySelectorAll('.sources li')].length;
      const related = [...document.querySelectorAll('.related li a')].map(a => a.getAttribute('href'));
      const sumVisible = [...document.querySelectorAll('details summary')].every(s => s.getBoundingClientRect().width > 0);
      const img = document.querySelector('.editorial-figure img');
      return {overflow, tables: tables.length, tableW: tables.map(t => t.getBoundingClientRect().width),
              ctas, faqs, sources, related, sumVisible,
              imgH: img ? img.getBoundingClientRect().height : 0,
              h1: document.querySelector('h1')?.textContent};
    }""")
    page.screenshot(path=str(OUT / "mobile-390-artikel.png"), full_page=False)

print("overflow:", m["overflow"], "| tables:", m["tables"], m["tableW"], "| faqs:", m["faqs"], "| sources:", m["sources"])
print("ctas:", m["ctas"])
print("related:", m["related"])
print("imgH:", round(m["imgH"]), "| h1:", m["h1"])

if m["overflow"] != 0:
    fails.append(("overflow-390", m["overflow"]))
if m["tables"] < 1:
    fails.append(("table-missing", m["tables"]))
for w in m["tableW"]:
    if w > 391:
        fails.append(("table-width-390", w))
if m["faqs"] != 6:
    fails.append(("faq-count", m["faqs"]))
if m["sources"] != 16:
    fails.append(("source-count", m["sources"]))
if len(m["related"]) != 3:
    fails.append(("related-count", m["related"]))
if not m["sumVisible"]:
    fails.append(("faq-summary-unsichtbar", True))
if not (100 < m["imgH"] < 500):
    fails.append(("img-hoehe-390", m["imgH"]))
expected_ctas = [
    ("checklist_top", "#abschnitt-8"),
    ("compare_top", "/rollator-auswahl-passform-kosten.html"),
]
for cid, href in expected_ctas:
    if not any(c[0] == cid and c[1].endswith(href) for c in m["ctas"]):
        fails.append(("cta", (cid, href)))

if fails:
    print("FAILS:", fails)
    raise SystemExit(1)
print("Mobile 390px: 0 px Overflow, alle Zaehler korrekt")
