// Écrans + étiquettes -> PNG (textures pour Blender)
import {createRequire} from 'node:module'; const {chromium} = createRequire(import.meta.url)('playwright')
import fs from 'node:fs'; import path from 'node:path'; import {RACINE, cssLogos, src} from '../src/commun.mjs'
import ecrans from '../src/ecrans/ecrans.mjs'; import {etiquettes} from '../src/etiquettes/etiquettes.mjs'
const nav = await chromium.launch(); const tmp = path.join(RACINE,'src/.tmp.html')
for (const [dir, lot] of [['ecrans',ecrans],['etiquettes',etiquettes]]) for (const [n, e] of Object.entries(lot)) {
  const p = await nav.newPage({viewport:{width:e.w,height:e.h}, deviceScaleFactor: e.w<500?3:e.w<1500?2:1.5})
  fs.writeFileSync(tmp, `<!doctype html><meta charset=utf-8><link rel=stylesheet href="${src('fonts/fonts.css')}"><style>${e.css}${cssLogos}</style>${e.html}`)
  await p.goto('file://'+tmp); await p.evaluate(()=>document.fonts.ready); await p.screenshot({path:path.join(RACINE,'src',dir,n+'.png')}); await p.close()
}
fs.unlinkSync(tmp); await nav.close()
