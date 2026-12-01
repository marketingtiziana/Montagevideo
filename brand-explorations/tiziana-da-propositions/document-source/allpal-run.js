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
  const TEX = {
    satin: `background:linear-gradient(118deg,rgba(255,255,255,0) 26%,rgba(255,255,255,.11) 42%,rgba(255,255,255,0) 56%),linear-gradient(64deg,rgba(0,0,0,0) 48%,rgba(${sh},.42) 68%,rgba(0,0,0,0) 84%),linear-gradient(90deg,rgba(0,0,0,0) 80%,${hex2(acc, 0.28)} 94%,${hex2(acc, 0.14)} 100%),radial-gradient(90% 70% at`,
    pinstripe: `background:repeating-linear-gradient(90deg,rgba(255,255,255,0) 0 22px,rgba(255,255,255,.07) 22px 24px),linear-gradient(90deg,rgba(${sh},.35),rgba(0,0,0,0) 20%,rgba(0,0,0,0) 80%,rgba(${sh},.35)),radial-gradient(90% 70% at`,
    diagonal: `background:linear-gradient(135deg,rgba(0,0,0,0) 0 9%,${hex2(acc, 0.9)} 9% 9.25%,rgba(0,0,0,0) 9.25% 100%),linear-gradient(135deg,rgba(0,0,0,0) 0 88%,${hex2(acc, 0.9)} 88% 88.25%,rgba(0,0,0,0) 88.25% 100%),linear-gradient(135deg,rgba(255,255,255,.05) 0 50%,rgba(0,0,0,.12) 50% 100%),radial-gradient(90% 70% at`,
  }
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
