import fs from 'node:fs'; import path from 'node:path'; import {fileURLToPath} from 'node:url'
export const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
export const src = p => 'file://' + path.join(RACINE, 'src', p)
export const photo = n => src(`photos/${n}.jpg`)
export const rendu = n => src(`rendus/${n}`)
export const fcfa = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0')
export const FICTIF = 'Projet conceptuel réalisé à des fins de démonstration. Marque fictive, non associée à un client réel.'
// Logos : signes simples, dessinés pour ces marques fictives, colorés par currentColor / --a
const svg = (vb, d, h) => `<svg viewBox="0 0 ${vb}" style="height:${h};width:auto;display:block" aria-hidden="true">${d}</svg>`
export const signe = {
  kaliso: (h='1em') => svg('40 40', `<rect x="2" y="2" width="9" height="36" rx="1.5" fill="currentColor"/><path d="M15 20 28 2h11L26 20z" fill="currentColor"/><path d="M15 20h11l13 18H28z" fill="var(--a,#FF5B22)"/>`, h),
  ondeva: (h='1em') => svg('40 40', `<g fill="none" stroke="currentColor" stroke-width="5"><path d="M37 20a17 17 0 1 1-17-17"/><path d="M29 20a9 9 0 1 1-9-9" /></g><circle cx="33" cy="7" r="5" fill="var(--a,#FF5470)"/>`, h),
  tanaboa: (h='1em') => svg('40 40', `<circle cx="20" cy="20" r="19" fill="currentColor"/><path d="M8 29C8 15 17 7 32 8c1 15-7 24-21 23" fill="var(--a,#F6B80C)"/><path d="M7 33C13 24 19 18 27 13" stroke="currentColor" stroke-width="2.6" fill="none" stroke-linecap="round"/>`, h),
  habilea: (h='1em') => svg('32 40', `<path d="M2 40V16a14 14 0 0 1 28 0v24h-7V16a7 7 0 0 0-14 0v24z" fill="currentColor"/><rect x="13" y="26" width="6" height="14" fill="var(--a,#E39A2D)"/>`, h),
  batoka: (h='1em') => svg('40 40', `<path d="M2 2h20v16H2z" fill="currentColor"/><path d="M2 22h36v16H2z" fill="currentColor"/><path d="M26 2h12v16H26z" fill="var(--a,#1448FF)"/>`, h),
  sevara: (h='1em') => svg('40 40', `<path d="M2 28h10v10H2zM15 16h10v22H15z" fill="currentColor"/><path d="M28 2h10v36H28z" fill="var(--a,#FFC31A)"/>`, h),
}
const noms = {kaliso:'Kaliso',ondeva:'Ondeva',tanaboa:'Tanaboa',habilea:'Habiléa',batoka:'Batoka',sevara:'Sevara'}
export const logo = (m, taille='6mm', extra='') => `<span class="logo logo-${m}" style="font-size:${taille};${extra}">${signe[m]('1em')}<b>${noms[m]}</b></span>`
export const cssLogos = `.logo{display:inline-flex;align-items:center;gap:.38em;line-height:1;white-space:nowrap}.logo b{font-weight:inherit;font-size:1.08em}
.logo-kaliso{font-family:"Red Hat Display";font-weight:800;letter-spacing:-.035em}.logo-ondeva{font-family:Sora;font-weight:600;letter-spacing:-.05em}
.logo-tanaboa{font-family:Caprasimo;font-weight:400}.logo-habilea{font-family:Jost;font-weight:400;letter-spacing:.02em}
.logo-batoka{font-family:"Barlow Condensed";font-weight:700;font-size:1em}.logo-batoka b{font-size:1.35em;letter-spacing:-.01em}.logo-sevara{font-family:Lexend;font-weight:700;letter-spacing:-.045em}`
export const existe = p => fs.existsSync(path.join(RACINE, p))
