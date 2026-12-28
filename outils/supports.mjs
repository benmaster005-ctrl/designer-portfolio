// Compose les supports : HTML -> PDF écran, PDF imprimeur (fonds perdus 3 mm + traits de coupe), aperçus JPG
// Usage : node outils/supports.mjs [marque] [document] [--impression]
import {createRequire} from 'node:module'; const {chromium} = createRequire(import.meta.url)('playwright')
import fs from 'node:fs'; import path from 'node:path'; import {RACINE, cssLogos, src} from '../src/commun.mjs'
const [marque, voulu] = process.argv.slice(2).filter(a => !a.startsWith('--')); const impression = process.argv.includes('--impression')
const marques = marque ? [marque] : ['kaliso','ondeva','tanaboa','habilea','batoka','sevara']
const base = `*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{font-size:3.5mm;line-height:1.45;-webkit-font-smoothing:antialiased;font-kerning:normal}
.p{position:relative;overflow:hidden;break-after:page;background:#fff}.p>.i{position:absolute}.a{position:absolute}img{display:block;max-width:none}.cv{object-fit:cover}ul{list-style:none}table{border-collapse:collapse;width:100%}td,th{text-align:left;vertical-align:top}
.fic{font-size:2.3mm;line-height:1.35;opacity:.8}`
const fr = h => h.replace(/ ([?!:;»])/g, '\u00a0$1').replace(/« /g, '«\u00a0').replace(/6 00 00 00 00/g, '6\u00a000\u00a000\u00a000\u00a000').replace(/(\d) (FCFA|kg|g|ml|mm|h|V|VA|W|Mb\/s|m²|ports)(?![a-zé])/g, '$1\u00a0$2')
export const html = (m, d, b = 0) => { const u = d.u || 'mm', W = d.w + 2*b, H = d.h + 2*b, k = b ? 5 : 0
  const marques = b ? [0,1].flatMap(x => [0,1].flatMap(y => { const X = k+b+x*d.w, Y = k+b+y*d.h; return [`left:${x?X+b+.5:0}mm;top:${Y}mm;width:${k-.5}mm;height:.1mm`, `top:${y?Y+b+.5:0}mm;left:${X}mm;height:${k-.5}mm;width:.1mm`] })).map(s => `<i style="position:absolute;background:#000;${s}"></i>`).join('') : ''
  return `<!doctype html><html lang="fr"><meta charset="utf-8"><title>${d.titre}</title><link rel="stylesheet" href="${src('fonts/fonts.css')}"><style>${base}${cssLogos}
@page{size:${W+2*k}${u} ${H+2*k}${u};margin:0}.f{position:relative;width:${W+2*k}${u};height:${H+2*k}${u};break-after:page;overflow:hidden}.f>.p{position:absolute;left:${k}${u};top:${k}${u};width:${W}${u};height:${H}${u}}.p>.i{left:${b}${u};top:${b}${u};width:${d.w}${u};height:${d.h}${u}}
${m.css}</style><body>${d.pages.map(([cl, h]) => `<div class="f"><section class="p ${cl}"><div class="i">${fr(h)}</div></section>${marques}</div>`).join('')}</body></html>` }
if (import.meta.url === 'file://' + process.argv[1]) {
  const nav = await chromium.launch(); const out = path.join(RACINE, 'supports'); fs.mkdirSync(out, {recursive: true})
  await Promise.all(marques.map(async n => {
    const m = (await import(`../src/supports/${n}.mjs`)).default
    for (const d of m.docs) { if (voulu && d.id !== voulu) continue
      const px = d.u === 'px', mm = 96/25.4, W = px ? d.w : Math.round(d.w*mm), H = px ? d.h : Math.round(d.h*mm), tmp = path.join(RACINE, `src/.${n}-${d.id}.html`)
      const p = await nav.newPage({viewport: {width: W, height: H}, deviceScaleFactor: px ? 1 : 2}); fs.writeFileSync(tmp, html(m, d)); await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready)
      // Contrôle : aucun texte ne doit sortir de la page ni de sa boîte
      const pb = await p.evaluate(() => [...document.querySelectorAll('.p')].flatMap((s, i) => { const R = s.getBoundingClientRect(); return [...s.querySelectorAll('h1,h2,h3,p,li,td,th,span,b,small')].filter(e => e.childNodes.length && [...e.childNodes].some(c => c.nodeType == 3 && c.data.trim())).filter(e => { const g = document.createRange(); g.selectNodeContents(e); const r = g.getBoundingClientRect(); return !e.closest('.libre') && (r.left < R.left+4 || r.right > R.right-4 || r.top < R.top+4 || r.bottom > R.bottom-4) }).map(e => `p${i+1}: ${e.textContent.trim().slice(0,50)}`) }))
      if (pb.length) console.log(`! ${n}/${d.id}`, pb)
      for (let i = 0; i < d.pages.length; i++) { await p.evaluate(i => document.querySelectorAll('.f').forEach((f, k) => { f.style.display = k == i ? '' : 'none' }), i); await p.screenshot({path: path.join(out, `${n}-${d.id}-${i+1}.jpg`), type: 'jpeg', quality: 88}) }
      await p.evaluate(() => document.querySelectorAll('.f').forEach(f => { f.style.display = '' }))
      if (!px) { await p.pdf({path: path.join(out, `${n}-${d.id}.pdf`), preferCSSPageSize: true, printBackground: true})
        if (impression) { fs.mkdirSync(path.join(RACINE, 'impression'), {recursive: true}); fs.writeFileSync(tmp, html(m, d, 3)); await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.pdf({path: path.join(RACINE, 'impression', `${n}-${d.id}-fonds-perdus.pdf`), preferCSSPageSize: true, printBackground: true}) } }
      await p.close(); fs.unlinkSync(tmp) }
    console.log('ok', n) }))
  await nav.close()
}
