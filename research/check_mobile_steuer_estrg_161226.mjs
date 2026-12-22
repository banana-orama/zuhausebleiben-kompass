// Mobile-Check 22.12.2026: treppenlift-steuerlich-absetzen nach EStRG-2027-Refresh
// (Tagesordnung-Ergänzung: Quelle [11], 11 Quellen, Stand-Bumps 22.12)
// LAUNCH-Built lokal serviert (Assets relativ), 390px: 0 px Overflow + Abschnitt/Quellen-Strecke.
import { chromium } from 'playwright';
import { fileURLToPath } from 'url';
import path from 'path';

const root = path.dirname(fileURLToPath(import.meta.url));
const dist = path.join(root, '..', 'dist', 'treppenlift-steuerlich-absetzen.html');
const fileUrl = 'file://' + dist;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
await page.goto(fileUrl, { waitUntil: 'networkidle' });

const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
const h1 = await page.textContent('h1');
const meta = await page.textContent('.article-meta');
const srcCount = await page.locator('section.sources ol li').count();
const sups58 = await page.locator('sup.cite a[href="#source-5"], sup.cite a[href="#source-6"], sup.cite a[href="#source-7"], sup.cite a[href="#source-8"]').count();
const sups911 = await page.locator('sup.cite a[href="#source-9"], sup.cite a[href="#source-10"], sup.cite a[href="#source-11"]').count();
const reformHeading = await page.locator('h2', { hasText: 'geplante Reform 2027' }).count();
const detailsFaqs = await page.locator('section.faq details').count();

console.log(JSON.stringify({ overflow, h1: h1?.trim().slice(0, 60), meta: meta?.trim().slice(0, 80), srcCount, sups58, sups911, reformHeading, detailsFaqs }, null, 1));

await page.screenshot({ path: path.join(root, '..', 'research', 'estrg2027-161226-mobile-top.png'), clip: { x: 0, y: 0, width: 390, height: 844 } });
const src = await page.locator('section.sources').boundingBox();
if (src) await page.screenshot({ path: path.join(root, '..', 'research', 'estrg2027-161226-mobile-sources.png'), fullPage: true, clip: { x: 0, y: Math.max(0, src.y - 40), width: 390, height: 844 } });

if (overflow !== 0) { console.error('FAIL: horizontal overflow', overflow); process.exit(1); }
if (srcCount !== 11) { console.error('FAIL: sources count', srcCount); process.exit(1); }
if (sups58 < 4) { console.error('FAIL: sup anchors 5-8', sups58); process.exit(1); }
if (sups911 < 3) { console.error('FAIL: sup anchors 9-11', sups911); process.exit(1); }
console.log('MOBILE PASS');
await browser.close();
