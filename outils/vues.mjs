// Vues à plat des supports : une par projet (s-*.jpg), les doubles pages des brochures et catalogues, et l'image d'accueil.
// À lancer après outils/supports.mjs.
import {createRequire} from 'node:module'; const {chromium} = createRequire(import.meta.url)('playwright')
import fs from 'node:fs'; import path from 'node:path'; import {RACINE} from '../src/commun.mjs'; import {projets, doubles} from '../src/site/contenu.mjs'
const im = (n, w, r = 210/297) => `<img src="file://${RACINE}/supports/${n}.jpg" style="width:${w}px;height:${Math.round(w/r)}px">`
const grille = {
  kaliso: ['fiche-1','brochure-4','brochure-2','brochure-5'], ondeva: ['brochure-3','brochure-6','brochure-4','brochure-5'], tanaboa: ['catalogue-4','catalogue-6','catalogue-3','catalogue-8'],
  batoka: ['fiches-1','fiches-2','catalogue-2','catalogue-5'], sevara: ['programme-1','brochure-3','brochure-2','brochure-4'] }
const vues = Object.entries(grille).map(([m, g]) => ['s-' + m, 2000, 1300, projets.find(p => p.id == m).fond, `<div class="l" style="gap:56px">${im(m + '-flyer-1', 806)}<div style="display:grid;grid-template-columns:386px 386px;gap:48px">${g.map(x => im(`${m}-${x}`, 386)).join('')}</div></div>`])
vues.push(['s-habilea', 2000, 1300, projets.find(p => p.id == 'habilea').fond, `<div class="l" style="gap:50px"><div>${im('habilea-flyer-1', 1230, 297/210)}<div style="display:flex;gap:42px;margin-top:46px">${[3,4,6].map(i => im('habilea-presentation-' + i, 382, 338/190)).join('')}</div></div><div style="display:grid;gap:46px">${im('habilea-fiche-1', 376)}${im('habilea-fiche-2', 376)}</div></div>`])
for (const [doc, [a, b]] of Object.entries(doubles)) vues.push(['d-' + doc, 1600, 1131, '#fff', `<div class="l" style="gap:0">${im(`${doc}-${a}`, 800)}${im(`${doc}-${b}`, 800)}</div>`])
const A = 612, g = 36
vues.push(['accueil', 2600, 1420, '#0E1B3D', `<div style="display:grid;grid-template-columns:repeat(4,${A}px);gap:${g}px;padding:22px 22px">${['kaliso','batoka','tanaboa','sevara'].map(m => im(m + '-flyer-1', A)).join('')}<div style="grid-column:span 2">${im('habilea-flyer-1', 2*A + g, 297/210)}</div>${im('ondeva-flyer-1', A)}${im('tanaboa-catalogue-8', A)}</div>`])
// La « photo » que le commerçant envoie, en haut de la page d'accueil
vues.push(['photo-client', 744, 424, '#b9b3a6', `<div style="width:744px;height:424px;background:#b9b3a6 url(file://${RACINE}/src/rendus/b-gamme.png) 46% 40%/860px;filter:saturate(.55) contrast(.86) brightness(.94)"></div>`])
const nav = await chromium.launch(), tmp = path.join(RACINE, 'src/.vues.html')
for (const [nom, w, h, fond, corps] of vues) { const p = await nav.newPage({viewport: {width: w, height: h}})
  fs.writeFileSync(tmp, `<!doctype html><style>*{margin:0;box-sizing:border-box}body{width:${w}px;height:${h}px;background:${fond};overflow:hidden}.l{height:100%;display:flex;align-items:center;justify-content:center}img{display:block;${nom.startsWith('d-') ? '' : 'box-shadow:0 2px 5px #0002,0 14px 34px #00000030'}}</style>${corps}`)
  await p.goto('file://' + tmp); await p.screenshot({path: path.join(RACINE, 'src/rendus', nom + '.jpg'), type: 'jpeg', quality: 90}); await p.close() }
fs.unlinkSync(tmp); await nav.close(); console.log('vues à plat :', vues.length)
