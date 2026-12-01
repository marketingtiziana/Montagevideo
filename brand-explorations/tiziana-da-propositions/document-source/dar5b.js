/* Palette « photo denim » (denim, soie ivoire, beige de sa peau, or des bijoux, anthracite du fond) :
   Z1–Z10 = les 10 DA premium recolorées (dar5a.js), B1–B6 = 6 nouvelles DA nées de la photo. Chargé après dar5a.js. */
;(function () {
  const E = window.ENG, L = window.LIB, { A, T } = E
  const t = (c, h) => T(c, h)
  const ROLE = 'Fondatrice & directrice de Fynovates'
  const Q1 = 'Avant de choisir une structure, il faut comprendre la situation.'
  const Q2 = 'Une structure doit servir un projet, pas l’inverse.'
  const Q3 = 'Je préfère comprendre le problème avant de chercher la solution.'
  const Q4 = 'Ce qui est adapté à un entrepreneur ne l’est pas nécessairement à un autre.'
  const QQ = 'Qu’est-ce que cela change pour le reste ?'
  const ACT = 'Réception obligatoire pour toutes les entreprises au 1<sup>er</sup> septembre 2026 ; émission pour les PME au 1<sup>er</sup> septembre 2027. Source : impots.gouv.fr'
  const DN = '#0B162B', DE = '#2E3A5C', SO = '#F3EDE4', PE = '#E0A88C', PC = '#EDC9B4', PD = '#B9826A', OR = '#D5AB74', AN = '#1A1919', AG = '#3C404C'
  const tile = (bg, inner) => `<div style="position:relative;width:1080px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>`
  const span = (bg, inner) => ({ span: `<div style="position:relative;width:3240px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>` })
  const ph = (d, k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const sh = 'drop-shadow(0 40px 60px rgba(0,0,0,.45))'
  const cut = (d, k, css, s = sh) => E.cut(d, k, css, s)
  const grain = (a = 0.07) => L.film(a)
  const GOLDG = 'linear-gradient(115deg,#9a6f3e 0%,#f0d3a0 26%,#c0915a 44%,#f8e4c0 60%,#a77b46 78%,#e2bf8a 100%)'
  const gold = `background:${GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent`
  const ten = (s, c, ls = '.24em') => `font:400 ${s}px/1.3 'Tenor Sans';color:${c};letter-spacing:${ls}`
  const gar = (s, c, st = 'normal', w = 400) => `font:${st} ${w} ${s}px/1.12 'EB Garamond';color:${c}`
  const dm = (s, c, st = 'normal') => `font:${st} 400 ${s}px/1.02 'DM Serif Display';color:${c}`
  const cin = (s, c, w = 600, ls = '.18em') => `font:${w} ${s}px/1.1 Cinzel;color:${c};letter-spacing:${ls}`
  const ita = (s, c, ls = '.02em') => `font:400 ${s}px/1 Italiana;color:${c};letter-spacing:${ls}`
  const glo = (s, c) => `font:400 ${s}px/1.04 Gloock;color:${c}`
  const bod = (s, c, st = 'normal', w = 700) => `font:${st} ${w} ${s}px/1 'Bodoni Moda';color:${c}`
  const col = { f: 'saturate(.9) contrast(1.05) brightness(1.02)' }
  /* matières de la tenue */
  const denim = (c = DN) => A(`inset:0;background:${c};background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.055) 0 2px,transparent 2px 7px),repeating-linear-gradient(-45deg,rgba(0,0,0,.22) 0 1px,transparent 1px 6px)`) + L.noise({ alpha: 0.12, freq: 1.1, oct: 2, blend: 'overlay' }) + A('inset:0;background:radial-gradient(80% 90% at 50% 40%,rgba(120,150,210,.12),rgba(0,0,0,.3))')
  const satin = () => A(`inset:0;background:linear-gradient(115deg,#EAE2D6 0%,#FBF8F3 28%,#E3DACD 46%,#F9F5EF 60%,#E8E0D4 80%,#F4EEE6 100%)`) + L.noise({ alpha: 0.03, blend: 'multiply' })
  const stitch = (ins = 46, c = '#D9A86A') => A(`inset:${ins}px;border:5px dashed ${c};border-radius:6px;opacity:.85`) + A(`inset:${ins + 18}px;border:5px dashed ${c};border-radius:6px;opacity:.85`)
  const button = (x, y, r = 90) => A(`left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f8e4c0,#c0915a 55%,#7a5530);box-shadow:0 6px 12px rgba(0,0,0,.4)`, A(`inset:${r * 0.22}px;border-radius:50%;border:3px solid rgba(90,60,30,.5)`))
  const skin = (c = PC) => A(`inset:0;background:radial-gradient(90% 90% at 40% 30%,${c},${PE} 120%)`) + grain(0.05)
  const emb = (s, c = PC) => `font:400 ${s}px/1 Italiana;color:${c};text-shadow:-3px -3px 4px rgba(255,255,255,.45),4px 4px 6px rgba(120,70,45,.35)`
  const studio = (cx = '50%') => A(`inset:0;background:radial-gradient(60% 75% at ${cx} 55%,${AG},${AN} 100%)`) + grain(0.08)
  const tissue = () => A(`inset:0;background:${PC};background-image:radial-gradient(rgba(140,80,55,.28) 1.6px,transparent 2px);background-size:60px 60px`) + L.noise({ alpha: 0.05, blend: 'multiply' })

  const B = [
    { id: 'B1', fam: 'Photo', slug: 'denim-et-soie', name: 'Denim & soie', grade: col, pal: [['Denim nuit', DN], ['Soie ivoire', SO], ['Fil doré', '#D9A86A'], ['Beige peau', PE]],
      logic: 'Sa tenue devient la charte : bandes de denim surpiquées au fil doré, bandes de soie ivoire satinée, boutons dorés comme puces. L’écusson cuir du jean porte l’actualité.', typo: 'Bodoni Moda · Tenor Sans · Cinzel (écusson)',
      spec: ["font:700 30pt/1 'Bodoni Moda';color:#F3EDE4", 'Tiziana Caci', "font:400 11pt 'Tenor Sans';letter-spacing:.3em;color:#D9A86A", 'DENIM · SOIE · OR'], risk: 'Très lié à une tenue : la DA doit rester cohérente même quand elle porte autre chose sur les photos.' },
    { id: 'B2', fam: 'Photo', slug: 'ton-sur-ton-peau', name: 'Ton sur ton peau', grade: col, pal: [['Beige peau', PE], ['Peau clair', PC], ['Peau profond', PD], ['Denim nuit', DN]],
      logic: 'Un éditorial ton sur ton dans le beige exact de sa peau : lettres géantes embossées dans la matière, portraits couleur, une seule encre denim pour les phrases.', typo: 'Italiana (embossé) · EB Garamond · Tenor Sans',
      spec: ["font:400 34pt/1 Italiana;color:#B9826A", 'Tiziana', "font:italic 400 15pt 'EB Garamond';color:#0B162B", 'Une structure doit servir un projet…'], risk: 'Le ton sur ton demande des contrastes soignés pour rester lisible en miniature.' },
    { id: 'B3', fam: 'Photo', slug: 'la-chaine-doree', name: 'La chaîne dorée', grade: col, pal: [['Denim nuit', DN], ['Or bijou', OR], ['Perle', '#F7F3EC'], ['Beige peau', PE]],
      logic: 'Son collier devient le fil du profil : une chaîne dorée traverse chaque ligne et relie les posts entre eux, une perle marque le point clé. The Whole Picture : tout est relié.', typo: 'Cinzel (doré) · EB Garamond italique · Tenor Sans',
      spec: ['font:600 24pt/1 Cinzel;letter-spacing:.2em;background:linear-gradient(115deg,#9a6f3e,#f0d3a0,#c0915a,#f8e4c0);-webkit-background-clip:text;color:transparent', 'TIZIANA CACI', "font:italic 400 16pt 'EB Garamond';color:#EDC9B4", 'tout est relié'], risk: 'Le motif chaîne doit rester fin, sinon il devient décoratif.' },
    { id: 'B4', fam: 'Photo', slug: 'le-contre-jour', name: 'Le contre-jour', grade: col, pal: [['Anthracite', AN], ['Gris studio', AG], ['Soie ivoire', SO], ['Beige peau', PE]],
      logic: 'Le fond exact de la photo, anthracite dégradé, devient le studio de tout le profil : Tiziana détourée se fond dans le décor, grandes lettres ivoire, accents beige peau.', typo: 'DM Serif Display · Tenor Sans · EB Garamond',
      spec: ["font:400 30pt/1 'DM Serif Display';color:#F3EDE4", 'Tiziana Caci', "font:400 11pt 'Tenor Sans';letter-spacing:.3em;color:#E0A88C", 'THE WHOLE PICTURE'], risk: 'Profil sombre : alterner avec des posts clairs (soie) pour garder du rythme.' },
    { id: 'B5', fam: 'Photo', slug: 'le-sur-mesure', name: 'Le sur-mesure', grade: col, pal: [['Papier patron', PC], ['Beige peau', PE], ['Denim', DE], ['Fil doré', '#D9A86A']],
      logic: 'Sa phrase « Ce qui est adapté à un entrepreneur ne l’est pas nécessairement à un autre » devient un patron de couture : papier pointé, lignes de coupe, mètre ruban. Le conseil sur mesure.', typo: 'Gloock · Tenor Sans · Allura (annotations)',
      spec: ["font:400 28pt/1 Gloock;color:#2E3A5C", 'Sur mesure', "font:400 11pt 'Tenor Sans';letter-spacing:.3em", 'PATRON N° 01 · TIZIANA CACI'], risk: 'La métaphore couture doit rester un clin d’œil, au service du message fiscal.' },
    { id: 'B6', fam: 'Photo', slug: 'le-nuancier', name: 'Le nuancier', grade: col, pal: [['Beige peau', PE], ['Soie ivoire', SO], ['Denim', DE], ['Or bijou', OR]],
      logic: 'La palette tirée de la photo devient le système : bandes et cartes nuancier nommées (beige peau, soie, denim, or) qui portent les phrases. Une charte qui se montre.', typo: 'Tenor Sans · DM Serif Display · EB Garamond',
      spec: ["font:400 13pt 'Tenor Sans';letter-spacing:.2em", 'BEIGE PEAU · #E0A88C', "font:400 24pt 'DM Serif Display'", 'The Whole Picture'], risk: 'Les noms de nuances sont des propositions, à harmoniser avec la charte Fynovates.' },
  ]
  B.forEach((d) => { d.bio = ['Fondatrice & directrice de @fynovates', 'The reality behind business.']; d.ring = d.pal[0][1]; d.bg = d.pal[0][1] })
  const R = {}

  R.B1 = (d) => {
    const patch = (css, a, b) => A(`${css};background:${PD};border-radius:10px;box-shadow:inset 0 0 0 3px rgba(0,0,0,.15),0 20px 30px -12px rgba(0,0,0,.45)`, L.noise({ alpha: 0.18, freq: 0.9, blend: 'multiply' }) + A('inset:22px;border:4px dashed #F1D6B5;border-radius:6px') + t(`left:60px;right:60px;top:70px;text-align:center;${cin(52, '#3a2418', 800, '.08em')}`, a) + t(`left:60px;right:60px;top:210px;text-align:center;${gar(36, '#3a2418', 'italic')}`, b))
    return [
      span(DN, denim() + stitch() + t(`left:150px;top:200px;${bod(240, SO)}`, 'Tiziana<br>Caci') + button(158, 780, 70) + t(`left:260px;top:790px;${ten(28, '#D9A86A')}`, ROLE.toUpperCase()) + cut(d, 'denim-portrait', 'left:1220px;top:150px;width:900px') + t(`left:2280px;top:330px;width:820px;${bod(110, SO, 'italic', 400)}`, 'The Whole Picture')),
      [tile(SO, satin() + t(`left:100px;top:140px;${ten(22, PD)}`, 'RÉFLEXION') + t(`left:100px;right:100px;top:250px;${bod(96, DN)}`, Q3)), tile(DN, ph(d, 'denim-portrait', 'inset:0', '50% 22%')), tile(DN, denim() + stitch(40) + t(`left:110px;top:150px;${ten(22, '#D9A86A')}`, 'POINT DE VUE') + t(`left:110px;right:110px;top:260px;${bod(104, SO)}`, Q2) + button(110, 1150, 80))],
      span(SO, satin() + patch('left:180px;top:240px;width:1500px;height:420px', 'FACTURES ÉLECTRONIQUES', '2026 · 2027 · impots.gouv.fr') + t(`left:190px;top:760px;width:1480px;${gar(52, DN)}`, ACT) + cut(d, 'studio-marine', 'left:1800px;top:200px;width:900px') + t(`left:2620px;top:300px;width:540px;${bod(80, DE, 'italic', 400)}`, QQ)),
      [tile(DN, denim() + stitch(40) + t(`left:110px;right:110px;top:260px;${bod(92, SO)}`, Q4) + button(110, 1150, 80)), tile(SO, ph(d, 'bibliotheque-sourire', 'inset:0', '50% 30%')), tile(SO, satin() + t(`left:100px;right:100px;top:300px;${bod(130, DN, 'italic', 400)}`, '« ' + Q1 + ' »'))],
    ]
  }

  R.B2 = (d) => {
    const ink = (s, st = 'normal') => gar(s, DN, st)
    return [
      span(PC, skin(PC) + t(`left:40px;top:120px;white-space:nowrap;${emb(860)}`, 'Tiziana') + cut(d, 'denim-portrait', 'left:1180px;top:200px;width:940px', 'drop-shadow(0 30px 40px rgba(120,70,45,.35))') + t(`left:120px;top:1130px;${ten(28, DN)}`, ROLE.toUpperCase()) + t(`left:2300px;top:1100px;width:860px;${ink(64, 'italic')}`, 'The Whole Picture')),
      [tile(PE, skin(PE) + t(`left:100px;top:140px;${ten(22, DN)}`, 'RÉFLEXION') + t(`left:100px;right:100px;top:250px;${ink(100)}`, Q3)), tile(PE, ph(d, 'denim-portrait', 'left:0;top:0;width:1080px;height:1440px', '50% 18%')), tile(PC, skin(PC) + t(`left:100px;top:140px;${ten(22, DN)}`, 'POINT DE VUE') + t(`left:100px;right:100px;top:250px;${ink(108)}`, Q2))],
      span(PE, skin(PE) + t(`left:0;right:0;top:180px;text-align:center;white-space:nowrap;${emb(620, PE)}`, 'Whole Picture') + t(`left:140px;top:960px;width:1300px;${ink(66)}`, Q1) + cut(d, 'studio-marine-reflexion', 'left:1500px;top:330px;width:820px', 'drop-shadow(0 30px 40px rgba(120,70,45,.35))') + t(`left:2400px;top:980px;width:760px;${ink(58, 'italic')}`, QQ)),
      [tile(PC, skin(PC) + t(`left:100px;top:140px;${ten(22, DN)}`, 'ACTUALITÉ') + t(`left:100px;right:100px;top:240px;${ink(110)}`, 'Factures électroniques') + t(`left:100px;right:100px;top:620px;${gar(44, DN)}`, ACT)), tile(PE, ph(d, 'restaurant-bras-croises', 'inset:0', '50% 25%')), tile(PE, skin(PE) + t(`left:100px;right:100px;top:300px;${ink(96)}`, Q4))],
    ]
  }

  R.B3 = (d) => {
    const chain = (y, w = 3240, x0 = 0) => {
      let h = ''
      for (let x = x0, i = 0; x < x0 + w; x += 74, i++) h += i % 2 ? A(`left:${x}px;top:${y - 16}px;width:96px;height:44px;border-radius:22px;border:10px solid ${OR};box-shadow:inset 0 2px 2px rgba(255,240,210,.6),0 4px 6px rgba(0,0,0,.4);box-sizing:border-box`) : A(`left:${x}px;top:${y - 30}px;width:96px;height:72px;border-radius:36px;border:10px solid #C29A62;box-shadow:inset 0 2px 2px rgba(255,240,210,.5),0 4px 6px rgba(0,0,0,.4);box-sizing:border-box`)
      return h
    }
    const pearl = (x, y, r = 110) => A(`left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#efe9df 45%,#c9bfb2);box-shadow:0 10px 20px rgba(0,0,0,.45)`)
    const ink = (s, c = SO, st = 'normal') => gar(s, c, st)
    return [
      span(DN, denim('#0E1A33') + t(`left:140px;top:220px;${cin(150, '', 600)};${gold}`, 'TIZIANA<br>CACI') + t(`left:146px;top:640px;${ten(28, PC)}`, ROLE.toUpperCase()) + t(`left:146px;top:740px;${ink(70, PE, 'italic')}`, 'The Whole Picture') + cut(d, 'denim-portrait', 'left:1900px;top:150px;width:900px') + chain(1200) + pearl(1500, 1145)),
      [tile(DN, denim('#0E1A33') + t(`left:100px;right:100px;top:200px;${ink(98)}`, Q3) + chain(1240, 1080)), tile(DN, ph(d, 'denim-portrait', 'inset:0', '50% 40%') + chain(1240, 1080) + pearl(485, 1185)), tile(SO, A('inset:0;background:' + SO) + grain(0.04) + t(`left:100px;right:100px;top:200px;${ink(106, DN)}`, Q2) + chain(1240, 1080))],
      span(DN, denim('#0E1A33') + t(`left:140px;top:180px;${ten(26, PE)}`, 'L’ACTUALITÉ') + t(`left:140px;top:260px;width:1200px;${ink(130)}`, 'Factures électroniques') + t(`left:140px;top:600px;width:1100px;${gar(44, '#C6CDDF')}`, ACT) + cut(d, 'studio-marine', 'left:1300px;top:200px;width:860px') + t(`left:2300px;top:300px;width:840px;${ink(96, PC, 'italic')}`, QQ) + chain(1220) + pearl(2650, 1165)),
      [tile(SO, A('inset:0;background:' + SO) + grain(0.04) + t(`left:100px;right:100px;top:200px;${ink(94, DN)}`, Q4) + chain(1240, 1080)), tile(DN, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + chain(1240, 1080)), tile(DN, denim('#0E1A33') + t(`left:0;right:0;top:420px;text-align:center;${cin(220, '', 400, '.05em')};${gold}`, 'TC') + chain(1240, 1080) + pearl(485, 1185))],
    ]
  }

  R.B4 = (d) => [
    span(AN, studio('62%') + t(`left:140px;top:260px;${dm(230, SO)}`, 'Tiziana<br>Caci') + t(`left:146px;top:770px;${ten(28, PE)}`, ROLE.toUpperCase()) + cut(d, 'denim-portrait', 'left:1500px;top:120px;width:1000px', 'drop-shadow(0 0 40px rgba(0,0,0,.4))') + t(`left:2560px;top:900px;width:600px;${gar(56, PC, 'italic')}`, 'The Whole Picture')),
    [tile(AN, ph(d, 'studio-marine-reflexion', 'inset:0', '50% 20%')), tile(AN, studio() + t(`left:100px;top:150px;${ten(22, PE)}`, 'RÉFLEXION') + t(`left:100px;right:100px;top:260px;${dm(104, SO)}`, Q3)), tile(AN, ph(d, 'denim-portrait', 'inset:0', '50% 15%'))],
    span(SO, A('inset:0;background:' + SO) + grain(0.04) + t(`left:140px;top:180px;${ten(26, PD)}`, 'L’ACTUALITÉ') + t(`left:140px;top:260px;width:1300px;${dm(150, AN)}`, 'Factures électroniques') + t(`left:140px;top:680px;width:1200px;${gar(46, AN)}`, ACT) + A(`left:1620px;top:0;width:1620px;height:1440px`, studio('50%')) + cut(d, 'studio-marine', 'left:1900px;top:180px;width:920px') + t(`left:2800px;top:260px;width:380px;${dm(66, SO, 'italic')}`, QQ)),
    span(AN, studio('35%') + cut(d, 'denim-portrait', 'left:300px;top:200px;width:900px', 'drop-shadow(0 0 40px rgba(0,0,0,.4))') + t(`left:1380px;top:260px;width:1760px;${dm(150, SO)}`, Q2) + t(`left:1386px;top:900px;width:1500px;${gar(58, PE, 'italic')}`, Q4)),
  ]

  R.B5 = (d) => {
    const tape = (y, x0 = 0, w = 3240) => A(`left:${x0}px;top:${y}px;width:${w}px;height:90px;background:#E8C67A;box-shadow:0 8px 12px rgba(0,0,0,.25)`, Array.from({ length: Math.floor(w / 30) }, (_, i) => A(`left:${i * 30}px;top:0;width:3px;height:${i % 10 ? (i % 5 ? 22 : 36) : 50}px;background:#3a2c1a`) + (i % 10 ? '' : t(`left:${i * 30 + 8}px;top:48px;font:500 26px 'Tenor Sans';color:#3a2c1a`, String(i / 10 + Math.round(x0 / 300))))).join(''))
    const piece = (css, inner) => A(`${css};border:5px dashed ${DE};border-radius:40px 8px 40px 8px`, inner)
    const notch = (x, y) => A(`left:${x}px;top:${y}px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-top:36px solid ${DE}`)
    const pin = (x, y) => A(`left:${x}px;top:${y}px;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f2b8a0,#a8452f);box-shadow:0 4px 6px rgba(0,0,0,.35)`)
    const lbl = (x, css) => t(`${css};${ten(24, DE)}`, x)
    const al = (s, c = PD) => `font:400 ${s}px/1 Allura;color:${c}`
    return [
      span(PC, tissue() + tape(70) + piece('left:140px;top:260px;width:1500px;height:1040px', t(`left:90px;top:110px;${glo(220, DE)}`, 'Tiziana<br>Caci') + t(`left:96px;top:620px;${ten(28, DE)}`, ROLE.toUpperCase()) + t(`left:96px;top:740px;${al(110)}`, 'sur mesure')) + notch(870, 245) + lbl('PATRON N° 01 · DROIT FIL ↕', 'left:160px;top:1330px') + cut(d, 'denim-portrait', 'left:1900px;top:200px;width:900px', 'drop-shadow(0 30px 40px rgba(90,50,35,.35))')),
      span(PE, tissue().replace(PC, PE) + piece('left:140px;top:170px;width:2000px;height:1100px', t(`left:100px;top:100px;${ten(24, DE)}`, 'PIÈCE 02 · RÉFLEXION') + t(`left:100px;right:120px;top:200px;${glo(130, DE)}`, Q4) + t(`left:100px;bottom:90px;${al(120, '#6b3a28')}`, '✂ sur mesure')) + notch(1100, 155) + cut(d, 'studio-marine-reflexion', 'left:2280px;top:300px;width:820px', 'drop-shadow(0 30px 40px rgba(90,50,35,.35))')),
      [tile(PC, tissue() + piece('left:80px;top:150px;right:80px;bottom:150px', t(`left:70px;top:80px;${ten(22, DE)}`, 'PIÈCE 03') + t(`left:70px;right:70px;top:180px;${glo(104, DE)}`, Q2)) + A(`left:80px;right:80px;top:1080px;border-top:5px dashed ${PD}`) + t(`left:90px;top:1030px;font:400 60px Inter;color:${PD}`, '✂')), tile(PC, tissue() + A('left:130px;top:170px;width:820px;height:1100px;background:#FAF5EF;padding:26px;box-sizing:border-box;box-shadow:0 26px 40px -16px rgba(0,0,0,.45);transform:rotate(-2deg)', ph(d, 'denim-portrait', 'inset:26px', '50% 30%')) + pin(160, 200) + pin(880, 210)), tile(PE, tissue().replace(PC, PE) + t(`left:100px;top:150px;${ten(22, DE)}`, 'ACTUALITÉ') + t(`left:100px;right:100px;top:240px;${glo(108, DE)}`, 'Factures électroniques') + t(`left:100px;right:100px;top:620px;${gar(44, DE)}`, ACT))],
      span(PC, tissue() + tape(1250) + t(`left:140px;top:180px;width:1700px;${glo(120, DE)}`, Q1) + t(`left:140px;top:760px;width:1600px;${al(130)}`, QQ) + cut(d, 'restaurant-bras-croises', 'left:2140px;top:180px;width:880px', 'drop-shadow(0 30px 40px rgba(90,50,35,.35))')),
    ]
  }

  R.B6 = (d) => {
    const SW = [['BEIGE PEAU', PE, DN], ['PEAU CLAIR', PC, DN], ['SOIE IVOIRE', SO, DN], ['OR BIJOU', OR, DN], ['DENIM', DE, SO], ['DENIM NUIT', DN, SO]]
    const card = (css, [n, c, fg], inner = '', rot = 0) => A(`${css};background:#FAF7F2;box-shadow:0 30px 50px -20px rgba(0,0,0,.45);transform:rotate(${rot}deg);overflow:hidden`, A(`left:0;right:0;top:0;bottom:180px;background:${c}`, inner.replace(/__FG__/g, fg)) + t(`left:50px;bottom:100px;${ten(26, AN)}`, n) + t(`left:50px;bottom:56px;${ten(22, '#8a7f76', '.12em')}`, c))
    return [
      span(SO, SW.map(([n, c, fg], i) => A(`left:${i * 540}px;top:0;width:540px;height:1440px;background:${c}`, t(`left:40px;bottom:70px;${ten(24, fg)}`, `${n}<br>${c}`))).join('') + t(`left:60px;top:90px;${dm(170, DN)}`, 'Tiziana Caci') + t(`left:66px;top:300px;${ten(26, DN)}`, ROLE.toUpperCase()) + cut(d, 'denim-portrait', 'left:1180px;top:240px;width:900px')),
      [tile(SO, A('inset:0;background:#EFE9E1') + card('left:110px;top:140px;width:860px;height:1160px', SW[0], t(`left:60px;right:60px;top:80px;${dm(96, '__FG__')}`, Q3))), tile(SO, A('inset:0;background:#EFE9E1') + card('left:110px;top:140px;width:860px;height:1160px', SW[2], ph(d, 'denim-portrait', 'inset:0', '50% 20%'))), tile(SO, A('inset:0;background:#EFE9E1') + card('left:110px;top:140px;width:860px;height:1160px', SW[4], t(`left:60px;right:60px;top:80px;${dm(104, '__FG__')}`, Q2)))],
      span('#EFE9E1', grain(0.03) + [0, 1, 2, 3, 4].map((i) => card(`left:${1500 + i * 60}px;top:200px;width:760px;height:1100px;transform-origin:50% 100%`, SW[5 - i], i === 4 ? t(`left:50px;right:50px;top:70px;${dm(70, '__FG__', 'italic')}`, QQ) : '', -24 + i * 12)).join('') + t(`left:140px;top:180px;${ten(26, PD)}`, 'L’ACTUALITÉ') + t(`left:140px;top:260px;width:1200px;${dm(140, DN)}`, 'Factures électroniques') + t(`left:140px;top:640px;width:1150px;${gar(46, DN)}`, ACT) + cut(d, 'studio-marine', 'left:2500px;top:260px;width:720px')),
      [tile(SO, A('inset:0;background:#EFE9E1') + card('left:110px;top:140px;width:860px;height:1160px', SW[1], t(`left:60px;right:60px;top:80px;${dm(88, '__FG__')}`, Q4))), tile(SO, A('inset:0;background:#EFE9E1') + card('left:110px;top:140px;width:860px;height:1160px', SW[5], ph(d, 'bibliotheque-sourire', 'inset:0', '50% 30%'))), tile(SO, A('inset:0;background:#EFE9E1') + card('left:110px;top:140px;width:860px;height:1160px', SW[3], t(`left:60px;right:60px;top:200px;${dm(150, '__FG__', 'italic')}`, 'The Whole Picture')))],
    ]
  }

  window.DAR = [...window.DAR_Z, ...B]
  window.DAR_POSTS = (d) => {
    if (!R[d.id]) return window.DARZ_POSTS(d)
    const out = []
    for (const row of R[d.id](d)) {
      if (row.span) for (let j = 0; j < 3; j++) out.push(`<div style="position:relative;width:1080px;height:1440px;overflow:hidden"><div style="position:absolute;left:${-1080 * j}px;top:0;width:3240px;height:1440px">${E.fr(row.span)}</div></div>`)
      else out.push(...row.map(E.fr))
    }
    return out
  }
  window.DAR_AVATAR = (d) => `<div style="position:relative;width:800px;height:800px;overflow:hidden;background:${d.bg}">${E.photo(d, 'denim-portrait', 'left:-60px;top:-20px;width:920px;height:1380px', '50% 8%')}</div>`
})()
