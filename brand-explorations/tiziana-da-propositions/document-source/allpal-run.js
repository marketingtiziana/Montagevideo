/* DA D « bleu satin & or » appliquée à une proposition de ALLPAL (?v=p01…) : recolorage de fyno.js + fond satin
   (plis lumineux, drapé) ou rayure / filets diagonaux selon la proposition, + liseré du cadre. */
;(function () {
  const V = window.ALLPAL
  const v = V.find((x) => x.id === new URLSearchParams(location.search).get('v')) || V[0]
  window.BV = v
  const d = window.DAS.find((x) => x.id === 'D')
  d.grade = { f: v.grade }
  d.ring = v.word
  const sh = v.shadow, acc = v.frame || v.text
  const hex2 = (h, a) => { if (!/^#/.test(h)) return `rgba(255,255,255,${a})`; const n = parseInt(h.slice(1), 16); return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})` }
  let TEX = {
    satin: `background:linear-gradient(118deg,rgba(255,255,255,0) 26%,rgba(255,255,255,.11) 42%,rgba(255,255,255,0) 56%),linear-gradient(64deg,rgba(0,0,0,0) 48%,rgba(${sh},.42) 68%,rgba(0,0,0,0) 84%),linear-gradient(90deg,rgba(0,0,0,0) 80%,${hex2(acc, 0.28)} 94%,${hex2(acc, 0.14)} 100%),radial-gradient(90% 70% at`,
    pinstripe: `background:repeating-linear-gradient(90deg,rgba(255,255,255,0) 0 22px,rgba(255,255,255,.07) 22px 24px),linear-gradient(90deg,rgba(${sh},.35),rgba(0,0,0,0) 20%,rgba(0,0,0,0) 80%,rgba(${sh},.35)),radial-gradient(90% 70% at`,
    diagonal: `background:linear-gradient(135deg,rgba(0,0,0,0) 0 9%,${hex2(acc, 0.9)} 9% 9.25%,rgba(0,0,0,0) 9.25% 100%),linear-gradient(135deg,rgba(0,0,0,0) 0 88%,${hex2(acc, 0.9)} 88% 88.25%,rgba(0,0,0,0) 88.25% 100%),linear-gradient(135deg,rgba(255,255,255,.05) 0 50%,rgba(0,0,0,.12) 50% 100%),radial-gradient(90% 70% at`,
  }
  /* textures supplémentaires (bruit SVG en data URI : papier, cuir, plâtre, béton, marbre…) */
  const n0 = parseInt(String(v.bg).slice(1), 16), LIGHT = (0.299 * ((n0 >> 16) & 255) + 0.587 * ((n0 >> 8) & 255) + 0.114 * (n0 & 255)) / 255 > 0.55
  const INK = LIGHT ? '0.25 0.24 0.3' : '1 1 1'
  const noise = (fr, oct, a, type = 'fractalNoise', ink = INK) => { if (LIGHT) a = +(a * 0.5).toFixed(3); const [r, g, b] = ink.split(' '); const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="700" height="700"><filter id="n"><feTurbulence type="${type}" baseFrequency="${fr}" numOctaves="${oct}" seed="7" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 ${r} 0 0 0 0 ${g} 0 0 0 0 ${b} ${a} 0 0 0 0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>`; return `url('data:image/svg+xml,${encodeURIComponent(svg)}')` }
  const L = LIGHT ? 'rgba(13,8,46,' : 'rgba(255,255,255,', D = LIGHT ? 'rgba(13,8,46,' : 'rgba(0,0,0,'
  const end = 'radial-gradient(90% 70% at'
  Object.assign(TEX, {
    velours: `background:repeating-linear-gradient(90deg,${L}0) 0 40px,${L}.06) 70px,${D}.16) 110px,${L}0) 140px),${noise(0.9, 2, 0.08)},${end}`,
    cuir: `background:${noise(0.85, 3, 0.32, 'fractalNoise', LIGHT ? '0.05 0.03 0.18' : '0 0 0')},${noise(0.18, 2, 0.12)},radial-gradient(80% 90% at 50% 40%,rgba(255,255,255,.05),${D}.3)),${end}`,
    papier: `background:${noise(0.75, 2, 0.11)},${noise(0.035, 3, 0.09)},${end}`,
    lin: `background:repeating-linear-gradient(0deg,${L}.045) 0 1px,transparent 1px 5px),repeating-linear-gradient(90deg,${D}.05) 0 1px,transparent 1px 6px),${noise(0.6, 2, 0.08)},${end}`,
    grain: `background:${noise(1.6, 1, 0.2)},${end}`,
    marbre: `background:${noise('0.004 0.012', 5, 0.28, 'turbulence')},${noise(0.5, 2, 0.05)},${end}`,
    travertin: `background:repeating-linear-gradient(178deg,${L}0) 0 24px,${D}.10) 25px,${L}0) 31px),${noise(0.45, 4, 0.14)},${end}`,
    metal: `background:repeating-linear-gradient(90deg,${L}.05) 0 1px,transparent 1px 3px),${noise('0.002 0.8', 2, 0.16)},linear-gradient(100deg,${L}0) 30%,${L}.10) 48%,${L}0) 62%),${end}`,
    carbone: `background:repeating-linear-gradient(45deg,${L}.05) 0 6px,${D}.12) 6px 12px),repeating-linear-gradient(-45deg,${L}.04) 0 6px,${D}.10) 6px 12px),${end}`,
    platre: `background:${noise(0.012, 5, 0.2)},${noise(0.6, 2, 0.06)},${end}`,
    beton: `background:${noise(0.5, 3, 0.22)},${noise(0.05, 4, 0.1)},${end}`,
    denim: `background:repeating-linear-gradient(45deg,${L}.06) 0 2px,transparent 2px 7px),repeating-linear-gradient(-45deg,${D}.22) 0 1px,transparent 1px 6px),${noise(1.1, 2, 0.1)},${end}`,
    laque: `background:linear-gradient(165deg,${L}0) 18%,${L}.16) 30%,${L}0) 42%),linear-gradient(165deg,${L}0) 60%,${L}.07) 68%,${L}0) 76%),${end}`,
    guilloche: `background:repeating-radial-gradient(circle at 0% 100%,${L}0) 0 14px,${L}.07) 14px 15px),repeating-radial-gradient(circle at 100% 100%,${L}0) 0 14px,${L}.06) 14px 15px),${end}`,
    grille: `background:linear-gradient(${L}.07) 1px,transparent 1px) 0 0/72px 72px,linear-gradient(90deg,${L}.07) 1px,transparent 1px) 0 0/72px 72px,${end}`,
    trame: `background:radial-gradient(${L}.09) 28%,transparent 31%) 0 0/16px 16px,${end}`,
    artdeco: `background:repeating-conic-gradient(from -90deg at 50% 108%,${L}.06) 0 2deg,${L}0) 2deg 7deg),${end}`,
  })
  window.RECOLOR = (h) => {
    const dark = /^\s*<div style="position:relative;[^"]*background:#141414/.test(h)
    const W = dark ? v.wordDark : v.word
    if (dark) h = h.replace(/^(\s*<div style="position:relative;[^"]*background:)#141414/, `$1${v.darkBg || '#0D082E'}`)
    const map = [
      [/background:radial-gradient\(90% 70% at/g, TEX[v.texture] || TEX.satin],
      [/color:#141414;;background:rgba\(255,255,255,\.92\)/g, `color:${v.bandText};;background:${v.band}`],
      [/(background:#141414;[^"]*?)color:#FFFFFF/g, `$1color:${v.tagText}`],
      [/#a4a4a4/gi, v.c1], [/#6a6a6a/gi, v.c2], [/#4e4e4e/gi, v.c3], [/#7a7a7a/gi, v.bg], [/#5a5a5a/gi, v.tag],
      [/color:#141414/gi, 'color:' + v.text], [/#141414/gi, v.tag], [/#8a8a8a/gi, v.muted], [/#cfcfcf/gi, v.soft], [/#FFFFFF/g, W],
      [/rgba\(255,255,255,\.9[02]?\)/g, dark ? v.wordDark : v.ghost], [/rgba\(255,255,255,\.22\)/g, v.ghost.replace(/,[.\d]+\)$/, ',.25)')], [/rgba\(0,0,0,/g, `rgba(${v.shadow},`]]
    let out = map.reduce((x, [a, b]) => x.replace(a, b), h)
    if (v.frame) out = out.replace(/<\/div>\s*$/, `<div style="position:absolute;inset:28px;border:2px solid ${v.frame};pointer-events:none;z-index:5"></div></div>`)
    return out
  }
})()
