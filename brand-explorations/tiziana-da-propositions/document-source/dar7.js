/* 6 variantes du collage éditorial C1, plus travaillées : papiers déchirés à fibre blanche et ombre réelle,
   washi tape, calque, feuille d’or, épingles perle, fil doré, flèches manuscrites, lettres découpées. Palette photo. */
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
  const DN = '#0B162B', DE = '#2E3A5C', SO = '#F3EDE4', PE = '#E0A88C', PC = '#EDC9B4', PD = '#B9826A', OR = '#D5AB74', AN = '#1A1919', CR = '#FAF6F0', P2 = '#E9BCA3', P3 = '#D49A7E', P4 = '#F2D8C9'
  const tile = (bg, inner) => `<div style="position:relative;width:1080px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>`
  const ph = (d, k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const cut = (d, k, css, s = 'drop-shadow(0 26px 30px rgba(50,25,15,.38))') => E.cut(d, k, css, s)
  const grain = (a = 0.06) => L.film(a)
  const GOLDG = 'linear-gradient(115deg,#9a6f3e 0%,#f0d3a0 26%,#c0915a 44%,#f8e4c0 60%,#a77b46 78%,#e2bf8a 100%)'
  const gold = `background:${GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent`
  const ten = (s, c, ls = '.24em') => `font:400 ${s}px/1.3 'Tenor Sans';color:${c};letter-spacing:${ls}`
  const gar = (s, c, st = 'normal', w = 400) => `font:${st} ${w} ${s}px/1.14 'EB Garamond';color:${c}`
  const dm = (s, c, st = 'normal') => `font:${st} 400 ${s}px/1.02 'DM Serif Display';color:${c}`
  const ita = (s, c, ls = '.02em') => `font:400 ${s}px/1.05 Italiana;color:${c};letter-spacing:${ls}`
  const bod = (s, c, st = 'normal', w = 700) => `font:${st} ${w} ${s}px/1.02 'Bodoni Moda';color:${c}`
  const al = (s, c) => `font:400 ${s}px/1 Allura;color:${c}`
  const col = { f: 'saturate(.9) contrast(1.05) brightness(1.02)' }
  const DP = '../photographies/tiziana/tz-denim-portrait.jpg'
  const zoom = (css, w, h, cx, cy, z) => A(`${css};width:${w}px;height:${h}px;background:url(${DP}) no-repeat;background-size:${1024 * z}px ${1536 * z}px;background-position:${w / 2 - cx * z}px ${h / 2 - cy * z}px;filter:${col.f}`)
  const rnd = (s) => () => ((s = (s * 9301 + 49297) % 233280) / 233280)
  const torn = (seed = 3, a = 1.4, n = 46) => { const r = rnd(seed), p = []; for (let i = 0; i <= n; i++) p.push(`${(i / n) * 100}% ${r() * a}%`); for (let i = 0; i <= n; i++) p.push(`${100 - r() * a}% ${(i / n) * 100}%`); for (let i = n; i >= 0; i--) p.push(`${(i / n) * 100}% ${100 - r() * a}%`); for (let i = n; i >= 0; i--) p.push(`${r() * a}% ${(i / n) * 100}%`); return `clip-path:polygon(${p.join(',')})` }

  /* ——— matériaux ——— */
  const shadowWrap = (css, inner, rot = 0, sh = 'drop-shadow(0 18px 22px rgba(45,22,12,.32)) drop-shadow(0 3px 4px rgba(45,22,12,.2))') => A(`${css};filter:${sh};transform:rotate(${rot}deg)`, inner)
  /* papier déchiré : liseré fibreux blanc + papier coloré + texture */
  const piece = (css, c, seed, inner = '', rot = 0, a = 1.6, fiber = '#FDFBF7') => shadowWrap(css, A(`inset:0;background:${fiber};${torn(seed, a + 0.9)}`) + A(`inset:7px;background:${c};${torn(seed + 7, a)};overflow:hidden`, L.noise({ alpha: 0.05, blend: 'multiply' }) + inner), rot)
  const photoPiece = (d, k, css, pos, seed, rot = 0, a = 1.2) => shadowWrap(css, A(`inset:0;background:#FDFBF7;${torn(seed, a + 0.8)}`) + A(`inset:14px;${torn(seed + 3, a)};overflow:hidden`, ph(d, k, 'inset:0', pos)), rot)
  const zoomPiece = (css, w, h, cx, cy, z, seed, rot = 0) => shadowWrap(`${css};width:${w}px;height:${h}px`, A(`inset:0;background:#FDFBF7;${torn(seed, 2)}`) + A(`inset:14px;${torn(seed + 3, 1.4)};overflow:hidden`, zoom('left:0;top:0', w - 28, h - 28, cx, cy, z)), rot)
  const washi = (css, rot = 0, c = 'rgba(237,201,180,.78)', stripe = 'rgba(255,255,255,.35)') => A(`${css};width:260px;height:74px;background:${c};background-image:repeating-linear-gradient(90deg,transparent 0 18px,${stripe} 18px 22px);transform:rotate(${rot}deg);clip-path:polygon(2% 0,98% 0,100% 14%,97% 30%,100% 46%,97% 62%,100% 80%,98% 100%,2% 100%,0 84%,3% 66%,0 50%,3% 34%,0 18%);box-shadow:0 2px 3px rgba(0,0,0,.1)`)
  const vellum = (css, inner, rot = 0) => A(`${css};background:rgba(252,249,244,.52);backdrop-filter:blur(3px) brightness(1.06);-webkit-backdrop-filter:blur(3px) brightness(1.06);box-shadow:0 10px 20px -10px rgba(0,0,0,.25);transform:rotate(${rot}deg)`, inner)
  const flakes = (seed, x, y, w, h, n = 9, s = 70) => { const r = rnd(seed); let o = ''; for (let i = 0; i < n; i++) { const sz = s * (0.35 + r()), pts = Array.from({ length: 6 }, (_, j) => `${50 + Math.cos((j / 6) * 6.28) * (30 + r() * 20)}% ${50 + Math.sin((j / 6) * 6.28) * (30 + r() * 20)}%`).join(','); o += A(`left:${x + r() * w}px;top:${y + r() * h}px;width:${sz}px;height:${sz}px;background:${GOLDG};clip-path:polygon(${pts});transform:rotate(${r() * 90}deg);opacity:.95`) } return o }
  const pearl = (x, y, r = 46) => A(`left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#efe9df 45%,#c9bfb2);box-shadow:0 6px 10px rgba(0,0,0,.35)`)
  const arrow = (css, c, flip = false) => `<svg viewBox="0 0 300 160" style="position:absolute;${css};overflow:visible${flip ? ';transform:scaleX(-1)' : ''}"><path d="M10,130 C80,20 190,10 270,70" fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round"/><path d="M245,40 L272,72 L232,86" fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>`
  const thread = (css, c = OR, dpath = 'M0,80 C200,0 400,160 600,60 S900,100 1080,40') => `<svg viewBox="0 0 1080 160" style="position:absolute;${css};overflow:visible"><path d="${dpath}" fill="none" stroke="${c}" stroke-width="5" stroke-dasharray="18 10" stroke-linecap="round"/></svg>`
  const circleMark = (css, c = PD) => `<svg viewBox="0 0 400 200" style="position:absolute;${css};overflow:visible"><path d="M30,110 C20,40 180,10 300,30 C390,45 400,140 300,170 C200,195 40,180 40,100" fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round"/></svg>`
  const denimPaper = (c = DN) => A(`inset:0;background:${c};background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.06) 0 2px,transparent 2px 7px),repeating-linear-gradient(-45deg,rgba(0,0,0,.22) 0 1px,transparent 1px 6px)`) + L.noise({ alpha: 0.12, freq: 1.1, oct: 2, blend: 'overlay' })
  /* morceau de denim effiloché */
  const fray = (css, seed, rot = 0, inner = '', c = DE) => shadowWrap(css, A(`inset:0;${torn(seed, 3.2, 70)};overflow:hidden`, denimPaper(c) + Array.from({ length: 26 }, (_, i) => A(`left:${(i / 26) * 100}%;top:-2px;width:2px;height:${18 + (i * 37) % 30}px;background:rgba(220,228,245,.55)`)).join('') + inner), rot, 'drop-shadow(0 14px 16px rgba(0,0,0,.35))')
  const ground = (c, a = 0.3) => X.paper(c, a)
  const lab = (x, c, css, s = 22) => t(`${css};${ten(s, c)}`, x)
  const letters = (word, x, y, s, seed, pals = [SO, PE, DN, CR, PC], fonts = ["'Bodoni Moda'", "'DM Serif Display'", 'Gloock', 'Cinzel', 'Italiana']) => { const r = rnd(seed); let o = '', cx = x; for (const ch of word) { if (ch === ' ') { cx += s * 0.35; continue } const bg = pals[Math.floor(r() * pals.length)], fg = bg === DN ? SO : DN, f = fonts[Math.floor(r() * fonts.length)], w = s * (ch === 'M' || ch === 'W' ? 1.02 : ch === 'I' ? 0.5 : 0.82); o += shadowWrap(`left:${cx}px;top:${y + (r() - 0.5) * s * 0.18}px;width:${w}px;height:${s * 1.05}px`, A(`inset:0;background:${bg};${torn(Math.floor(r() * 999), 4, 12)}`, t(`inset:0;display:flex;align-items:center;justify-content:center;font:400 ${s * 0.72}px/1 ${f};color:${fg}`, ch)), (r() - 0.5) * 10, 'drop-shadow(0 6px 6px rgba(0,0,0,.3))'); cx += w + s * 0.04 } return o }

  const META = [
    ['K1', 'collage-couture', 'Le collage couture', 'Le collage C1 avec de vraies matières de sa tenue : morceaux de denim effilochés, ruban de soie, fil doré qui court d’un post à l’autre, épingles perle.', 'Bodoni Moda · Allura · Tenor Sans', [['Soie ivoire', SO], ['Denim', DE], ['Fil doré', OR], ['Beige peau', PE]]],
    ['K2', 'collage-nuit-et-or', 'Nuit & feuille d’or', 'Le collage sur fond denim nuit : papiers ivoire déchirés, éclats de feuille d’or, écriture dorée. Le plus luxueux et le plus « soirée ».', 'DM Serif Display · Allura doré · Tenor Sans', [['Denim nuit', DN], ['Papier ivoire', CR], ['Feuille d’or', OR], ['Beige peau', PE]]],
    ['K3', 'carnet-de-voyage', 'Le carnet de bord', 'Le carnet de la dirigeante internationale : étiquettes, timbres monogrammés, enveloppes, tirages photo, washi tape. Aucun lieu inventé : seulement des moments.', 'EB Garamond · Allura · Tenor Sans', [['Papier ivoire', CR], ['Beige peau', PE], ['Denim', DE], ['Or bijou', OR]]],
    ['K4', 'lettres-decoupees', 'Les lettres découpées', 'Les mots clés composés lettre à lettre dans des papiers et des typographies différents (Bodoni, DM Serif, Gloock, Cinzel, Italiana) : un collage typographique très éditorial.', 'Bodoni Moda · DM Serif · Gloock · Cinzel · Italiana', [['Soie ivoire', SO], ['Beige peau', PE], ['Denim nuit', DN], ['Peau clair', PC]]],
    ['K5', 'ton-sur-ton-peau', 'Le collage peau', 'Un collage ton sur ton dans toutes les nuances de sa peau : papiers peau superposés, calque translucide, gaufrage. Très doux, très couture.', 'Italiana · EB Garamond italique · Allura', [['Peau clair', PC], ['Beige peau', PE], ['Peau profond', PD], ['Denim nuit', DN]]],
    ['K6', 'dossier-collage', 'Le dossier collage', 'Le collage rencontre le dossier V2 : feuilles annotées déchirées, trombones dorés, notes repositionnables peau, surlignage, flèches et cercles manuscrits.', 'EB Garamond · Allura (annotations) · Tenor Sans', [['Papier ivoire', CR], ['Beige peau', PE], ['Denim', DE], ['Or bijou', OR]]],
  ]
  const DAS = META.map(([id, slug, name, logic, typo, pal]) => ({ id, slug, name, logic, typo, pal, fam: 'Collage', grade: col, bio: ['Fondatrice & directrice de @fynovates', 'The reality behind business.'], ring: DE, bg: pal[0][1],
    spec: [`font:400 40pt/1 Allura;color:${PE}`, 'Tiziana', "font:700 22pt 'Bodoni Moda'", 'Caci'], risk: 'Un collage doit rester précis et aéré : trois à quatre éléments par post maximum.' }))
  DAS[1].spec = ["font:400 40pt/1 Allura;background:linear-gradient(115deg,#9a6f3e,#f0d3a0,#c0915a,#f8e4c0);-webkit-background-clip:text;color:transparent", 'Tiziana', "font:400 20pt 'DM Serif Display'", 'The Whole Picture']
  DAS[3].spec = ["font:700 26pt 'Bodoni Moda'", 'W · H · O · L · E', "font:400 22pt Gloock", 'Picture']
  const R = {}

  /* K1 — Le collage couture */
  R.K1 = (d) => [
    tile(SO, ground(SO) + fray('left:40px;top:760px;width:560px;height:520px', 3, -8) + photoPiece(d, 'denim-portrait', 'left:280px;top:130px;width:700px;height:930px', '50% 18%', 5, 3) + pearl(600, 150) + t(`left:90px;top:1080px;${al(200, PD)}`, 'Tiziana') + t(`left:610px;top:1200px;${bod(110, DN)}`, 'Caci') + lab(ROLE.toUpperCase(), DE, 'left:90px;top:80px')),
    tile(PE, ground(PE, 0.35) + piece('left:110px;top:240px;width:860px;height:900px', CR, 11, t(`left:80px;right:80px;top:120px;${bod(84, DN)}`, Q3) + t(`left:80px;bottom:90px;${al(90, PD)}`, 'à retenir'), -2) + washi('left:380px;top:200px', 4) + thread('left:0;top:1180px;width:1080px;height:160px')),
    tile(DN, denimPaper() + zoomPiece('left:150px;top:200px', 780, 900, 505, 700, 2.5, 17, 2) + pearl(510, 180) + t(`left:150px;top:1160px;${al(110, OR)}`, 'or & perle') + thread('left:-200px;top:1250px;width:1500px;height:160px', OR, 'M0,60 C300,160 700,0 1080,90')),
    tile(SO, ground(SO) + A('left:0;right:0;top:640px;height:120px;background:linear-gradient(180deg,#EDE6DA,#FBF8F3 45%,#E3DACD);box-shadow:0 8px 12px rgba(0,0,0,.12)') + t(`left:90px;top:230px;${bod(170, DN)}`, 'The') + t(`left:90px;top:420px;${bod(190, DE, 'italic', 400)}`, 'Whole') + t(`left:90px;top:820px;${bod(190, DN)}`, 'Picture') + pearl(940, 670) + lab('RUBAN DE SOIE', PD, 'left:90px;bottom:120px')),
    tile(CR, photoPiece(d, 'bibliotheque-sourire', 'left:70px;top:110px;width:940px;height:1080px', '50% 30%', 23, -1.5) + washi('left:90px;top:80px', -12) + washi('left:760px;top:1130px', -6) + t(`left:110px;bottom:70px;${al(110, PD)}`, 'au bureau')),
    tile(SO, ground(SO) + fray('left:430px;top:1020px;width:560px;height:300px', 29, 4) + t(`left:100px;right:100px;top:220px;${bod(118, DN)}`, Q2) + lab('POINT DE VUE', PD, 'left:100px;top:130px') + pearl(940, 1040)),
    tile(DE, denimPaper(DE) + piece('left:120px;top:200px;width:840px;height:1040px', CR, 31, t(`left:70px;top:80px;${ten(22, PD)}`, 'ACTUALITÉ · IMPOTS.GOUV.FR') + t(`left:70px;right:70px;top:160px;${bod(96, DN)}`, 'Factures électroniques') + t(`left:70px;right:80px;top:480px;${gar(42, DN)}`, ACT), 1.5) + A('left:740px;top:150px;width:60px;height:190px;border:9px solid ' + OR + ';border-radius:30px;transform:rotate(10deg)')),
    tile(PE, ground(PE, 0.35) + piece('left:140px;top:240px;width:800px;height:800px', SO, 37, '', 0, 2) + cut(d, 'denim-portrait', 'left:190px;top:200px;width:700px') + thread('left:0;top:1080px;width:1080px;height:160px', DN) + lab('TIZIANA CACI', DN, 'left:110px;top:110px')),
    tile(DN, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + piece('left:100px;right:100px;bottom:120px;height:440px', CR, 41, t(`left:70px;right:70px;top:70px;${gar(56, DN)}`, Q4), -1) + washi('left:410px;top:850px', -4, 'rgba(46,58,92,.7)')),
    tile(SO, ground(SO) + [['studio-marine', '50% 20%'], ['restaurant-bras-croises', '50% 25%'], ['fenetre-ronde-contre-jour', '50% 40%']].map(([k, p], i) => photoPiece(d, k, `left:${70 + i * 320}px;top:${190 + (i % 2) * 110}px;width:330px;height:960px`, p, 43 + i * 5, [-2, 1.5, -1][i], 1.8)).join('') + thread('left:0;top:110px;width:1080px;height:160px', OR) + t(`left:110px;bottom:80px;${al(90, PD)}`, 'trois moments')),
    tile(DN, denimPaper() + t(`left:90px;right:90px;top:320px;${al(190, PC)}`, QQ) + thread('left:60px;top:1020px;width:900px;height:160px', OR, 'M0,60 C200,140 500,0 900,70') + lab('LA QUESTION SIGNATURE', OR, 'left:110px;top:150px')),
    tile(SO, ground(SO) + t(`left:0;right:0;top:300px;text-align:center;${ita(470, DN, '-.02em')}`, 'TC') + fray('left:-40px;top:1060px;width:1160px;height:420px', 53, -2) + pearl(520, 1030) + t(`left:0;right:0;bottom:150px;text-align:center;${ten(30, SO, '.4em')}`, 'FYNOVATES')),
  ]

  /* K2 — Nuit & feuille d’or */
  R.K2 = (d) => {
    const night = () => denimPaper(DN) + A('inset:0;background:radial-gradient(70% 60% at 50% 35%,rgba(90,110,170,.18),transparent 70%)') + grain(0.05)
    return [
      tile(DN, night() + photoPiece(d, 'denim-portrait', 'left:140px;top:160px;width:800px;height:1000px', '50% 18%', 61, -2) + flakes(3, 120, 120, 300, 200, 10) + flakes(4, 700, 1050, 300, 200, 8) + t(`left:110px;top:1150px;${al(200, '')};${gold}`, 'Tiziana Caci')),
      tile(DN, night() + piece('left:110px;top:270px;width:860px;height:820px', CR, 63, t(`left:80px;right:80px;top:110px;${dm(84, DN)}`, Q3), 2) + flakes(5, 760, 200, 220, 160, 7)),
      tile(AN, zoomPiece('left:120px;top:180px', 840, 1000, 505, 700, 2.4, 67, -1.5) + flakes(6, 100, 1120, 880, 200, 12, 80) + lab('LE DÉTAIL', OR, 'left:120px;top:110px')),
      tile(DN, night() + t(`left:90px;top:300px;${dm(210, CR)}`, 'The') + t(`left:90px;top:520px;${al(300, '')};${gold}`, 'Whole') + t(`left:90px;top:860px;${dm(210, CR)}`, 'Picture') + flakes(7, 600, 300, 400, 300, 8)),
      tile(DN, photoPiece(d, 'salle-restaurant', 'left:80px;top:100px;width:920px;height:1100px', '50% 40%', 71, 1) + flakes(8, 80, 1180, 920, 140, 10) + t(`left:110px;bottom:60px;${al(110, '')};${gold}`, 'entre deux rendez-vous')),
      tile(DN, night() + t(`left:100px;right:100px;top:300px;${dm(120, CR)}`, Q2) + A('left:100px;top:230px;width:180px;height:4px;background:' + GOLDG) + flakes(9, 700, 1000, 300, 300, 9)),
      tile(DN, night() + piece('left:130px;top:220px;width:820px;height:1020px', CR, 73, t(`left:70px;top:80px;${ten(22, PD)}`, 'ACTUALITÉ') + t(`left:70px;right:70px;top:150px;${dm(96, DN)}`, 'Factures électroniques') + t(`left:70px;right:70px;top:470px;${gar(42, DN)}`, ACT), -1.5) + flakes(10, 760, 140, 240, 160, 6)),
      tile(AN, A('left:190px;top:260px;width:700px;height:700px;border-radius:50%;background:' + GOLDG + ';opacity:.92') + cut(d, 'denim-portrait', 'left:200px;top:180px;width:680px', 'drop-shadow(0 30px 40px rgba(0,0,0,.55))') + flakes(11, 120, 1120, 840, 200, 10) + lab('TIZIANA CACI', PC, 'left:110px;top:110px')),
      tile(DN, night() + photoPiece(d, 'bibliotheque-ordinateur', 'left:110px;top:130px;width:860px;height:740px', '40% 35%', 79, 2) + piece('left:160px;top:820px;width:820px;height:460px', CR, 83, t(`left:60px;right:60px;top:60px;${gar(50, DN)}`, Q4), -2)),
      tile(DN, night() + [['studio-marine-reflexion', '50% 20%'], ['fenetre-ronde-lecture', '50% 35%']].map(([k, p], i) => photoPiece(d, k, `left:${90 + i * 460}px;top:${220 + i * 140}px;width:440px;height:880px`, p, 87 + i * 4, [-3, 2][i], 1.8)).join('') + flakes(12, 80, 120, 900, 100, 8)),
      tile(DN, night() + t(`left:90px;right:90px;top:330px;${al(190, '')};${gold}`, QQ) + flakes(13, 100, 1100, 880, 200, 10)),
      tile(DN, night() + t(`left:0;right:0;top:420px;text-align:center;${ita(480, '')};${gold}`, 'TC') + flakes(14, 200, 300, 700, 700, 14, 60) + t(`left:0;right:0;bottom:180px;text-align:center;${ten(30, PC, '.4em')}`, 'FYNOVATES')),
    ]
  }

  /* K3 — Le carnet de bord */
  R.K3 = (d) => {
    const tag = (css, txt, rot) => shadowWrap(css, A('inset:0;background:' + PC + ';clip-path:polygon(18% 0,100% 0,100% 100%,18% 100%,0 50%)', L.noise({ alpha: 0.06, blend: 'multiply' }) + A('left:50px;top:calc(50% - 22px);width:44px;height:44px;border-radius:50%;background:' + SO + ';box-shadow:inset 0 2px 3px rgba(0,0,0,.25)') + t('left:22%;right:6%;top:0;bottom:0;display:flex;align-items:center;' + ten(30, DN, '.2em'), txt)), rot)
    const stamp = (css, rot, c = DE) => shadowWrap(css, A(`inset:0;background:${CR};-webkit-mask:radial-gradient(circle 9px at 9px 9px,transparent 98%,#000) -9px -9px/26px 26px;mask:radial-gradient(circle 9px at 9px 9px,transparent 98%,#000) -9px -9px/26px 26px`) + A(`inset:22px;background:${c};display:flex;align-items:center;justify-content:center`, `<div style="${ita(110, SO)}">TC</div>`), rot, 'drop-shadow(0 6px 8px rgba(0,0,0,.3))')
    const envelope = (css, rot, inner = '') => shadowWrap(css, A('inset:0;background:' + P2) + A('inset:0;background:' + P3 + ';clip-path:polygon(0 0,100% 0,50% 55%)') + L.noise({ alpha: 0.06, blend: 'multiply' }) + inner, rot)
    const print = (d, k, css, pos, rot, cap = '') => shadowWrap(css, A('inset:0;background:#FDFBF7') + ph(d, k, 'left:26px;top:26px;right:26px;bottom:120px', pos) + (cap ? t(`left:30px;bottom:30px;${al(70, PD)}`, cap) : ''), rot)
    return [
      tile(CR, ground(CR) + envelope('left:90px;top:780px;width:700px;height:460px', -6) + print(d, 'denim-portrait', 'left:330px;top:120px;width:640px;height:880px', '50% 18%', 4, 'Tiziana') + stamp('left:120px;top:160px;width:240px;height:280px', -8) + lab(ROLE.toUpperCase(), DE, 'left:110px;top:1300px')),
      tile(PE, ground(PE, 0.35) + piece('left:110px;top:230px;width:860px;height:880px', CR, 101, t(`left:80px;right:80px;top:110px;${gar(84, DN)}`, Q3), 1.5) + washi('left:120px;top:190px', -10, 'rgba(46,58,92,.72)', 'rgba(255,255,255,.18)')),
      tile(SO, ground(SO) + print(d, 'voyage-valise', 'left:150px;top:140px;width:780px;height:1040px', '50% 30%', -2, 'en partance') + tag('left:520px;top:1040px;width:480px;height:170px', 'T · C', -10)),
      tile(DN, denimPaper() + tag('left:120px;top:250px;width:840px;height:220px', 'THE WHOLE', -4) + tag('left:160px;top:560px;width:820px;height:220px', 'PICTURE', 3) + stamp('left:700px;top:880px;width:260px;height:300px', 6, PD) + t(`left:120px;bottom:120px;${al(110, PC)}`, 'Tiziana')),
      tile(CR, ground(CR) + print(d, 'balcon-telephone', 'left:90px;top:120px;width:560px;height:780px', '50% 30%', -4) + print(d, 'dejeuner-affaires', 'left:440px;top:560px;width:560px;height:760px', '50% 30%', 5) + washi('left:300px;top:90px', 8)),
      tile(SO, ground(SO) + envelope('left:120px;top:300px;width:840px;height:560px', 2, t(`left:80px;right:80px;bottom:60px;${gar(62, DN)}`, Q2)) + stamp('left:740px;top:240px;width:220px;height:260px', 8)),
      tile(PE, ground(PE, 0.35) + piece('left:120px;top:200px;width:840px;height:1060px', CR, 107, t(`left:70px;top:80px;${ten(22, PD)}`, 'NOTE DE BORD · ACTUALITÉ') + t(`left:70px;right:70px;top:150px;${gar(92, DN)}`, 'Factures électroniques') + t(`left:70px;right:70px;top:430px;${gar(42, DN)}`, ACT), -1) + washi('left:690px;top:170px', 12)),
      tile(DE, denimPaper(DE) + print(d, 'studio-marine', 'left:200px;top:200px;width:680px;height:940px', '50% 20%', -3, 'studio') + stamp('left:110px;top:1060px;width:220px;height:260px', -6, PD) + tag('left:640px;top:1110px;width:400px;height:150px', 'N° 08', 6)),
      tile(CR, ground(CR) + piece('left:110px;top:520px;width:860px;height:640px', PC, 111, t(`left:70px;right:70px;top:80px;${gar(60, DN)}`, Q4), 2) + print(d, 'fenetre-ronde-lecture', 'left:330px;top:90px;width:420px;height:560px', '50% 35%', -5)),
      tile(SO, ground(SO) + [['restaurant-bras-croises', '50% 25%', -6], ['bibliotheque-sourire', '50% 30%', 4], ['balcon-message', '50% 30%', -2]].map(([k, p, r], i) => print(d, k, `left:${80 + i * 290}px;top:${200 + i * 160}px;width:480px;height:660px`, p, r)).join('') + t(`left:110px;bottom:90px;${al(90, PD)}`, 'trois moments')),
      tile(DN, denimPaper() + envelope('left:110px;top:260px;width:860px;height:600px', -2) + t(`left:90px;right:90px;top:930px;${al(130, PC)}`, QQ)),
      tile(CR, ground(CR) + stamp('left:340px;top:330px;width:400px;height:470px', -4) + t(`left:0;right:0;top:920px;text-align:center;${gar(64, DN, 'italic')}`, 'Tiziana Caci') + t(`left:0;right:0;top:1020px;text-align:center;${ten(24, PD, '.4em')}`, 'FYNOVATES')),
    ]
  }

  /* K4 — Les lettres découpées */
  R.K4 = (d) => [
    tile(SO, ground(SO) + letters('TIZIANA', 60, 150, 128, 201) + photoPiece(d, 'denim-portrait', 'left:180px;top:380px;width:720px;height:820px', '50% 22%', 203, -1.5) + letters('CACI', 560, 1150, 132, 205) + lab(ROLE.toUpperCase(), PD, 'left:90px;bottom:60px')),
    tile(DN, denimPaper() + letters('COMPRENDRE', 40, 230, 96, 207, [SO, PE, CR, PC]) + t(`left:100px;right:100px;top:520px;${gar(64, SO, 'italic')}`, Q3) + washi('left:740px;top:1100px', -8)),
    tile(PE, ground(PE, 0.35) + zoomPiece('left:150px;top:160px', 780, 960, 470, 335, 2, 209, 2) + letters('REGARD', 200, 1160, 110, 211)),
    tile(SO, ground(SO) + letters('THE', 120, 260, 170, 213) + letters('WHOLE', 80, 520, 170, 215) + letters('PICTURE', 60, 780, 140, 217) + t(`left:110px;bottom:140px;${al(110, PD)}`, 'Tiziana Caci')),
    tile(CR, photoPiece(d, 'bibliotheque-ordinateur', 'left:60px;top:90px;width:960px;height:1100px', '40% 35%', 219, 1) + letters('BUREAU', 210, 1190, 110, 221, [DN, PE, SO])),
    tile(PC, ground(PC, 0.35) + letters('PROJET', 90, 200, 140, 223) + t(`left:100px;right:100px;top:500px;${bod(96, DN)}`, Q2) + washi('left:120px;top:150px', -6, 'rgba(46,58,92,.7)', 'rgba(255,255,255,.2)')),
    tile(DN, denimPaper() + letters('2026', 160, 180, 190, 225, [SO, PE, CR]) + letters('2027', 160, 460, 190, 227, [PC, OR, SO]) + piece('left:100px;top:780px;width:880px;height:520px', CR, 229, t(`left:60px;right:60px;top:60px;${gar(42, DN)}`, '<b>Factures électroniques.</b> ' + ACT), -1)),
    tile(SO, ground(SO) + piece('left:140px;top:240px;width:800px;height:800px', PE, 231, '', 0, 2.2) + cut(d, 'denim-portrait', 'left:190px;top:200px;width:700px') + letters('TC', 760, 1080, 150, 233)),
    tile(PE, ph(d, 'restaurant-bras-croises', 'inset:0', '50% 25%') + piece('left:90px;right:90px;bottom:110px;height:470px', CR, 235, letters('ADAPTÉ', 50, 40, 90, 237) + t(`left:60px;right:60px;top:170px;${gar(48, DN)}`, Q4), -1)),
    tile(SO, ground(SO) + [['studio-marine', '50% 20%'], ['studio-marine-reflexion', '50% 20%'], ['bibliotheque-sourire', '50% 30%']].map(([k, p], i) => photoPiece(d, k, `left:${70 + i * 320}px;top:${200 + (i % 2) * 120}px;width:330px;height:920px`, p, 239 + i * 5, [-2, 1.5, -1][i], 1.8)).join('') + letters('TROIS', 300, 1180, 100, 251)),
    tile(DN, denimPaper() + letters('LE RESTE ?', 50, 220, 108, 253, [SO, PE, CR, PC]) + t(`left:100px;right:100px;top:520px;${al(150, PC)}`, QQ)),
    tile(PC, ground(PC, 0.35) + letters('FYNOVATES', 40, 560, 108, 255) + t(`left:0;right:0;top:820px;text-align:center;${al(150, DN)}`, 'Tiziana')),
  ]

  /* K5 — Le collage peau */
  R.K5 = (d) => {
    const emb = (s, c) => `font:400 ${s}px/1 Italiana;color:${c};text-shadow:-2px -2px 3px rgba(255,255,255,.5),3px 3px 5px rgba(120,70,45,.3)`
    const soft = (bg) => A(`inset:0;background:radial-gradient(90% 90% at 40% 30%,${bg},${PE} 140%)`) + grain(0.04)
    return [
      tile(PC, soft(PC) + piece('left:60px;top:120px;width:620px;height:820px', P2, 301, '', -4) + piece('left:360px;top:420px;width:640px;height:880px', P3, 303, '', 3) + photoPiece(d, 'denim-portrait', 'left:220px;top:220px;width:640px;height:860px', '50% 18%', 305, -1) + t(`left:110px;top:1120px;${emb(170, P3)}`, 'Tiziana') + t(`left:640px;top:1230px;${ten(28, DN, '.3em')}`, 'CACI')),
      tile(PE, soft(PE) + piece('left:110px;top:260px;width:860px;height:860px', P4, 307, t(`left:80px;right:80px;top:110px;${gar(84, DN, 'italic')}`, Q3), 2) + vellum('left:520px;top:180px;width:420px;height:240px', t(`left:40px;top:70px;${al(90, PD)}`, 'à retenir'), -6)),
      tile(PC, soft(PC) + zoomPiece('left:180px;top:180px', 720, 900, 600, 440, 1.9, 311, -2) + piece('left:130px;top:1000px;width:520px;height:220px', P3, 313, t(`left:50px;top:60px;${ten(24, DN)}`, 'BEIGE PEAU · #E0A88C'), 3)),
      tile(P3, soft(P3) + t(`left:80px;top:220px;${emb(230, PD)}`, 'The') + t(`left:80px;top:500px;${emb(260, PD)}`, 'Whole') + t(`left:80px;top:820px;${emb(260, PD)}`, 'Picture') + vellum('left:500px;top:1100px;width:480px;height:180px', t(`left:40px;top:50px;${ten(24, DN)}`, 'TIZIANA CACI'), 4)),
      tile(PC, soft(PC) + photoPiece(d, 'restaurant-bras-croises', 'left:120px;top:110px;width:840px;height:1060px', '50% 25%', 317, 1.5) + vellum('left:90px;top:1040px;width:620px;height:250px', t(`left:50px;top:70px;${al(110, PD)}`, 'entre deux rendez-vous'), -3)),
      tile(P4, soft(P4) + piece('left:480px;top:560px;width:520px;height:250px', PE, 319, '', -3) + t(`left:100px;right:100px;top:250px;${gar(106, DN)}`, Q2) + lab('POINT DE VUE', PD, 'left:100px;top:150px')),
      tile(PE, soft(PE) + piece('left:120px;top:210px;width:840px;height:1040px', P4, 323, t(`left:70px;top:80px;${ten(22, PD)}`, 'ACTUALITÉ') + t(`left:70px;right:70px;top:150px;${gar(92, DN)}`, 'Factures électroniques') + t(`left:70px;right:70px;top:430px;${gar(42, DN)}`, ACT), -1.5)),
      tile(PC, soft(PC) + piece('left:140px;top:250px;width:800px;height:800px', P2, 327, '', 0, 2.4) + piece('left:220px;top:330px;width:640px;height:640px', P4, 329, '', 0, 2.4) + cut(d, 'denim-portrait', 'left:200px;top:200px;width:680px')),
      tile(P3, soft(P3) + photoPiece(d, 'fenetre-ronde-contre-jour', 'left:110px;top:120px;width:860px;height:700px', '50% 40%', 331, -2) + piece('left:140px;top:760px;width:820px;height:520px', P4, 333, t(`left:60px;right:60px;top:70px;${gar(54, DN)}`, Q4), 2)),
      tile(PC, soft(PC) + [[P2, -5], [P3, 3], [P4, -2]].map(([c, r], i) => piece(`left:${100 + i * 40}px;top:${220 + i * 30}px;width:820px;height:960px`, c, 337 + i * 9, i === 2 ? photoPiece(d, 'bibliotheque-sourire', 'left:60px;top:60px;right:60px;bottom:60px', '50% 30%', 361, 0) : '', r)).join('')),
      tile(PE, soft(PE) + vellum('left:90px;top:300px;width:900px;height:820px', t(`left:70px;right:70px;top:110px;${al(150, DN)}`, QQ), -1)),
      tile(PC, soft(PC) + t(`left:0;right:0;top:380px;text-align:center;${emb(520, P2)}`, 'TC') + piece('left:-30px;top:1060px;width:1140px;height:420px', P3, 371, '', -1) + t(`left:0;right:0;bottom:150px;text-align:center;${ten(30, DN, '.4em')}`, 'FYNOVATES')),
    ]
  }

  /* K6 — Le dossier collage */
  R.K6 = (d) => {
    const clip = (x, y, rot = 8) => A(`left:${x}px;top:${y}px;width:62px;height:200px;border:9px solid ${OR};border-radius:31px;transform:rotate(${rot}deg);box-shadow:0 4px 6px rgba(0,0,0,.25)`)
    const sticky = (css, inner, rot, c = PC) => shadowWrap(css, A(`inset:0;background:${c}`, L.noise({ alpha: 0.05, blend: 'multiply' }) + A('left:0;right:0;top:0;height:60px;background:rgba(0,0,0,.04)') + inner), rot, 'drop-shadow(0 14px 14px rgba(0,0,0,.25))')
    const hl = (x) => `<span style="background:linear-gradient(transparent 55%,rgba(224,168,140,.6) 55%,rgba(224,168,140,.6) 92%,transparent 92%)">${x}</span>`
    const sheet = (css, inner, seed, rot) => piece(css, CR, seed, A('inset:0;background-image:repeating-linear-gradient(180deg,transparent 0 62px,rgba(46,58,92,.12) 62px 64px)') + inner, rot, 1.2)
    return [
      tile(DE, denimPaper(DE) + sheet('left:90px;top:150px;width:900px;height:1150px', t(`left:70px;top:70px;${ten(22, PD)}`, 'DOSSIER · PRÉSENTATION') + photoPiece(d, 'denim-portrait', 'left:70px;top:150px;width:520px;height:700px', '50% 18%', 401, -2) + t(`left:70px;top:900px;${gar(110, DN)}`, 'Tiziana Caci') + t(`left:74px;top:1030px;${ten(22, DN)}`, ROLE.toUpperCase()) + arrow('left:600px;top:420px;width:220px;height:120px', PD) + t(`left:640px;top:330px;width:230px;${al(70, PD)}`, 'The Whole Picture'), 403, -1) + clip(780, 100)),
      tile(PE, ground(PE, 0.35) + sheet('left:110px;top:220px;width:860px;height:900px', t(`left:70px;right:70px;top:110px;${gar(82, DN)}`, `Je préfère ${hl('comprendre le problème')} avant de chercher la solution.`) + circleMark('left:40px;top:80px;width:520px;height:220px', PD), 407, 1.5) + sticky('left:620px;top:1000px;width:360px;height:320px', t(`left:40px;top:90px;${al(80, DN)}`, 'à retenir'), 6)),
      tile(CR, ground(CR) + zoomPiece('left:120px;top:150px', 840, 940, 410, 975, 3, 409, -2) + sticky('left:150px;top:1040px;width:420px;height:280px', t(`left:40px;top:80px;${ten(22, DN)}`, 'PIÈCE N° 03<br>LE BOUTON'), -4) + clip(760, 110)),
      tile(DN, denimPaper() + sheet('left:120px;top:220px;width:840px;height:1000px', t(`left:70px;top:120px;${gar(150, DN)}`, 'The') + t(`left:70px;top:300px;${gar(170, DN, 'italic')}`, hl('Whole')) + t(`left:70px;top:520px;${gar(150, DN)}`, 'Picture') + arrow('left:440px;top:720px;width:260px;height:140px', PD, true) + t(`left:80px;top:800px;${al(90, PD)}`, 'la méthode'), 411, 2) + clip(200, 170, -6)),
      tile(PE, photoPiece(d, 'bibliotheque-plan-large', 'left:70px;top:110px;width:940px;height:1060px', '50% 40%', 413, -1) + sticky('left:620px;top:1060px;width:380px;height:300px', t(`left:40px;top:90px;${al(90, DN)}`, 'au bureau'), 5)),
      tile(CR, ground(CR) + sheet('left:90px;top:170px;width:900px;height:1080px', t(`left:70px;top:70px;${ten(22, PD)}`, 'NOTE · POINT DE VUE') + t(`left:70px;right:70px;top:150px;${gar(96, DN)}`, `Une structure doit servir ${hl('un projet')}, pas l’inverse.`) + circleMark('left:430px;top:420px;width:460px;height:200px', PD), 417, -1)),
      tile(DE, denimPaper(DE) + sheet('left:120px;top:200px;width:840px;height:1060px', t(`left:70px;top:70px;${ten(22, PD)}`, 'ACTUALITÉ · IMPOTS.GOUV.FR') + t(`left:70px;right:70px;top:140px;${gar(96, DN)}`, `Factures ${hl('électroniques')}`) + t(`left:70px;right:70px;top:420px;${gar(42, DN)}`, ACT) + t(`left:70px;bottom:80px;${al(90, PD)}`, '2026 → 2027'), 419, 1) + clip(760, 150)),
      tile(PE, ground(PE, 0.35) + sheet('left:140px;top:250px;width:800px;height:820px', '', 421, -2) + cut(d, 'denim-portrait', 'left:200px;top:200px;width:680px') + sticky('left:90px;top:1060px;width:420px;height:280px', t(`left:40px;top:90px;${ten(24, DN)}`, 'TIZIANA CACI'), -5)),
      tile(CR, ground(CR) + photoPiece(d, 'table-reflexion', 'left:110px;top:120px;width:860px;height:720px', '50% 35%', 423, 2) + sheet('left:120px;top:780px;width:840px;height:520px', t(`left:60px;right:60px;top:60px;${gar(50, DN)}`, `Ce qui est ${hl('adapté')} à un entrepreneur ne l’est pas nécessairement à un autre.`), 427, -1.5)),
      tile(SO, ground(SO) + [['studio-marine', '50% 20%', 'pièce 01'], ['voyage-valise-fenetre', '50% 40%', 'pièce 02'], ['salle-restaurant', '50% 40%', 'pièce 03']].map(([k, p, n], i) => photoPiece(d, k, `left:${70 + i * 320}px;top:${190 + (i % 2) * 110}px;width:330px;height:900px`, p, 431 + i * 5, [-2, 1.5, -1][i], 1.8) + t(`left:${90 + i * 320}px;top:${1110 + (i % 2) * 110}px;${al(64, PD)}`, n)).join('') + clip(500, 120)),
      tile(DN, denimPaper() + sticky('left:150px;top:300px;width:780px;height:740px', t(`left:70px;right:70px;top:130px;${al(130, DN)}`, QQ), -3, PE) + arrow('left:620px;top:1080px;width:280px;height:150px', PC)),
      tile(CR, ground(CR) + t(`left:0;right:0;top:330px;text-align:center;${ita(470, DN, '-.02em')}`, 'TC') + circleMark('left:180px;top:300px;width:720px;height:420px', PD) + sticky('left:330px;top:1000px;width:420px;height:280px', t(`left:40px;top:90px;${ten(24, DN, '.3em')}`, 'FYNOVATES'), 3)),
    ]
  }

  window.DAR = DAS
  window.DAR_POSTS = (d) => R[d.id](d).map(E.fr)
  window.DAR_AVATAR = (d) => `<div style="position:relative;width:800px;height:800px;overflow:hidden;background:${d.bg}">${E.photo(d, 'denim-portrait', 'left:-60px;top:-20px;width:920px;height:1380px', '50% 8%')}</div>`
})()
