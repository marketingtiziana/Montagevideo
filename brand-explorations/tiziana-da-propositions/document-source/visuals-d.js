;(function () {
  const E = window.ENG, d = window.DAS.find((x) => x.id === 'D'), STAGE = +(new URLSearchParams(location.search).get('stage') || 1)
  const V = '../plaquette-D-graphite-studio/visuels/', P = (i) => `../propositions/D-graphite-studio/post-${String(i + 1).padStart(2, '0')}.jpg`
  let items = window.D_ITEMS
  if (STAGE === 2) {
    const posts = Array.from({ length: 12 }, (_, i) => P(i))
    items = [
      { out: 'plaquette-D-graphite-studio/visuels/profil-instagram.png', w: 600, h: 1700, scale: 2, html: `<div style="padding:20px">${E.igPhone(d, { avatar: V + 'avatar.jpg', posts, reel: [2] }, [[V + 'highlight-1.jpg', 'À propos'], [V + 'highlight-2.jpg', 'Le cabinet'], [V + 'highlight-3.jpg', 'Réflexions']])}</div>` },
      { out: 'plaquette-D-graphite-studio/visuels/page-linkedin.jpg', w: 1240, h: 1320, scale: 1, html: E.linkedinPage(d, { banner: V + 'banniere-linkedin.jpg', avatar: V + 'avatar.jpg', signHtml: `<img src="${V}wordmark-2.jpg" style="width:100%;border-radius:8px">`, posts: [[V + 'linkedin-post-2.jpg', 'Je préfère comprendre le problème avant de chercher la solution. Ce que cela change dans la manière d’accompagner un entrepreneur.', 'Réflexion'], [V + 'linkedin-post-1.jpg', 'Une structure doit servir un projet, pas l’inverse.', 'Point de vue'], [V + 'linkedin-post-3.jpg', 'Factures électroniques : réception obligatoire pour toutes les entreprises au 1er septembre 2026.', 'Actualité']] }) },
    ]
  }
  document.getElementById('v').innerHTML = items.map((it) => `<div data-out="${it.out}" data-scale="${it.scale}" style="width:${it.w}px;height:${it.h}px;margin:0 0 20px">${it.html}</div>`).join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
