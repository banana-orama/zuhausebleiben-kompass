// Mobile-Gate 390px für /ueberbrueckungsbetrag-pflegekasse.html (LAUNCH-dist).
// NEU-Artikel-Falle: LAUNCH-Assets sind absolute URLs und existieren auf Produktion
// erst nach dem Deploy -> alle Domain-Requests auf die lokale dist geroutet (fs.read).
// Prüft: 0 px Overflow, FAQ via textContent (details-collapse), Tabelle im Scroll-
// Container, Checklisten-H2, Screenshot in Evidence.
import {chromium} from '@playwright/test';
import {readFileSync} from 'fs';
import {fileURLToPath} from 'url';
import path from 'path';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DIST = path.join(ROOT, 'dist');
const SLUG = 'ueberbrueckungsbetrag-pflegekasse';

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
const faqOk = await page.evaluate(() => {
  const ds = [...document.querySelectorAll('details')];
  return ds.length >= 6 && ds.every(d => d.textContent.includes('?') || d.textContent.length > 40);
});
const tableScroll = await page.evaluate(() => {
  const t = document.querySelector('.table-scroll');
  return t ? getComputedStyle(t).overflowX !== 'visible' : 'no-table';
});
const checklist = await page.evaluate(() => [...document.querySelectorAll('h2')].some(h => /checkliste/i.test(h.textContent)));
await page.screenshot({path: path.join(ROOT, 'research/evidence/pnog-ueberbrueckungsbetrag-221226/mobile-390.png'), fullPage: true});
await b.close();

console.log(JSON.stringify({overflow, imgH, faqOk, tableScroll, checklist}, null, 1));
const ok = overflow === 0 && faqOk && checklist && (tableScroll === true || tableScroll === 'no-table');
console.log(ok ? 'MOBILE: PASS' : 'MOBILE: FAIL');
process.exit(ok ? 0 : 1);
