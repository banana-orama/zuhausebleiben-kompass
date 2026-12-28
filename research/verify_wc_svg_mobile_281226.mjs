// SVG-Geometrie- + Mobile-Gate für /wc-hoeher-setzen.html (LAUNCH-dist).
// SVG: getBBox-vs-viewBox je Text/Rect + PAIRWISE Rect-vs-Rect + Text-vs-Text
// Overlap (element-on-element-Falle), direkt auf die SVG-DATEI gerichtet.
// Mobile 390px: 0 px Overflow, FAQ via textContent, Tabellen-Scroll-Muster,
// Bild mit lokal gerouteten Assets (LAUNCH = absolute URLs), Screenshots.
import {chromium} from '@playwright/test';
import {readFileSync} from 'fs';
import {fileURLToPath} from 'url';
import path from 'path';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DIST = path.join(ROOT, 'dist');
const EV = path.join(ROOT, 'research/evidence/wc-281226');
const SLUG = 'wc-hoeher-setzen';
const SVG = 'wc-hoeher-setzen.svg';

const b = await chromium.launch();
const page = await b.newPage({viewport: {width: 1000, height: 900}});

// --- SVG geometry ---
await page.route('https://zuhausebleiben-kompass.de/assets/images/' + SVG, (route) => {
  route.fulfill({status: 200, body: readFileSync(path.join(DIST, 'assets/images/' + SVG)), contentType: 'image/svg+xml'});
});
await page.goto('https://zuhausebleiben-kompass.de/assets/images/' + SVG, {waitUntil: 'networkidle'});
const svg = await page.evaluate(() => {
  const el = document.querySelector('svg');
  const vb = el.viewBox.baseVal;
  const items = [...el.querySelectorAll('text, rect')].map(n => {
    const r = n.getBBox();
    return {tag: n.tagName, text: (n.tagName === 'text' ? n.textContent.trim().slice(0, 40) : ''), x: r.x, y: r.y, w: r.width, h: r.height};
  });
  const out = items.map(i => {
    if (i.x < -0.5 || i.y < -0.5 || i.x + i.w > vb.width + 0.5 || i.y + i.h > vb.height + 0.5)
      return `OUT-OF-VIEWBOX ${i.tag} "${i.text}" [${i.x.toFixed(1)},${i.y.toFixed(1)},${(i.x + i.w).toFixed(1)},${(i.y + i.h).toFixed(1)}]`;
    return null;
  }).filter(Boolean);
  const overlap = (a, b) => Math.max(0, Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y));
  const pairs = [];
  const rects = items.filter(i => i.tag === 'rect' && i.w > 50 && i.h > 50 && i.w < vb.width * 0.9 && i.h < vb.height * 0.9);
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) {
    const a = overlap(rects[i], rects[j]);
    if (a > 1) pairs.push(`RECT-OVERLAP ${rects[i].text || i} x ${rects[j].text || j} = ${a.toFixed(0)}px²`);
  }
  const texts = items.filter(i => i.tag === 'text' && i.text);
  for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
    if (overlap(texts[i], texts[j]) > 4) pairs.push(`TEXT-OVERLAP "${texts[i].text}" x "${texts[j].text}"`);
  }
  return {viewBox: `${vb.width}x${vb.height}`, count: items.length, out, pairs};
});
await page.screenshot({path: path.join(EV, 'svg-render.png'), fullPage: false});
console.log(JSON.stringify({svgViewBox: svg.viewBox, svgItems: svg.count, svgOut: svg.out, svgPairs: svg.pairs}, null, 1));
const svgOk = svg.out.length === 0 && svg.pairs.length === 0;

// --- Mobile 390 ---
const m = await b.newPage({viewport: {width: 390, height: 844}});
await m.route('https://zuhausebleiben-kompass.de/**', (route) => {
  const url = route.request().url();
  const p = url.replace('https://zuhausebleiben-kompass.de/', '').split('?')[0].split('#')[0];
  try {
    const body = readFileSync(path.join(DIST, p));
    const ctype = p.endsWith('.svg') ? 'image/svg+xml' : (p.endsWith('.css') ? 'text/css' : (p.endsWith('.html') || p === '' ? 'text/html; charset=utf-8' : 'application/octet-stream'));
    route.fulfill({status: 200, body, contentType: ctype});
  } catch { route.fulfill({status: 404, body: 'missing'}); }
});
await m.goto(`https://zuhausebleiben-kompass.de/${SLUG}.html`, {waitUntil: 'networkidle'});
await m.waitForTimeout(500);
const overflow = await m.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
const imgH = await m.evaluate(() => {
  const i = document.querySelector('figure img, main img');
  return i ? Math.round(i.getBoundingClientRect().height) : -1;
});
const faqOk = await m.evaluate(() => {
  const ds = [...document.querySelectorAll('details')];
  return ds.length >= 6 && ds.every(d => d.textContent.length > 60);
});
const tableScroll = await m.evaluate(() => {
  const t = document.querySelector('.table-scroll');
  return t ? getComputedStyle(t).overflowX !== 'visible' : 'no-table';
});
const checklist = await m.evaluate(() => [...document.querySelectorAll('h2')].some(h => /checkliste/i.test(h.textContent)));
const tocStart = await m.evaluate(() => document.querySelectorAll('.article-toc ol').length);
const related = await m.evaluate(() => [...document.querySelectorAll('.related a')].map(a => a.getAttribute('href')));
const cta = await m.evaluate(() => [...document.querySelectorAll('.reader-actions a')].map(a => [a.getAttribute('data-cta-id'), a.getAttribute('href'), a.textContent.trim()]));
await m.screenshot({path: path.join(EV, 'mobile-390.png'), fullPage: true});
await b.close();

console.log(JSON.stringify({overflow, imgH, faqOk, tableScroll, checklist, tocOls: tocStart, related, cta}, null, 1));
const mobOk = overflow === 0 && faqOk && checklist && imgH > 150 && (tableScroll === true || tableScroll === 'no-table') && tocStart === 2;
console.log(svgOk && mobOk ? 'SVG+MOBILE: PASS' : 'SVG+MOBILE: FAIL');
process.exit(svgOk && mobOk ? 0 : 1);
