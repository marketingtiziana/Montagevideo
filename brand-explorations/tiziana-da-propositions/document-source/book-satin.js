/* Comparatif A4 paysage — DA D en bleu satin et or (3 variantes) */
;(function () {
  const V = window.SATIN
  const fr = (t) => t.replace(/ ([?:!;»])/g, ' $1').replace(/« /g, '« ')
  const slug = (v) => `${v.id}-${v.name.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z]+/g, '-')}`
  const F = (v, f) => `../plaquette-D-bleu-satin/${slug(v)}/${f}`
  const P = (v, i) => F(v, `post-${String(i + 1).padStart(2, '0')}.jpg`)
  const pages = [], toc = []
  const page = (inner, o = {}) => {
    const n = pages.length + 1
    if (o.toc) toc.push({ n, t: o.toc })
    const foot = o.nofoot ? '' : `<div class="foot" style="color:${o.fc || '#a2927f'}"><span>Tiziana Caci · DA D en bleu satin & or</span><span>${o.label ? o.label + ' · ' : ''}${String(n).padStart(2, '0')}</span></div>`
    pages.push(`<section class="page" style="${o.style || ''}">${fr(inner)}${foot}</section>`)
  }
  const im = (src, css = '', cls = 'r') => `<img class="${cls}" src="${src}" style="${css}">`
  const BB = (s, c = '#1F2D4B') => `font:400 ${s}pt/.9 'Bebas Neue';color:${c};letter-spacing:.01em`
  const kick = (t, c = '#B1856A') => `<div class="kick" style="color:${c}">${t}</div>`
  const h1 = (t, c = '#1F2D4B', s = 38) => `<div style="${BB(s, c)};margin-top:3mm">${t}</div>`
  const cell = (v, i) => `<div style="aspect-ratio:3/4;overflow:hidden"><img src="${P(v, i)}" style="width:100%;${i === 2 ? 'margin-top:-22%' : ''}"></div>`
  const grid = (v, c = 3, g = 0.8) => `<div class="grid" style="grid-template-columns:repeat(${c},1fr);gap:${g}mm">${Array.from({ length: 12 }, (_, i) => cell(v, i)).join('')}</div>`
  const sw = (v) => [['Centre', v.c1], ['Fond', v.c2], ['Bords', v.c3], ['Textes or', v.text], ['Mots géants', v.word], ['Étiquette', v.tag]]

  const PAL = window.SATIN_PAL
  page(`<div style="position:absolute;inset:0;background:linear-gradient(118deg,rgba(255,255,255,0) 26%,rgba(150,175,225,.13) 42%,rgba(255,255,255,0) 56%),linear-gradient(90deg,rgba(177,133,106,0) 78%,rgba(177,133,106,.35) 100%),radial-gradient(90% 90% at 40% 35%,#2A3B60,#1F2D4B 55%,#061125)"></div><div style="position:absolute;inset:8mm;border:.4mm solid #9F7F71"></div><div style="position:relative">${kick('Proposition D · Graphite studio', '#B1856A')}<div style="${BB(60, '#E5B08A')};margin-top:5mm">LA MÊME DA,<br>EN BLEU SATIN & OR</div><p class="lead" style="color:#C9B8AE">La palette fournie, appliquée à exactement la même grammaire. Trois façons de la porter : Satin nuit, Marine & or, Nuit couleur.</p></div>
    <div style="position:absolute;left:17mm;right:17mm;bottom:16mm;display:grid;grid-template-columns:repeat(6,1fr);gap:4mm">${V.flatMap((v) => [11, 0].map((i) => `<div>${im(P(v, i), 'width:100%', 'r sh')}<div style="${BB(12, '#E5B08A')};margin-top:2mm">${v.name}</div></div>`)).join('')}</div>`, { nofoot: true })
  const tocIdx = pages.length
  page('__TOC__')
  page(`${kick('Le principe')}${h1('ON NE CHANGE QUE LA COULEUR')}<div class="grid g2" style="margin-top:6mm;gap:12mm"><div><p class="lead" style="margin-top:0">La grammaire de la proposition D est conservée à l’identique : fond studio en dégradé, Tiziana détourée devant un mot géant, chute en or, étiquette de format. Seuls changent la teinte du fond, la couleur des textes et le virage des photos.</p>
    <h3 style="margin-top:6mm">Ce qui change pour chaque variante</h3><p>Le dégradé du fond studio (centre, fond, bords) · la couleur de l’encre (chutes, fonds pleins) · la couleur des mots géants · le traitement des photos (bleuté, doré ou couleur naturelle), un fond satin (reflets en diagonale, drapé or à droite) et un liseré or autour de chaque visuel.</p>
    <h3 style="margin-top:6mm">Ce qui ne change pas</h3><p>Typographies (Bebas Neue, Inter), mises en page, formats, textes validés, photos réelles et détourages.</p></div>
    <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:3mm">${V.map((v) => `<div>${im(P(v, 0), 'width:100%')}<div style="${BB(13)};margin-top:1.5mm">${v.name}</div></div>`).join('')}</div></div>`, { toc: 'Le principe' })
  page(`${kick('La palette fournie')}${h1('BLEUS SATIN & ORS')}<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:3mm;margin-top:6mm">${[['Bleu nuit', PAL.nuit, 'Ombres'], ['Bleu marine', PAL.marine, 'Teinte dominante'], ['Bleu satin', PAL.satin, 'Reflets'], ['Bandeau', PAL.bandeau, 'Étiquette « Fondatrice · Fynovates »'], ['Or rosé', PAL.rose, 'Titre « TIZIANA », mots géants'], ['Or du drapé', PAL.drape, 'Drapé à droite, chutes de phrase'], ['Liseré', PAL.lisere, 'Cadre fin autour du visuel']].map(([n, c, u]) => `<div><div class="r" style="height:44mm;background:${c};box-shadow:inset 0 0 0 .25mm rgba(0,0,0,.12)"></div><div style="${BB(15)};margin-top:2.5mm">${n}</div><div style="font:600 8pt Inter">${c}</div><p style="font-size:7.6pt;color:#6b6b6b">${u}</p></div>`).join('')}</div>
    <div class="grid g3" style="margin-top:6mm;gap:5mm">${V.map((v) => `<div style="display:flex;gap:2mm">${[0, 6].map((i) => im(P(v, i), 'flex:1;width:0')).join('')}</div>`).join('')}</div>`, { toc: 'La palette' })
  page(`${kick('Vue d’ensemble')}${h1('LES TROIS FEEDS')}<div class="grid g3" style="margin-top:4mm;gap:7mm">${V.map((v) => `<div>${grid(v, 4, 0.6)}<div style="${BB(15)};margin-top:2mm">${v.id.toUpperCase()} · ${v.name}</div></div>`).join('')}</div>`, { toc: 'Vue d’ensemble' })

  for (const v of V) {
    page(`<div style="display:grid;grid-template-columns:84mm 1fr;gap:9mm"><div>${kick(`Variante ${v.id.toUpperCase()}`)}${h1(v.name.toUpperCase(), '#1F2D4B', 44)}<p style="margin-top:4mm">${v.desc}</p>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm;margin-top:6mm">${sw(v).map(([n, c]) => `<div><div class="r" style="height:13mm;background:${c};box-shadow:inset 0 0 0 .25mm rgba(0,0,0,.12)"></div><div style="font:600 7pt Inter;margin-top:1mm">${n}</div><div style="font:500 7pt Inter;color:#8a7e71">${c.toUpperCase()}</div></div>`).join('')}</div>
      <div class="r" style="height:16mm;margin-top:4mm;background:radial-gradient(90% 120% at 50% 40%,${v.c1},${v.c2} 70%,${v.c3})"></div><p class="cap">Le dégradé du fond studio (avant les reflets satin).</p><p class="cap" style="margin-top:2mm">Virage photo : ${v.grade.replace(/\(/g, ' (')}</p></div>
      <div class="grid g3" style="gap:4mm;align-content:start">${[0, 1, 6, 4, 8, 11].map((i) => im(P(v, i), 'width:100%', 'r sh')).join('')}</div></div>`, { toc: `${v.id.toUpperCase()} · ${v.name}`, label: v.name })
    page(`<div style="display:grid;grid-template-columns:58mm 1fr;gap:8mm"><div>${im(F(v, 'profil-instagram.png'), 'width:58mm', '')}</div><div>
      <h3>Carrousel</h3><div style="display:flex;gap:2mm">${[P(v, 4), F(v, 'carrousel-2.jpg'), F(v, 'carrousel-3.jpg'), F(v, 'carrousel-4.jpg'), F(v, 'carrousel-5.jpg')].map((s) => im(s, 'flex:1;width:0')).join('')}</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin-top:4mm"><div><h3>Reels et story</h3><div style="display:flex;gap:2mm">${[P(v, 2), F(v, 'reel-2.jpg'), F(v, 'reel-3.jpg'), F(v, 'story-1.jpg')].map((s) => im(s, 'flex:1;width:0')).join('')}</div></div>
      <div><h3>LinkedIn</h3>${im(F(v, 'banniere-linkedin.jpg'), 'width:100%')}<div style="display:flex;gap:2mm;margin-top:2mm">${[1, 2, 3].map((k) => im(F(v, `linkedin-post-${k}.jpg`), 'flex:1;width:0')).join('')}</div></div></div></div></div>`, { label: v.name })
  }

  page(`${kick('Comparaison')}${h1('LES TROIS VARIANTES CÔTE À CÔTE')}<div class="grid g3" style="margin-top:5mm;gap:7mm">${V.map((v) => `<div><div style="display:flex;gap:2mm">${[1, 9, 11].map((i) => im(P(v, i), 'flex:1;width:0')).join('')}</div><div style="display:flex;height:4mm;margin-top:2mm">${[v.c1, v.c2, v.c3, v.word, v.text].map((c) => `<span style="flex:1;background:${c}"></span>`).join('')}</div><div style="${BB(15)};margin-top:1.5mm">${v.name}</div><p style="font-size:8.4pt">${v.desc}</p></div>`).join('')}</div>`, { toc: 'Comparaison' })
  const R = [['Satin nuit', 'La plus unifiée : photos et fond dans la même gamme de bleus, l’or ressort fortement.', 'Le teint bleuté peut paraître froid ; à réserver aux détourages studio.'], ['Marine & or', 'Le meilleur équilibre : la chaleur des photos répond à l’or, Tiziana se détache du fond.', 'Deux tonalités à maîtriser (bleu + sépia) sur la durée.'], ['Nuit couleur', 'La plus vivante et naturelle ; le visage garde ses vraies couleurs.', 'Les décors en couleur peuvent casser l’unité du feed.']]
  page(`${kick('Lecture')}${h1('FORCES ET RISQUES')}<table class="t" style="margin-top:5mm"><tr><th>Variante</th><th>Forces</th><th>Risques</th></tr>${R.map(([n, a, b]) => `<tr><td><b>${n}</b></td><td>${a}</td><td>${b}</td></tr>`).join('')}</table>
    <div class="grid g2" style="margin-top:7mm;gap:10mm"><div class="card"><h4 style="font:400 15pt 'Bebas Neue'">Notre lecture</h4><p><b>Marine & or</b> est la plus équilibrée et la plus élégante ; <b>Satin nuit</b> la plus graphique ; <b>Nuit couleur</b> la plus naturelle. Combinaison possible : Marine & or pour les détourages, Nuit couleur pour les photos de coulisses.</p></div><div class="card"><h4 style="font:400 15pt 'Bebas Neue'">Prochaine étape</h4><p>Choisir une variante (ou une combinaison), puis je mets à jour la plaquette complète de la proposition D dans cette palette.</p></div></div>`, { toc: 'Forces et risques' })

  pages[tocIdx] = pages[tocIdx].replace('__TOC__', fr(`${kick('Sommaire')}${h1('CONTENU')}<div class="toc" style="margin-top:6mm;columns:2;column-gap:14mm">${toc.map((t) => `<div class="row"><span>${t.t}</span><i>${String(t.n).padStart(2, '0')}</i></div>`).join('')}</div>`))
  document.getElementById('book').innerHTML = pages.join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
