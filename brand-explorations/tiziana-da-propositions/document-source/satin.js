/* DA D « Graphite studio » déclinée en bleu satin et or : même grammaire, nouvelles couleurs.
   Palette fournie : bleu nuit #061125 (ombres), bleu marine #1F2D4B (dominante), bleu satin #1D2942 (reflets),
   bandeau #0E1220, or rosé #E5B08A (titres), or du drapé #B1856A, liseré du cadre #9F7F71. */
;(function () {
  const P = { nuit: '#061125', marine: '#1F2D4B', satin: '#1D2942', bandeau: '#0E1220', rose: '#E5B08A', drape: '#B1856A', lisere: '#9F7F71' }
  const V = (window.SATIN = [
    { id: 's1', name: 'Satin nuit', desc: 'Photos en monochrome bleuté, mots géants en or rosé, liseré or : la plus fidèle à la palette, très unifiée.', c1: '#2A3B60', c2: P.marine, c3: P.nuit, bg: P.marine, tag: P.bandeau, dark: P.nuit, text: P.drape, muted: P.lisere, soft: '#C9B8AE', word: P.rose, ghost: 'rgba(229,176,138,.95)', shadow: '2,6,16', frame: true, grade: 'grayscale(1) sepia(.3) hue-rotate(180deg) saturate(1.25) contrast(1.08) brightness(.98)' },
    { id: 's2', name: 'Marine & or', desc: 'Photos en noir et blanc réchauffé (tons dorés) sur fond marine : Tiziana se détache davantage du fond.', c1: '#2A3B60', c2: P.marine, c3: P.nuit, bg: P.marine, tag: P.bandeau, dark: P.nuit, text: P.drape, muted: P.lisere, soft: '#C9B8AE', word: P.rose, ghost: 'rgba(229,176,138,.95)', shadow: '2,6,16', frame: true, grade: 'grayscale(1) sepia(.5) saturate(1.05) contrast(1.06) brightness(1.04)' },
    { id: 's3', name: 'Nuit couleur', desc: 'Fond plus profond, photos en couleur naturelle légèrement adoucie : la plus vivante et la plus « réelle ».', c1: P.marine, c2: P.satin, c3: P.nuit, bg: P.satin, tag: P.bandeau, dark: P.nuit, text: P.drape, muted: P.lisere, soft: '#C9B8AE', word: P.rose, ghost: 'rgba(229,176,138,.95)', shadow: '2,6,16', frame: true, grade: 'saturate(.8) contrast(1.04) brightness(1.02)' },
  ])
  window.SATIN_PAL = P
  const v = V.find((x) => x.id === new URLSearchParams(location.search).get('v')) || V[0]
  window.BV = v
  const d = window.DAS.find((x) => x.id === 'D')
  d.grade = { f: v.grade }
  d.ring = P.rose
  /* fond satin : plis lumineux en diagonale, ombre, drapé or à droite, par-dessus le dégradé studio */
  const satin = `background:linear-gradient(118deg,rgba(255,255,255,0) 26%,rgba(150,175,225,.13) 42%,rgba(255,255,255,0) 56%),linear-gradient(64deg,rgba(0,0,0,0) 48%,rgba(6,17,37,.45) 68%,rgba(0,0,0,0) 84%),linear-gradient(90deg,rgba(177,133,106,0) 80%,rgba(177,133,106,.32) 94%,rgba(229,176,138,.18) 100%),radial-gradient(90% 70% at`
  const map = [[/background:radial-gradient\(90% 70% at/g, satin], [/#a4a4a4/gi, v.c1], [/#6a6a6a/gi, v.c2], [/#4e4e4e/gi, v.c3], [/#7a7a7a/gi, v.bg], [/#5a5a5a/gi, v.tag],
    [/color:#141414/gi, 'color:' + v.text], [/#141414/gi, v.tag], [/#8a8a8a/gi, v.muted], [/#cfcfcf/gi, v.soft], [/#FFFFFF/g, v.word],
    [/rgba\(255,255,255,\.9[02]?\)/g, v.ghost], [/rgba\(255,255,255,\.22\)/g, 'rgba(229,176,138,.22)'], [/rgba\(0,0,0,/g, `rgba(${v.shadow},`]]
  const frame = `<div style="position:absolute;inset:28px;border:2px solid ${P.lisere};pointer-events:none;z-index:5"></div>`
  window.RECOLOR = (h) => { let s = map.reduce((x, [a, b]) => x.replace(a, b), h); if (v.frame) s = s.replace(/<\/div>\s*$/, frame + '</div>'); return s }
})()
