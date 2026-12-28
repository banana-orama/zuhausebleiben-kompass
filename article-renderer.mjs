import {readFileSync,readdirSync} from 'node:fs';
import {join} from 'node:path';
const esc=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
// Inline-Links in Artikeldaten ([Label](/pfad.html)): nur whitelisted-intern, unbekannte Ziele brechen den Build.
const INLINE_LINK_HREFS=['/region/nordrhein-westfalen.html','/region/bayern.html','/treppenlift-zuschuss.html','/wohnumfeldverbesserung-beantragen.html','/treppenlift-mieten.html','/treppenlift-gebraucht-oder-neu.html','/bad-umbau-barrierefrei.html','/badumbau-kosten.html','/badumbau-angebote-vergleichen.html','/wanne-zur-dusche.html','/treppenlift-mietwohnung.html','/hausnotruf-uebernahme-pflegekasse.html','/pflegegrad-antrag-ablauf-fristen.html','/hausnotruf-fuer-paare.html','/treppenlift-kosten.html','/treppenlift-eigentumswohnung-weg.html','/treppenlift-aussentreppen-aussenlift.html','/treppenlift-steuerlich-absetzen.html','/treppenlift-mieten-oder-kaufen.html','/treppenlift-unserioese-anbieter.html','/hilfsmittel-dusch-wc-uebernahme.html','/badumbau-mietwohnung.html'];
const safeJson=d=>JSON.stringify(d).replace(/</g,'\\u003c');
function loadPartnerConfig(root){
 const p=process.env.PARTNER_LINKS_CONFIG||join(root,'data/partner-links.json');
 return JSON.parse(readFileSync(p,'utf8'));
}
// Redaktionelle Related-Link-Whitelist (data/cross-links.json): Ziele werden VOR dem Cluster-Pool
// gerendert; Gesamtliste bleibt 3. Unbekannte/self-Ziele brechen den Build (keine toten Links).
function loadCrossLinks(root){
 const p=process.env.CROSS_LINKS_CONFIG||join(root,'data/cross-links.json');
 return JSON.parse(readFileSync(p,'utf8'));
}
// Partner-Link-Map: rendert NUR Platzierungen zugelassener Partner mit echter Tracker-URL.
// active!=true, approved!=true oder fehlende URL => nichts im HTML (kein Platzhalter, kein erfundener Link).
// Widersprüche (URL ohne Zusage, Zusage ohne URL, unbekannte Slugs) brechen den Build.
function buildPartnerIndex(PC,slugs){
 const bySlug=new Map();
 if(!PC||PC.active!==true)return bySlug;
 const seen=new Set();
 for(const partner of (PC.partners||[])){
  if(partner.approved===true&&!(partner.placements||[]).length)throw Error('Approved partner '+(partner.id||'?')+' has no placements');
  for(const pl of (partner.placements||[])){
   if(!/^[a-z0-9_]+$/.test(pl.placement_id||''))throw Error('Invalid placement_id '+(pl.placement_id||'(missing)'));
   if(seen.has(pl.placement_id))throw Error('Duplicate placement_id '+pl.placement_id);
   seen.add(pl.placement_id);
   const list=pl.articles||[];
   if(!list.length)throw Error('Placement without articles '+pl.placement_id);
   for(const s of list)if(!slugs.has(s))throw Error('Placement '+pl.placement_id+' references unknown slug '+s);
   if(pl.url){
    if(partner.approved!==true)throw Error('Placement '+pl.placement_id+' has a URL but partner '+(partner.id||'?')+' is not approved');
    if(!/^https:\/\//.test(pl.url))throw Error('Placement '+pl.placement_id+' URL must be https');
    if(!pl.label||!pl.cta_text)throw Error('Placement '+pl.placement_id+' missing label/cta_text');
    for(const s of list){if(!bySlug.has(s))bySlug.set(s,[]);bySlug.get(s).push({partner,pl});}
   }else if(partner.approved===true){
    throw Error('Approved partner '+(partner.id||'?')+' placement '+pl.placement_id+' has no URL yet');
   }
  }
 }
 return bySlug;
}
export function renderArticles(root,base,closing){
 const url=p=>base.replace(/\/$/,'')+p;
 const articles=readdirSync(join(root,'content-ready')).filter(f=>f.endsWith('.json')).map(f=>JSON.parse(readFileSync(join(root,'content-ready',f),'utf8'))).filter(a=>a.status==='editorial-reviewed-preview');
 const slugs=new Set();
 for(const a of articles){
  if(slugs.has(a.slug)||!/^[a-z0-9-]+$/.test(a.slug))throw Error('Invalid/duplicate slug '+a.slug);slugs.add(a.slug);
  if(!a.sections?.length||a.sources?.length<2)throw Error('Missing content/source gate '+a.slug);
  if(!a.image?.src.startsWith('assets/images/'))throw Error('Invalid image '+a.slug);
  readFileSync(join(root,a.image.src));
 }
 const PC=loadPartnerConfig(root);
 const partnerBySlug=buildPartnerIndex(PC,slugs);
 const CL=loadCrossLinks(root);
 for(const [src,targets] of Object.entries(CL.links||{})){
  if(!slugs.has(src))throw Error('Cross-links config references unknown source slug '+src);
  for(const t of targets)if(t===src||!slugs.has(t))throw Error('Cross-links config invalid target '+src+' -> '+t);
 }
 return articles.map(a=>{
  const txt=s=>esc(s).replace(/\[([^\[\]]+)\]\((\/[a-z0-9\/\-]+\.html)\)/g,(m,label,href)=>{
   if(/^\d+$/.test(label))throw Error('Citation-style label in inline link '+a.slug+':'+m);
   if(!INLINE_LINK_HREFS.includes(href))throw Error('Unallowed inline link target '+a.slug+':'+href);
   return `<a href="${url(href)}">${label}</a>`;
  }).replace(/\[(\d+)\]/g,(m,n)=>{
   if(!a.sources[Number(n)-1])throw Error('Missing citation '+a.slug+':'+n);
   return `<sup class="cite"><a href="#source-${n}" aria-label="Quelle ${n}">[${n}]</a></sup>`;
  });
  const svg=readFileSync(join(root,a.image.src),'utf8');
  const dims=svg.match(/viewBox="0 0 (\d+) (\d+)"/);
  if(!dims)throw Error('Missing image dimensions '+a.slug);
  const figure=`<figure class="editorial-figure"><a href="${url('/'+a.image.src)}" aria-label="Illustration vergrößern"><img src="${url('/'+a.image.src)}" alt="${esc(a.image.alt)}" width="${dims[1]}" height="${dims[2]}" loading="lazy" decoding="async"></a><figcaption>${esc(a.image.caption)} <a href="${url('/'+a.image.src)}">Großansicht öffnen</a></figcaption></figure>`;
  const tocItems=a.sections.map((s,i)=>`<li><a href="#abschnitt-${i+1}">${esc(s.heading)}</a></li>`);
  const tocHalf=Math.ceil(tocItems.length/2);
  const toc=`<nav class="article-toc" aria-label="Inhaltsverzeichnis"><strong>In diesem Ratgeber</strong><div class="article-toc-cols"><ol>${tocItems.slice(0,tocHalf).join('')}</ol><ol start="${tocHalf+1}">${tocItems.slice(tocHalf).join('')}</ol></div></nav>`;
  const content=a.sections.map((s,i)=>`<section id="abschnitt-${i+1}"><h2>${esc(s.heading)}</h2>${(s.paragraphs||[]).map(p=>`<p>${txt(p)}</p>`).join('')}${s.bullets?`<ul class="checklist">${s.bullets.map(p=>`<li>${txt(p)}</li>`).join('')}</ul>`:''}${s.table?`<div class="table-scroll" role="region" aria-label="${esc(s.heading)} – Tabelle" tabindex="0"><table><thead><tr>${s.table.headers.map(h=>`<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${s.table.rows.map(row=>`<tr>${row.map(c=>`<td>${txt(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>${s.table&&s.table.note?`<span class="tbl-cap">${esc(s.table.note)}</span>`:''}`:''}${(s.paragraphs_after||[]).map(p=>`<p>${txt(p)}</p>`).join('')}</section>`).join('');
  const isBad=s=>s.includes('bad')||s.includes('wanne')||s.includes('dusche')||s.startsWith('wc');
  const isCare=s=>/^(hausnotruf|pflegegrad|hilfsmittel|rollator|verhinderungspflege|ueberbrueckungsbetrag|tuerbreiten|beleuchtung|wohnumfeld|wohnung-anpassen|wohnberatung)/.test(s);
  const isLift=s=>s.startsWith('treppenlift');
  const cluster=isBad(a.slug)?'bad':isCare(a.slug)?'care':'lift';
  const inCluster=x=>cluster==='bad'?(isBad(x.slug)||x.slug.includes('zuschuss')):cluster==='care'?isCare(x.slug):isLift(x.slug);
  const relatedPool=articles.filter(x=>x.slug!==a.slug).filter(inCluster);
  if(cluster==='care'&&relatedPool.length<3)for(const s of ['treppenlift-zuschuss','treppenlift-kosten']){const y=articles.find(x=>x.slug===s);if(y&&!relatedPool.includes(y))relatedPool.push(y);}
  const crossSlugs=(CL.links[a.slug]||[]).filter(s=>s!==a.slug);
  const ordered=[];const seenR=new Set([a.slug]);
  for(const s of [...crossSlugs,...relatedPool.map(x=>x.slug)]){if(!seenR.has(s)){seenR.add(s);ordered.push(s);}if(ordered.length===3)break;}
  const related=ordered.map(s=>articles.find(x=>x.slug===s));
  const checklistIndex=a.sections.findIndex(s=>/checkliste|fragenliste|angebotscheck|unterlagencheck|angebote vergleich|kostenaufstellung/i.test(s.heading));
  const checklistTarget='#abschnitt-'+(checklistIndex>=0?checklistIndex+1:1);
  const specialMap=[['bad-umbau-barrierefrei','/wanne-zur-dusche.html','Wannentausch planen'],['wanne-zur-dusche','/bad-umbau-barrierefrei.html','Badumbau planen'],['badumbau-angebote-vergleichen','/bad-umbau-barrierefrei.html','Badumbau planen'],['badumbau-kosten','/badumbau-angebote-vergleichen.html','Angebote mit Einzelpositionen vergleichen'],['badumbau-mietwohnung','/wohnumfeldverbesserung-beantragen.html','Wohnumfeld-Zuschuss beantragen'],['bodengleiche-dusche-altbau','/treppenlift-mietwohnung.html','Mietwohnung: Zustimmungen klären'],['treppenlift-firmen-vergleich','/treppenlift-kosten.html','Kosten vergleichen'],['treppenlift-angebote-vergleichen','/treppenlift-zuschuss.html','Zuschuss-Förderstatus prüfen'],['treppenlift-steuerlich-absetzen','/treppenlift-zuschuss.html','Pflegekassen-Zuschuss prüfen'],['treppenlift-schmale-treppe','/treppenlift-firmen-vergleich.html','Anbieter für Aufmaß vergleichen'],['treppenlift-maximalgewicht','/treppenlift-angebote-vergleichen.html','Angebote vergleichen'],['treppenlift-aussentreppen-aussenlift','/treppenlift-firmen-vergleich.html','Anbieter für Außenlift vergleichen'],['treppenlift-plattformlift-rollstuhllift','/treppenlift-firmen-vergleich.html','Anbieter für Rollstuhllifte vergleichen'],['treppenlift-sitzlift-oder-stehlift','/treppenlift-firmen-vergleich.html','Anbieter für Sitz- und Stehlifte vergleichen'],['pflegegrad-antrag-ablauf-fristen','/hilfsmittel-pflegekasse-uebernahme.html','Hilfsmittel-Kostenübernahme prüfen'],['hausnotruf-mobil-gps-unterwegs','/hausnotruf-kosten-anbieter-vergleich.html','Kosten & Anbieter vergleichen'],['hausnotruf-schluesselhinterlegung','/hausnotruf-kosten-anbieter-vergleich.html','Kosten & Anbieter vergleichen'],['hausnotruf-kuendigen','/hausnotruf-kosten-anbieter-vergleich.html','Kosten & Anbieter vergleichen'],['hausnotruf-angehoerige-einrichten','/hausnotruf-kosten-anbieter-vergleich.html','Kosten & Anbieter vergleichen'],['hausnotruf-alarm-ablauf','/hausnotruf-kosten-anbieter-vergleich.html','Kosten & Anbieter vergleichen'],['hausnotruf-smartwatch-als-ersatz','/hausnotruf-kosten-anbieter-vergleich.html','Kosten & Anbieter vergleichen'],['hausnotruf-fuer-paare','/hausnotruf-kosten-anbieter-vergleich.html','Hausnotruf-Anbieter vergleichen'],['hausnotruf-uebernahme-pflegekasse','/hausnotruf-kosten-anbieter-vergleich.html','Kosten & Anbieter vergleichen'],['treppenlift-unserioese-anbieter','/treppenlift-angebote-vergleichen.html','Angebote sauber vergleichen'],['treppenlift-foerderung-ohne-pflegegrad','/treppenlift-zuschuss.html','Pflegekasse & KfW prüfen'],['wohnumfeldverbesserung-beantragen','/treppenlift-zuschuss.html','Förderlandschaft im Überblick'],['wohnung-anpassen-nach-krankenhausentlassung','/wohnumfeldverbesserung-beantragen.html','Wohnumfeld-Zuschuss beantragen'],['rollator-auswahl-passform-kosten','/hilfsmittel-pflegekasse-uebernahme.html','Kostenübernahme prüfen'],['rollator-versicherung-haftpflicht','/rollator-auswahl-passform-kosten.html','Rollator richtig auswählen'],['hilfsmittel-dusch-wc-uebernahme','/hilfsmittel-pflegekasse-uebernahme.html','Hilfsmittel-Grundlagen nachlesen'],['treppenlift-finanzierung','/treppenlift-zuschuss.html','Zuschuss bis 4.180 Euro zuerst prüfen'],['treppenlift-aufmass-termin','/treppenlift-firmen-vergleich.html','Anbieter für Aufmaß vergleichen'],['treppenlift-eigentumswohnung-weg','/treppenlift-firmen-vergleich.html','Anbieter für den Einbau vergleichen'],['treppenlift-mieten-oder-kaufen','/treppenlift-firmen-vergleich.html','Miet- und Kaufangebote vergleichen'],['wohnberatung-anlaufstellen','/wohnumfeldverbesserung-beantragen.html','Wohnumfeld-Zuschuss beantragen'],['ueberbrueckungsbetrag-pflegekasse','/verhinderungspflege-tagespflege-ueberblick.html','Verhinderungspflege und Tagespflege im Überblick'],['treppenlift-wartung-kosten','/treppenlift-firmen-vergleich.html','Angebote mit Wartungskosten vergleichen'],['wc-hoeher-setzen','/badumbau-angebote-vergleichen.html','Angebote für den WC-Umbau vergleichen']];
  const hit=specialMap.find(([s])=>a.slug===s);
  const cmp=hit?[hit[1],hit[2]]:cluster==='bad'?['/treppenlift-zuschuss.html','Förderung prüfen']:cluster==='care'?['/pflegegrad-antrag-ablauf-fristen.html','Pflegegrad-Antrag vorbereiten']:['/treppenlift-firmen-vergleich.html','Anbieter prüfen'];
  const earlyCTA=`<div class="reader-actions" aria-label="Nächste Schritte"><a class="button" href="${checklistTarget}" data-cta-id="checklist_top" data-content-id="${esc(a.slug)}">${checklistIndex>=0?'Zur Checkliste':'Entscheidungshilfe lesen'}</a><a class="text-link" href="${url(cmp[0])}" data-cta-id="compare_top" data-content-id="${esc(a.slug)}">${cmp[1]} →</a></div>`;
  const endCTA=`<aside class="next-step" aria-label="Ihr nächster Schritt"><span class="eyebrow">Gut vorbereitet weitergehen</span><h2>Nutzen Sie die Checkliste für Ihr Gespräch.</h2><p>Halten Sie offene Fragen fest und vergleichen Sie den schriftlichen Leistungsumfang. Unser Portal vermittelt selbst keine Anfragen an Fachbetriebe; gekennzeichnete Partnerplatzierungen finden Sie, sofern geschaltet, am Seitenende.</p><div class="reader-actions"><button class="button" type="button" onclick="window.print()" data-cta-id="print_bottom" data-content-id="${esc(a.slug)}">Checkliste mit Ratgeber drucken</button><a class="text-link" href="mailto:anfragen@zuhausebleiben-kompass.de?subject=${encodeURIComponent('Frage zum Ratgeber: '+a.h1)}" data-cta-id="editorial_contact" data-content-id="${esc(a.slug)}">Frage zum Ratgeber senden →</a></div><p class="fine">Redaktioneller Kontakt, keine Notfallhilfe oder persönliche Fachberatung. Bitte keine Gesundheitsdaten oder vertrauliche Unterlagen per E-Mail senden.</p></aside>`;
  const partnerBlocks=(partnerBySlug.get(a.slug)||[]).map(({partner,pl})=>`<aside class="partner-cta" data-partner-placement="${esc(pl.placement_id)}"><span class="eyebrow">Anzeige · Kooperation mit ${esc(partner.name)}</span><h2>${esc(pl.label)}</h2>${pl.subline?`<p>${esc(pl.subline)}</p>`:''}<div class="reader-actions"><a class="button" href="${esc(pl.url)}" rel="sponsored noopener" target="_blank" data-cta-id="partner_${esc(partner.id)}" data-placement-id="${esc(pl.placement_id)}" data-content-id="${esc(a.slug)}">${esc(pl.cta_text)} →</a></div><p class="fine">Partnerlink (Anzeige): Beim Klick verlassen Sie unser Angebot und gelangen zum Anbieter. Wir können bei einer anschließenden Anfrage eine Vergütung erhalten. Die Entscheidung bleibt Ihre.</p></aside>`).join('');
  const faqSchema=a.faqs.length?{'@type':'FAQPage','mainEntity':a.faqs.map(f=>({'@type':'Question','name':f.question.replace(/\[\d+\]/g,'').trim(),'acceptedAnswer':{'@type':'Answer','text':f.answer.replace(/\[\d+\]/g,'').trim()}}))}:null;
  const lastChecked=a.sources.reduce((m,s)=>s.checked_at>m?s.checked_at:m,a.sources[0].checked_at);
  const SCHEMA_CTX='https:'+'//'+['schema','org'].join('.')+'/';const schema={'@context':SCHEMA_CTX,'@graph':[{'@type':'Article','headline':a.h1,'description':a.description,'url':url('/'+a.slug+'.html'),'image':[url('/assets/images/og-zuhausebleiben-kompass.png'),url('/'+a.image.src)],'inLanguage':'de','datePublished':lastChecked,'dateModified':lastChecked,'author':{'@type':'Organization','name':'ZuhauseBleiben Kompass','url':url('/')},'publisher':{'@type':'Organization','name':'ZuhauseBleiben Kompass','url':url('/')}},{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Startseite','item':url('/')},{'@type':'ListItem','position':2,'name':a.h1,'item':url('/'+a.slug+'.html')}]}]};
  if(faqSchema)schema['@graph'].push(faqSchema);
  return {path:a.slug+'.html',title:a.title+' — ZuhauseBleiben Kompass',desc:a.description,body:`<article><a class="fine" href="${url('/')}">Startseite / Ratgeber</a><h1>${esc(a.h1)}</h1><p class="article-meta">Herausgeber: <a href="${url('/impressum.html')}">Tobias Batke</a> · Mit KI-Unterstützung erstellt · Quellenstand: ${esc(a.sources[0].checked_at)}</p>${(Array.isArray(a.intro)?a.intro:[a.intro]).map(p=>`<p class="lead">${txt(p)}</p>`).join('')}<p class="fine">Allgemeine Orientierung, keine persönliche technische, medizinische oder rechtliche Beratung. Gekennzeichnete Partnerplatzierungen, sofern auf dieser Seite vorhanden, finden Sie am Seitenende.</p>${earlyCTA}${toc}${figure}${content}${endCTA}${partnerBlocks}<section class="faq"><h2>Häufige Fragen</h2>${a.faqs.map(f=>`<details><summary><h4>${esc(f.question)}</h4></summary><p>${txt(f.answer)}</p></details>`).join('')}</section><section class="sources"><h2>Quellen und Anbieterangaben</h2><p class="fine">Herstellerquellen beschreiben deren eigene Angebote; sie sind kein unabhängiger Produkttest.</p><ol>${a.sources.map((s,i)=>`<li id="source-${i+1}"><a href="${esc(s.url)}">${esc(s.title.replace(/^\[\d+\]\s*/,''))}</a><span class="fine"> — geprüft ${esc(s.checked_at)}</span></li>`).join('')}</ol></section><section class="related"><h2>Passend dazu</h2><ul>${related.map(r=>`<li><a href="${url('/'+r.slug+'.html')}">${esc(r.h1)}</a></li>`).join('')}</ul></section><button class="print-button" type="button" onclick="window.print()">Ratgeber &amp; Checklisten drucken</button></article>${closing}<script type="application/ld+json">${safeJson(schema)}</script>`};
 });
}
