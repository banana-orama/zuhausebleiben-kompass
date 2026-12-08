#!/usr/bin/env python3
"""Mobile-Check Region Saarland 08.12.2026: 390px Overflow = 0, 2 Tabellen im
Scroll-Container, CTA-/FAQ-/Quellen-/Related-Zähler, Screenshots (LAUNCH-dist)."""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / 'dist/region/saarland.html'
OUT = ROOT / 'research/evidence/region-saarland-081226'
OUT.mkdir(parents=True, exist_ok=True)

fails = []
m = None
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={'width': 390, 'height': 844})
    page.goto(PAGE.as_uri())
    page.wait_for_load_state('load')
    page.wait_for_timeout(400)
    m = page.evaluate("""() => {
      const d = document.documentElement;
      const overflow = Math.max(d.scrollWidth, document.body.scrollWidth) - d.clientWidth;
      const tables = [...document.querySelectorAll('.table-scroll')];
      const ctas = [...document.querySelectorAll('.next-step a.button')].map(a => a.getAttribute('href'));
      const faqs = [...document.querySelectorAll('details')].length;
      const sources = [...document.querySelectorAll('.sources li')].length;
      const related = [...document.querySelectorAll('.related li a')].map(a => a.getAttribute('href'));
      const summaryVisible = [...document.querySelectorAll('details summary')].every(s => s.getBoundingClientRect().width > 0);
      const faqText = [...document.querySelectorAll('details p')].map(p => p.textContent.length);
      return {overflow, tables: tables.length,
              tableW: tables.map(t => t.getBoundingClientRect().width),
              ctas, faqs, sources, related, summaryVisible, faqText,
              h1: document.querySelector('h1')?.textContent};
    }""")
    if m['overflow'] != 0:
        fails.append(('overflow-390', m['overflow']))
    if m['tables'] != 2:
        fails.append(('tables', m['tables']))
    for w in m['tableW']:
        if w > 390 + 1:
            fails.append(('table-width-390', w))
    for href in ['https://zuhausebleiben-kompass.de/treppenlift-zuschuss.html',
                 'https://zuhausebleiben-kompass.de/wohnumfeldverbesserung-beantragen.html',
                 'https://zuhausebleiben-kompass.de/treppenlift-mietwohnung.html']:
        if href not in m['ctas']:
            fails.append(('cta-missing', href))
    if m['faqs'] != 6:
        fails.append(('faqs', m['faqs']))
    if m['sources'] != 15:
        fails.append(('sources', m['sources']))
    if len(m['related']) != 3:
        fails.append(('related', m['related']))
    if not m['summaryVisible']:
        fails.append(('summary-invisible', None))
    short = [x for x in m['faqText'] if x < 200]
    if short:
        fails.append(('faq-text-short', short))
    if m['h1'] != 'Umbau und Förderung im Saarland':
        fails.append(('h1', m['h1']))
    page.screenshot(path=str(OUT / 'mobile_top_390.png'), full_page=False)
    page.evaluate("document.querySelectorAll('.table-scroll')[1]?.scrollIntoView()")
    page.wait_for_timeout(200)
    page.screenshot(path=str(OUT / 'mobile_konditionen_390.png'), full_page=False)
    b.close()

for f in fails:
    print('FAIL', f)
print('tables=%d tableW=%s ctas=%d faqs=%d faqLen=%s sources=%d related=%d overflow=%s h1=%s' % (
    m['tables'], m['tableW'], len(m['ctas']), m['faqs'], m['faqText'], m['sources'], len(m['related']), m['overflow'], m['h1']))
print('GESAMT:', len(fails), 'FAILS')
raise SystemExit(1 if fails else 0)
