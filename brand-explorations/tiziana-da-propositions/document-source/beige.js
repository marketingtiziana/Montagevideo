/* DA D « Graphite studio » déclinée en beige : même grammaire, nouvelles couleurs.
   Le recolorage remplace les couleurs graphite par la nuance choisie ; les photos passent en monochrome chaud. */
;(function () {
  const V = (window.BEIGE = [
    { id: 'b1', name: 'Sable', desc: 'Beige sable lumineux, mots blancs : la plus proche du feed de référence en plus clair.', c1: '#EADDCB', c2: '#CDB59A', c3: '#A88C70', bg: '#C2A98D', tag: '#9C8268', ink: '#3A2A1F', muted: '#8C735E', soft: '#E6D8C8', word: '#FFFFFF', ghost: 'rgba(255,255,255,.92)', shadow: '58,40,26', grade: 'grayscale(1) sepia(.42) saturate(1.05) contrast(1.04) brightness(1.06)' },
    { id: 'b2', name: 'Caramel', desc: 'Beige caramel plus profond, comme la référence : chaud, affirmé, très lisible.', c1: '#D8BC9D', c2: '#B48D69', c3: '#87654A', bg: '#A98361', tag: '#7A5A41', ink: '#2B1D14', muted: '#6B4E3A', soft: '#E3CDB5', word: '#FFFFFF', ghost: 'rgba(255,255,255,.92)', shadow: '52,32,18', grade: 'grayscale(1) sepia(.6) saturate(1.1) contrast(1.05) brightness(1.03)' },
    { id: 'b3', name: 'Lin', desc: 'Ivoire et lin très clairs, mots géants ton sur ton : la plus douce et la plus aérée.', c1: '#F6F0E7', c2: '#E4D8C8', c3: '#CBBBA6', bg: '#DDD0BE', tag: '#3A322B', ink: '#2F2924', muted: '#9A8B7A', soft: '#EFE7DC', word: '#BFAE97', ghost: 'rgba(191,174,151,.95)', shadow: '70,55,40', grade: 'grayscale(1) sepia(.28) contrast(1.02) brightness(1.08)' },
    { id: 'b4', name: 'Taupe', desc: 'Beige taupe, plus gris et plus sobre : le pont entre le graphite et le beige.', c1: '#D2C7BA', c2: '#A99B8B', c3: '#7D6F60', bg: '#9C8D7D', tag: '#5E5246', ink: '#26201B', muted: '#6E6052', soft: '#DCD3C9', word: '#FBF7F2', ghost: 'rgba(251,247,242,.92)', shadow: '40,32,25', grade: 'grayscale(1) sepia(.3) contrast(1.06) brightness(1.04)' },
    { id: 'b5', name: 'Beige rosé', desc: 'Un beige légèrement rosé, nude : plus chaleureux et plus féminin, sans être romantique.', c1: '#EBDCD0', c2: '#CCB2A2', c3: '#A3877A', bg: '#BFA393', tag: '#8A6C61', ink: '#3A2722', muted: '#8A6C61', soft: '#EADCD2', word: '#FFFFFF', ghost: 'rgba(255,255,255,.92)', shadow: '60,36,30', grade: 'grayscale(1) sepia(.38) hue-rotate(-8deg) saturate(1.05) contrast(1.04) brightness(1.06)' },
    { id: 'b6', name: 'Moka', desc: 'Beige profond et moka : la version la plus premium et contrastée, mots crème.', c1: '#B89C80', c2: '#8C6F56', c3: '#5C4534', bg: '#7E634D', tag: '#2A1C13', ink: '#1E140E', muted: '#5E4635', soft: '#CDB69E', word: '#F5EADC', ghost: 'rgba(245,234,220,.94)', shadow: '30,18,10', grade: 'grayscale(1) sepia(.55) saturate(1.1) contrast(1.08) brightness(.98)' },
  ])
  const v = V.find((x) => x.id === new URLSearchParams(location.search).get('v')) || V[0]
  window.BV = v
  const d = window.DAS.find((x) => x.id === 'D')
  d.grade = { f: v.grade }
  d.ring = v.c3
  const map = [[/#a4a4a4/gi, v.c1], [/#6a6a6a/gi, v.c2], [/#4e4e4e/gi, v.c3], [/#7a7a7a/gi, v.bg], [/#5a5a5a/gi, v.tag], [/#141414/gi, v.ink], [/#8a8a8a/gi, v.muted], [/#cfcfcf/gi, v.soft], [/#FFFFFF/g, v.word], [/rgba\(255,255,255,\.9[02]?\)/g, v.ghost], [/rgba\(255,255,255,\.22\)/g, v.word === '#FFFFFF' ? 'rgba(255,255,255,.28)' : v.ghost.replace(/,[.\d]+\)$/, ',.35)')], [/rgba\(0,0,0,/g, `rgba(${v.shadow},`]]
  window.RECOLOR = (h) => map.reduce((s, [a, b]) => s.replace(a, b), h)
})()
