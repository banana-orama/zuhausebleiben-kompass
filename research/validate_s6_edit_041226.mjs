// Validate the patched article JSON parses and section 6 carries the new wording.
import { readFileSync } from 'node:fs';
const d = JSON.parse(readFileSync('content-ready/hausnotruf-kosten-anbieter-vergleich.json', 'utf8'));
const s6 = d.sections[6];
console.log('JSON OK, sections:', d.sections.length);
console.log('s6 heading:', s6.heading);
console.log('s6 p0:', s6.paragraphs[0]);
console.log('Kostenuebernahme occurrences:', JSON.stringify(d).match(/Kostenübernahme/g)?.length ?? 0);
console.log('em-dash in s6:', /—/.test(JSON.stringify(s6)) ? 'FAIL' : 'none');
