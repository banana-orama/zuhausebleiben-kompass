// Mobile 390px check (30.12.2026 Citability-Pass): geänderter Wartungs-Ratgeber,
// 13 Sektionen, TOC-Hälften start=8, keine Seiten-Overflow, SVG-Attribute, FAQ per textContent lesbar.
import {chromium} from '@playwright/test';
const b = await chromium.launch();
const page = await b.newPage({viewport: {width: 390, height: 844}});
await page.goto('file:///Users/mac/agentic-business/barrierefrei-leads/dist/treppenlift-wartung-kosten.html');
const t = await page.evaluate(() => {
  const sections = document.querySelectorAll('section[id^="abschnitt-"]').length;
  const tocStart = document.querySelector('.article-toc-cols ol[start]')?.getAttribute('start');
  const img = document.querySelector('img[src*="wartung-jahr"]');
  const faqText = [...document.querySelectorAll('.faq details')].map(d => d.textContent.replace(/\s+/g, ' ').trim());
  const headings = [...document.querySelectorAll('section h2')].map(h => h.textContent.trim());
  return {
    sections,
    tocStart,
    pageOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
    imgHasSize: !!img && img.hasAttribute('width') && img.hasAttribute('height'),
    faqCount: faqText.length,
    faqAkkuImInhalt: faqText.some(x => x.includes('100 bis 400 €')),
    headingFrageFormen: headings.filter(h => h.includes('?')).length,
  };
});
console.log(JSON.stringify(t, null, 1));
const ok = t.sections === 13 && t.tocStart === '8' && !t.pageOverflow && t.imgHasSize && t.faqCount === 6 && t.faqAkkuImInhalt;
console.log(ok ? 'MOBILE PASS 390px' : 'MOBILE FAIL');
await b.close();
process.exit(ok ? 0 : 1);
