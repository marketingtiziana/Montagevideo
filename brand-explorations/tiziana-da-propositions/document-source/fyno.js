/* DA D « Graphite studio » : bleu nuit Fynovates (#0D082E) avec touches de beige (#E7E4DD) ou de blanc. Même grammaire, seules les couleurs changent.
   Champs : c1/c2/c3 dégradé studio (centre, fond, bords) · bg fond plein · tag étiquettes et fonds sombres · tagText texte des étiquettes
   word mots géants · wordDark mots sur fond sombre · text chutes et textes · muted secondaire · band/bandText bandeau des Reels · grade traitement photo. */
;(function () {
  const N = '#0D082E', NI = '#07051C', NM = '#221D52', B = '#E7E4DD', W = '#FEFEFE'
  const V = (window.PALS = [
    { id: 'f1', name: 'Nuit & lin', family: 'Bleu + beige', desc: 'Le bleu nuit Fynovates en fond, le beige en mots géants : sobre, institutionnel, immédiatement associé au cabinet.', c1: NM, c2: N, c3: NI, bg: N, tag: NI, tagText: B, word: B, wordDark: B, text: '#C9BFA9', muted: '#8E8CA8', soft: '#D9D8E3', ghost: 'rgba(231,228,221,.95)', band: B, bandText: N, shadow: '4,2,20', frame: null, grade: 'grayscale(1) sepia(.2) hue-rotate(200deg) saturate(.9) contrast(1.06) brightness(1.02)' },
    { id: 'f2', name: 'Nuit & sable doré', family: 'Bleu + beige', desc: 'Bleu nuit, beige et un sable plus doré pour les chutes, liseré fin : la version la plus « femme d’affaires » et premium.', c1: NM, c2: N, c3: NI, bg: N, tag: NI, tagText: '#D4B98C', word: B, wordDark: B, text: '#D4B98C', muted: '#A69C86', soft: '#E7E4DD', ghost: 'rgba(231,228,221,.95)', band: B, bandText: N, shadow: '4,2,20', frame: '#D4B98C', grade: 'grayscale(1) sepia(.35) contrast(1.06) brightness(1.03)' },
    { id: 'f3', name: 'Lin & bleu nuit', family: 'Bleu + beige', desc: 'L’inverse : fond beige clair, mots bleu nuit, posts « point de vue » en bleu plein. Lumineux, très corporate, élégant.', c1: '#F3F1EC', c2: B, c3: '#CBC6B9', bg: B, tag: N, tagText: B, word: N, wordDark: B, text: N, muted: '#6B6890', soft: '#E6E5EE', ghost: 'rgba(13,8,46,.92)', band: N, bandText: B, shadow: '13,8,46', frame: null, grade: 'grayscale(1) sepia(.12) contrast(1.06) brightness(1.04)' },
    { id: 'f4', name: 'Nuit & bandeaux lin', family: 'Bleu + beige', desc: 'Fond bleu nuit, étiquettes et bandeaux beige, chutes lavande grisée : le beige devient un code de lecture discret.', c1: NM, c2: N, c3: NI, bg: N, tag: B, tagText: N, word: B, wordDark: B, text: '#B9B6D3', muted: '#8E8CA8', soft: '#D9D8E3', ghost: 'rgba(231,228,221,.95)', band: B, bandText: N, shadow: '4,2,20', frame: null, grade: 'grayscale(1) contrast(1.08) brightness(1.02)' },
    { id: 'w1', name: 'Nuit & blanc pur', family: 'Touches de blanc', desc: 'Bleu nuit, mots blancs, chutes beige, étiquettes blanches et liseré blanc : net, lumineux, très haut de gamme.', c1: NM, c2: N, c3: NI, bg: N, tag: W, tagText: N, word: W, wordDark: W, text: B, muted: '#A9A6C2', soft: '#E6E5EE', ghost: 'rgba(254,254,254,.95)', band: W, bandText: N, shadow: '4,2,20', frame: 'rgba(254,254,254,.7)', grade: 'grayscale(1) contrast(1.08) brightness(1.04)' },
    { id: 'w2', name: 'Blanc éditorial & nuit', family: 'Touches de blanc', desc: 'Fond blanc, mots bleu nuit, liseré beige, posts forts en bleu plein : la plus « rapport annuel » et institutionnelle.', c1: W, c2: '#F4F3F0', c3: '#DCDAD3', bg: '#F4F3F0', tag: N, tagText: W, word: N, wordDark: W, text: N, muted: '#8E8CA8', soft: '#E7E4DD', ghost: 'rgba(13,8,46,.92)', band: N, bandText: W, shadow: '13,8,46', frame: '#C9BFA9', grade: 'grayscale(1) contrast(1.1) brightness(1.04)' },
    { id: 'w3', name: 'Nuit, blanc & lin', family: 'Touches de blanc', desc: 'Les trois couleurs à la fois : fond bleu nuit, mots blancs, étiquettes et liseré beige. Équilibrée et chaleureuse.', c1: NM, c2: N, c3: NI, bg: N, tag: B, tagText: N, word: W, wordDark: W, text: B, muted: '#A9A6C2', soft: '#E6E5EE', ghost: 'rgba(254,254,254,.95)', band: B, bandText: N, shadow: '4,2,20', frame: B, grade: 'grayscale(1) sepia(.18) contrast(1.06) brightness(1.03)' },
    { id: 'w4', name: 'Gris perle & nuit', family: 'Touches de blanc', desc: 'Fond gris perle Fynovates presque blanc, mots bleu nuit, chutes violet grisé : doux, moderne, très lisible.', c1: '#FAFAFB', c2: '#F1F1F3', c3: '#D9D8E3', bg: '#F1F1F3', tag: N, tagText: W, word: N, wordDark: W, text: '#4A4766', muted: '#8E8CA8', soft: '#E6E5EE', ghost: 'rgba(13,8,46,.92)', band: N, bandText: W, shadow: '13,8,46', frame: null, grade: 'grayscale(1) contrast(1.06) brightness(1.05)' },
  ])
  const v = V.find((x) => x.id === new URLSearchParams(location.search).get('v')) || V[0]
  window.BV = v
  const d = window.DAS.find((x) => x.id === 'D')
  d.grade = { f: v.grade }
  d.ring = v.word
  window.RECOLOR = (h) => {
    const dark = /^\s*<div style="position:relative;[^"]*background:#141414/.test(h)
    const W = dark ? v.wordDark : v.word
    if (dark) h = h.replace(/^(\s*<div style="position:relative;[^"]*background:)#141414/, `$1${v.darkBg || '#0D082E'}`)
    const map = [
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
