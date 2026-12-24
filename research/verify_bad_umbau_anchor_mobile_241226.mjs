// Mobile-Gate 390px für /bad-umbau-barrierefrei.html (LAUNCH-dist) — Anchor-Split 24.12.2026.
// Eingriff: H2/Anchor-Check gegen SERP-Funnel-Muster (gsc-daily 24.12): Antrag-Absatz aus
// Pflegekasse-Sektion in eigene Sektion "Antrag vor dem Umbaubeginn stellen" (Abschnitt 10)
// verschoben, Lead-in de-dupliziert, keine neuen Zahlen.
// Prüft: 0 px Overflow, neue Sektion als H2 + TOC-Eintrag, Abschnitt-10-Anker,
// FAQ via textContent (details-collapse), Tabelle im Scroll-Container, Screenshot in Evidence.
import {chromium} from '@playwright/test';
import {readFileSync} from 'fs';
import {fileURLToPath} from 'url';
import path from 'path';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DIST = path.join(ROOT, 'dist');
const SLUG = 'bad-umbau-barrierefrei';

const b = await chromium.launch();
const page = await b.newPage({viewport: {width: 390, height: 844}});
await page.route('https://zuhausebleiben-kompass.de/**', (route) => {
  const url = route.request().url();
  const p = url.replace('https://zuhausebleiben-kompass.de/', '').split('?')[0].split('#')[0];
  const f = path.join(DIST, p);
  try {
    const body = readFileSync(f);
    const ctype = p.endsWith('.svg') ? 'image/svg+xml' : (p.endsWith('.css') ? 'text/css' : (p.endsWith('.png') ? 'image/png' : (p.endsWith('.html') || p === '' ? 'text/html; charset=utf-8' : 'application/octet-stream')));
    route.fulfill({status: 200, body, contentType: ctype});
  } catch {
    route.fulfill({status: 404, body: 'missing'});
  }
});
await page.goto(`https://zuhausebleiben-kompass.de/${SLUG}.html`, {waitUntil: 'networkidle'});
await page.waitForTimeout(500);

const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
const imgH = await page.evaluate(() => {
  const i = document.querySelector('figure img, article img, main img');
  return i ? Math.round(i.getBoundingClientRect().height) : -1;
});
const tocOk = await page.evaluate(() => {
  const toc = document.querySelector('nav.toc, .toc, [class*="toc"]');
  return toc ? toc.textContent.includes('Antrag vor dem Umbaubeginn stellen') : false;
});
const secOk = await page.evaluate(() => {
  const sec = document.querySelector('#abschnitt-10');
  if (!sec) return false;
  const h2 = sec.querySelector('h2');
  return !!h2 && h2.textContent.trim() === 'Antrag vor dem Umbaubeginn stellen'
    && sec.textContent.includes('Absatz 7') && sec.textContent.includes('§ 40 Absatz 4');
});
const faqOk = await page.evaluate(() => {
  const ds = [...document.querySelectorAll('details')];
  return ds.length >= 6 && ds.every(d => d.textContent.includes('?') || d.textContent.length > 40);
});
const tablesOk = await page.evaluate(() => {
  const ts = [...document.querySelectorAll('.table-scroll')];
  return ts.length >= 4 && ts.every(t => t.querySelector('table'));
});
const pflegekasseOk = await page.evaluate(() => {
  const sec = document.querySelector('#abschnitt-9');
  return !!sec && sec.textContent.includes('4.180') && sec.textContent.includes('16.720')
    && !sec.textContent.includes('Genehmigungsfiktion');
});

await page.screenshot({path: path.join(ROOT, 'research', 'bad-umbau-antrag-anchor-241226-mobile-top.png'), clip: {x: 0, y: 0, width: 390, height: 844}});
await b.close();

console.log('overflow_px:', overflow, 'imgH:', imgH);
console.log('toc_entry:', tocOk, 'sec10_anchor_h2:', secOk, 'faq:', faqOk, 'tables:', tablesOk, 'pflegekasse_split:', pflegekasseOk);
if (overflow > 0) { console.error('FAIL: overflow'); process.exit(1); }
if (!tocOk || !secOk || !faqOk || !tablesOk || !pflegekasseOk) { console.error('FAIL: content checks'); process.exit(1); }
console.log('MOBILE PASS 390px');
