/* 12 posts DA D par proposition de couleurs (ALLPAL) */
;(function () {
  const v = window.BV, d = window.DAS.find((x) => x.id === 'D')
  const OUT = `${window.ALLPAL_OUT || 'plaquette-D-toutes-palettes'}/${v.id}/`
  const items = []
  for (let i = 0; i < 12; i++) items.push({ out: OUT + `post-${String(i + 1).padStart(2, '0')}.jpg`, w: 1080, h: i === 2 ? 1920 : 1440, html: window.RECOLOR(window.DA_POST(d, i)) })
  document.getElementById('v').innerHTML = items.map((it) => `<div data-out="${it.out}" data-scale="1" style="width:${it.w}px;height:${it.h}px;margin:0 0 20px">${it.html}</div>`).join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
