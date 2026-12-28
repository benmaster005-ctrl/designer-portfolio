{
  const q = (s, e = document) => [...e.querySelectorAll(s)]
  // Défilement des pages : boutons et flèches du clavier
  for (const d of q('.doc')) {
    const p = d.querySelector('.pages'); if (!p) continue
    const va = s => { const w = p.firstElementChild.getBoundingClientRect().width + 18; p.scrollBy({left: s * w, behavior: 'smooth'}) }
    q('.fl', d).forEach(b => b.addEventListener('click', () => va(+b.dataset.s)))
    new ResizeObserver(() => q('.fl', d).forEach(b => b.hidden = p.clientWidth > 0 && p.scrollWidth <= p.clientWidth + 2)).observe(p)
    p.addEventListener('keydown', e => { if (e.key == 'ArrowRight' || e.key == 'ArrowLeft') { e.preventDefault(); va(e.key == 'ArrowRight' ? 1 : -1) } })
  }
  // Agrandissement
  const dia = document.querySelector('dialog')
  if (dia) {
    q('[data-zoom]').forEach(b => b.addEventListener('click', () => { const i = b.querySelector('img'), g = dia.querySelector('img'); g.src = i.currentSrc || i.src; g.alt = i.alt; g.className = i.width > i.height ? 'pay' : ''; dia.showModal(); dia.scrollTo(0, 0) }))
    dia.addEventListener('click', () => dia.close())
  }
  // Accueil : le prix du message est entouré, une flèche le mène à son étiquette sur le flyer
  const env = document.querySelector('.env')
  if (env) {
    const prix = env.querySelector('.bu b'), fl = env.querySelector('.rec img'), tr = env.querySelector('.tr'), [rond, trait, tete] = tr.children
    const trace = () => { const E = env.getBoundingClientRect(), r = prix.getBoundingClientRect(), F = fl.getBoundingClientRect(); if (!E.width) return
      const x = r.left - E.left + r.width/2, y = r.top - E.top + r.height/2, a = r.width/2 + 11, b = r.height*.62, X = F.left - E.left, Y = F.top - E.top
      rond.setAttribute('d', `M${x+a*.35} ${y-b*1.08}C${x-a*.7} ${y-b*1.3} ${x-a*1.25} ${y-b*.4} ${x-a*1.02} ${y+b*.25}C${x-a*.75} ${y+b*1.3} ${x+a*.85} ${y+b*1.25} ${x+a*1.05} ${y+b*.05}C${x+a*1.12} ${y-b*.9} ${x+a*.2} ${y-b*1.25} ${x-a*.35} ${y-b*.98}`)
      const sx = x + a + 12, sy = y - 4
      if (X > sx) { const tx = X + F.width*.482, ty = Y + F.height*.3, d = tx - sx, k = Math.min(1, F.width/590)
        trait.setAttribute('d', `M${sx} ${sy}C${sx+d*.44} ${sy-14} ${sx+d*.34} ${ty+12} ${tx} ${ty}`); tete.setAttribute('d', `M${tx-32*k} ${ty-20*k}L${tx} ${ty}L${tx-28*k} ${ty+23*k}`) }
      else { const tx = X + F.width*.905, ty = Y + F.height*.262, m = E.width + 6
        trait.setAttribute('d', `M${sx} ${sy}C${m} ${sy} ${m} ${sy+70} ${m} ${sy+130}L${m} ${ty-60}C${m} ${ty-14} ${m-6} ${ty} ${tx} ${ty}`); tete.setAttribute('d', `M${tx+15} ${ty-15}L${tx} ${ty}L${tx+17} ${ty+12}`) } }
    new ResizeObserver(trace).observe(env); document.fonts.ready.then(() => { trace(); new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { tr.classList.add('ok'); o.disconnect() } }).observe(prix) })
  }
  // Demande de devis : compose un message, n'envoie rien toute seule
  const f = document.getElementById('devis')
  if (f) {
    const v = n => f.elements[n].value.trim(), etat = document.getElementById('etat')
    const msg = () => [`Bonjour, je souhaite un devis.`, `Support : ${v('support')}`, v('entreprise') && `Entreprise : ${v('entreprise')}`, v('produit') && `À présenter : ${v('produit')}`, v('delai') && `Pour le : ${v('delai')}`, v('nom') && `Contact : ${v('nom')}`].filter(Boolean).join('\n')
    f.addEventListener('submit', async e => { e.preventDefault()
      try { await navigator.clipboard.writeText(msg()); etat.textContent = 'Message copié. Collez-le dans WhatsApp ou dans un e-mail.' } catch { etat.textContent = msg(); etat.style.whiteSpace = 'pre-line' } })
    const maj = () => { document.getElementById('msg').textContent = msg(); const t = encodeURIComponent(msg()); q('[data-wa]').forEach(a => a.href = `https://wa.me/${a.dataset.wa}?text=${t}`); q('[data-ma]').forEach(a => a.href = `mailto:${a.dataset.ma}?subject=${encodeURIComponent('Demande de devis')}&body=${t}`) }
    f.addEventListener('input', maj); maj()
  }
}
