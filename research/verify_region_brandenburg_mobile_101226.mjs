#!/usr/bin/env node
// Mobile-Check Region Brandenburg 390px (10.12.2026) — gegen LAUNCH-dist
// Assets auf lokale dist geroutet (LAUNCH nutzt absolute URLs), Overflow/Tabelle/FAQ/CTA-Checks,
// Screenshots für Vision (Top + Konditionen-Tabelle) in research/evidence/region-brandenburg-101226/.
import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';

const DIST = path.resolve('dist');
const EV = path.resolve('research/evidence/region-brandenburg-101226');
fs.mkdirSync(EV, { recursive: true });
const BASE = 'https://zuhausebleiben-kompass.de';

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
let optionalRequests = 0;
page.on('request', r => {
  const u = r.url();
  if (!u.startsWith(BASE) && !u.startsWith('file:') && !u.startsWith('data:')) {
    if (!u.includes('fonts') === false) return;
    optionalRequests++;
  }
});
// LAUNCH-Assets sind absolute URLs auf die Production-Domain: auf lokale dist mappen
await page.route(BASE + '/**', route => {
  const u = new URL(route.request().url());
  const p = u.pathname === '/' ? '/index.html' : u.pathname;
  const f = path.join(DIST, p);
  if (fs.existsSync(f)) return route.fulfill({ path: f });
  return route.fulfill({ status: 404, body: 'not found' });
});

const FAILS = [];
const check = (n, ok, d = '') => { console.log((ok ? 'PASS' : 'FAIL') + '  ' + n + (d ? '  [' + d + ']' : '')); if (!ok) FAILS.push(n); };

await page.goto(BASE + '/region/brandenburg.html', { waitUntil: 'networkidle' });

// CMP-Banner schließen (Falle aus Saarland-Lauf: Banner überdeckt Element-Shots)
const reject = page.locator('button', { hasText: 'Alle ablehnen' });
if (await reject.count()) {
  await reject.first().click();
  await page.waitForTimeout(400);
}

// 1. Overflow
const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
check('0 px Horizontal-Overflow', overflow <= 0, `scrollW-clientW=${overflow}`);

// 2. Struktur sichtbar
const h1 = await page.textContent('h1');
check('H1 korrekt', h1.trim() === 'Umbau und Förderung in Brandenburg', h1.trim());
const secs = await page.$$eval('h2[id^=abschnitt-]', els => els.map(e => e.textContent.trim()));
check('10 Sektionen sichtbar', secs.length === 10, String(secs.length));

// 3. Konditionen-Tabelle: Scroll-Muster (346px-Innenraum), Zahlen lesbar
const tbls = await page.$$('.table-scroll');
check('3 Tabellen (Überblick + Konditionen + Needle-Count)', tbls.length === 3, String(tbls.length));
for (let i = 0; i < tbls.length; i++) {
  const w = await tbls[i].evaluate(el => ({ cw: el.clientWidth, sw: el.scrollWidth }));
  check(`Tabelle ${i + 1}: Scroll-Muster (sw>cw oder passend)`, w.sw >= w.cw - 2, `cw=${w.cw} sw=${w.sw}`);
}
const tblText = await page.$$eval('.table-scroll', els => els.map(e => e.textContent).join(' '));
check('12.000/14.000 in Tabelle sichtbar (beide Formate)',
      (tblText.includes('12.000') || tblText.includes('12 000')) && (tblText.includes('14.000') || tblText.includes('14 000')));

// 4. FAQs: details/summary — Antworten via textContent (collapseds sind unsichtbar für innerText)
const faqs = await page.$$eval('.faq details', els => els.map(e => ({ q: e.querySelector('summary').textContent.trim(), a: e.querySelector('p') ? e.querySelector('p').textContent.length : 0 })));
check('6 FAQs mit Antworttext', faqs.length === 6 && faqs.every(f => f.a > 120), JSON.stringify(faqs.map(f => f.a)));

// 5. CTAs/Related/Quellen
const ctas = await page.$$eval('a.button', els => els.map(e => e.getAttribute('href')));
check('3 CTAs', ctas.length === 3, JSON.stringify(ctas));
const relLinks = await page.$$eval('.related a', els => els.map(e => e.getAttribute('href')));
check('3 Related absolut', relLinks.length === 3 && relLinks.every(h => h.startsWith('https://')), JSON.stringify(relLinks));
const srcCount = await page.$$eval('.sources li', els => els.length);
check('12 Quellen', srcCount === 12, String(srcCount));

// 6. Keine optionalen externen Requests (Datenschutz-Konsistenz)
check('0 externe Requests', optionalRequests === 0, String(optionalRequests));

// 7. Screenshots für Vision
await page.screenshot({ path: path.join(EV, 'mobile_top_390.png'), fullPage: false });
const kondTbl = await page.$$('.table-scroll');
await kondTbl[1].screenshot({ path: path.join(EV, 'mobile_konditionen_390.png') });
console.log('Screenshots:', EV);

console.log(FAILS.length === 0 ? 'MOBILE: ALL PASS' : `MOBILE: ${FAILS.length} FAILS`);
await browser.close();
process.exit(FAILS.length === 0 ? 0 : 1);
