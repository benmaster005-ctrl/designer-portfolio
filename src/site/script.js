{
  const q = (s, e = document) => [...e.querySelectorAll(s)]
  // Défilement des pages : boutons et flèches du clavier
  for (const d of q('.doc')) {
    const p = d.querySelector('.pages'); if (!p) continue
    const va = s => { const w = p.firstElementChild.getBoundingClientRect().width + 18; p.scrollBy({left: s * w, behavior: 'smooth'}) }
    q('.fl', d).forEach(b => b.addEventListener('click', () => va(+b.dataset.s)))
    p.addEventListener('keydown', e => { if (e.key == 'ArrowRight' || e.key == 'ArrowLeft') { e.preventDefault(); va(e.key == 'ArrowRight' ? 1 : -1) } })
  }
  // Agrandissement
  const dia = document.querySelector('dialog')
  if (dia) {
    q('[data-zoom]').forEach(b => b.addEventListener('click', () => { const i = b.querySelector('img'), g = dia.querySelector('img'); g.src = i.currentSrc || i.src; g.alt = i.alt; dia.showModal() }))
    dia.addEventListener('click', () => dia.close())
  }
  // Demande de devis : compose un message, n'envoie rien toute seule
  const f = document.getElementById('devis')
  if (f) {
    const v = n => f.elements[n].value.trim(), etat = document.getElementById('etat')
    const msg = () => [`Bonjour, je souhaite un devis.`, `Support : ${v('support')}`, v('entreprise') && `Entreprise : ${v('entreprise')}`, v('produit') && `À présenter : ${v('produit')}`, v('delai') && `Pour le : ${v('delai')}`, v('nom') && `Contact : ${v('nom')}`].filter(Boolean).join('\n')
    f.addEventListener('submit', async e => { e.preventDefault()
      try { await navigator.clipboard.writeText(msg()); etat.textContent = 'Message copié. Collez-le dans WhatsApp ou dans un e-mail.' } catch { etat.textContent = msg(); etat.style.whiteSpace = 'pre-line' } })
    const maj = () => { const t = encodeURIComponent(msg()); q('[data-wa]').forEach(a => a.href = `https://wa.me/${a.dataset.wa}?text=${t}`); q('[data-ma]').forEach(a => a.href = `mailto:${a.dataset.ma}?subject=${encodeURIComponent('Demande de devis')}&body=${t}`) }
    f.addEventListener('input', maj); maj()
  }
}
