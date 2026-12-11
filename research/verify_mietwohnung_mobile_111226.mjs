#!/usr/bin/env node
// Mobile-Check Ratgeber badumbau-mietwohnung 390px (11.12.2026) — gegen lokale dist geroutet
// Assets auf lokale dist geroutet, Overflow/Tabelle/FAQ/CTA/Related-Checks,
// Screenshots für Vision (Top + Routen-Tabelle + SVG-Figure) in research/evidence/badumbau-mietwohnung-111226/.
import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';

const DIST = path.resolve('dist');
const EV = path.resolve('research/evidence/badumbau-mietwohnung-111226');
fs.mkdirSync(EV, { recursive: true });
const BASE = 'https://zuhausebleiben-kompass.de';

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
let optionalRequests = 0;
page.on('request', r => {
  const u = r.url();
  if (!u.startsWith(BASE) && !u.startsWith('file:') && !u.startsWith('data:')) optionalRequests++;
});
await page.route(BASE + '/**', route => {
  const u = new URL(route.request().url());
  const p = u.pathname === '/' ? '/index.html' : u.pathname;
  const f = path.join(DIST, p);
  if (fs.existsSync(f)) return route.fulfill({ path: f });
  return route.fulfill({ status: 404, body: 'not found' });
});

const FAILS = [];
const check = (n, ok, d = '') => { console.log((ok ? 'PASS' : 'FAIL') + '  ' + n + (d ? '  [' + d + ']' : '')); if (!ok) FAILS.push(n); };

await page.goto(BASE + '/badumbau-mietwohnung.html', { waitUntil: 'networkidle' });
const reject = page.locator('button', { hasText: 'Alle ablehnen' });
if (await reject.count()) { await reject.first().click(); await page.waitForTimeout(400); }

// 1. Overflow
const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
check('0 px Horizontal-Overflow', overflow <= 0, `scrollW-clientW=${overflow}`);

// 2. Struktur
const h1 = await page.textContent('h1');
check('H1 korrekt', /Badumbau in der Mietwohnung/.test(h1 || ''), (h1 || '').slice(0, 60));
const meta = await page.textContent('.article-meta');
check('Herausgeber + Quellenstand', /Tobias Batke/.test(meta || '') && /2026-12-11/.test(meta || ''));

// 3. TOC-Anker + Early-CTA Checklisten-Ziel existiert
const tocLinks = await page.$$eval('.article-toc a', els => els.map(e => e.getAttribute('href')));
check('TOC hat 13 Abschnitte', (tocLinks || []).length === 13, `${(tocLinks || []).length} Links`);
const checkAnchor = tocLinks && tocLinks.includes('#abschnitt-10');
check('TOC-Ziel Checkliste (#abschnitt-10)', !!checkAnchor);
const anchorOk = await page.$eval('#abschnitt-10', el => el.id === 'abschnitt-10').catch(() => false);
check('Anchor #abschnitt-10 existiert im Ziel', !!anchorOk);
const early = await page.$eval('[aria-label="Nächste Schritte"]', el => el.innerHTML).catch(() => '');
check('Early-CTA: Zur Checkliste', /Zur Checkliste/.test(early || ''));
check('Early-CTA: Wohnumfeld-Zuschuss beantragen (specialMap)', /wohnumfeldverbesserung-beantragen\.html/.test(early || ''));

// 4. Tabelle: 3 Routen-Zeilen, kein Cell-Overflow
const thCount = await page.$$eval('table th', els => els.length);
const trCount = await page.$$eval('table tbody tr', els => els.length);
check('Routen-Tabelle 4 Spalten x 3 Zeilen', thCount === 4 && trCount === 3, `${thCount} th / ${trCount} tr`);
const tblOverflow = await page.evaluate(() => {
  const t = document.querySelector('table');
  if (!t) return -1;
  return t.scrollWidth - t.clientWidth;
});
check('Tabelle ohne Horizontal-Scroll', tblOverflow <= 0, `diff=${tblOverflow}`);

// 5. FAQ per textContent (details sind eingeklappt, innerText unsichtbar)
const faqText = await page.$eval('section.faq', el => el.textContent);
check('FAQ: 5 Fragen', (faqText.match(/Muss der Vermieter|Wer zahlt|Zahlt die Pflegekasse|kombinieren|zurückgebaut/gi) || []).length >= 5);
check('FAQ enthält Kombinationsregel-Quote', /Wird eine Maßnahme \(z\. B\. Badumbau\) mit dem Zuschuss/.test(faqText || ''));

// 6. Inline-Links gerendert (Labels, nicht [n]-Zitate)
const bodyLinks = await page.$$eval('article p a, article li a', els => els.map(e => ({ href: e.getAttribute('href'), t: e.textContent })));
const inlineTargets = bodyLinks.filter(l => ['/wohnumfeldverbesserung-beantragen.html', '/badumbau-angebote-vergleichen.html', '/wanne-zur-dusche.html', '/treppenlift-mietwohnung.html'].some(p => (l.href || '').endsWith(p)));
check('Inline-Links: alle 4 Ziel-Hrefs gerendert', new Set(inlineTargets.map(l => l.href)).size === 4, `${inlineTargets.length} Matches`);

// 7. Related: Cross-Slots vorn
const related = await page.$$eval('section.related a', els => els.map(e => e.getAttribute('href')));
check('Related: 3 Einträge', (related || []).length === 3, related.join(' | '));
check('Related: badumbau-angebote-vergleichen vorn', related[0] && related[0].includes('badumbau-angebote-vergleichen'));
check('Related: wanne-zur-dusche Position 2', related[1] && related[1].includes('wanne-zur-dusche'));

// 8. Quellen: 6 Einträge mit URLs
const srcLinks = await page.$$eval('section.sources li a', els => els.map(e => e.getAttribute('href')));
check('Quellen: 6', (srcLinks || []).length === 6, `${(srcLinks || []).length}`);
check('Quellen: gii 554 + KfW 159', srcLinks.some(u => u.includes('/bgb/__554.html')) && srcLinks.some(u => u.includes('Altersgerecht-Umbauen')));

// 9. Bild: SVG vorhanden mit width/height + Alt
const img = await page.$eval('figure img', el => ({ src: el.getAttribute('src'), alt: el.getAttribute('alt'), w: el.naturalWidth, h: el.naturalHeight })).catch(() => null);
check('Artikel-SVG gerendert', !!img && /badumbau-mietwohnung-routen\.svg/.test(img.src || ''), img && img.src);
check('SVG natürliche Dimensionen > 0', !!img && img.w > 0 && img.h > 0, img && `${img.w}x${img.h}`);
check('Alt-Text gesetzt (nicht dekorativ)', !!img && (img.alt || '').length > 40);

// 10. Optionale Requests: 0
check('0 optionale externe Requests', optionalRequests === 0, `${optionalRequests}`);

// Screenshots
await page.screenshot({ path: path.join(EV, 'mobile_top_390.png'), clip: { x: 0, y: 0, width: 390, height: 844 } });
const fig = await page.$('figure');
if (fig) await fig.screenshot({ path: path.join(EV, 'mobile_figure_390.png') }).catch(() => {});
const table = await page.$('table');
if (table) await table.screenshot({ path: path.join(EV, 'mobile_table_390.png') }).catch(() => {});

console.log(`\n${FAILS.length === 0 ? 'ALL PASS' : FAILS.length + ' FAILS: ' + FAILS.join(', ')}`);
await browser.close();
process.exit(FAILS.length === 0 ? 0 : 1);
