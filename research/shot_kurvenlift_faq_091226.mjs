// Screenshots: Kurvenlift FAQ-Bereich (h4-in-summary Optik) + TOC/Seitenkopf (Desktop 1280).
// LAUNCH-dist lokal (file://), keine optionalen Requests relevant (statisch).
import { chromium } from 'playwright';
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
await page.goto('file:///Users/mac/agentic-business/barrierefrei-leads/dist/treppenlift-kurvige-treppe.html');
await page.waitForLoadState('networkidle');
await page.evaluate(() => document.querySelector('.faq').scrollIntoView());
await page.waitForTimeout(300);
await page.screenshot({ path: 'research/evidence/kurvenlift-091226/faq-h4-desktop-091226.png' });
// FAQ aufklappen (2. Frage) für die Antwort-Optik
await page.evaluate(() => { document.querySelectorAll('.faq details')[1].open = true; });
await page.waitForTimeout(200);
await page.screenshot({ path: 'research/evidence/kurvenlift-091226/faq-h4-open-desktop-091226.png' });
await page.evaluate(() => document.querySelector('.article-toc').scrollIntoView());
await page.waitForTimeout(300);
await page.screenshot({ path: 'research/evidence/kurvenlift-091226/toc-16-desktop-091226.png' });
const h4Count = await page.evaluate(() => document.querySelectorAll('.faq summary h4').length);
console.log('faq summary h4 count:', h4Count);
await browser.close();
