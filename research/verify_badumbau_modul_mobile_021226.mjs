// Mobile-Check 390px: Bad-Umbau-Modul + Inline-Anker-Seite + 3 Checklisten (Assets -> lokale dist).
import {chromium} from 'playwright';
import {mkdirSync} from 'node:fs';

const ROOT = '/Users/mac/agentic-business/barrierefrei-leads';
const OUT = `${ROOT}/research/evidence/bad-umbau-gsc-021226`;
mkdirSync(OUT, {recursive: true});

const pages = [
  'https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html',
  'https://zuhausebleiben-kompass.de/badumbau-kosten.html',
  'https://zuhausebleiben-kompass.de/checklisten/badumbau-kosten.html',
  'https://zuhausebleiben-kompass.de/checklisten/badumbau-angebote-vergleichen.html',
  'https://zuhausebleiben-kompass.de/checklisten/tuerbreiten-schwellen-schnellcheck.html',
];

const browser = await chromium.launch();
const ctx = await browser.newContext({viewport: {width: 390, height: 844}});
const page = await ctx.newPage();
await page.route('https://zuhausebleiben-kompass.de/assets/**', async (route) => {
  const u = new URL(route.request().url());
  const {readFile} = await import('node:fs/promises');
  try {
    const local = `${ROOT}/dist${u.pathname}`;
    const body = await readFile(local);
    const type = u.pathname.endsWith('.svg') ? 'image/svg+xml' : u.pathname.endsWith('.png') ? 'image/png' : 'text/css';
    await route.fulfill({body, contentType: type});
  } catch { await route.abort(); }
});
await page.route('https://zuhausebleiben-kompass.de/**', async (route) => {
  const u = new URL(route.request().url());
  const {readFile} = await import('node:fs/promises');
  try {
    const local = `${ROOT}/dist${u.pathname.replace(/\.html$/, '.html')}`;
    const body = await readFile(local);
    await route.fulfill({body, contentType: 'text/html; charset=utf-8'});
  } catch { await route.continue(); }
});

let fails = 0;
for (const [i, url] of pages.entries()) {
  const resp = await page.goto(url, {waitUntil: 'load'});
  const path = url.replace('https://zuhausebleiben-kompass.de/', '').replace('.html', '');
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const tables = await page.evaluate(() => [...document.querySelectorAll('.table-scroll')].map(t => ({w: t.scrollWidth, inner: t.querySelector('table')?.scrollWidth || 0})));
  const related = await page.evaluate(() => {
    const el = document.querySelector('a[href="https://zuhausebleiben-kompass.de/bad-umbau-barrierefrei.html"], a[href="/bad-umbau-barrierefrei.html"]');
    if (!el) return null;
    const r = el.getBoundingClientRect();
    return {visible: r.width > 0 && r.height > 0, h: Math.round(r.height)};
  });
  const imgH = await page.evaluate(() => { const img = document.querySelector('figure img'); return img ? Math.round(img.getBoundingClientRect().height) : null; });
  const shot = `${OUT}/mobile390-${i}-${path.replace(/\//g, '_')}.png`;
  await page.screenshot({path: shot, fullPage: false});
  const ok = overflow === 0 && (related === null || related.visible);
  if (!ok) fails++;
  console.log(`${ok ? 'PASS' : 'FAIL'} ${path} | overflow=${overflow}px | tables=${JSON.stringify(tables)} | bad-umbau-link=${JSON.stringify(related)} | imgH=${imgH} | shot=${shot}`);
}
// Aufnahmeschuss des neuen Moduls für die Sichtkontrolle
await page.goto(pages[0], {waitUntil: 'load'});
await page.evaluate(() => document.getElementById('abschnitt-3')?.scrollIntoView());
await page.waitForTimeout(400);
const modulShot = `${OUT}/mobile390-modul-abschnitt3.png`;
await page.screenshot({path: modulShot, fullPage: false});
console.log('MODUL-SHOT=' + modulShot);
await browser.close();
process.exit(fails ? 1 : 0);
