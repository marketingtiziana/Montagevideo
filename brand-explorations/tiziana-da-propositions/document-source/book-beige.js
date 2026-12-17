/* Comparatif A4 paysage — DA D en 6 nuances de beige */
;(function () {
  const V = window.BEIGE
  const fr = (t) => t.replace(/ ([?:!;»])/g, ' $1').replace(/« /g, '« ')
  const slug = (v) => `${v.id}-${v.name.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z]+/g, '-')}`
  const F = (v, f) => `../plaquette-D-beige/${slug(v)}/${f}`
  const P = (v, i) => F(v, `post-${String(i + 1).padStart(2, '0')}.jpg`)
  const pages = [], toc = []
  const page = (inner, o = {}) => {
    const n = pages.length + 1
    if (o.toc) toc.push({ n, t: o.toc })
    const foot = o.nofoot ? '' : `<div class="foot" style="color:${o.fc || '#a2927f'}"><span>Tiziana Caci · DA D en beige</span><span>${o.label ? o.label + ' · ' : ''}${String(n).padStart(2, '0')}</span></div>`
    pages.push(`<section class="page" style="${o.style || ''}">${fr(inner)}${foot}</section>`)
  }
  const im = (src, css = '', cls = 'r') => `<img class="${cls}" src="${src}" style="${css}">`
  const BB = (s, c = '#2E2218') => `font:400 ${s}pt/.9 'Bebas Neue';color:${c};letter-spacing:.01em`
  const kick = (t, c = '#a2927f') => `<div class="kick" style="color:${c}">${t}</div>`
  const h1 = (t, c = '#2E2218', s = 38) => `<div style="${BB(s, c)};margin-top:3mm">${t}</div>`
  const cell = (v, i) => `<div style="aspect-ratio:3/4;overflow:hidden"><img src="${P(v, i)}" style="width:100%;${i === 2 ? 'margin-top:-22%' : ''}"></div>`
  const grid = (v, c = 3, g = 0.8) => `<div class="grid" style="grid-template-columns:repeat(${c},1fr);gap:${g}mm">${Array.from({ length: 12 }, (_, i) => cell(v, i)).join('')}</div>`
  const sw = (v) => [['Centre', v.c1], ['Fond', v.c2], ['Bords', v.c3], ['Encre', v.ink], ['Mots géants', v.word], ['Étiquette', v.tag]]

  page(`<div style="position:absolute;inset:0;background:linear-gradient(160deg,#F7F2EC,#E8DCCD)"></div><div style="position:relative">${kick('Proposition D · Graphite studio')}<div style="${BB(60)};margin-top:5mm">LA MÊME DA,<br>EN BEIGE</div><p class="lead">Six nuances testées sur exactement la même grammaire : Sable, Caramel, Lin, Taupe, Beige rosé, Moka.</p></div>
    <div style="position:absolute;left:17mm;right:17mm;bottom:16mm;display:grid;grid-template-columns:repeat(6,1fr);gap:4mm">${V.map((v) => `<div>${im(P(v, 11), 'width:100%', 'r sh')}<div style="${BB(13)};margin-top:2mm">${v.name}</div></div>`).join('')}</div>`, { nofoot: true })
  const tocIdx = pages.length
  page('__TOC__')
  page(`${kick('Le principe')}${h1('ON NE CHANGE QUE LA COULEUR')}<div class="grid g2" style="margin-top:6mm;gap:12mm"><div><p class="lead" style="margin-top:0">La grammaire de la proposition D est conservée à l’identique : fond studio en dégradé, Tiziana détourée devant un mot géant, chute en couleur foncée, étiquette de format. Seuls changent la teinte du fond, la couleur des textes et le virage des photos.</p>
    <h3 style="margin-top:6mm">Ce qui change pour chaque nuance</h3><p>Le dégradé du fond studio (centre, fond, bords) · la couleur de l’encre (chutes, fonds pleins) · la couleur des mots géants · le virage chaud des photos noir et blanc, pour que Tiziana appartienne au même univers que le fond.</p>
    <h3 style="margin-top:6mm">Ce qui ne change pas</h3><p>Typographies (Bebas Neue, Inter), mises en page, formats, textes validés, photos réelles et détourages.</p></div>
    <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:3mm">${V.map((v) => `<div>${im(P(v, 0), 'width:100%')}<div style="${BB(13)};margin-top:1.5mm">${v.name}</div></div>`).join('')}</div></div>`, { toc: 'Le principe' })
  for (const s of [0, 3]) page(`${kick('Vue d’ensemble')}${h1(s ? 'TAUPE, BEIGE ROSÉ, MOKA' : 'SABLE, CARAMEL, LIN')}<div class="grid g3" style="margin-top:4mm;gap:7mm">${V.slice(s, s + 3).map((v) => `<div>${grid(v, 4, 0.6)}<div style="${BB(15)};margin-top:2mm">${v.id.toUpperCase()} · ${v.name}</div></div>`).join('')}</div>`, s ? {} : { toc: 'Vue d’ensemble' })

  for (const v of V) {
    page(`<div style="display:grid;grid-template-columns:84mm 1fr;gap:9mm"><div>${kick(`Nuance ${v.id.toUpperCase()}`)}${h1(v.name.toUpperCase(), '#2E2218', 44)}<p style="margin-top:4mm">${v.desc}</p>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm;margin-top:6mm">${sw(v).map(([n, c]) => `<div><div class="r" style="height:13mm;background:${c};box-shadow:inset 0 0 0 .25mm rgba(0,0,0,.12)"></div><div style="font:600 7pt Inter;margin-top:1mm">${n}</div><div style="font:500 7pt Inter;color:#8a7e71">${c.toUpperCase()}</div></div>`).join('')}</div>
      <div class="r" style="height:16mm;margin-top:4mm;background:radial-gradient(90% 120% at 50% 40%,${v.c1},${v.c2} 70%,${v.c3})"></div><p class="cap">Le dégradé du fond studio.</p><p class="cap" style="margin-top:2mm">Virage photo : ${v.grade.replace(/\(/g, ' (')}</p></div>
      <div class="grid g3" style="gap:4mm;align-content:start">${[0, 1, 6, 4, 8, 11].map((i) => im(P(v, i), 'width:100%', 'r sh')).join('')}</div></div>`, { toc: `${v.id.toUpperCase()} · ${v.name}`, label: v.name })
    page(`<div style="display:grid;grid-template-columns:58mm 1fr;gap:8mm"><div>${im(F(v, 'profil-instagram.png'), 'width:58mm', '')}</div><div>
      <h3>Carrousel</h3><div style="display:flex;gap:2mm">${[P(v, 4), F(v, 'carrousel-2.jpg'), F(v, 'carrousel-3.jpg'), F(v, 'carrousel-4.jpg'), F(v, 'carrousel-5.jpg')].map((s) => im(s, 'flex:1;width:0')).join('')}</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin-top:4mm"><div><h3>Reels et story</h3><div style="display:flex;gap:2mm">${[P(v, 2), F(v, 'reel-2.jpg'), F(v, 'reel-3.jpg'), F(v, 'story-1.jpg')].map((s) => im(s, 'flex:1;width:0')).join('')}</div></div>
      <div><h3>LinkedIn</h3>${im(F(v, 'banniere-linkedin.jpg'), 'width:100%')}<div style="display:flex;gap:2mm;margin-top:2mm">${[1, 2, 3].map((k) => im(F(v, `linkedin-post-${k}.jpg`), 'flex:1;width:0')).join('')}</div></div></div></div></div>`, { label: v.name })
  }

  page(`${kick('Comparaison')}${h1('LES SIX NUANCES CÔTE À CÔTE')}<div class="grid" style="grid-template-columns:repeat(6,1fr);gap:4mm;margin-top:5mm">${V.map((v) => `<div>${im(P(v, 1), 'width:100%')}${im(P(v, 9), 'width:100%;margin-top:2mm')}<div style="display:flex;height:4mm;margin-top:2mm">${[v.c1, v.c2, v.c3, v.ink].map((c) => `<span style="flex:1;background:${c}"></span>`).join('')}</div><div style="${BB(13)};margin-top:1.5mm">${v.name}</div></div>`).join('')}</div>`, { toc: 'Comparaison' })
  const R = [['Sable', 'La plus proche de la référence, lumineuse et facile à tenir.', 'Peut se confondre avec beaucoup de comptes beiges.'], ['Caramel', 'La plus chaleureuse et affirmée ; les mots blancs ressortent très bien.', 'Plus dense : à aérer avec des photos claires.'], ['Lin', 'La plus douce et élégante, ton sur ton.', 'Mots géants moins contrastés ; moins lisible en miniature.'], ['Taupe', 'La plus sobre et la plus « pro », pont avec le graphite.', 'Moins chaleureuse que les autres beiges.'], ['Beige rosé', 'La plus chaleureuse et personnelle.', 'Risque d’un ton plus « lifestyle ».'], ['Moka', 'La plus premium et contrastée.', 'Plus sombre en continu ; moins « beige » au sens strict.']]
  page(`${kick('Lecture')}${h1('FORCES ET RISQUES')}<table class="t" style="margin-top:5mm"><tr><th>Nuance</th><th>Forces</th><th>Risques</th></tr>${R.map(([n, a, b]) => `<tr><td><b>${n}</b></td><td>${a}</td><td>${b}</td></tr>`).join('')}</table>
    <div class="grid g2" style="margin-top:7mm;gap:10mm"><div class="card"><h4 style="font:400 15pt 'Bebas Neue'">Notre lecture</h4><p><b>Caramel</b> et <b>Sable</b> sont les plus fidèles à l’esprit de la référence ; <b>Taupe</b> est la plus professionnelle ; <b>Moka</b> la plus premium. Une combinaison possible : Sable pour le fond, l’encre Moka pour les posts « Point de vue ».</p></div><div class="card"><h4 style="font:400 15pt 'Bebas Neue'">Prochaine étape</h4><p>Choisir une ou deux nuances, puis je mets à jour la plaquette complète de la proposition D avec la nuance retenue.</p></div></div>`, { toc: 'Forces et risques' })

  pages[tocIdx] = pages[tocIdx].replace('__TOC__', fr(`${kick('Sommaire')}${h1('CONTENU')}<div class="toc" style="margin-top:6mm;columns:2;column-gap:14mm">${toc.map((t) => `<div class="row"><span>${t.t}</span><i>${String(t.n).padStart(2, '0')}</i></div>`).join('')}</div>`))
  document.getElementById('book').innerHTML = pages.join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
