/* 6 DA « créatrice » dans la palette photo (denim, soie ivoire, beige peau, or, anthracite) :
   chaque post a sa propre composition ; le feed est pensé comme une planche (rythme clair / foncé / photo). */
;(function () {
  const E = window.ENG, L = window.LIB, { A, T } = E, X = E.tex
  const t = (c, h) => T(c, h)
  const ROLE = 'Fondatrice & directrice de Fynovates'
  const Q1 = 'Avant de choisir une structure, il faut comprendre la situation.'
  const Q2 = 'Une structure doit servir un projet, pas l’inverse.'
  const Q3 = 'Je préfère comprendre le problème avant de chercher la solution.'
  const Q4 = 'Ce qui est adapté à un entrepreneur ne l’est pas nécessairement à un autre.'
  const QQ = 'Qu’est-ce que cela change pour le reste ?'
  const ACT = 'Réception obligatoire pour toutes les entreprises au 1<sup>er</sup> septembre 2026 ; émission pour les PME au 1<sup>er</sup> septembre 2027. Source : impots.gouv.fr'
  const DN = '#0B162B', DE = '#2E3A5C', SO = '#F3EDE4', PE = '#E0A88C', PC = '#EDC9B4', PD = '#B9826A', OR = '#D5AB74', AN = '#1A1919', AG = '#3C404C', CR = '#FAF6F0'
  const tile = (bg, inner) => `<div style="position:relative;width:1080px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>`
  const ph = (d, k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const cut = (d, k, css, s = 'drop-shadow(0 30px 40px rgba(60,30,20,.35))') => E.cut(d, k, css, s)
  const grain = (a = 0.06) => L.film(a)
  const GOLDG = 'linear-gradient(115deg,#9a6f3e 0%,#f0d3a0 26%,#c0915a 44%,#f8e4c0 60%,#a77b46 78%,#e2bf8a 100%)'
  const gold = `background:${GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent`
  const ten = (s, c, ls = '.24em') => `font:400 ${s}px/1.3 'Tenor Sans';color:${c};letter-spacing:${ls}`
  const gar = (s, c, st = 'normal', w = 400) => `font:${st} ${w} ${s}px/1.14 'EB Garamond';color:${c}`
  const dm = (s, c, st = 'normal') => `font:${st} 400 ${s}px/1.02 'DM Serif Display';color:${c}`
  const cin = (s, c, w = 600, ls = '.18em') => `font:${w} ${s}px/1.1 Cinzel;color:${c};letter-spacing:${ls}`
  const ita = (s, c, ls = '.02em') => `font:400 ${s}px/1.05 Italiana;color:${c};letter-spacing:${ls}`
  const glo = (s, c) => `font:400 ${s}px/1.04 Gloock;color:${c}`
  const bod = (s, c, st = 'normal', w = 700) => `font:${st} ${w} ${s}px/1 'Bodoni Moda';color:${c}`
  const al = (s, c) => `font:400 ${s}px/1 Allura;color:${c}`
  const col = { f: 'saturate(.9) contrast(1.05) brightness(1.02)' }
  const FLT = col.f
  /* zoom sur le portrait denim (1024 × 1536) : centre (cx, cy) en px d’origine, facteur z */
  const DP = '../photographies/tiziana/tz-denim-portrait.jpg'
  const zoom = (css, w, h, cx, cy, z) => A(`${css};width:${w}px;height:${h}px;background:url(${DP}) no-repeat;background-size:${1024 * z}px ${1536 * z}px;background-position:${w / 2 - cx * z}px ${h / 2 - cy * z}px;filter:${FLT}`)
  const PHS = (k) => E.PH(k)
  /* bord déchiré déterministe */
  const rnd = (s) => () => ((s = (s * 9301 + 49297) % 233280) / 233280)
  const torn = (seed = 3, a = 1.4, n = 34) => { const r = rnd(seed), p = []; for (let i = 0; i <= n; i++) p.push(`${(i / n) * 100}% ${r() * a}%`); for (let i = 0; i <= n; i++) p.push(`${100 - r() * a}% ${(i / n) * 100}%`); for (let i = n; i >= 0; i--) p.push(`${(i / n) * 100}% ${100 - r() * a}%`); for (let i = n; i >= 0; i--) p.push(`${r() * a}% ${(i / n) * 100}%`); return `clip-path:polygon(${p.join(',')})` }
  const paper = (c = CR, a = 0.28) => X.paper(c, a)
  const tape = (css) => A(`${css};width:230px;height:70px;background:rgba(236,220,196,.72);box-shadow:0 2px 4px rgba(0,0,0,.12)`)
  const denim = (c = DN) => A(`inset:0;background:${c};background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.055) 0 2px,transparent 2px 7px),repeating-linear-gradient(-45deg,rgba(0,0,0,.22) 0 1px,transparent 1px 6px)`) + L.noise({ alpha: 0.12, freq: 1.1, oct: 2, blend: 'overlay' })
  const satin = () => A(`inset:0;background:linear-gradient(115deg,#EAE2D6 0%,#FBF8F3 28%,#E3DACD 46%,#F9F5EF 60%,#E8E0D4 80%,#F4EEE6 100%)`)
  const skin = (c = PC) => A(`inset:0;background:radial-gradient(90% 90% at 40% 30%,${c},${PE} 130%)`) + grain(0.04)
  const duo = (k, css, pos, dark = DN, light = PE) => A(`${css};overflow:hidden;isolation:isolate`, `<img src="${PHS(k)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${pos};filter:grayscale(1) contrast(1.15) brightness(1.05)">` + A(`inset:0;background:${light};mix-blend-mode:multiply`) + A(`inset:0;background:${dark};mix-blend-mode:lighten`))
  const ring = (id, txt, c, r = 250, fs = 34) => `<svg viewBox="0 0 600 600" style="position:absolute;inset:0;width:100%;height:100%"><defs><path id="${id}" d="M300,300 m-${r},0 a${r},${r} 0 1,1 ${2 * r},0 a${r},${r} 0 1,1 -${2 * r},0"/></defs><text style="font:400 ${fs}px 'Tenor Sans';letter-spacing:9px" fill="${c}"><textPath href="#${id}">${txt}</textPath></text></svg>`
  const lab = (x, c, css) => t(`${css};${ten(22, c)}`, x)

  const DAS = [
    { id: 'C1', slug: 'le-collage', name: 'Le collage éditorial', fam: 'Créatrice', pal: [['Soie ivoire', SO], ['Beige peau', PE], ['Denim nuit', DN], ['Or bijou', OR]],
      logic: 'Un carnet de créatrice : papiers déchirés, rubans adhésifs, découpes et annotations manuscrites. Chaque post est un collage différent, le feed garde un damier clair / denim.', typo: 'Bodoni Moda · Allura (manuscrit) · Tenor Sans', spec: ["font:400 40pt/1 Allura;color:#B9826A", 'Tiziana', "font:700 22pt 'Bodoni Moda'", 'Caci'], risk: 'Le collage doit rester aéré et précis pour garder la stature dirigeante.' },
    { id: 'C2', slug: 'le-moodboard', name: 'Le moodboard', fam: 'Créatrice', pal: [['Peau clair', PC], ['Soie ivoire', SO], ['Denim', DE], ['Or bijou', OR]],
      logic: 'Quiet luxury : grilles irrégulières, gros plans sur les détails de sa tenue (collier, boutons, montre, denim, soie), filets fins et beaucoup d’air.', typo: 'Italiana · Tenor Sans · EB Garamond italique', spec: ["font:400 30pt/1 Italiana", 'The Whole Picture', "font:400 10pt 'Tenor Sans';letter-spacing:.3em", 'OR · DENIM · SOIE · PEAU'], risk: 'Les détails doivent toujours ramener à elle et au propos, pas à la mode.' },
    { id: 'C3', slug: 'le-magazine', name: 'Le magazine', fam: 'Créatrice', pal: [['Soie ivoire', SO], ['Denim nuit', DN], ['Beige peau', PE], ['Anthracite', AN]],
      logic: 'Chaque post est une page différente d’un même magazine : couverture, sommaire, citation exergue, portrait, chiffre, définition, colophon. Le feed se feuillette.', typo: 'DM Serif Display · EB Garamond · Tenor Sans', spec: ["font:400 30pt/1 'DM Serif Display'", 'The Whole Picture', "font:italic 400 14pt 'EB Garamond'", 'Sommaire — 01 Réflexion · 02 Point de vue'], risk: 'Aucun vrai titre de presse : le magazine est son concept, sans parution sous-entendue.' },
    { id: 'C4', slug: 'la-papeterie', name: 'La papeterie', fam: 'Créatrice', pal: [['Papier coton', CR], ['Beige peau', PE], ['Denim', DE], ['Or bijou', OR]],
      logic: 'Sa correspondance d’affaires : carte de visite gaufrée, enveloppe scellée, cartes de correspondance, carte postale, étiquette. Chaque post est un objet papier photographié.', typo: 'Cinzel · EB Garamond · Allura (signature)', spec: ['font:600 20pt Cinzel;letter-spacing:.25em', 'TIZIANA CACI', "font:400 28pt Allura;color:#B9826A", 'Tiziana'], risk: 'Les objets doivent rester sobres et réalistes, sans effet « faire-part ».' },
    { id: 'C5', slug: 'le-studio-creatif', name: 'Le studio créatif', fam: 'Créatrice', pal: [['Denim nuit', DN], ['Beige peau', PE], ['Soie ivoire', SO], ['Anthracite', AN]],
      logic: 'Des cadrages audacieux : très gros plans, duotones denim / peau, photo dans les lettres, portrait répété, texte en cercle, reflet. Le plus « créatrice de contenu ».', typo: 'Bodoni Moda · Tenor Sans · DM Serif italique', spec: ["font:700 30pt/1 'Bodoni Moda'", 'COMPRENDRE', "font:400 10pt 'Tenor Sans';letter-spacing:.3em", 'THE WHOLE PICTURE · TIZIANA CACI'], risk: 'Les effets doivent rester rares dans la vraie vie : un effet fort par post, pas plus.' },
    { id: 'C6', slug: 'arches-et-formes', name: 'Arches & formes', fam: 'Créatrice', pal: [['Peau clair', PC], ['Beige peau', PE], ['Denim', DE], ['Or bijou', OR]],
      logic: 'Arches, cercles et pilules dans les couleurs de la palette, qui accueillent photos et phrases. Doux, graphique et très reconnaissable en miniature.', typo: 'Gloock · Italiana · Tenor Sans', spec: ["font:400 28pt Gloock", 'Comprendre la situation', "font:400 10pt 'Tenor Sans';letter-spacing:.3em", 'ARCHE · CERCLE · PILULE'], risk: 'Esthétique répandue sur Instagram : la singularité vient des matières et des textes.' },
  ]
  DAS.forEach((d) => { d.grade = col; d.bio = ['Fondatrice & directrice de @fynovates', 'The reality behind business.']; d.ring = d.pal[2][1]; d.bg = d.pal[0][1] })
  const R = {}

  /* C1 — Le collage éditorial */
  R.C1 = (d) => [
    tile(SO, paper(SO) + A(`left:120px;top:140px;width:840px;height:880px;${torn(7, 1.2)};background:#fff;padding:26px;box-sizing:border-box;transform:rotate(-2deg)`, ph(d, 'denim-portrait', 'inset:26px', '50% 20%')) + tape('left:420px;top:110px;transform:rotate(-6deg)') + t(`left:110px;top:1070px;${al(190, PD)}`, 'Tiziana') + t(`left:600px;top:1150px;${bod(120, DN)}`, 'Caci') + lab(ROLE.toUpperCase(), DN, 'left:120px;top:80px')),
    tile(PE, paper(PE, 0.35) + A(`left:90px;top:300px;width:900px;height:760px;${torn(11, 1.6)};transform:rotate(2deg)`, denim() + t(`left:80px;right:80px;top:110px;${bod(86, SO)}`, Q3)) + tape('left:110px;top:270px;transform:rotate(-12deg)') + tape('left:760px;top:1010px;transform:rotate(-8deg)') + A('left:700px;top:120px;width:260px;height:260px;border-radius:50%;overflow:hidden;border:10px solid ' + CR, zoom('left:0;top:0', 240, 240, 475, 330, 0.9)) + lab('RÉFLEXION', DN, 'left:90px;top:150px')),
    tile(SO, paper(SO) + A(`left:120px;top:200px;width:840px;height:840px;${torn(5, 1.3)};transform:rotate(1.5deg);overflow:hidden`, zoom('left:0;top:0', 840, 840, 505, 690, 2.4)) + t(`left:130px;top:1100px;${al(110, PD)}`, 'le détail') + lab('OR · COLLIER', DN, 'left:560px;top:1150px')),
    tile(DN, denim() + ['The', 'Whole', 'Picture'].map((w, i) => A(`left:${[120, 260, 160][i]}px;top:${300 + i * 300}px;${torn(20 + i, 3)};background:${[SO, PE, CR][i]};padding:40px 70px;transform:rotate(${[-3, 2, -1][i]}deg)`, `<div style="${bod(150, DN, i === 1 ? 'italic' : 'normal', i === 1 ? 400 : 700)}">${w}</div>`)).join('') + lab('TIZIANA CACI', PC, 'left:120px;bottom:120px')),
    tile(CR, A(`inset:0;${torn(9, 0.8)}`, ph(d, 'bibliotheque-sourire', 'inset:0', '50% 30%')) + A(`left:0;right:0;bottom:0;height:260px;background:${CR};${torn(13, 12)}`) + t(`left:110px;bottom:90px;${al(120, PD)}`, 'au bureau')),
    tile(SO, paper(SO) + A(`left:420px;top:560px;width:560px;height:230px;${torn(17, 4)};background:${PE};transform:rotate(-3deg)`) + t(`left:100px;right:100px;top:250px;${bod(118, DN)}`, Q2) + lab('POINT DE VUE', PD, 'left:100px;top:150px')),
    tile(DN, denim() + A(`left:130px;top:200px;width:820px;height:1040px;background:${CR};${torn(23, 1.4)};transform:rotate(-1.5deg)`, paper(CR, 0.25) + t(`left:70px;top:80px;${ten(22, PD)}`, 'ACTUALITÉ · IMPOTS.GOUV.FR') + t(`left:70px;right:70px;top:160px;${bod(96, DN)}`, 'Factures électroniques') + A('left:70px;width:200px;top:420px;height:3px;background:' + PD) + t(`left:70px;right:80px;top:470px;${gar(42, DN)}`, ACT)) + A('left:700px;top:150px;width:60px;height:190px;border:9px solid ' + OR + ';border-radius:30px;transform:rotate(10deg)')),
    tile(PE, skin(PE) + A(`left:140px;top:240px;width:800px;height:800px;border-radius:50%;background:${SO};${torn(31, 1.5)}`) + cut(d, 'denim-portrait', 'left:180px;top:200px;width:720px') + lab('TIZIANA CACI', DN, 'left:110px;top:110px')),
    tile(DN, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + A(`left:110px;right:110px;bottom:130px;background:${CR};${torn(37, 2.5)};padding:70px 70px 80px;transform:rotate(-1deg)`, `<div style="${gar(58, DN)}">${Q4}</div>`) + tape('left:420px;bottom:560px;transform:rotate(-4deg)')),
    tile(SO, paper(SO) + [['studio-marine', '50% 20%'], ['restaurant-bras-croises', '50% 25%'], ['fenetre-ronde-contre-jour', '50% 40%']].map(([k, p], i) => A(`left:${90 + i * 310}px;top:${180 + (i % 2) * 120}px;width:300px;height:980px;${torn(41 + i, 2)};transform:rotate(${[-2, 1.5, -1][i]}deg);overflow:hidden`, ph(d, k, 'inset:0', p))).join('') + t(`left:110px;bottom:90px;${al(90, PD)}`, 'trois moments')),
    tile(DN, denim() + t(`left:90px;right:90px;top:330px;${al(190, PC)}`, QQ) + A('left:120px;top:1060px;width:600px;height:8px;border-radius:4px;background:' + GOLDG + ';transform:rotate(-3deg)') + lab('LA QUESTION SIGNATURE', OR, 'left:110px;top:150px')),
    tile(SO, paper(SO) + t(`left:0;right:0;top:330px;text-align:center;${ita(470, DN, '-.02em')}`, 'TC') + A(`left:0;right:0;bottom:0;height:360px;background:${PE};${torn(51, 10)}`) + t(`left:0;right:0;bottom:150px;text-align:center;${ten(30, DN, '.4em')}`, 'FYNOVATES')),
  ]

  /* C2 — Le moodboard */
  R.C2 = (d) => {
    const fine = (c = DN) => A(`inset:44px;border:2px solid ${c};opacity:.35`)
    const sw = (x, y, w, h, c, n) => A(`left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${c}`) + t(`left:${x}px;top:${y + h + 18}px;${ten(18, DN, '.2em')}`, n)
    return [
      tile(SO, ph(d, 'denim-portrait', 'left:90px;top:90px;width:560px;height:900px', '50% 20%') + sw(700, 90, 290, 270, PE, 'BEIGE PEAU') + sw(700, 440, 290, 270, DE, 'DENIM') + sw(700, 790, 290, 200, OR, 'OR') + t(`left:90px;top:1080px;${ita(130, DN)}`, 'Tiziana Caci') + lab(ROLE.toUpperCase(), PD, 'left:96px;top:1250px')),
      tile(PC, zoom('inset:0', 1080, 1440, 505, 700, 2.9) + fine(SO) + lab('OR · #D5AB74', SO, 'left:90px;bottom:90px')),
      tile(PC, skin(PC) + t(`left:110px;right:110px;top:420px;text-align:center;${ita(108, DN)}`, Q1) + A('left:490px;top:300px;width:100px;height:2px;background:' + DN) + lab('TIZIANA CACI', DN, 'left:0;right:0;bottom:140px;text-align:center')),
      tile(SO, zoom('left:90px;top:200px', 430, 900, 120, 1180, 3) + zoom('left:560px;top:200px', 430, 900, 300, 1060, 2.6) + lab('DENIM', DN, 'left:90px;top:1140px') + lab('SOIE', DN, 'left:560px;top:1140px') + t(`left:90px;top:1220px;${gar(52, DN, 'italic')}`, 'Les matières d’une journée.')),
      tile(SO, ph(d, 'studio-marine-reflexion', 'left:310px;top:150px;width:460px;height:900px', '50% 20%') + t(`left:310px;top:1090px;${gar(40, DN, 'italic')}`, 'Réflexion,') + lab('STUDIO', PD, 'left:310px;top:1160px')),
      tile(DN, A('inset:0;background:' + DN) + grain(0.05) + [PE, PC, SO, OR, DE].map((c, i) => A(`left:${130 + i * 168}px;top:300px;width:150px;height:520px;background:${c}`)).join('') + t(`left:130px;top:900px;width:820px;${ita(120, SO)}`, 'The Whole Picture')),
      tile(PC, skin(PC) + ph(d, 'bibliotheque-ordinateur', 'left:390px;top:110px;width:600px;height:760px', '40% 35%') + A(`left:90px;top:620px;width:620px;height:auto;background:${CR};padding:60px;box-shadow:0 30px 50px -24px rgba(0,0,0,.35)`, `<div style="${ten(18, PD)}">RÉFLEXION</div><div style="${gar(56, DN)};margin-top:24px">${Q3}</div>`)),
      tile(SO, zoom('left:0;top:430px', 1080, 360, 475, 335, 2.2) + t(`left:100px;right:100px;top:150px;${ita(92, DN)}`, QQ) + lab('LA QUESTION SIGNATURE', PD, 'left:100px;top:880px')),
      tile(SO, fine() + lab('ACTUALITÉ', PD, 'left:110px;top:150px') + t(`left:110px;right:110px;top:220px;${ita(120, DN)}`, 'Factures électroniques') + [['Réception', 'Toutes les entreprises', '1er sept. 2026'], ['Émission', 'PME', '1er sept. 2027']].map(([a, b, c], i) => A(`left:110px;right:110px;top:${620 + i * 190}px;height:170px;border-top:2px solid rgba(11,22,43,.3);display:flex;align-items:center;gap:40px`, `<div style="${ten(24, DN)};width:240px">${a.toUpperCase()}</div><div style="${gar(44, DN, 'italic')};flex:1">${b}</div><div style="${ita(56, DN)}">${c}</div>`)).join('') + t(`left:110px;bottom:120px;${ten(18, PD)}`, 'SOURCE : IMPOTS.GOUV.FR')),
      tile(PC, zoom('left:150px;top:150px', 780, 900, 770, 1440, 3.2) + t(`left:150px;top:1110px;${ita(90, DN)}`, '2026 → 2027') + lab('LE CALENDRIER DE L’ACTUALITÉ', PD, 'left:154px;top:1230px')),
      tile(DE, A('inset:0;background:' + DE) + grain(0.05) + t(`left:110px;right:110px;top:380px;${ita(118, SO)}`, Q2) + A('left:110px;top:260px;width:120px;height:2px;background:' + OR)),
      tile(SO, ph(d, 'denim-portrait', 'left:70px;top:70px;right:70px;bottom:250px', '50% 15%') + t(`left:70px;bottom:110px;${ita(96, DN)}`, 'Tiziana Caci') + lab('FYNOVATES', PD, 'right:70px;bottom:128px')),
    ]
  }

  /* C3 — Le magazine */
  R.C3 = (d) => {
    const folio = (n, c = DN) => t(`left:90px;bottom:60px;${ten(18, c)}`, `THE WHOLE PICTURE — ${n}`)
    return [
      tile(DN, ph(d, 'denim-portrait', 'inset:0', '50% 18%') + A('inset:0;background:linear-gradient(180deg,rgba(11,22,43,.25),transparent 30%,transparent 65%,rgba(11,22,43,.75))') + t(`left:0;right:0;top:50px;text-align:center;white-space:nowrap;${dm(116, SO)}`, 'The Whole Picture') + t(`left:80px;bottom:200px;width:600px;${dm(70, SO)}`, 'Tiziana Caci') + t(`left:80px;bottom:130px;${ten(20, PC)}`, ROLE.toUpperCase()) + t(`right:80px;bottom:150px;width:330px;text-align:right;${gar(36, SO, 'italic')}`, '« Une structure doit servir un projet, pas l’inverse. »')),
      tile(SO, X.paper(SO, 0.15) + t(`left:90px;top:130px;${dm(120, DN)}`, 'Sommaire') + [['01', 'Réflexion'], ['02', 'Point de vue'], ['03', 'Actualité'], ['04', 'La question']].map(([n, x], i) => A(`left:90px;right:440px;top:${380 + i * 150}px;height:130px;border-bottom:2px solid rgba(11,22,43,.2);display:flex;align-items:baseline;gap:30px`, `<span style="${dm(70, PE)}">${n}</span><span style="${gar(54, DN)}">${x}</span>`)).join('') + ph(d, 'studio-marine', 'right:90px;top:380px;width:300px;height:560px', '50% 20%') + folio('02')),
      tile(PC, skin(PC) + t(`left:60px;top:40px;${dm(560, PE)}`, '“') + t(`left:110px;right:110px;top:420px;${dm(104, DN, 'italic')}`, Q3) + t(`left:110px;bottom:160px;${ten(22, DN)}`, '— TIZIANA CACI') + folio('03')),
      tile(SO, ph(d, 'restaurant-bras-croises', 'left:0;top:0;width:560px;height:1440px', '50% 25%') + t(`left:620px;top:150px;${ten(20, PD)}`, 'PORTRAIT') + t(`left:620px;top:220px;width:400px;${dm(96, DN)}`, 'Tiziana Caci') + t(`left:620px;top:480px;width:400px;${gar(40, DN, 'italic')}`, ROLE + '.') + A('left:620px;top:650px;width:80px;height:3px;background:' + PE) + t(`left:620px;top:700px;width:390px;${gar(36, DN)}`, 'The Whole Picture : regarder l’ensemble.'.replace(' : regarder l’ensemble.', '.')) + folio('04')),
      tile(SO, X.paper(SO, 0.15) + lab('ESSAI', PD, 'left:110px;top:150px') + t(`left:110px;right:110px;top:250px;${gar(72, DN)}`, `<span style="float:left;${dm(330, DN)};line-height:.78;margin:12px 26px 0 0">A</span>${Q1.slice(1)}`) + folio('05')),
      tile(DN, A('inset:0;background:' + DN) + grain(0.05) + lab('ACTUALITÉ · EN CHIFFRES', PE, 'left:100px;top:130px') + t(`left:90px;top:220px;${dm(330, SO)}`, '2026') + t(`left:100px;top:560px;width:860px;${gar(42, PC)}`, 'Réception des factures électroniques obligatoire pour toutes les entreprises.') + t(`left:90px;top:760px;${dm(330, PE)}`, '2027') + t(`left:100px;top:1100px;width:860px;${gar(42, PC)}`, 'Émission obligatoire pour les PME. Source : impots.gouv.fr') + folio('06', PC)),
      tile(AN, ph(d, 'bibliotheque-ordinateur', 'left:0;top:0;width:1080px;height:1120px', '40% 35%') + A('left:0;right:0;bottom:0;height:320px;background:' + SO) + t(`left:90px;bottom:170px;${dm(64, DN)}`, 'Au bureau.') + t(`left:90px;bottom:110px;${gar(34, DN, 'italic')}`, 'Tiziana Caci, fondatrice et directrice de Fynovates.') + folio('07')),
      tile(PE, skin(PE) + t(`left:110px;top:220px;${dm(150, DN)}`, 'Structure') + t(`left:116px;top:400px;${gar(44, DN, 'italic')}`, 'nom féminin · selon Tiziana Caci') + A('left:110px;top:480px;width:860px;height:2px;background:' + DN) + t(`left:110px;right:110px;top:540px;${gar(82, DN)}`, Q2) + folio('08')),
      tile(SO, X.paper(SO, 0.15) + lab('LE POINT DE VUE', PD, 'left:110px;top:150px') + t(`left:110px;right:110px;top:240px;${dm(88, DN)}`, Q4) + A('left:110px;bottom:170px;width:130px;height:130px;border-radius:50%;overflow:hidden', ph(d, 'denim-portrait', 'inset:0', '50% 15%')) + t(`left:270px;bottom:210px;${ten(22, DN)}`, 'PAR TIZIANA CACI') + folio('09')),
      tile(AN, ph(d, 'salle-restaurant', 'inset:0', '50% 40%') + A('inset:0;background:linear-gradient(180deg,transparent 45%,rgba(26,25,25,.85))') + t(`left:90px;bottom:180px;width:900px;${dm(110, SO)}`, 'Entre deux<br>rendez-vous.') + folio('10', PC)),
      tile(PC, skin(PC) + t(`left:90px;right:90px;top:300px;${dm(150, DN)}`, QQ) + t(`left:96px;bottom:200px;${ten(22, DN)}`, 'LA QUESTION SIGNATURE') + folio('11')),
      tile(DN, A('inset:0;background:' + DN) + grain(0.05) + t(`left:0;right:0;top:360px;text-align:center;${dm(300, '')};${gold}`, 'TC') + t(`left:0;right:0;top:760px;text-align:center;${gar(54, SO, 'italic')}`, 'The Whole Picture') + t(`left:0;right:0;top:860px;text-align:center;${ten(22, PC)}`, 'PAR TIZIANA CACI · FYNOVATES') + folio('12', PC)),
    ]
  }

  /* C4 — La papeterie */
  R.C4 = (d) => {
    const card = (css, inner, rot = 0, c = CR) => A(`${css};box-shadow:0 30px 50px -20px rgba(40,20,10,.45);transform:rotate(${rot}deg);overflow:hidden`, paper(c, 0.32) + inner)
    const seal = (x, y, r = 200) => A(`left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:48% 52% 50% 50%;background:radial-gradient(circle at 38% 32%,#4A5A86,${DE} 55%,#0b1326);box-shadow:0 10px 20px rgba(0,0,0,.35),inset 0 -6px 12px rgba(0,0,0,.4)`, t(`inset:0;display:flex;align-items:center;justify-content:center;font:600 ${r * 0.3}px Cinzel;color:#3a4a74;text-shadow:0 -2px 1px rgba(0,0,0,.5),0 2px 1px rgba(255,255,255,.2)`, 'TC'))
    const blind = (s, c) => `font:400 ${s}px/1 Italiana;color:${c};text-shadow:-2px -2px 3px rgba(255,255,255,.55),3px 3px 4px rgba(120,70,45,.35)`
    return [
      tile(PE, skin(PE) + card('left:150px;top:470px;width:780px;height:450px', t(`left:70px;top:90px;${cin(46, DN, 600, '.18em')}`, 'TIZIANA CACI') + t(`left:72px;top:170px;${gar(34, DN, 'italic')}`, 'Fondatrice & directrice') + t(`left:72px;bottom:80px;${ten(22, PD)}`, 'FYNOVATES'), -3) + card('left:230px;top:620px;width:780px;height:450px', A('inset:0;background:' + DN) + t(`inset:0;display:flex;align-items:center;justify-content:center;${cin(90, '', 400, '.1em')};${gold}`, 'TC'), 6, DN)),
      tile(SO, satin() + card('left:110px;top:330px;width:860px;height:600px', A('left:0;right:0;top:0;height:300px;background:linear-gradient(160deg,rgba(0,0,0,.06),transparent);clip-path:polygon(0 0,100% 0,50% 100%)') + t(`left:80px;bottom:90px;${gar(46, DN)}`, 'Tiziana Caci<br><span style="font-style:italic">Fynovates</span>'), -2) + seal(450, 520)),
      tile(DN, A('inset:0;background:' + DN) + grain(0.05) + card('left:150px;top:250px;width:780px;height:940px', lab('RÉFLEXION', PD, 'left:70px;top:80px') + t(`left:70px;right:70px;top:170px;${gar(76, DN)}`, Q3) + t(`left:70px;bottom:80px;${al(90, PD)}`, 'Tiziana'), 2)),
      tile(PC, skin(PC) + A('left:150px;top:230px;width:780px;height:980px;background:' + CR + ';padding:40px;box-sizing:border-box;box-shadow:0 20px 30px -15px rgba(0,0,0,.35);transform:rotate(-1deg)', ph(d, 'denim-portrait', 'inset:40px 40px 140px', '50% 18%') + t(`left:44px;bottom:40px;${al(80, PD)}`, 'portrait, studio')) + [[140, 220], [880, 220]].map(([x, y]) => A(`left:${x}px;top:${y}px;width:70px;height:70px;background:${DN};clip-path:polygon(0 0,100% 0,0 100%)`)).join('')),
      tile(PE, skin(PE) + t(`left:0;right:0;top:420px;text-align:center;${blind(420, PE)}`, 'TC') + t(`left:0;right:0;top:960px;text-align:center;${ten(26, PD, '.5em')}`, 'TIZIANA CACI')),
      tile(SO, satin() + card('left:110px;top:150px;width:860px;height:1140px', t(`left:80px;top:90px;${ten(20, PD)}`, 'POINT DE VUE') + t(`left:80px;right:80px;top:180px;${gar(84, DN)}`, Q2) + t(`left:80px;bottom:120px;${al(130, DE)}`, 'Tiziana') + A('left:80px;bottom:110px;width:340px;height:2px;background:' + DE), -1)),
      tile(DE, A('inset:0;background:' + DE) + grain(0.05) + card('left:130px;top:220px;width:820px;height:1020px', A('left:0;right:0;top:0;height:120px;background:' + PE, t(`left:70px;top:42px;${ten(24, DN)}`, 'NOTE · ACTUALITÉ')) + t(`left:70px;right:70px;top:190px;${gar(84, DN)}`, 'Factures électroniques') + t(`left:70px;right:70px;top:420px;${gar(42, DN)}`, ACT), 1.5) + A('left:740px;top:170px;width:60px;height:190px;border:9px solid ' + OR + ';border-radius:30px;transform:rotate(8deg)')),
      tile(PC, skin(PC) + [3, -4, 7].map((r, i) => card(`left:${170 + i * 20}px;top:${330 - i * 20}px;width:740px;height:820px`, i === 2 ? t(`left:70px;right:70px;top:140px;${gar(78, DN, 'italic')}`, QQ) + lab('LA QUESTION SIGNATURE', PD, 'left:70px;bottom:90px') : '', r, i === 1 ? SO : CR)).join('')),
      tile(SO, satin() + A('left:150px;top:200px;width:780px;height:960px;background:' + PC + ';padding:70px;box-sizing:border-box;box-shadow:0 20px 30px -15px rgba(0,0,0,.3)', ph(d, 'fenetre-ronde-lecture', 'inset:70px', '50% 35%')) + t(`left:160px;top:1200px;${al(100, PD)}`, 'lecture, côté fenêtre')),
      tile(DN, A('inset:0;background:' + DN) + grain(0.05) + A('left:530px;top:0;width:4px;height:420px;background:' + PE) + A('left:290px;top:400px;width:500px;height:760px;clip-path:polygon(18% 0,82% 0,100% 12%,100% 100%,0 100%,0 12%);box-shadow:0 20px 30px rgba(0,0,0,.4)', paper(CR, 0.3) + A('left:225px;top:60px;width:50px;height:50px;border-radius:50%;background:' + DN) + t(`left:50px;right:50px;top:200px;text-align:center;${ita(96, DN)}`, 'The Whole Picture') + t(`left:0;right:0;bottom:90px;text-align:center;${ten(18, PD)}`, 'T · C'))),
      tile(PE, skin(PE) + card('left:110px;top:250px;width:860px;height:940px', A('left:0;top:0;width:430px;height:100%;background:linear-gradient(90deg,rgba(0,0,0,.08),transparent)') + t(`left:80px;right:80px;top:200px;${gar(72, DN)}`, Q4), -1.5)),
      tile(SO, satin() + card('left:90px;top:300px;width:900px;height:620px', A('left:450px;top:70px;width:2px;height:480px;background:rgba(11,22,43,.25)') + t(`left:60px;top:80px;width:350px;${gar(44, DN, 'italic')}`, Q1) + A('right:60px;top:60px;width:150px;height:180px;border:3px dashed ' + PD, t(`inset:0;display:flex;align-items:center;justify-content:center;${cin(40, PD)}`, 'TC')) + [320, 400, 480].map((y) => A(`left:500px;right:60px;top:${y}px;height:2px;background:rgba(11,22,43,.25)`)).join('') + t(`left:500px;top:340px;${al(70, DE)}`, 'Fynovates'), 2) + lab('CARTE POSTALE', PD, 'left:100px;top:1040px')),
    ]
  }

  /* C5 — Le studio créatif */
  R.C5 = (d) => [
    tile(PE, zoom('left:0;top:0', 1080, 1440, 600, 380, 2.3) + t(`left:60px;top:120px;writing-mode:vertical-rl;transform:rotate(180deg);${bod(150, SO)}`, 'Tiziana Caci')),
    tile(DN, duo('studio-marine', 'inset:0', '50% 20%', DN, PE) + t(`left:90px;bottom:120px;${ten(26, PC)}`, 'THE WHOLE PICTURE')),
    tile(SO, A('inset:0;background:' + SO) + t(`left:0;right:0;top:120px;text-align:center;white-space:nowrap;font:700 300px/.9 'Bodoni Moda';background:url(${PHS('denim-portrait')}) 50% 78%/cover;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:2px #0B162B;letter-spacing:-.02em`, 'COM<br>PREN<br>DRE') + t(`left:110px;right:110px;top:1080px;${gar(54, DN, 'italic')}`, 'Je préfère comprendre le problème avant de chercher la solution.') + t(`left:110px;bottom:110px;${ten(20, PD)}`, 'RÉFLEXION')),
    tile(PE, A('left:0;right:0;top:0;height:760px;background:' + PE) + A('left:0;right:0;top:760px;bottom:0;background:' + DN) + grain(0.05) + cut(d, 'denim-portrait', 'left:180px;top:170px;width:720px', 'drop-shadow(0 20px 30px rgba(0,0,0,.35))') + t(`left:90px;top:90px;${ten(22, DN)}`, 'TIZIANA CACI') + t(`right:90px;bottom:90px;${ten(22, PC)}`, 'FYNOVATES')),
    tile(AN, [0, 1, 2].map((i) => A(`left:${i * 360}px;top:0;width:360px;height:1440px;overflow:hidden`, ph(d, 'denim-portrait', `left:${-i * 360 + (i - 1) * 40}px;top:${(i - 1) * 60}px;width:1080px;height:1440px`, '50% 20%'))).join('') + A('inset:0;background:linear-gradient(90deg,rgba(11,22,43,.0),rgba(11,22,43,.0) 66%,rgba(11,22,43,.35))')),
    tile(SO, A('inset:0;background:' + SO) + grain(0.03) + A('left:450px;top:200px;width:180px;height:240px;overflow:hidden', ph(d, 'studio-marine-reflexion', 'inset:0', '50% 20%')) + t(`left:220px;right:220px;top:620px;text-align:center;${gar(54, DN)}`, Q3) + t(`left:0;right:0;bottom:150px;text-align:center;${ten(18, PD)}`, 'TIZIANA CACI')),
    tile(DN, A('inset:0;background:' + DN) + grain(0.05) + A('left:240px;top:420px;width:600px;height:600px;border-radius:50%;overflow:hidden', zoom('left:0;top:0', 600, 600, 490, 420, 1.15)) + A('left:90px;top:270px;width:900px;height:900px', ring('r5', 'THE WHOLE PICTURE · TIZIANA CACI · FYNOVATES · THE WHOLE PICTURE ·', PC, 270, 32))),
    tile(PE, duo('bibliotheque-sourire', 'inset:0', '50% 30%', DE, PC) + A(`left:90px;right:90px;bottom:120px;padding:60px;background:rgba(11,22,43,.86)`, `<div style="${dm(70, SO)}">${Q2}</div>`)),
    tile(SO, A('inset:0;background:' + SO) + t(`left:70px;top:150px;font:700 390px/1 'Bodoni Moda';color:transparent;-webkit-text-stroke:4px ${DN}`, '2026') + t(`left:70px;top:620px;font:700 390px/1 'Bodoni Moda';color:${PE}`, '2027') + t(`left:90px;top:1080px;width:900px;${gar(38, DN)}`, ACT) + t(`left:90px;top:80px;${ten(20, PD)}`, 'FACTURES ÉLECTRONIQUES')),
    tile(AN, ph(d, 'denim-portrait', 'left:0;top:0;width:1080px;height:800px', '50% 18%') + A('left:0;top:800px;width:1080px;height:640px;overflow:hidden;opacity:.35;transform:scaleY(-1);filter:blur(2px)', ph(d, 'denim-portrait', 'left:0;top:-160px;width:1080px;height:800px', '50% 18%')) + A('left:0;right:0;top:800px;bottom:0;background:linear-gradient(180deg,rgba(26,25,25,.2),' + AN + ' 70%)') + t(`left:90px;bottom:130px;${dm(80, SO, 'italic')}`, 'Réfléchir avant d’agir.'.replace('Réfléchir avant d’agir.', 'The Whole Picture'))),
    tile(PC, A('inset:0;background:' + PC) + t(`left:0;right:0;top:20px;text-align:center;font:700 1250px/1 'Bodoni Moda';background:url(${PHS('denim-portrait')}) 50% 80%/cover;-webkit-background-clip:text;background-clip:text;color:transparent`, '?') + t(`left:90px;right:90px;bottom:120px;${dm(66, DN, 'italic')}`, QQ)),
    tile(SO, A('inset:0;background:' + SO) + [[505, 700, 2.6, 'COLLIER'], [470, 330, 2.2, 'REGARD'], [770, 1450, 3, 'MONTRE'], [410, 975, 3.4, 'BOUTON']].map(([cx, cy, z, n], i) => zoom(`left:${80 + (i % 2) * 470}px;top:${100 + Math.floor(i / 2) * 640}px`, 450, 540, cx, cy, z) + t(`left:${80 + (i % 2) * 470}px;top:${660 + Math.floor(i / 2) * 640}px;${ten(18, DN)}`, n)).join('')),
  ]

  /* C6 — Arches & formes */
  R.C6 = (d) => {
    const arch = (css, inner, bg = 'transparent') => A(`${css};border-radius:999px 999px 0 0;overflow:hidden;background:${bg}`, inner)
    return [
      tile(PC, skin(PC) + A('left:640px;top:140px;width:320px;height:320px;border-radius:50%;background:' + OR) + arch('left:170px;top:300px;width:740px;height:1000px', ph(d, 'denim-portrait', 'inset:0', '50% 18%')) + t(`left:110px;top:110px;${glo(80, DN)}`, 'Tiziana Caci')),
      tile(SO, A('inset:0;background:' + SO) + grain(0.03) + A('left:90px;top:270px;width:900px;height:900px;border-radius:50%;background:' + DE, t(`left:150px;right:150px;top:250px;text-align:center;${glo(68, SO)}`, Q3))),
      tile(PE, skin(PE) + arch('left:250px;top:250px;width:620px;height:980px', '', 'transparent') + A('left:210px;top:210px;width:620px;height:980px;border:4px solid ' + DN + ';border-radius:999px 999px 0 0') + arch('left:250px;top:250px;width:620px;height:980px', ph(d, 'bibliotheque-ordinateur', 'inset:0', '40% 35%'))),
      tile(DN, A('inset:0;background:' + DN) + grain(0.05) + A('left:190px;top:200px;width:700px;height:350px;border-radius:350px 350px 0 0;background:' + PE) + A('left:190px;top:550px;width:700px;height:350px;background:' + PC) + A('left:365px;top:900px;width:350px;height:175px;border-radius:0 0 175px 175px;background:' + OR) + t(`left:0;right:0;top:1150px;text-align:center;${ita(110, SO)}`, 'The Whole Picture')),
      tile(SO, A('inset:0;background:' + SO) + A('left:140px;top:250px;width:800px;height:800px;border-radius:50%;background:' + PE) + cut(d, 'denim-portrait', 'left:190px;top:170px;width:700px') + t(`left:0;right:0;bottom:100px;text-align:center;${ten(24, DN)}`, ROLE.toUpperCase())),
      tile(PC, skin(PC) + A('left:110px;top:400px;width:860px;height:640px;border-radius:320px;background:' + DN, t(`left:110px;right:110px;top:170px;text-align:center;${glo(80, SO)}`, Q2))),
      tile(SO, A('inset:0;background:' + SO) + arch('left:150px;top:170px;width:780px;height:1100px', A('inset:0;background:' + PE) + t(`left:90px;top:300px;${ten(22, DN)}`, 'ACTUALITÉ') + t(`left:90px;right:90px;top:370px;${glo(92, DN)}`, 'Factures électroniques') + t(`left:90px;right:90px;top:640px;${gar(40, DN)}`, ACT))),
      tile(DE, A('inset:0;background:' + DE) + grain(0.05) + arch('left:110px;top:300px;width:410px;height:840px', ph(d, 'restaurant-bras-croises', 'inset:0', '50% 25%')) + arch('left:560px;top:300px;width:410px;height:840px', ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%')) + t(`left:110px;top:170px;${ten(22, PC)}`, 'DEUX MOMENTS') + t(`left:110px;bottom:150px;${ita(70, SO)}`, 'Rendez-vous · Déplacement')),
      tile(PE, skin(PE) + [['0', '0', '0 0 100% 0'], ['auto', '0', '0 0 0 100%']].map(([l, tp, br], i) => A(`${i ? 'right' : 'left'}:0;top:0;width:300px;height:300px;background:${i ? OR : DN};border-radius:${br}`)).join('') + A('left:0;bottom:0;width:300px;height:300px;background:' + SO + ';border-radius:0 100% 0 0') + t(`left:140px;right:140px;top:430px;${glo(76, DN)}`, Q4)),
      tile(SO, A('inset:0;background:' + SO) + A('left:190px;top:270px;width:700px;height:700px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 20px ' + PC + ',0 0 0 24px ' + DN, zoom('left:0;top:0', 700, 700, 480, 420, 1.2)) + t(`left:0;right:0;top:1100px;text-align:center;${ita(96, DN)}`, 'Tiziana Caci')),
      tile(DN, A('inset:0;background:' + DN) + grain(0.05) + A('left:150px;top:200px;width:780px;height:1100px;border:4px solid ' + PE + ';border-radius:999px 999px 0 0') + t(`left:240px;right:240px;top:560px;text-align:center;${glo(84, SO)}`, QQ)),
      tile(PC, skin(PC) + A('left:290px;top:420px;width:500px;height:500px;border-radius:50%;background:' + DN, t(`inset:0;display:flex;align-items:center;justify-content:center;${ita(220, '')};${gold}`, 'TC')) + A('left:240px;top:370px;width:600px;height:600px', ring('r6', 'TIZIANA CACI · FYNOVATES · THE WHOLE PICTURE · ', DN, 270, 30))),
    ]
  }

  window.DAR = DAS
  window.DAR_POSTS = (d) => R[d.id](d).map(E.fr)
  window.DAR_AVATAR = (d) => `<div style="position:relative;width:800px;height:800px;overflow:hidden;background:${d.bg}">${E.photo(d, 'denim-portrait', 'left:-60px;top:-20px;width:920px;height:1380px', '50% 8%')}</div>`
})()
