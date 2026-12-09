// Mobile-Check 390px für treppenlift-kurvige-treppe (Launch-Build in dist/).
// Route https://zuhausebleiben-kompass.de/assets/** -> lokale dist (Launch-Build nutzt absolute Asset-URLs).
// Prüft: kein Horizontal-Overflow, Bild mit echter Höhe, Early-CTA-Anker #abschnitt-15 (Checkliste = Sektion 15 nach der 16-Sektionen-Restrukturierung),
// 10 Checklisten-Bullets, FAQ via textContent lesbar (details), Tabelle ohne Overflow,
// denied-state: 0 optionale Requests (kein gtm/gtag/collect).
import { chromium } from 'playwright';
import path from 'path';
import http from 'http';
import fs from 'fs';

const ROOT = '/Users/mac/agentic-business/barrierefrei-leads/dist';
const base = 'https://zuhausebleiben-kompass.de';
const server = http.createServer((req, res) => {
  const p = req.url.split('?')[0].replace(base.replace('https://', '').replace('http://', ''), '');
  const rel = p === '/' ? '/index.html' : p.replace(/^\//, '');
  const f = path.join(ROOT, rel);
  if (fs.existsSync(f)) {
    const ext = path.extname(f);
    const mime = { '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.css': 'text/css', '.js': 'text/javascript', '.html': 'text/html' }[ext] || 'application/octet-stream';
    res.writeHead(200, { 'content-type': mime });
    res.end(fs.readFileSync(f));
  } else { res.writeHead(404); res.end('nf'); }
});
await new Promise(r => server.listen(0, r));
const port = server.address().port;

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
const page = await ctx.newPage();
const optionalReqs = [];
page.on('request', r => {
  const u = r.url();
  if (/googletagmanager|google-analytics|gtag|collect|analytics/.test(u)) optionalReqs.push(u);
});
await page.route('https://zuhausebleiben-kompass.de/**', route => {
  const u = new URL(route.request().url());
  const f = path.join(ROOT, u.pathname === '/' ? 'index.html' : u.pathname.replace(/^\//, ''));
  if (fs.existsSync(f)) {
    const ext = path.extname(f);
    const mime = { '.svg': 'image/svg+xml', '.png': 'image/png', '.css': 'text/css', '.js': 'text/javascript', '.html': 'text/html' }[ext] || 'application/octet-stream';
    route.fulfill({ body: fs.readFileSync(f), contentType: mime });
  } else route.fulfill({ status: 404, body: 'nf' });
});
const fails = [];
await page.goto(`${base}/treppenlift-kurvige-treppe.html`, { waitUntil: 'load' });
await page.waitForTimeout(500);

const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
if (overflow > 0) fails.push(`Horizontal-Overflow ${overflow}px`);
const img = await page.evaluate(() => {
  const i = document.querySelector('figure img, article img');
  return i ? { w: i.naturalWidth, h: i.naturalHeight, cw: i.clientWidth, ch: i.clientHeight, alt: (i.alt || '').slice(0, 40) } : null;
});
if (!img || !img.w) fails.push('Bild ohne naturalWidth (Alt-Box-Fake)');
else if (img.ch < 120) fails.push(`Bildhöhe verdächtig klein: ${img.ch}px`);
const anchor = await page.evaluate(() => !!document.querySelector('#abschnitt-15'));
if (!anchor) fails.push('Early-CTA-Anker #abschnitt-15 fehlt');
const bullets = await page.evaluate(() => document.querySelectorAll('article ul li').length);
if (bullets < 10) fails.push(`Nur ${bullets} Bullets`);
const cta = await page.evaluate(() => {
  const a = document.querySelector('[data-cta-id="checklist_top"]');
  return a ? { href: a.getAttribute('href'), text: a.textContent.trim() } : null;
});
if (!cta || cta.href !== '#abschnitt-15' || !/Checkliste/.test(cta.text)) fails.push(`Early-CTA: ${JSON.stringify(cta)}`);
const faqText = await page.evaluate(() => [...document.querySelectorAll('details')].map(d => d.textContent).join(' '));
if (!/kurvige Treppe/.test(faqText) || !/4.180/.test(faqText)) fails.push('FAQ-Text (details) unvollständig');
// Tabelle: Haus-Design rollt Tabellen mobil in .table-scroll (min-width 580px) — der Dokument-Overflow (oben geprüft = 0) ist das Gate.
const tableOk = await page.evaluate(() => {
  const t = document.querySelector('table');
  if (!t) return false;
  const sc = t.closest('.table-scroll');
  if (!sc) return false;
  const r = t.getBoundingClientRect();
  return r.width >= 560 && sc.scrollWidth >= sc.clientWidth;
});
if (!tableOk) fails.push('Tabelle nicht im Scroll-Container oder ohne Rollbreite');
const robots = await page.evaluate(() => document.querySelector('meta[name="robots"]').content);
if (!/index,follow/.test(robots)) fails.push(`LAUNCH-robots falsch: ${robots}`);
if (optionalReqs.length) fails.push(`Optionale Requests im denied-state: ${optionalReqs.length}`);

console.log(JSON.stringify({ overflow, img, anchor, bullets, cta, tableOk, robots, optionalReqs: optionalReqs.length, fails }, null, 1));
await page.screenshot({ path: '/Users/mac/agentic-business/barrierefrei-leads/research/evidence/kurvenlift-091226/mobile-390-top.png' });
console.log('screenshot: research/evidence/kurvenlift-091226/mobile-390-top.png');
await browser.close();
server.close();
if (fails.length) process.exit(1);
