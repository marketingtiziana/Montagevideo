/* Comparatif A4 paysage — DA D en 12 palettes hors beige et hors bleu & or */
;(function () {
  const V = window.PALS
  const fr = (t) => t.replace(/ ([?:!;»])/g, ' $1').replace(/« /g, '« ')
  const slug = (v) => `${v.id}-${v.name.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z]+/g, '-')}`
  const F = (v, f) => `../plaquette-D-palettes/${slug(v)}/${f}`
  const P = (v, i) => F(v, `post-${String(i + 1).padStart(2, '0')}.jpg`)
  const pages = [], toc = []
  const page = (inner, o = {}) => {
    const n = pages.length + 1
    if (o.toc) toc.push({ n, t: o.toc })
    const foot = o.nofoot ? '' : `<div class="foot" style="color:#9a958c"><span>Tiziana Caci · DA D — 12 palettes</span><span>${o.label ? o.label + ' · ' : ''}${String(n).padStart(2, '0')}</span></div>`
    pages.push(`<section class="page" style="${o.style || ''}">${fr(inner)}${foot}</section>`)
  }
  const im = (src, css = '', cls = 'r') => `<img class="${cls}" src="${src}" style="${css}">`
  const BB = (s, c = '#1A1A1A') => `font:400 ${s}pt/.9 'Bebas Neue';color:${c};letter-spacing:.01em`
  const kick = (t, c = '#8a857c') => `<div class="kick" style="color:${c}">${t}</div>`
  const h1 = (t, s = 36) => `<div style="${BB(s)};margin-top:3mm">${t}</div>`
  const strip = (v, h = 6) => `<div style="display:flex;height:${h}mm;border-radius:1mm;overflow:hidden">${[v.c3, v.c2, v.c1, v.word, v.text, v.tag].map((c) => `<span style="flex:1;background:${c}"></span>`).join('')}</div>`
  const sw = (v) => [['Fond', v.c2], ['Centre', v.c1], ['Bords', v.c3], ['Mots géants', v.word], ['Chutes', v.text], ['Étiquettes', v.tag]]
  const cell = (v, i) => `<div style="aspect-ratio:3/4;overflow:hidden"><img src="${P(v, i)}" style="width:100%;${i === 2 ? 'margin-top:-22%' : ''}"></div>`
  const grid = (v) => `<div class="grid" style="grid-template-columns:repeat(4,1fr);gap:.6mm">${Array.from({ length: 12 }, (_, i) => cell(v, i)).join('')}</div>`
  const FAM = ['Sombre', 'Clair', 'Chaud', 'Contraste']

  page(`<div style="position:absolute;inset:0;background:#F3F1EC"></div><div style="position:relative;display:grid;grid-template-columns:96mm 1fr;gap:8mm;height:100%;align-items:center"><div>${kick('Proposition D · Graphite studio')}<div style="${BB(56)};margin-top:5mm">12 PALETTES,<br>UNE SEULE DA</div><p class="lead">Ni beige, ni bleu & or : douze codes couleur différents, testés sur exactement la même grammaire et les mêmes posts.</p></div>
    <div class="grid" style="grid-template-columns:repeat(6,1fr);gap:2.5mm">${V.map((v) => `<div>${im(P(v, 0), 'width:100%')}<div style="font:600 6.4pt Inter;margin-top:1mm;color:#555">${v.id.slice(1)} · ${v.name}</div></div>`).join('')}</div></div>`, { nofoot: true })
  const tocIdx = pages.length
  page('__TOC__')
  page(`${kick('Les 12 codes couleur')}${h1('QUATRE FAMILLES')}<div class="grid g4" style="margin-top:5mm;gap:6mm">${FAM.map((f) => `<div><div style="${BB(18)};border-bottom:.4mm solid #1A1A1A;padding-bottom:1.5mm">${f}</div>${V.filter((v) => v.family === f).map((v) => `<div style="margin-top:3mm">${strip(v, 9)}<div style="${BB(14)};margin-top:1.5mm">${v.id.slice(1)} · ${v.name}</div><p style="font-size:7.8pt;color:#555">${v.desc}</p></div>`).join('')}</div>`).join('')}</div>`, { toc: 'Les 12 palettes' })
  for (let s = 0; s < 12; s += 4) page(`${kick('Vue d’ensemble')}${h1(`LES FEEDS ${s + 1} À ${s + 4}`)}<div class="grid g4" style="margin-top:4mm;gap:6mm">${V.slice(s, s + 4).map((v) => `<div>${grid(v)}<div style="${BB(14)};margin-top:2mm">${v.id.slice(1)} · ${v.name}</div></div>`).join('')}</div>`, s ? {} : { toc: 'Vue d’ensemble des feeds' })
  for (const v of V) page(`<div style="display:grid;grid-template-columns:86mm 1fr;gap:8mm"><div>${kick(`Palette ${v.id.slice(1)} · ${v.family}`)}${h1(v.name.toUpperCase(), 26)}<p style="margin-top:3mm">${v.desc}</p>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm;margin-top:5mm">${sw(v).map(([n, c]) => `<div><div class="r" style="height:12mm;background:${c};box-shadow:inset 0 0 0 .25mm rgba(0,0,0,.12)"></div><div style="font:600 7pt Inter;margin-top:1mm">${n}</div><div style="font:500 7pt Inter;color:#777">${c.toUpperCase()}</div></div>`).join('')}</div>
      <div style="display:grid;grid-template-columns:auto 1fr;gap:3mm;margin-top:4mm"><div>${im(F(v, 'profil-instagram.png'), 'height:72mm;width:auto', '')}</div><div style="display:grid;gap:2mm;align-content:start">${[F(v, 'banniere-linkedin.jpg'), F(v, 'carrousel-5.jpg')].map((s) => im(s, 'width:100%')).join('')}</div></div></div>
      <div class="grid g3" style="gap:4mm;align-content:start">${[0, 1, 6, 4, 8, 11].map((i) => im(P(v, i), 'width:100%', 'r sh')).join('')}</div></div>`, { toc: `${v.id.slice(1)} · ${v.name}`, label: v.name })
  const R = [['Forêt & laiton', 'Sombre', 'Patrimonial, calme, maison de conseil', '★★★★', '★★★★★', 'Peut paraître classique'], ['Bordeaux & crème', 'Sombre', 'Affirmé, chaleureux', '★★★★★', '★★★★', 'Couleur forte à porter tous les jours'], ['Terracotta & ivoire', 'Chaud', 'Solaire, international', '★★★★', '★★★★', 'Moins « corporate »'], ['Bleu poudre & encre', 'Clair', 'Frais, net, léger', '★★★★', '★★★', 'Moins de caractère que les sombres'], ['Ardoise & corail', 'Contraste', 'Moderne, énergique', '★★★★★', '★★★★', 'Corail à doser'], ['Noir & rouge', 'Contraste', 'Graphique, affiche', '★★★★★', '★★★★', 'Ton plus « militant »'], ['Sauge & olive', 'Clair', 'Naturel, apaisé', '★★★', '★★★★', 'Risque d’univers bien-être'], ['Prune & champagne', 'Sombre', 'Premium, mystérieux', '★★★★', '★★★★', 'Plus féminin'], ['Pétrole & cuivre', 'Sombre', 'Finance internationale, chaleur', '★★★★★', '★★★★★', 'Exige des photos bien contrastées'], ['Lavande & aubergine', 'Clair', 'Original, intellectuel', '★★★', '★★★★★', 'Peut surprendre le public business'], ['Blanc galerie & noir', 'Clair', 'Éditorial, épuré', '★★★★★', '★★', 'Peu différenciant'], ['Moutarde & charbon', 'Contraste', 'Audacieux, très visible', '★★★★', '★★★★★', 'Fatigant si trop fréquent']]
  page(`${kick('Lecture')}${h1('COMPARAISON')}<table class="t" style="margin-top:4mm"><tr><th>Palette</th><th>Famille</th><th>Effet</th><th>Lisibilité</th><th>Différenciation</th><th>Risque</th></tr>${R.map((r, i) => `<tr><td><b>${String(i + 1).padStart(2, '0')} · ${r[0]}</b></td>${r.slice(1).map((c) => `<td>${c}</td>`).join('')}</tr>`).join('')}</table><p class="cap" style="margin-top:2mm">Appréciations créatives pour lancer la discussion.</p>`, { toc: 'Comparaison' })
  page(`${kick('Recommandation')}${h1('NOTRE SÉLECTION')}<div class="grid g3" style="margin-top:6mm;gap:6mm">${[[8, 'Le meilleur équilibre', 'Pétrole & cuivre : sérieux comme un cabinet international, chaud grâce au cuivre, très peu vu sur Instagram.'], [0, 'La plus « maison »', 'Forêt & laiton : patrimoniale, calme, cohérente avec une dirigeante de conseil qui inspire confiance.'], [4, 'La plus moderne', 'Ardoise & corail : contemporaine, énergique, une couleur signature mémorable sans être criarde.']].map(([i, t, x]) => `<div>${im(P(V[i], 0), 'width:100%', 'r sh')}<div style="${BB(16)};margin-top:3mm">${t}</div><p style="margin-top:1mm">${x}</p></div>`).join('')}</div>
    <div class="card" style="margin-top:5mm"><p><b>Prochaine étape.</b> Choisir une ou deux palettes : je refais alors la plaquette complète de la proposition D dans la couleur retenue (identité, construction, photo, Instagram, LinkedIn, règles).</p></div>`, { toc: 'Recommandation' })

  pages[tocIdx] = pages[tocIdx].replace('__TOC__', fr(`${kick('Sommaire')}${h1('CONTENU')}<div class="toc" style="margin-top:6mm;columns:2;column-gap:14mm">${toc.map((t) => `<div class="row"><span>${t.t}</span><i>${String(t.n).padStart(2, '0')}</i></div>`).join('')}</div>`))
  document.getElementById('book').innerHTML = pages.join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
