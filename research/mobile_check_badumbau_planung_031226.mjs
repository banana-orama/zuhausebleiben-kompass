// Mobile 390px check for the bad-umbau-barrierefrei Empf.5 update (LAUNCH dist build).
// Assets: launch builds use absolute production URLs -> route /assets/** to local dist.
import { chromium } from 'playwright';
const path = await import('path');

const ROOT = '/Users/mac/agentic-business/barrierefrei-leads';
const page0 = 'bad-umbau-barrierefrei.html';

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const distAssets = path.resolve(ROOT, 'dist/assets');
  await ctx.route('https://zuhausebleiben-kompass.de/assets/**', async (route) => {
    const url = new URL(route.request().url());
    const fsPath = distAssets + decodeURIComponent(url.pathname).replace('/assets', '');
    const { readFileSync } = await import('fs');
    try {
      const body = readFileSync(fsPath);
      const type = url.pathname.endsWith('.svg') ? 'image/svg+xml' : 'application/octet-stream';
      await route.fulfill({ status: 200, contentType: type, body });
    } catch {
      await route.fulfill({ status: 404, body: 'missing' });
    }
  });
  const page = await ctx.newPage();
  await page.goto('file://' + path.resolve(ROOT, 'dist', page0));
  await page.waitForTimeout(600);
  const r = await page.evaluate(() => {
    const doc = document.documentElement;
    const overflowX = Math.max(doc.scrollWidth - window.innerWidth, 0);
    const widest = [...document.querySelectorAll('body *')].map(e => {
      const b = e.getBoundingClientRect();
      return { tag: e.tagName, cls: (e.className || '').toString().slice(0, 30), right: Math.round(b.right) };
    }).filter(x => x.right > window.innerWidth + 1).slice(0, 8);
    const text = document.body.innerText;
    return {
      overflowX, widest,
      has: {
        doorRule: text.includes('Drehflügeltüren dürfen nicht ins Bad hinein schlagen'),
        pct2: text.includes('zugleich als Bewegungsfläche für das WC'),
        threeQ: (document.querySelector('section.faq')?.textContent || '').includes('Prüfen Sie drei Fragen, bevor Sie ein Angebot anfordern'),
        normText: text.includes('Abschnitt 5.5.2 der Fassung 2011-09'),
        tableNote: text.includes('Planungsgrundlagen des Bayerischen Staatsministeriums'),
        sources12: document.querySelectorAll('section.sources ol li').length === 12,
        stmb: text.includes('Planungsgrundlagen DIN 18040-1/-2'),
        supCites: document.querySelectorAll('sup.cite').length,
      },
    };
  });
  console.log(JSON.stringify(r, null, 1));
  const bad = r.overflowX > 0 || !r.has.doorRule || !r.has.pct2 || !r.has.threeQ ||
    !r.has.normText || !r.has.tableNote || !r.has.sources12 || !r.has.stmb;
  console.log(bad ? 'MOBILE CHECK: FAIL' : 'MOBILE CHECK: PASS');
  await page.screenshot({ path: ROOT + '/research/evidence/bad-umbau-planung-031226/mobile-390-top.png' });
  await browser.close();
  process.exit(bad ? 1 : 0);
})();
