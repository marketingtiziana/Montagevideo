/* stage 1 : 12 posts + avatar par DA · stage 2 : profil Instagram et planche de feed (grille complète) */
;(function () {
  const E = window.ENG, qs = new URLSearchParams(location.search), STAGE = +(qs.get('stage') || 1), ONLY = qs.get('dir')
  const items = [], add = (out, w, h, html, scale = 1) => items.push({ out, w, h, html, scale })
  const hl = (c, x) => `<div style="width:300px;height:300px;background:${c};display:flex;align-items:center;justify-content:center;font:500 90px 'Bodoni Moda';color:${c === '#0D082E' ? '#E7E4DD' : '#0D082E'}">${x}</div>`
  for (const d of window.DAR) {
    if (ONLY && d.id !== ONLY) continue
    const F = `propositions-palette-photo/${d.id}-${d.slug}`
    if (STAGE === 1) {
      window.DAR_POSTS(d).forEach((h, i) => add(`${F}/post-${String(i + 1).padStart(2, '0')}.jpg`, 1080, 1440, h))
      add(`${F}/avatar.jpg`, 800, 800, window.DAR_AVATAR(d))
      ;[['#0D082E', 'TC'], ['#E7E4DD', 'WP'], ['#D4B98C', '→']].forEach(([c, x], k) => add(`${F}/highlight-${k + 1}.jpg`, 300, 300, hl(c, x)))
    } else {
      const posts = Array.from({ length: 12 }, (_, i) => `../${F}/post-${String(i + 1).padStart(2, '0')}.jpg`)
      add(`${F}/profil-instagram.png`, 600, 1700, `<div style="padding:20px">${E.igPhone(d, { avatar: `../${F}/avatar.jpg`, posts, reel: [] }, [[`../${F}/highlight-1.jpg`, 'À propos'], [`../${F}/highlight-2.jpg`, 'Méthode'], [`../${F}/highlight-3.jpg`, 'Le cabinet']])}</div>`, 2)
      add(`${F}/planche-feed.jpg`, 1626, 2896, `<div style="display:grid;grid-template-columns:repeat(3,540px);gap:3px;background:#fff">${posts.map((p) => `<img src="${p}" style="width:540px;height:720px;display:block">`).join('')}</div>`)
    }
  }
  document.getElementById('v').innerHTML = items.map((it) => `<div data-out="${it.out}" data-scale="${it.scale}" style="width:${it.w}px;height:${it.h}px;margin:0 0 20px">${it.html}</div>`).join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
