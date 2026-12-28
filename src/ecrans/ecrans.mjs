// Écrans fictifs de l'application Kaliso (données d'exemple cohérentes entre elles)
import {logo, signe, fcfa} from '../commun.mjs'
const css = `*{box-sizing:border-box;margin:0}body{font-family:"Red Hat Display";color:#1B1024;background:#F5F1FC;-webkit-font-smoothing:antialiased}
.app{display:grid;grid-template-columns:236px 1fr;height:900px;width:1440px}
nav{background:#1B1024;color:#fff;padding:30px 20px;display:flex;flex-direction:column;gap:6px;font-size:16px;font-weight:600}
nav .logo{margin:0 10px 30px}nav a{padding:13px 16px;border-radius:10px;color:#CFC3DE}nav a.on{background:#CDBBFF;color:#1B1024}
nav p{margin-top:auto;font-size:14px;color:#CFC3DE;padding:0 14px;line-height:1.5}
main{padding:30px 36px;display:grid;gap:20px;align-content:start}header{display:flex;align-items:center;justify-content:space-between}h1{font-size:30px;font-weight:800;letter-spacing:-.02em}
.btn{background:#FF5B22;color:#fff;font-weight:700;padding:13px 22px;border-radius:10px;font-size:16px}
.k{display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:18px}.k>div,.c{background:#fff;border-radius:16px;padding:22px 24px}.k span{font-size:15px;font-weight:600;color:#6A5C7A}.k b{display:block;font-size:38px;font-weight:800;letter-spacing:-.03em;margin-top:6px}.k small{font-size:18px;font-weight:700}.k>div:first-child{background:#CDBBFF}.k>div:first-child span{color:#3b2a55}
.d{display:grid;grid-template-columns:1.35fr 1fr;gap:18px}h2{font-size:19px;font-weight:800;margin-bottom:14px}
.bars{display:flex;align-items:flex-end;gap:16px;height:196px}.bars div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;gap:8px;text-align:center;font-size:14px;font-weight:600;color:#6A5C7A;height:100%}.bars i{display:block;background:#CDBBFF;border-radius:7px 7px 0 0}.bars .on i{background:#FF5B22}
table{width:100%;border-collapse:collapse;font-size:16px;font-weight:500}td,th{padding:10px 0;border-top:1px solid #ECE5F6;text-align:left}th{border:0;font-size:14px;color:#6A5C7A;font-weight:600}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;font-weight:700}
.e{font-size:13px;font-weight:700;padding:4px 10px;border-radius:20px;background:#D9F3E5;color:#0E6B45}.e.a{background:#FFE3D8;color:#A8350B}
.s{display:grid;gap:15px}.s div{display:grid;grid-template-columns:1fr auto;font-size:16px;font-weight:600;row-gap:6px}.s u{grid-column:1/3;height:9px;background:#ECE5F6;border-radius:9px;text-decoration:none;position:relative;overflow:hidden}.s u i{position:absolute;inset:0 auto 0 0;background:#CDBBFF;border-radius:9px}.s .a u i{background:#FF5B22}.s .a span{color:#C63E0C}`
const nav = on => `<nav>${logo('kaliso','27px')}${['Tableau de bord','Ventes','Stock','Clients','Encaissements','Rapports'].map(x=>`<a class="${x==on?'on':''}">${x}</a>`).join('')}<p>Boutique Centre<br>Données d’exemple</p></nav>`
const jours = [['Lun',742],['Mar',910],['Mer',655],['Jeu',1048],['Ven',1190],['Sam',1284.5]]
const ventes = [['F-0412','Superette du Marché',384000,1],['F-0411','Restaurant Le Palmier',216500,0],['F-0410','Boutique Mère Jeanne',148000,1],['F-0409','Alimentation Bel Air',100000,0]]
const stock = [['Riz parfumé 25 kg',18,60,1],['Huile raffinée 5 L',142,180],['Sucre 1 kg',310,400],['Savon 400 g',22,120,1],['Lait en poudre 400 g',96,150]]
const barres = s => `<div class="s">${s.map(([n,q,m,a])=>`<div class="${a?'a':''}">${n}<span>${q}${a?' · bas':''}</span><u><i style="width:${q/m*100}%"></i></u></div>`).join('')}</div>`
export const bord = `<div class="app">${nav('Tableau de bord')}<main><header><h1>Samedi, à la fermeture</h1><span class="btn">Nouvelle vente</span></header>
<div class="k"><div><span>Vendu aujourd’hui</span><b>${fcfa(1284500)} <small>FCFA</small></b></div><div><span>Encaissé</span><b>${fcfa(968000)}</b></div><div><span>Reste à recouvrer</span><b style="color:#D9440F">${fcfa(316500)}</b></div></div>
<div class="d"><div class="c"><h2>Ventes de la semaine (milliers de FCFA)</h2><div class="bars">${jours.map(([j,v],i)=>`<div class="${i==5?'on':''}">${fcfa(Math.round(v))}<i style="height:${v/1284.5*78}%"></i>${j}</div>`).join('')}</div></div><div class="c"><h2>Niveau de stock</h2>${barres(stock)}</div></div>
<div class="c"><h2 style="margin-bottom:4px">Dernières factures</h2><table><tr><th>Facture</th><th>Client</th><th>Statut</th><th class="n">Montant (FCFA)</th></tr>${ventes.map(v=>`<tr><td>${v[0]}</td><td>${v[1]}</td><td><span class="e ${v[3]?'':'a'}">${v[3]?'Payée':'À recouvrer'}</span></td><td class="n">${fcfa(v[2])}</td></tr>`).join('')}</table></div></main></div>`
const lignes = [['Riz parfumé 25 kg',8,17500],['Huile raffinée 5 L',20,6200],['Sucre 1 kg',150,800]]
export const total = lignes.reduce((s,l)=>s+l[1]*l[2],0)
export const facture = `<div class="app">${nav('Ventes')}<main><header><h1>Facture F-0412</h1><span class="btn">Encaisser</span></header>
<div class="k" style="grid-template-columns:1.35fr 1fr"><div><span>Client</span><b>Superette du Marché</b></div><div><span>Total à payer</span><b>${fcfa(total)} <small>FCFA</small></b></div></div>
<div class="c"><table style="font-size:20px"><tr><th>Article</th><th class="n">Qté</th><th class="n">Prix unitaire</th><th class="n">Montant</th></tr>${lignes.map(l=>`<tr><td style="padding:26px 0">${l[0]}</td><td class="n">${l[1]}</td><td class="n">${fcfa(l[2])}</td><td class="n">${fcfa(l[1]*l[2])}</td></tr>`).join('')}</table></div>
<div class="d"><div class="c"><h2>Règlement</h2><div style="display:flex;gap:12px;font-weight:700;font-size:18px"><span style="flex:1;border:2px solid #ECE5F6;border-radius:12px;padding:20px">Espèces</span><span style="flex:1;border:3px solid #FF5B22;border-radius:12px;padding:19px">Mobile money</span><span style="flex:1;border:2px solid #ECE5F6;border-radius:12px;padding:20px">À crédit</span></div></div><div class="c"><h2>Effet sur le stock</h2>${barres([['Riz parfumé 25 kg',18,60,1],['Huile raffinée 5 L',142,180]])}</div></div></main></div>`
const mob = `*{box-sizing:border-box;margin:0}body{font-family:"Red Hat Display";color:#1B1024;background:#fff;width:390px;height:844px;overflow:hidden}
.t{padding:58px 24px 18px;display:flex;justify-content:space-between;align-items:center}h1{font-size:30px;font-weight:800;letter-spacing:-.025em}.l{padding:0 24px}
.l>div{display:grid;grid-template-columns:1fr auto;padding:17px 0;border-top:1px solid #ECE5F6;font-size:18px;font-weight:700;row-gap:4px}.l small{font-size:15px;color:#6A5C7A;font-weight:600}.l .a b{color:#D9440F}
.big{margin:0 24px 22px;background:#CDBBFF;border-radius:20px;padding:22px}.big b{display:block;font-size:40px;font-weight:800;letter-spacing:-.03em}.f{position:absolute;left:24px;right:24px;bottom:34px;background:#FF5B22;color:#fff;text-align:center;font-weight:800;font-size:20px;padding:20px;border-radius:16px}`
export const mobileStock = `<div class="t"><h1>Stock</h1>${signe.kaliso('30px')}</div><div class="big"><span style="font-weight:700">À réapprovisionner</span><b>2 articles</b></div><div class="l">${stock.map(s=>`<div class="${s[3]?'a':''}">${s[0]}<b>${s[1]}</b><small>Seuil d’alerte : ${[25,40,80,30,30][stock.indexOf(s)]}</small><small>en stock</small></div>`).join('')}</div><div class="f">Commander</div>`
export const mobileVente = `<div class="t"><h1>Encaisser</h1>${signe.kaliso('30px')}</div><div class="big"><span style="font-weight:700">Facture F-0412</span><b>${fcfa(total)} F</b></div><div class="l">${lignes.map(l=>`<div>${l[0]}<b>${fcfa(l[1]*l[2])}</b><small>${l[1]} × ${fcfa(l[2])}</small></div>`).join('')}<div style="border-top:3px solid #1B1024">Mobile money<b>${fcfa(total)}</b><small>Reste à payer</small><small>0</small></div></div><div class="f">Valider le paiement</div>`
export default {
  'k-bord': {html: bord, css, w:1440, h:900}, 'k-facture': {html: facture, css, w:1440, h:900},
  'k-m-stock': {html: mobileStock, css: mob, w:390, h:844}, 'k-m-vente': {html: mobileVente, css: mob, w:390, h:844},
}
