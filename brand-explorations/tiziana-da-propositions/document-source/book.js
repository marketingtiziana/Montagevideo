/* Plaquette A4 paysage — 10 propositions de DA */
;(function () {
  const D = window.DAS, CR = window.CRITERIA
  const fr = (t) => t.replace(/ ([?:!;»])/g, ' $1').replace(/« /g, '« ')
  const pages = [], toc = []
  const page = (inner, o = {}) => {
    const n = pages.length + 1
    if (o.toc) toc.push({ n, t: o.toc })
    const foot = o.nofoot ? '' : `<div class="foot" style="${o.fc ? 'color:' + o.fc : ''}"><span>Tiziana Caci · 10 propositions de direction artistique</span><span>${o.label ? o.label + ' · ' : ''}${String(n).padStart(2, '0')}</span></div>`
    pages.push(`<section class="page" style="${o.style || ''}">${fr(inner)}${foot}</section>`)
  }
  const F = (d, p) => `../propositions/${d.id}-${d.slug}/${p}`
  const P = (d, i) => F(d, `post-${String(i + 1).padStart(2, '0')}.jpg`)
  const im = (src, css = '', cls = 'r') => `<img class="${cls}" src="${src}" style="${css}">`
  const cell = (d, i, css = '') => `<div style="aspect-ratio:3/4;overflow:hidden;${css}"><img src="${P(d, i)}" style="width:100%;${i === 2 ? 'margin-top:-22%' : ''}"></div>`
  const grid12 = (d, gap = 1, c = 3) => `<div class="grid" style="grid-template-columns:repeat(${c},1fr);gap:${gap}mm">${Array.from({ length: 12 }, (_, i) => cell(d, i)).join('')}</div>`
  const lbl = (d) => `<div style="font:600 7pt Manrope;letter-spacing:.14em;margin-top:1.6mm;color:#6b6b6b">${d.id} · ${d.name.toUpperCase()}</div>`

  page(`<div style="position:absolute;inset:0;background:#F2F2F0"></div><div style="position:relative"><div class="kick">Personal branding · direction artistique</div><div style="font:500 50pt/.95 'Cormorant Garamond';margin-top:8mm;color:#111">Dix propositions,<br><i>noir, blanc, gris, corporate</i></div><p class="lead">La logique du feed de référence — formats récurrents, texte posé sur la photo, alternance photo / prise de parole — déclinée en dix directions graphiques vraiment différentes.</p></div>
    <div style="position:absolute;left:17mm;right:17mm;bottom:18mm;display:grid;grid-template-columns:repeat(10,1fr);gap:2.5mm">${D.map((d) => `<div>${im(P(d, 11), 'width:100%')}<div style="font:700 7pt Manrope;margin-top:1.5mm;color:#111">${d.id}</div></div>`).join('')}</div>`, { nofoot: true, style: 'color:#111' })
  const tocIdx = pages.length
  page('__TOC__')
  page(`<div class="kick">Méthode</div><h1>Ce qu’on garde de la référence, <i>ce qui change</i></h1>
    <div class="grid g2" style="margin-top:7mm;gap:12mm"><div><h3>On garde la logique</h3>${['Des formats récurrents reconnaissables (« The reality behind business », « Le brief international », « Coulisses du cabinet »)', 'Le texte posé directement sur la photo, pas dans une case', 'L’alternance : photo de Tiziana / prise de parole / photo / format pédagogique', 'Tiziana présente sur au moins une publication sur deux', 'Une phrase forte par post, lisible en miniature'].map((x) => `<div class="card" style="margin-bottom:2mm"><p>${x}</p></div>`).join('')}</div>
    <div><h3>On change l’univers</h3><p>Plus de beige tonal : dix directions noir, blanc, gris, bleu nuit, plus professionnelles et plus construites. Chaque DA a sa propre grammaire (typographie, mise en page, traitement photo), pas seulement une couleur.</p>
    <h3 style="margin-top:6mm">Les 12 publications testées (même ordre partout)</h3><p style="font-size:8.6pt">${['Portrait', 'Réflexion', 'Reel', 'Au bureau', 'Carrousel', 'Coulisses', 'Prise de position', 'Spontané', 'Actualité', 'International', 'Réflexion sur photo', 'Portrait éditorial'].map((x, i) => `<b>${i + 1}</b> ${x}`).join(' · ')}</p>
    <h3 style="margin-top:6mm">Textes</h3><p style="font-size:8.6pt">Uniquement les expressions validées du playbook et l’actualité factures électroniques (source impots.gouv.fr). Les noms de formats sont des propositions.</p></div></div>`, { toc: 'Méthode' })
  for (const s of [0, 5]) page(`<div class="kick">Vue d’ensemble</div><h1>Les feeds ${s ? 'F à J' : 'A à E'}</h1><div class="grid" style="grid-template-columns:repeat(5,1fr);gap:5mm;margin-top:5mm">${D.slice(s, s + 5).map((d) => `<div>${grid12(d, 0.6)}${lbl(d)}</div>`).join('')}</div>`, s ? {} : { toc: 'Vue d’ensemble des 10 feeds' })

  for (const d of D) {
    const sw = `<div style="display:flex;gap:2.5mm">${d.pal.map(([n, c]) => `<div style="flex:1"><div class="r" style="height:12mm;background:${c};box-shadow:inset 0 0 0 .25mm rgba(0,0,0,.12)"></div><div style="font:600 7.4pt Manrope;margin-top:1.2mm">${n}</div><div style="font:500 7pt Manrope;color:#888">${c}</div></div>`).join('')}</div>`
    page(`<div style="display:grid;grid-template-columns:92mm 1fr;gap:9mm;height:100%"><div><div class="kick">Proposition ${d.id} · ${d.family}</div><h1 style="font-size:30pt">${d.name}</h1><p style="margin-top:4mm">${d.concept}</p>
      <h3 style="margin-top:5mm">Palette</h3>${sw}<h3 style="margin-top:5mm">Typographies</h3><p style="font-size:8.6pt">${d.fonts}</p>
      <div class="card" style="margin-top:5mm"><p><b>Forces.</b> ${d.strengths}</p><p style="margin-top:1.5mm"><b>Risques.</b> ${d.risks}</p></div></div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;align-content:start">${[1, 6, 11].map((i) => im(P(d, i), 'width:100%', 'r sh')).join('')}${[3, 4, 8].map((i) => im(P(d, i), 'width:100%', 'r sh')).join('')}</div></div>`, { toc: `${d.id} · ${d.name}`, label: d.id })
    page(`<div style="display:grid;grid-template-columns:60mm 1fr 52mm;gap:8mm;align-items:start"><div>${im(F(d, 'profil-instagram.png'), 'width:60mm', '')}</div><div><div class="kick">Proposition ${d.id}</div><h1 style="font-size:24pt;margin-bottom:4mm">Le feed complet</h1>${grid12(d, 1.2, 4)}</div><div><h3>Couverture de Reel</h3>${im(P(d, 2), 'width:100%', 'r sh')}<h3 style="margin-top:4mm">Stories à la une</h3><div style="display:flex;gap:2mm">${[1, 2, 3].map((k) => im(F(d, `highlight-${k}.jpg`), 'width:14mm;border-radius:50%;box-shadow:0 0 0 .3mm #ccc', '')).join('')}</div></div></div>`, { label: d.id })
  }

  const col = (v) => (v >= 9 ? '#222' : v >= 8 ? '#666' : '#aaa')
  page(`<div class="kick">Évaluation</div><h1>Notation des dix propositions</h1><table class="t" style="margin-top:4mm"><tr><th>Proposition</th>${CR.map((c) => `<th style="font-size:5.8pt">${c}</th>`).join('')}<th>Total</th></tr>${D.map((d) => `<tr><td><b>${d.id}</b> ${d.name}</td>${d.scores.map((v) => `<td style="text-align:center"><span style="display:inline-block;width:6mm;height:6mm;line-height:6mm;border-radius:50%;background:${col(v)};color:#fff;font-weight:700;font-size:7.4pt">${v}</span></td>`).join('')}<td style="text-align:center;font-weight:700">${d.scores.reduce((a, b) => a + b)}/80</td></tr>`).join('')}</table><p class="cap" style="margin-top:3mm">Appréciations créatives pour lancer la discussion, pas des mesures.</p>`, { toc: 'Notation' })
  page(`<div class="kick">Recommandations</div><h1>Comment choisir</h1><div class="grid g2" style="margin-top:6mm;gap:12mm"><div><h3>Notre lecture</h3><p><b>Les plus pro :</b> B Swiss corporate, G Bleu nuit corporate, E Architecture gris.<br><b>Les plus design :</b> D Graphite studio, F Statement, H Split duotone.<br><b>Les plus élégantes :</b> A Éditorial noir & blanc, C Noir premium.<br><b>Les plus naturelles :</b> I Documentaire, J Greige signature.</p><p style="margin-top:3mm">Combinaison souvent efficace : une base sobre (A, B ou G) pour les posts pédagogiques, et une grammaire plus graphique (D ou F) réservée aux Reels et aux prises de position.</p></div>
    <div><h3>Prochaine étape</h3>${['Garder 3 propositions coup de cœur.', 'Les montrer à Tiziana : dans laquelle se reconnaît-elle ?', 'Produire 6 vrais posts dans la finaliste et les tester.', 'Shooting complémentaire : fond studio gris (pour D), réunion avec collaborateurs, face caméra vertical.'].map((x, i) => `<div class="card" style="margin-bottom:2mm"><p><b>0${i + 1}</b> &nbsp; ${x}</p></div>`).join('')}</div></div>`, { toc: 'Recommandations' })
  page(`<div class="kick">Sources</div><h1>Photographies et crédits</h1><div class="grid g3" style="margin-top:6mm;gap:8mm"><div class="card"><h4>Tiziana</h4><p>Photos réelles du shooting, étalonnage et détourage uniquement. Aucune personne générée.</p></div><div class="card"><h4>Architecture</h4><p>Images CC0 (Openverse), proposition E. Sources : sources-photographiques.md.</p></div><div class="card"><h4>Typographies</h4><p>Inter, Manrope, Oswald, Bebas Neue, Cormorant Garamond, Instrument Serif, Fraunces — SIL Open Font License.</p></div></div>`, { toc: 'Sources' })

  pages[tocIdx] = pages[tocIdx].replace('__TOC__', fr(`<div class="kick">Sommaire</div><h1>Contenu</h1><div class="toc" style="margin-top:6mm;columns:2;column-gap:14mm">${toc.map((t) => `<div class="row"><span>${t.t}</span><i>${String(t.n).padStart(2, '0')}</i></div>`).join('')}</div>`))
  document.getElementById('book').innerHTML = pages.join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
