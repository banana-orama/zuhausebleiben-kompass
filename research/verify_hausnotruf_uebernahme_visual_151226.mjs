// Visual gates: hausnotruf-uebernahme-antrag.svg + Mobile-Check des neuen Artikels.
// 1) SVG-Datei direkt: alle text/rect/circle-Boxen vs. viewBox + pairwise text/text & rect/text-Overlap.
// 2) Mobile 390px: dist/hausnotruf-uebernahme-pflegekasse.html mit lokal gerouteten Assets
//    (LAUNCH-Build nutzt absolute Asset-URLs — Route.fulfill auf dist, nie Produktion).
import {chromium} from '@playwright/test';
import {readFileSync} from 'node:fs';
import {join} from 'node:path';

const ROOT = '/Users/mac/agentic-business/barrierefrei-leads';
const fails = [];
let n = 0;
const check = (label, ok) => { n++; if (!ok) { fails.push(label); console.log('FAIL ' + label); } };

const browser = await chromium.launch();

// --- Part 1: SVG geometry ---
{
  const page = await browser.newPage({viewport: {width: 1100, height: 900}});
  await page.goto('file://' + ROOT + '/assets/images/hausnotruf-uebernahme-antrag.svg');
  const boxes = await page.evaluate(() => {
    const vb = document.querySelector('svg').viewBox.baseVal;
    const out = {w: vb.width, h: vb.height, items: []};
    for (const el of document.querySelectorAll('text, rect, circle')) {
      const b = el.getBBox();
      const tag = el.tagName.toLowerCase();
      const label = tag === 'text' ? (el.textContent || '').slice(0, 50) : tag;
      out.items.push({tag, label, x: b.x, y: b.y, w: b.width, h: b.height});
    }
    return out;
  });
  const {w, h, items} = boxes;
  for (const it of items) {
    check(`SVG inside-VB ${it.tag}:${(it.label || '').slice(0, 30)}`,
      it.x >= -1 && it.y >= -1 && it.x + it.w <= w + 1 && it.y + it.h <= h + 1);
  }
  // pairwise overlap: text vs text, text vs circle (rects die als Bands fliehen dürfen sich mit Text überlappen — Band-Text ist Absicht)
  const texts = items.filter(i => i.tag === 'text' && !/^\s*\d+\s*$/.test(i.label)); // Nummern-Kreise: Text IM Kreis ist Design
  const circles = items.filter(i => i.tag === 'circle');
  const ov = (a, b) => Math.max(0, Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x)) *
                      Math.max(0, Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y)) > 4; // >4px² = echtes Overlap
  for (let i = 0; i < texts.length; i++) {
    for (let j = i + 1; j < texts.length; j++) {
      check(`SVG text/text-Overlap ${texts[i].label.slice(0, 25)} vs ${texts[j].label.slice(0, 25)}`, !ov(texts[i], texts[j]));
    }
    for (const c of circles) check(`SVG text/circle-Overlap ${texts[i].label.slice(0, 25)}`, !ov(texts[i], c));
  }
  try {
    await page.locator('svg').screenshot({path: ROOT + '/research/evidence/hausnotruf-uebernahme-151226/svg-full.png', timeout: 8000});
  } catch (e) {
    console.log('WARN svg screenshot skipped: ' + e.message.split('\n')[0]);
  }
  await page.close();
}

// --- Part 2: Mobile 390px ---
{
  const page = await browser.newPage({viewport: {width: 390, height: 844}});
  const dist = ROOT + '/dist';
  await page.route('**/assets/**', route => {
    const u = new URL(route.request().url());
    const p = u.pathname.replace(/^.*\/assets\//, 'assets/');
    try { route.fulfill({path: join(dist, p)}); } catch { route.fulfill({status: 404, body: 'missing'}); }
  });
  await page.goto('file://' + dist + '/hausnotruf-uebernahme-pflegekasse.html');
  await page.waitForTimeout(300);
  const m = await page.evaluate(() => ({
    overflow: document.scrollingElement.scrollWidth - document.documentElement.clientWidth,
    h1: document.querySelector('h1')?.textContent?.slice(0, 60),
    toc: document.querySelectorAll('.article-toc ol li').length,
    faq: document.querySelectorAll('details').length,
    figH: document.querySelector('figure img')?.getBoundingClientRect()?.height,
    textLen: document.body.textContent.length,
    extReqs: performance.getEntriesByType('resource'),
  }));
  console.log('Mobile figH:', Math.round(m.figH), '| ext non-asset:', m.extReqs.filter(r => !/zuhausebleiben-kompass\.de\/assets\//.test(r.name)).map(r => r.name).slice(0, 3));
  check('Mobile kein horizontales Overflow (<=0px)', m.overflow <= 0);
  check('Mobile H1 sichtbar', (m.h1 || '').includes('Kostenübernahme'));
  check('Mobile TOC-Einträge >= 8', m.toc >= 8);
  check('Mobile 5 FAQ-details', m.faq === 5);
  check('Mobile Figur gerendert (>=200px, nicht Alt-Box)', m.figH >= 200);
  check('Mobile keine externen Requests', m.extReqs.filter(r => !/zuhausebleiben-kompass\.de\/assets\//.test(r.name)).length === 0);
  // FAQ via textContent (details sind collapsed; innerText würde sie nicht liefern)
  const faqText = await page.evaluate(() => document.body.textContent.includes('Werden die 27 Euro direkt mit dem Anbieter abgerechnet'));
  check('Mobile FAQ-Text via textContent', faqText);
  await page.screenshot({path: ROOT + '/research/evidence/hausnotruf-uebernahme-151226/mobile-top.png'});
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.waitForTimeout(200);
  await page.screenshot({path: ROOT + '/research/evidence/hausnotruf-uebernahme-151226/mobile-bottom.png'});
  await page.close();
}

await browser.close();
console.log(`\nErgebnis: ${n - fails.length}/${n} PASS, ${fails.length} FAIL`);
process.exit(fails.length ? 1 : 0);
