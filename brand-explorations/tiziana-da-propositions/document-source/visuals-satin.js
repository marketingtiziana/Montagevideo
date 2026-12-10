;(function () {
  const E = window.ENG, v = window.BV, d = window.DAS.find((x) => x.id === 'D'), STAGE = +(new URLSearchParams(location.search).get('stage') || 1)
  const OUT = `plaquette-D-bleu-satin/${v.id}-${v.name.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z]+/g, '-')}/`, REL = '../' + OUT
  let items = []
  if (STAGE === 1) {
    for (let i = 0; i < 12; i++) items.push({ out: OUT + `post-${String(i + 1).padStart(2, '0')}.jpg`, w: 1080, h: i === 2 ? 1920 : 1440, scale: 1, html: window.RECOLOR(window.DA_POST(d, i)) })
    for (const it of window.D_ITEMS) if (!/eviter|calque|detourage|page-linkedin|profil/.test(it.out)) items.push({ ...it, out: OUT + it.out.split('/').pop(), html: window.RECOLOR(it.html.replaceAll('../propositions/D-graphite-studio/', REL)) })
  } else {
    const posts = Array.from({ length: 12 }, (_, i) => REL + `post-${String(i + 1).padStart(2, '0')}.jpg`)
    items = [{ out: OUT + 'profil-instagram.png', w: 600, h: 1700, scale: 2, html: `<div style="padding:20px">${E.igPhone(d, { avatar: REL + 'avatar.jpg', posts, reel: [2] }, [[REL + 'highlight-1.jpg', 'À propos'], [REL + 'highlight-2.jpg', 'Le cabinet'], [REL + 'highlight-3.jpg', 'Réflexions']])}</div>` },
      { out: OUT + 'page-linkedin.jpg', w: 1240, h: 1320, scale: 1, html: E.linkedinPage(d, { banner: REL + 'banniere-linkedin.jpg', avatar: REL + 'avatar.jpg', signHtml: `<img src="${REL}wordmark-2.jpg" style="width:100%;border-radius:8px">`, posts: [[REL + 'linkedin-post-2.jpg', 'Je préfère comprendre le problème avant de chercher la solution.', 'Réflexion'], [REL + 'linkedin-post-1.jpg', 'Une structure doit servir un projet, pas l’inverse.', 'Point de vue'], [REL + 'linkedin-post-3.jpg', 'Factures électroniques : réception obligatoire pour toutes les entreprises au 1er septembre 2026.', 'Actualité']] }) }]
  }
  document.getElementById('v').innerHTML = items.map((it) => `<div data-out="${it.out}" data-scale="${it.scale}" style="width:${it.w}px;height:${it.h}px;margin:0 0 20px">${it.html}</div>`).join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
