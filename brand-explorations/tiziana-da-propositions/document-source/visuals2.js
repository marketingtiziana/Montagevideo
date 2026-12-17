/* stage 1: posts, avatar, highlights per DA · stage 2: Instagram profile mockups */
;(function () {
  const E = window.ENG, qs = new URLSearchParams(location.search), STAGE = +(qs.get('stage') || 1), ONLY = qs.get('dir')
  const items = [], add = (out, w, h, html, scale = 1) => items.push({ out, w, h, html, scale })
  for (const d of window.DAS2) {
    if (ONLY && d.id !== ONLY) continue
    const F = `propositions-fynovates/${d.id}-${d.slug}`
    if (STAGE === 1) {
      for (let i = 0; i < 12; i++) add(`${F}/post-${String(i + 1).padStart(2, '0')}.jpg`, 1080, i === 2 ? 1920 : 1440, window.DA2_POST(d, i))
      add(`${F}/avatar.jpg`, 800, 800, window.DA2_AVATAR(d))
      ;[0, 1, 2].forEach((k) => add(`${F}/highlight-${k + 1}.jpg`, 300, 300, window.DA2_HL(d, k)))
    } else {
      const posts = Array.from({ length: 12 }, (_, i) => `../${F}/post-${String(i + 1).padStart(2, '0')}.jpg`)
      add(`${F}/profil-instagram.png`, 600, 1700, `<div style="padding:20px">${E.igPhone(d, { avatar: `../${F}/avatar.jpg`, posts, reel: [2] }, [1, 2, 3].map((k, j) => [`../${F}/highlight-${k}.jpg`, ['À propos', 'Le cabinet', 'Le brief'][j]]))}</div>`, 2)
    }
  }
  document.getElementById('v').innerHTML = items.map((it) => `<div data-out="${it.out}" data-scale="${it.scale}" style="width:${it.w}px;height:${it.h}px;margin:0 0 20px">${it.html}</div>`).join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
