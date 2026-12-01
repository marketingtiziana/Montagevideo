/* Plaquette A4 paysage — 6 variantes du collage C1 */
;(function () {
  const D = window.DAR
  const fr = (t) => t.replace(/ ([?:!;»])/g, ' $1').replace(/« /g, '« ')
  const pages = [], toc = []
  const N = '#0D082E', B = '#E7E4DD', BS = '#D4B98C'
  const page = (inner, o = {}) => {
    const n = pages.length + 1
    if (o.toc) toc.push({ n, t: o.toc })
    const foot = o.nofoot ? '' : `<div class="foot" style="color:${o.dark ? '#8E8CA8' : '#9a958c'}"><span>Tiziana Caci · 6 variantes collage · palette photo</span><span>${o.label ? o.label + ' · ' : ''}${String(n).padStart(2, '0')}</span></div>`
    pages.push(`<section class="page" style="${o.dark ? `background:${N};color:#fff` : ''}">${fr(inner)}${foot}</section>`)
  }
  const F = (d, p) => `../propositions-collage/${d.id}-${d.slug}/${p}`
  const P = (d, i) => F(d, `post-${String(i + 1).padStart(2, '0')}.jpg`)
  const im = (src, css = '', cls = 'r') => `<img class="${cls}" src="${src}" style="${css}">`
  const kick = (x, c = BS) => `<div class="kick" style="color:${c}">${x}</div>`
  const H = (x, s = 36, c = N, f = "'Bodoni Moda'", w = 700) => `<div style="font:${w} ${s}pt/.95 ${f};color:${c};margin-top:3mm">${x}</div>`
  const SPEC = Object.fromEntries(D.map((d) => [d.id, d.spec])), RISK = Object.fromEntries(D.map((d) => [d.id, d.risk]))

  page(`<div style="position:absolute;inset:0;background:${N}"></div><div style="position:relative;display:grid;grid-template-columns:86mm 1fr;gap:8mm;height:100%;align-items:center"><div>${kick('Personal branding · direction artistique')}<div style="font:400 50pt/.9 'Instrument Serif';color:${B};margin-top:5mm">Le collage,<br><i style="color:#E0A88C">six variantes</i></div><p style="color:#cfcde0;font-size:10pt;margin-top:5mm">Six variantes plus travaillées du collage éditorial C1 : papiers déchirés à fibre blanche, ombres réelles, washi tape, calque, feuille d’or, épingles perle, fil doré, lettres découpées. Douze posts uniques par variante.</p></div>
    <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:3mm;align-items:start">${D.map((d) => `<div>${im(F(d, 'planche-feed.jpg'), 'width:100%', '')}<div style="font:600 5.6pt Inter;color:${B};margin-top:1mm;letter-spacing:.08em;white-space:nowrap;overflow:hidden">${d.id} · ${d.name.toUpperCase()}</div></div>`).join('')}</div></div>`, { nofoot: true })
  const tocIdx = pages.length
  page('__TOC__')
  page(`${kick('Le principe', '#8a857c')}${H('Le collage, <i style="font-weight:400">en plus précieux</i>', 30)}
    <div style="display:grid;grid-template-columns:52mm 1fr;gap:8mm;margin-top:6mm"><img class="r" src="../photographies/tiziana/tz-denim-portrait.jpg" style="width:52mm;height:78mm;object-fit:cover"><div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3mm">${[["Beige peau", "#E0A88C", "relevé sur le front et le cou"], ["Peau clair", "#EDC9B4", "lumière sur la peau"], ["Peau profond", "#B9826A", "ombre de la peau"], ["Soie ivoire", "#F3EDE4", "sa chemise"], ["Or bijou", "#D5AB74", "son collier"], ["Denim", "#2E3A5C", "son pantalon"], ["Denim nuit", "#0B162B", "sa veste"], ["Anthracite", "#1A1919", "le fond du studio"]].map(([n, c, w]) => `<div><div style="height:16mm;border-radius:1.6mm;background:${c};border:.3mm solid #ddd"></div><div style="font:600 8pt Inter;margin-top:1.2mm">${n}</div><div style="font:500 7pt Inter;color:#6b675f">${c} · ${w}</div></div>`).join('')}</div>
    <div class="grid g2" style="margin-top:6mm;gap:5mm">${[['Les matières du collage', 'Papier déchiré avec sa fibre blanche et son ombre, washi tape à bords dentelés, calque translucide, feuille d’or, épingles perle, fil doré, denim effiloché, lettres découpées.'], ['Six intentions', 'K1 couture · K2 nuit & or · K3 carnet de bord · K4 lettres découpées · K5 collage peau · K6 dossier collage. Chaque variante garde le damier clair / denim / photo de C1.']].map(([a, b]) => `<div class="card"><div style="font:700 12pt 'Bodoni Moda';margin-bottom:2mm">${a}</div><p>${b}</p></div>`).join('')}</div>
    <p class="cap" style="margin-top:4mm">Couleurs relevées par moyenne de pixels sur la photo fournie. Textes : uniquement fonction, expressions signature, question signature et actualité sourcée. Légendes courtes (« au bureau », « le détail »…) : propositions.</p></div></div>`, { toc: 'Le principe' })
  for (const d of D) {
    const [f1, x1, f2, x2] = SPEC[d.id]
    page(`<div style="display:grid;grid-template-columns:98mm 1fr;gap:10mm;height:100%"><div>${im(F(d, 'planche-feed.jpg'), 'height:178mm;width:auto', 'r sh')}</div>
      <div>${kick(`Proposition ${d.id} · variante du collage C1 · 12 posts uniques`, '#8a857c')}${H(d.name, 34)}<div class="card" style="margin-top:5mm"><div class="kick" style="color:#8a857c">Logique du feed</div><p style="font-size:10.4pt;margin-top:1.5mm">${d.logic}</p></div><div style="display:flex;gap:2mm;margin-top:3mm">${d.pal.map(([n, c]) => `<div style="flex:1"><div style="height:9mm;border-radius:1.4mm;background:${c};border:.3mm solid #ddd"></div><div style="font:500 6.6pt Inter;color:#6b675f;margin-top:1mm">${n}<br>${c}</div></div>`).join('')}</div>
      <div class="card" style="margin-top:3mm"><div class="kick" style="color:#8a857c">Typographie</div><p style="margin-top:1mm">${d.typo}</p><div style="margin-top:3mm;background:${N};border-radius:1.6mm;padding:5mm"><div style="${f1};color:${B}">${x1}</div><div style="${f2};color:${BS};margin-top:2mm">${x2}</div></div></div>
      <div class="card" style="margin-top:3mm;border-color:#e7c9c2;background:#fbf1ee"><div class="kick" style="color:#9A3B2E">Le risque assumé</div><p style="margin-top:1mm">${RISK[d.id]}</p></div></div></div>`, { toc: `${d.id} · ${d.name}`, label: d.id })
    page(`<div style="display:grid;grid-template-columns:58mm 1fr;gap:8mm"><div>${im(F(d, 'profil-instagram.png'), 'width:58mm', '')}<p class="cap" style="margin-top:2mm">Le profil tel qu’il apparaît sur téléphone.</p></div>
      <div><div class="kick" style="color:#8a857c">${d.id} · ${d.name} — les 12 couvertures</div><div class="grid" style="grid-template-columns:repeat(6,1fr);gap:2.4mm;margin-top:3mm">${[...Array(12).keys()].map((i) => im(P(d, i), 'width:100%')).join('')}</div></div></div>`, { label: d.id })
  }
  page(`${kick('Lecture', '#8a857c')}${H('Comparer les six variantes', 28)}<table class="t" style="margin-top:5mm"><tr><th>Variante</th><th>Signature</th><th>Effet feed</th><th>Stature dirigeante</th></tr>${[["K1 · Le collage couture", "Denim effiloché, soie, fil doré, perles", "★★★★★", "★★★★"], ["K2 · Nuit & feuille d’or", "Fond denim nuit, éclats d’or", "★★★★★", "★★★★★"], ["K3 · Le carnet de bord", "Étiquettes, timbres TC, enveloppes, tirages", "★★★★", "★★★★"], ["K4 · Les lettres découpées", "Mots composés lettre à lettre", "★★★★★", "★★★"], ["K5 · Le collage peau", "Ton sur ton peau, calque, gaufrage", "★★★★★", "★★★★"], ["K6 · Le dossier collage", "Trombones, notes, surlignage, flèches", "★★★★", "★★★★★"]].map((r) => `<tr>${r.map((c, i) => `<td>${i ? c : `<b>${c}</b>`}</td>`).join('')}</tr>`).join('')}</table>
    <div class="grid g2" style="margin-top:6mm;gap:8mm"><div class="card"><div style="font:700 13pt 'Bodoni Moda'">Notre lecture</div><p style="margin-top:1.5mm"><b>K2 Nuit & feuille d’or</b> est la plus luxueuse et la plus « personnalité ». <b>K5 Le collage peau</b> est la plus douce et la plus personnelle. <b>K6 Le dossier collage</b> garde le lien le plus fort avec son métier.</p></div><div class="card"><div style="font:700 13pt 'Bodoni Moda'">Combinaison possible</div><p style="margin-top:1.5mm">Alterner <b>K5</b> (clair, peau) et <b>K2</b> (nuit, or) d’une ligne à l’autre, avec des pièces <b>K6</b> pour l’actualité.</p></div></div>`, { toc: 'Comparaison' })
  pages[tocIdx] = pages[tocIdx].replace('__TOC__', fr(`${kick('Sommaire', '#8a857c')}${H('Contenu', 30)}<div class="toc" style="margin-top:6mm;columns:2;column-gap:14mm">${toc.map((t) => `<div class="row"><span>${t.t}</span><i>${String(t.n).padStart(2, '0')}</i></div>`).join('')}</div>`))
  document.getElementById('book').innerHTML = pages.join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
