// Mobile 390px check + table verify for the hausnotruf 7-Verband update (LAUNCH dist build).
// Assets: launch builds use absolute production URLs -> route /assets/** to local dist.
import { chromium } from 'playwright';
const path = await import('path');

const ROOT = '/Users/mac/agentic-business/barrierefrei-leads';
const page0 = 'hausnotruf-kosten-anbieter-vergleich.html';
const NEEDLES = [
  'Malteser', 'Johanniter', 'ASB', 'Caritas', 'Diakonie', 'AWO',
  'Grundsicherheit 27,00', '60,40', '64,90',
  'ab 27,00', '> 27 Euro monatlich', '54,99', 'Rhein-Hunsrück',
  '25,50', '21,50', '50,50', '60,50',
  'Der große Verbände', // should NOT exist (FAQ wording check below)
];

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
      return { tag: e.tagName, cls: (e.className || '').toString().slice(0, 30), right: Math.round(b.right), w: Math.round(b.width) };
    }).filter(x => x.right > window.innerWidth + 1).slice(0, 8);
    const text = document.body.innerText;
    return {
      overflowX, widest,
      has: {
        malteser: text.includes('Grundsicherheit 27,00'),
        johanniter: text.includes('ab 27,00'),
        drk: text.includes('> 27 Euro monatlich'),
        rhk: text.includes('54,99'),
        asb: text.includes('keine bundesweite Preisangabe'),
        caritas: text.includes('sehr unterschiedlich'),
        diakonie: text.includes('25,50'),
        awo: text.includes('60,50'),
        spanne: text.includes('27 bis 40 Euro'),
        faq: text.includes('Was kosten die Hausnotruf-Angebote der großen Verbände?'),
        sources: text.includes('Johanniter: Hausnotruf-Kosten'),
        tableRows: document.querySelectorAll('table tbody tr').length,
        supCites: document.querySelectorAll('sup.cite').length,
      },
      // scroll the provider table into view and measure visible width fit
      tableFits: (() => {
        const t = document.querySelector('.table-scroll');
        if (!t) return null;
        const b = t.getBoundingClientRect();
        return { left: Math.round(b.left), right: Math.round(b.right), vw: window.innerWidth };
      })(),
    };
  });
  console.log(JSON.stringify(r, null, 1));
  const bad = r.overflowX > 0 || !r.has.malteser || !r.has.johanniter || !r.has.drk ||
    !r.has.rhk || !r.has.asb || !r.has.caritas || !r.has.diakonie || !r.has.awo ||
    !r.has.spanne || !r.has.faq || !r.has.sources;
  console.log(bad ? 'MOBILE/TABLE CHECK: FAIL' : 'MOBILE/TABLE CHECK: PASS');
  await page.screenshot({ path: ROOT + '/research/hausnotruf-021226-mobile-top.png' });
  // screenshot of the provider table region
  const el = await page.$('.table-scroll');
  if (el) { await el.scrollIntoViewIfNeeded(); await page.waitForTimeout(300); await el.screenshot({ path: ROOT + '/research/hausnotruf-021226-table.png' }); }
  await browser.close();
  process.exit(bad ? 1 : 0);
})();
