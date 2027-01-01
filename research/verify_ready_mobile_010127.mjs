import { chromium } from '@playwright/test';
import { fileURLToPath } from 'url';
import path from 'path';

const ROOT = process.cwd();
const pages = [
  'verhinderungspflege-tagespflege-ueberblick.html',
  'ueberbrueckungsbetrag-pflegekasse.html',
  'region/sachsen.html',
  'region/mecklenburg-vorpommern.html',
];
const expects = {
  'verhinderungspflege-tagespflege-ueberblick.html': ['Was sich zum 1. Januar 2027 geändert hat', 'in Kraft getreten.[12][13][14]'],
  'ueberbrueckungsbetrag-pflegekasse.html': ['Seit dem 1. Januar 2027 ersetzt', 'BGBl. 2026 I Nr. 438 vom 30.12.2026'],
  'region/sachsen.html': ['Wiederöffnung 2027 bestätigt', 'Antragstellung ist auch in 2027 wieder möglich'],
  'region/mecklenburg-vorpommern.html': ['Direktabruf am 1. Januar 2027', 'Direktabruf 1. Januar 2027'],
};
let fails = 0;
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
await ctx.route('https://zuhausebleiben-kompass.de/assets/**', (route) => {
  const url = new URL(route.request().url());
  const local = path.join(ROOT, 'dist', 'assets', url.pathname.replace('/assets/', ''));
  return route.fulfill({ path: local }).catch(() => route.abort());
});
for (const p of pages) {
  const page = await ctx.newPage();
  await page.goto('file://' + path.join(ROOT, 'dist', p), { waitUntil: 'load' });
  await page.waitForTimeout(400);
  // CMP-Banner ggf. ablehnen
  try { const btn = page.locator('button:has-text("Alle ablehnen")'); if (await btn.count()) await btn.first().click({ timeout: 1500 }); } catch {}
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const body = await page.evaluate(() => document.body.innerText + ' ' + Array.from(document.querySelectorAll('details')).map(d => d.textContent).join(' '));
  const missing = (expects[p] || []).filter(n => !body.includes(n));
  const status = overflow <= 1 && missing.length === 0 ? 'PASS' : 'FAIL';
  if (status === 'FAIL') fails++;
  console.log(`${status} | ${p} | overflow=${overflow}px | missingNeedles=${missing.length ? JSON.stringify(missing) : '0'}`);
  await page.close();
}
await browser.close();
console.log(fails === 0 ? 'MOBILE ALL PASS' : `MOBILE FAILS: ${fails}`);
process.exit(fails === 0 ? 0 : 1);
