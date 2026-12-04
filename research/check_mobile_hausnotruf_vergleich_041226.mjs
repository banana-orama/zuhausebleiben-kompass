#!/usr/bin/env node
// Mobile-Check hausnotruf-kosten-anbieter-vergleich (04.12.2026): 390 px, Assets auf lokale dist
// geroutet (LAUNCH-Absolut-URLs 404en bis zum Deploy — Test-Artefakt, kein Layout-Fehler).
// Zusatz-Assertions fuer die Kostenuebernahme-Kalibrierung: neues H2 sichtbar, Tabelle intakt.
import { chromium } from '@playwright/test';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

(async () => {
  const dist = path.resolve(__dirname, '..', 'dist');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await page.route('**/assets/**', (route) => {
    const u = new URL(route.request().url());
    route.fulfill({ path: path.join(dist, u.pathname.replace(/^\//, '')) });
  });
  await page.goto('file://' + path.join(dist, 'hausnotruf-kosten-anbieter-vergleich.html'));
  await page.waitForTimeout(300);
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const imgH = await page.evaluate(() => {
    const img = document.querySelector('article img');
    return img ? Math.round(img.getBoundingClientRect().height) : -1;
  });
  const tables = await page.evaluate(() => document.querySelectorAll('.table-scroll').length);
  const ctas = await page.evaluate(() => document.querySelectorAll('[data-partner-placement]').length);
  const h2s = await page.evaluate(() => document.querySelectorAll('article h2').length);
  // Sektion-6-Check: neues H2 + PG-Tabelle im sichtbaren Layout
  const s6 = await page.evaluate(() => {
    const h2s = [...document.querySelectorAll('article h2')];
    const h = h2s.find((el) => el.textContent.includes('Kostenübernahme'));
    if (!h) return { found: false };
    const sec = h.closest('section');
    const table = sec ? sec.querySelector('table') : null;
    const rows = table ? table.querySelectorAll('tbody tr').length : 0;
    const hBox = h.getBoundingClientRect();
    return { found: true, rows, hVisible: hBox.height > 0 && hBox.width <= 390 };
  });
  // FAQ per textContent lesen (details collapse — innerText-Lehre)
  const faqKostenuebernahme = await page.evaluate(() => {
    const el = [...document.querySelectorAll('details summary')].find((s) =>
      s.textContent.includes('Übernimmt die Pflegekasse'));
    return el ? 'Q-present' : 'Q-missing';
  });
  console.log(JSON.stringify({ overflow, imgH, tables, ctas, h2s, s6, faqKostenuebernahme }));
  let fail = 0;
  if (overflow > 0) { console.error('OVERFLOW ' + overflow + 'px'); fail = 1; }
  if (!s6.found || s6.rows !== 5 || !s6.hVisible) { console.error('S6-FAIL ' + JSON.stringify(s6)); fail = 1; }
  if (faqKostenuebernahme !== 'Q-present') { console.error('FAQ-FAIL'); fail = 1; }
  await browser.close();
  process.exit(fail);
})();
