/* Plaquette A4 paysage — 10 DA premium : personnalité des affaires et des médias */
;(function () {
  const D = window.DAR
  const fr = (t) => t.replace(/ ([?:!;»])/g, ' $1').replace(/« /g, '« ')
  const pages = [], toc = []
  const N = '#0D082E', B = '#E7E4DD', BS = '#D4B98C'
  const page = (inner, o = {}) => {
    const n = pages.length + 1
    if (o.toc) toc.push({ n, t: o.toc })
    const foot = o.nofoot ? '' : `<div class="foot" style="color:${o.dark ? '#8E8CA8' : '#9a958c'}"><span>Tiziana Caci · 10 DA premium · affaires & médias</span><span>${o.label ? o.label + ' · ' : ''}${String(n).padStart(2, '0')}</span></div>`
    pages.push(`<section class="page" style="${o.dark ? `background:${N};color:#fff` : ''}">${fr(inner)}${foot}</section>`)
  }
  const F = (d, p) => `../propositions-premium/${d.id}-${d.slug}/${p}`
  const P = (d, i) => F(d, `post-${String(i + 1).padStart(2, '0')}.jpg`)
  const im = (src, css = '', cls = 'r') => `<img class="${cls}" src="${src}" style="${css}">`
  const kick = (x, c = BS) => `<div class="kick" style="color:${c}">${x}</div>`
  const H = (x, s = 36, c = N, f = "'Bodoni Moda'", w = 700) => `<div style="font:${w} ${s}pt/.95 ${f};color:${c};margin-top:3mm">${x}</div>`
  const SPEC = Object.fromEntries(D.map((d) => [d.id, d.spec])), RISK = Object.fromEntries(D.map((d) => [d.id, d.risk]))

  page(`<div style="position:absolute;inset:0;background:${N}"></div><div style="position:relative;display:grid;grid-template-columns:86mm 1fr;gap:8mm;height:100%;align-items:center"><div>${kick('Personal branding · direction artistique')}<div style="font:400 50pt/.9 'Instrument Serif';color:${B};margin-top:5mm">Affaires<br><i style="color:${BS}">&amp; médias</i></div><p style="color:#cfcde0;font-size:10pt;margin-top:5mm">Dix directions dans la lignée du dossier (V2) et du point de contrôle (V3), en version personnalité connue des affaires et des médias : matières, dorure, typographies éditoriales.</p></div>
    <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2.5mm 3mm;align-items:start">${D.map((d) => `<div>${im(F(d, 'planche-feed.jpg'), 'width:100%', '')}<div style="font:600 5.6pt Inter;color:${B};margin-top:1mm;letter-spacing:.08em;white-space:nowrap;overflow:hidden">${d.id} · ${d.name.toUpperCase()}</div></div>`).join('')}</div></div>`, { nofoot: true })
  const tocIdx = pages.length
  page('__TOC__')
  page(`${kick('Le principe', '#8a857c')}${H('Plus de stature, <i style="font-weight:400">plus de matière</i>', 30)}
    <div class="grid g3" style="margin-top:7mm;gap:6mm">${[['Les matières', 'Velours, cuir surpiqué, marbre, papier coton, noyer, plâtre, papier journal : chaque DA a sa texture, comme une maison ou un grand titre de presse.'], ['Les typographies', 'Fini les polices techniques (W2, W9). Didones et romaines de prestige : DM Serif Display, Cinzel, Italiana, EB Garamond, Gloock, Tenor Sans.'], ['Le registre', 'Codes d’une personnalité publique des affaires : couverture, entretien, une, scène, galerie, monogramme. Sans jamais inventer de média, d’article ou d’événement.']].map(([a, b]) => `<div class="card"><div style="font:700 13pt 'Bodoni Moda';margin-bottom:2mm">${a}</div><p>${b}</p></div>`).join('')}</div>
    <div class="grid g3" style="margin-top:6mm;gap:6mm">${[['Famille Dossier (lignée V2)', 'Y1 La couverture · Y2 Le porte-documents · Y4 L’entretien · Y6 La maison · Y9 Le bureau de direction.'], ['Famille Contrôle (lignée V3)', 'Y3 Marbre & laiton · Y5 La scène · Y7 La une · Y8 Le sceau · Y10 La galerie.'], ['Textes et photos', 'Photos réelles uniquement. Textes : fonction validée, 4 expressions signature, question signature, actualité impots.gouv.fr. Questions d’entretien (Y4) et étapes I–IV (Y3) : propositions.']].map(([a, b]) => `<div class="card" style="background:#F1F1F3"><div style="font:700 12pt 'Bodoni Moda';margin-bottom:2mm">${a}</div><p>${b}</p></div>`).join('')}</div>`, { toc: 'Le principe' })
  for (const d of D) {
    const [f1, x1, f2, x2] = SPEC[d.id]
    page(`<div style="display:grid;grid-template-columns:98mm 1fr;gap:10mm;height:100%"><div>${im(F(d, 'planche-feed.jpg'), 'height:178mm;width:auto', 'r sh')}</div>
      <div>${kick(`Proposition ${d.id} · famille ${d.fam === 'Dossier' ? 'Le dossier' : 'Le point de contrôle'}`, '#8a857c')}${H(d.name, 34)}<div class="card" style="margin-top:5mm"><div class="kick" style="color:#8a857c">Logique du feed</div><p style="font-size:10.4pt;margin-top:1.5mm">${d.logic}</p></div><div style="display:flex;gap:2mm;margin-top:3mm">${d.pal.map(([n, c]) => `<div style="flex:1"><div style="height:9mm;border-radius:1.4mm;background:${c};border:.3mm solid #ddd"></div><div style="font:500 6.6pt Inter;color:#6b675f;margin-top:1mm">${n}<br>${c}</div></div>`).join('')}</div>
      <div class="card" style="margin-top:3mm"><div class="kick" style="color:#8a857c">Typographie</div><p style="margin-top:1mm">${d.typo}</p><div style="margin-top:3mm;background:${N};border-radius:1.6mm;padding:5mm"><div style="${f1};color:${B}">${x1}</div><div style="${f2};color:${BS};margin-top:2mm">${x2}</div></div></div>
      <div class="card" style="margin-top:3mm;border-color:#e7c9c2;background:#fbf1ee"><div class="kick" style="color:#9A3B2E">Le risque assumé</div><p style="margin-top:1mm">${RISK[d.id]}</p></div></div></div>`, { toc: `${d.id} · ${d.name}`, label: d.id })
    page(`<div style="display:grid;grid-template-columns:58mm 1fr;gap:8mm"><div>${im(F(d, 'profil-instagram.png'), 'width:58mm', '')}<p class="cap" style="margin-top:2mm">Le profil tel qu’il apparaît sur téléphone.</p></div>
      <div><div class="kick" style="color:#8a857c">${d.id} · ${d.name} — posts en grand</div><div class="grid g4" style="gap:3mm;margin-top:3mm">${[0, 1, 2, 4, 6, 7, 8, 11].map((i) => im(P(d, i), 'width:100%')).join('')}</div></div></div>`, { label: d.id })
  }
  page(`${kick('Lecture', '#8a857c')}${H('Comparer les dix', 28)}<table class="t" style="margin-top:4mm;font-size:9pt"><tr><th>DA</th><th>Famille</th><th>Matières & charte</th><th>Impact profil</th><th>Stature affaires & médias</th></tr>${[["Y1 · La couverture", "Dossier", "Velours nuit + champagne", "★★★★★", "★★★★★"], ["Y2 · Le porte-documents", "Dossier", "Cuir marine + dorure", "★★★★", "★★★★★"], ["Y3 · Marbre & laiton", "Contrôle", "Marbre + laiton + nuit", "★★★★", "★★★★★"], ["Y4 · L’entretien", "Dossier", "Papier couché + encre", "★★★★", "★★★★★"], ["Y5 · La scène", "Contrôle", "Noir scène + lumière", "★★★★★", "★★★★"], ["Y6 · La maison", "Dossier", "Lin + velours + or", "★★★★★", "★★★★"], ["Y7 · La une", "Contrôle", "Papier journal + encre", "★★★★★", "★★★★★"], ["Y8 · Le sceau", "Contrôle", "Papier coton + cire nuit", "★★★★", "★★★★"], ["Y9 · Le bureau de direction", "Dossier", "Noyer + cuir + papier", "★★★★", "★★★★"], ["Y10 · La galerie", "Contrôle", "Plâtre + cadres noirs", "★★★★", "★★★★★"]].map((r) => `<tr>${r.map((c, i) => `<td style="padding:1.4mm 2mm">${i ? c : `<b>${c}</b>`}</td>`).join('')}</tr>`).join('')}</table>
    <div class="grid g2" style="margin-top:5mm;gap:8mm"><div class="card"><div style="font:700 12pt 'Bodoni Moda'">Notre lecture</div><p style="margin-top:1.5mm"><b>Y1 La couverture</b>, <b>Y4 L’entretien</b> et <b>Y7 La une</b> installent le mieux le statut de personnalité des affaires et des médias. <b>Y3 Marbre & laiton</b> est la version la plus institutionnelle du point de contrôle.</p></div><div class="card"><div style="font:700 12pt 'Bodoni Moda'">Combinaison possible</div><p style="margin-top:1.5mm">Base <b>Y4 L’entretien</b> (portraits, réponses) et une ligne <b>Y7 La une</b> pour chaque actualité sourcée, avec Y1 en lancement.</p></div></div>`, { toc: 'Comparaison' })
  pages[tocIdx] = pages[tocIdx].replace('__TOC__', fr(`${kick('Sommaire', '#8a857c')}${H('Contenu', 30)}<div class="toc" style="margin-top:6mm;columns:2;column-gap:14mm">${toc.map((t) => `<div class="row"><span>${t.t}</span><i>${String(t.n).padStart(2, '0')}</i></div>`).join('')}</div>`))
  document.getElementById('book').innerHTML = pages.join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
