/* 10 directions artistiques — noir, blanc, gris, corporate, design.
   Même logique que le feed de référence (formats récurrents, texte posé sur la photo, séries, alternance photo / texte),
   mais chaque DA a sa propre grammaire graphique. Seules les photos réelles de Tiziana sont utilisées.
   Textes : expressions validées du playbook + intitulés de formats (propositions). */
;(function () {
  const E = window.ENG, L = window.LIB, { A, T, box } = E, full = E.full
  const W = '#FFFFFF'
  const ph = (d, k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const cut = (d, k, css, sh) => E.cut(d, k, css, sh)
  const t = (css, html) => T(css, html)
  const noise = (a = 0.05, blend = 'overlay') => L.noise({ alpha: a, blend, rgb: [0.5, 0.5, 0.5] })
  const grad = (c1, c2, dir = '180deg') => A(`inset:0;background:linear-gradient(${dir},${c1},${c2})`)

  /* contenus communs (12 posts, même ordre pour les 10 DA) */
  const Q1 = ['Réflexion', 'Je préfère comprendre le problème', 'avant de chercher la solution.']
  const Q2 = ['Point de vue', 'Une structure doit servir un projet,', 'pas l’inverse.']
  const Q3 = ['Réflexion', 'Ce qui est adapté à un entrepreneur', 'ne l’est pas nécessairement à un autre.']
  const REEL = ['Résidence fiscale', 'ce que l’adresse ne prouve pas']
  const CAR = ['Le brief international', '5 questions avant de choisir sa banque à l’étranger']
  const ACT = ['Actualité · 1er septembre 2026', 'Factures électroniques', 'Réception obligatoire pour toutes les entreprises ; émission pour les PME au 1<sup>er</sup> septembre 2027.', 'Source : impots.gouv.fr']
  const SERIES = 'The reality behind business'

  const mk = (o) => o
  const D = (window.DAS = [
    mk({ id: 'A', slug: 'editorial-noir-blanc', name: 'Éditorial noir & blanc', family: 'Magazine',
      concept: 'Le compte comme un magazine économique : photos noir et blanc, grands titres serif, filets fins et numéros de parution. Tiziana est traitée comme la une d’un supplément business.',
      pal: [['Blanc', '#FFFFFF'], ['Encre', '#111111'], ['Gris', '#8A8A8A'], ['Gris clair', '#E9E9E7']], fonts: 'Cormorant Garamond 500 / italique · Inter 500–600',
      grade: { f: 'grayscale(1) contrast(1.08) brightness(1.03)' }, ring: '#111111', bg: '#FFFFFF', ink: '#111111',
      strengths: 'Très élégant, crédible, intemporel ; met le visage en valeur.', risks: 'Peut paraître distant si les légendes ne sont pas personnelles.', scores: [9, 7, 8, 8, 8, 9, 7, 9] }),
    mk({ id: 'B', slug: 'swiss-corporate', name: 'Swiss corporate', family: 'Grille suisse',
      concept: 'Une grille stricte, une seule typographie grotesque très grasse, des index et des numéros. Le sérieux d’un rapport annuel, la lisibilité d’une affiche.',
      pal: [['Gris papier', '#EDEDEB'], ['Noir', '#0A0A0A'], ['Gris moyen', '#9A9A9A'], ['Blanc', '#FFFFFF']], fonts: 'Inter 800 (titres serrés) · Inter 500 (index, légendes)',
      grade: { f: 'grayscale(1) contrast(1.12) brightness(1.04)' }, ring: '#0A0A0A', bg: '#EDEDEB', ink: '#0A0A0A',
      strengths: 'Le plus « pro » et structuré ; très reconnaissable en grille.', risks: 'Froid si l’on oublie les photos spontanées.', scores: [8, 6, 8, 10, 9, 7, 9, 9] }),
    mk({ id: 'C', slug: 'noir-premium', name: 'Noir premium', family: 'Nuit',
      concept: 'Fonds noirs, photos très contrastées, capitales fines très espacées et une touche d’italique argentée. Un univers sobre et affirmé, du soir et des décisions.',
      pal: [['Noir profond', '#0B0B0B'], ['Blanc', '#FFFFFF'], ['Argent', '#A8A8A8'], ['Graphite', '#2A2A2A']], fonts: 'Oswald 300 (capitales espacées) · Cormorant Garamond italique',
      grade: { f: 'grayscale(1) contrast(1.25) brightness(.92)' }, ring: '#0B0B0B', bg: '#0B0B0B', ink: '#FFFFFF',
      strengths: 'Très affirmé, premium, mémorable.', risks: 'Sombre en continu ; à aérer avec des photos lumineuses.', scores: [9, 6, 9, 9, 9, 8, 7, 8] }),
    mk({ id: 'D', slug: 'graphite-studio', name: 'Graphite studio', family: 'Détourage',
      concept: 'Fond studio gris, Tiziana détourée devant de très grands mots. L’effet de profondeur rend chaque post graphique tout en restant centré sur elle.',
      pal: [['Graphite clair', '#9A9A9A'], ['Graphite', '#5A5A5A'], ['Blanc', '#FFFFFF'], ['Noir', '#141414']], fonts: 'Bebas Neue (mots géants) · Inter 600',
      grade: { f: 'grayscale(1) contrast(1.1) brightness(1.05)' }, ring: '#5A5A5A', bg: '#7A7A7A', ink: '#141414',
      strengths: 'Le plus « design » ; Tiziana au premier plan.', risks: 'Demande des photos studio détourables ; à ne pas surcharger.', scores: [8, 6, 9, 9, 10, 10, 6, 7] }),
    mk({ id: 'E', slug: 'architecture-gris', name: 'Architecture gris', family: 'Minimal',
      concept: 'Gris béton, lignes d’architecture, beaucoup d’espace et une typographie fine. La rigueur sans la raideur : une entrepreneure qui construit.',
      pal: [['Béton clair', '#E6E7E8'], ['Anthracite', '#2E3135'], ['Gris acier', '#8C9096'], ['Blanc', '#FAFAFA']], fonts: 'Inter 300 (titres fins) · Inter 500 (labels)',
      grade: { f: 'grayscale(.9) contrast(1.02) brightness(1.06) hue-rotate(-8deg)' }, ring: '#8C9096', bg: '#E6E7E8', ink: '#2E3135',
      strengths: 'Moderne, calme, haut de gamme.', risks: 'Peut manquer de chaleur ; architecture à ne pas laisser dominer.', scores: [9, 7, 7, 9, 7, 7, 8, 9] }),
    mk({ id: 'F', slug: 'statement', name: 'Statement noir/blanc', family: 'Typo forte',
      concept: 'Des phrases-chocs en très grosses capitales, des surlignages blancs sur photo, une alternance noir / blanc nette. Le ton d’une prise de parole, pas d’une plaquette.',
      pal: [['Noir', '#000000'], ['Blanc', '#FFFFFF'], ['Gris surlignage', '#D6D6D6'], ['Gris foncé', '#3C3C3C']], fonts: 'Inter 900 (capitales) · Inter 500',
      grade: { f: 'grayscale(1) contrast(1.15)' }, ring: '#000000', bg: '#FFFFFF', ink: '#000000',
      strengths: 'Très fort en Reels et prises de position.', risks: 'Ton « coach » si toutes les publications crient.', scores: [7, 6, 9, 9, 9, 7, 8, 7] }),
    mk({ id: 'G', slug: 'bleu-nuit-corporate', name: 'Bleu nuit corporate', family: 'Conseil',
      concept: 'Le code d’un cabinet de conseil : bleu nuit, gris ardoise, cartes, chiffres et frises. Professionnel et rassurant, les photos restent en couleur naturelle.',
      pal: [['Bleu nuit', '#13203A'], ['Ardoise', '#5B6B82'], ['Acier clair', '#9DB0C8'], ['Gris très clair', '#F2F4F7']], fonts: 'Manrope 700 / 400',
      grade: { f: 'saturate(.82) contrast(1.03) brightness(1.03)' }, ring: '#13203A', bg: '#F2F4F7', ink: '#13203A',
      strengths: 'Le plus corporate et lisible ; parfait pour LinkedIn.', risks: 'Proche d’une page d’entreprise : la personne doit rester devant.', scores: [7, 7, 6, 8, 7, 7, 10, 10] }),
    mk({ id: 'H', slug: 'split-duotone', name: 'Split duotone', family: 'Écran partagé',
      concept: 'Chaque post est coupé en deux : la photo d’un côté, un aplat charbon ou ivoire de l’autre. Le feed devient un damier régulier, très construit.',
      pal: [['Charbon', '#2B2B2B'], ['Ivoire gris', '#F3F1EC'], ['Gris pierre', '#B9B6B0'], ['Noir', '#111111']], fonts: 'Instrument Serif · Inter 500',
      grade: { f: 'grayscale(1) contrast(1.06) brightness(1.04)' }, ring: '#2B2B2B', bg: '#F3F1EC', ink: '#2B2B2B',
      strengths: 'Grille très harmonieuse, facile à produire.', risks: 'Répétitif sur la durée sans variations de cadrage.', scores: [8, 7, 7, 8, 8, 8, 9, 8] }),
    mk({ id: 'I', slug: 'documentaire', name: 'Documentaire argentique', family: 'Reportage',
      concept: 'Le regard d’un reportage : grain argentique, bords de pellicule, numéros de vue, textes posés comme des notes. On suit Tiziana au travail, sans mise en scène.',
      pal: [['Papier', '#F4F3EF'], ['Noir film', '#141414'], ['Gris grain', '#7C7C78'], ['Blanc', '#FFFFFF']], fonts: 'Fraunces 300 · Inter 500 (capitales)',
      grade: { f: 'grayscale(1) contrast(1.18) brightness(1.02)' }, ring: '#141414', bg: '#F4F3EF', ink: '#141414',
      strengths: 'Le plus naturel et authentique.', risks: 'Moins « corporate » ; dépend de vraies photos spontanées.', scores: [8, 10, 8, 7, 8, 8, 7, 7] }),
    mk({ id: 'J', slug: 'greige-signature', name: 'Greige signature', family: 'Doux',
      concept: 'Un gris chaud, des photos désaturées en douceur, de grandes marges et des coins arrondis. Professionnel et apaisé, la variante la plus douce du gris.',
      pal: [['Greige', '#D8D5CF'], ['Taupe gris', '#8E877D'], ['Charbon chaud', '#3A3733'], ['Blanc', '#FAF9F7']], fonts: 'Fraunces 300 · Manrope 500',
      grade: { f: 'grayscale(.75) sepia(.12) contrast(1.02) brightness(1.04)' }, ring: '#8E877D', bg: '#D8D5CF', ink: '#3A3733',
      strengths: 'Élégant, accessible, facile à tenir.', risks: 'Moins distinctif que les versions noires.', scores: [8, 9, 7, 8, 7, 8, 9, 8] }),
  ])
  D.forEach((d) => { d.bio = ['Fondatrice & directrice de @fynovates', 'The reality behind business.']; d.pal0 = Object.fromEntries(d.pal.map(([n, c], i) => [i, c])) })
  window.CRITERIA = ['Élégance', 'Naturel', 'Personnalité', 'Modernité', 'Reconnaissabilité', 'Mise en valeur de Tiziana', 'Facilité de production', 'Cohérence Instagram / LinkedIn']

  /* ---------- builders par DA ---------- */
  const H = 1440, RH = 1920
  const B = {}
  const FIG = (n) => String(n).padStart(2, '0')

  /* A — Éditorial noir & blanc */
  B.A = (d) => {
    const ser = (s, c = '#111', w = 500) => `font:${w} ${s}px/1.02 'Cormorant Garamond';color:${c}`
    const lab = (c = '#111') => `font:600 17px/1 Inter;letter-spacing:.22em;text-transform:uppercase;color:${c}`
    const mast = (n, c = '#111', y = 70) => A(`left:70px;right:70px;top:${y}px;display:flex;justify-content:space-between;border-bottom:1.5px solid ${c};padding-bottom:16px;${lab(c)}`, `<span>${SERIES}</span><span>N° ${FIG(n)}</span>`)
    const photo = (k, pos, cap, n) => box(1080, H, '#fff', ph(d, k, 'left:0;top:0;width:1080px;height:1190px', pos) + A('left:70px;right:70px;top:1220px;display:flex;justify-content:space-between;align-items:baseline', `<span style="${ser(56)};font-style:italic">${cap}</span><span style="${lab('#8A8A8A')}">N° ${FIG(n)}</span>`))
    const quote = (q, n) => box(1080, H, '#fff', mast(n) + t(`left:70px;top:200px;${lab('#8A8A8A')}`, q[0]) + t(`left:70px;right:90px;top:420px;${ser(112)}`, `${q[1]} <i>${q[2]}</i>`) + A('left:70px;right:70px;bottom:70px;border-top:1.5px solid #111;padding-top:16px;display:flex;justify-content:space-between', `<span style="${lab()}">Tiziana Caci</span><span style="${lab('#8A8A8A')}">Fynovates</span>`))
    return {
      0: () => box(1080, H, '#111', ph(d, 'studio-marine', 'inset:0', '50% 16%') + mast(1, W) + t(`left:70px;bottom:80px;${ser(96, W)}`, 'Tiziana <i>Caci</i>')),
      1: () => quote(Q1, 2),
      2: () => box(1080, RH, '#111', ph(d, 'balcon-telephone', 'inset:0', '50% 20%') + grad('rgba(0,0,0,0) 45%', 'rgba(0,0,0,.8)') + mast(3, W, 280) + t(`left:70px;right:70px;top:1180px;${ser(140, W)}`, `${REEL[0]}<br><i style="font-size:90px">${REEL[1]}</i>`)),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'Au bureau.', 4),
      4: () => box(1080, H, '#fff', ph(d, 'bibliotheque-sourire', 'right:0;top:0;width:500px;height:1440px', '50% 25%') + t(`left:70px;top:90px;${lab('#8A8A8A')}`, CAR[0]) + t(`left:70px;top:150px;width:470px;${ser(100)}`, '5 questions<br><i>avant de choisir sa banque à l’étranger</i>') + t(`left:70px;bottom:80px;${lab()}`, '01 — 05 &nbsp; →')),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'Coulisses du cabinet.', 6),
      6: () => quote(Q2, 7),
      7: () => photo('dejeuner-affaires', '50% 30%', 'Entre deux rendez-vous.', 8),
      8: () => box(1080, H, '#fff', mast(9) + t(`left:70px;top:200px;${lab('#8A8A8A')}`, ACT[0]) + t(`left:70px;right:70px;top:270px;${ser(150)}`, 'Factures<br><i>électroniques</i>') + A('left:70px;right:70px;top:720px;border-top:1.5px solid #111') + t('left:70px;width:440px;top:760px;font:400 30px/1.5 Inter;color:#111', 'Réception obligatoire pour toutes les entreprises au 1<sup>er</sup> septembre 2026.') + t('left:570px;width:440px;top:760px;font:400 30px/1.5 Inter;color:#111', 'Émission obligatoire pour les PME au 1<sup>er</sup> septembre 2027.') + t(`left:70px;bottom:80px;${lab('#8A8A8A')}`, ACT[3])),
      9: () => photo('voyage-valise-fenetre', '50% 40%', 'En déplacement.', 10),
      10: () => box(1080, H, '#fff', ph(d, 'table-reflexion', 'left:0;top:0;width:1080px;height:780px', '50% 25%') + t(`left:70px;top:830px;${lab('#8A8A8A')}`, Q3[0]) + t(`left:70px;right:70px;top:890px;${ser(76)}`, `${Q3[1]} <i>${Q3[2]}</i>`)),
      11: () => box(1080, H, '#111', ph(d, 'studio-marine-reflexion', 'inset:0', '50% 18%') + grad('rgba(0,0,0,0) 50%', 'rgba(0,0,0,.75)') + mast(12, W) + t(`left:70px;right:70px;bottom:90px;${ser(124, W)}`, 'The reality<br><i>behind business</i>')),
      hl: ['N°', 'Le cabinet', 'Réflexions'], hlStyle: (s) => `font:500 ${s}px 'Cormorant Garamond';color:#111`,
    }
  }

  /* B — Swiss corporate */
  B.B = (d) => {
    const g = (s, c = '#0A0A0A', w = 800) => `font:${w} ${s}px/.98 Inter;letter-spacing:-.045em;color:${c}`
    const i5 = (c = '#0A0A0A') => `font:500 20px/1.2 Inter;letter-spacing:.01em;color:${c}`
    const head = (n, lab, c = '#0A0A0A') => A(`left:60px;right:60px;top:56px;display:grid;grid-template-columns:1fr 1fr 1fr;border-top:2px solid ${c};padding-top:14px;${i5(c)}`, `<span>${FIG(n)}/12</span><span>${lab}</span><span style="text-align:right">Tiziana Caci</span>`)
    const photo = (k, pos, cap, n, lab) => box(1080, H, d.bg, head(n, lab) + ph(d, k, 'left:60px;top:140px;width:960px;height:1080px', pos) + t(`left:60px;top:1250px;width:620px;${g(56)}`, cap) + t(`right:60px;top:1262px;${i5('#9A9A9A')}`, 'fynovates.com'))
    const quote = (q, n, dark) => box(1080, H, dark ? '#0A0A0A' : d.bg, head(n, q[0], dark ? W : '#0A0A0A') + t(`left:60px;right:60px;top:260px;${g(116, dark ? W : '#0A0A0A')}`, `${q[1]} <span style="color:#9A9A9A">${q[2]}</span>`) + t(`left:60px;bottom:60px;${i5(dark ? W : '#0A0A0A')}`, SERIES))
    return {
      0: () => box(1080, H, d.bg, head(1, 'Portrait') + ph(d, 'studio-marine', 'left:60px;top:140px;width:960px;height:1240px', '50% 16%') + t(`left:90px;bottom:100px;${g(84, W)}`, 'Tiziana<br>Caci')),
      1: () => quote(Q1, 2, false),
      2: () => box(1080, RH, '#000', ph(d, 'balcon-telephone', 'inset:0', '50% 20%') + A('left:60px;right:60px;top:1120px;background:#0A0A0A;padding:44px 40px 50px', `<div style="${i5('#9A9A9A')}">Reel · 03/12</div><div style="margin-top:22px;${g(104, W)}">${REEL[0]} :<br><span style="color:#9A9A9A">${REEL[1]}</span></div>`)),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'Au bureau.', 4, 'Coulisses'),
      4: () => box(1080, H, W, head(5, CAR[0]) + t(`left:44px;top:110px;${g(760, '#0A0A0A')};letter-spacing:-.08em`, '5') + t(`left:520px;right:60px;top:420px;${g(70)}`, 'questions avant de choisir sa banque à l’étranger') + ph(d, 'bibliotheque-sourire', 'left:520px;right:60px;top:860px;height:440px', '50% 25%') + t(`left:60px;bottom:60px;${i5()}`, 'Glisser →')),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'Coulisses du cabinet.', 6, 'Coulisses'),
      6: () => quote(Q2, 7, true),
      7: () => photo('dejeuner-affaires', '50% 30%', 'Entre deux rendez-vous.', 8, 'Spontané'),
      8: () => box(1080, H, d.bg, head(9, 'Actualité') + t(`left:60px;right:60px;top:200px;${g(130)}`, 'Factures électroniques') + A('left:60px;right:60px;top:560px;display:grid;grid-template-columns:1fr 1fr;gap:30px', `<div style="border-top:2px solid #0A0A0A;padding-top:20px"><div style="${g(190)}">2026</div><div style="${i5()};margin-top:14px;font-size:28px;line-height:1.4">1<sup>er</sup> septembre : réception obligatoire pour toutes les entreprises.</div></div><div style="border-top:2px solid #0A0A0A;padding-top:20px"><div style="${g(190, '#9A9A9A')}">2027</div><div style="${i5()};margin-top:14px;font-size:28px;line-height:1.4">1<sup>er</sup> septembre : émission obligatoire pour les PME.</div></div>`) + t(`left:60px;bottom:60px;${i5('#9A9A9A')}`, ACT[3])),
      9: () => photo('voyage-valise-fenetre', '50% 40%', 'En déplacement.', 10, 'International'),
      10: () => box(1080, H, d.bg, head(11, Q3[0]) + ph(d, 'table-reflexion', 'left:60px;top:140px;width:470px;height:1240px', '50% 25%') + t(`left:570px;right:60px;top:160px;${g(70)}`, `${Q3[1]} <span style="color:#9A9A9A">${Q3[2]}</span>`)),
      11: () => box(1080, H, '#000', ph(d, 'studio-marine-reflexion', 'inset:0', '50% 18%') + head(12, 'Éditorial', W) + t(`left:60px;right:60px;bottom:60px;${g(120, W)}`, 'The reality behind business')),
      hl: ['01', '02', '03'], hlStyle: (s) => `font:800 ${s}px Inter;letter-spacing:-.05em;color:#0A0A0A`,
    }
  }

  /* C — Noir premium */
  B.C = (d) => {
    const os = (s, c = W, w = 300, ls = '.14em') => `font:${w} ${s}px/1.12 Oswald;letter-spacing:${ls};text-transform:uppercase;color:${c}`
    const it = (s, c = '#A8A8A8') => `font:italic 400 ${s}px/1.05 'Cormorant Garamond';color:${c}`
    const vign = A('inset:0;background:radial-gradient(120% 90% at 50% 35%,rgba(0,0,0,0) 45%,rgba(0,0,0,.75))')
    const foot = (c = W) => A(`left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;align-items:center;${os(18, c, 400, '.32em')}`, `<span>Tiziana Caci</span><span style="flex:1;height:1px;background:${c};opacity:.4;margin:0 30px"></span><span>TRB</span>`)
    const photo = (k, pos, cap) => box(1080, H, '#0B0B0B', ph(d, k, 'inset:0', pos) + vign + t(`left:80px;bottom:140px;${it(64, W)}`, cap) + foot())
    const quote = (q) => box(1080, H, '#0B0B0B', noise(0.06) + t(`left:0;right:0;top:170px;text-align:center;${os(18, '#A8A8A8', 400, '.4em')}`, q[0]) + t(`left:90px;right:90px;top:420px;text-align:center;${os(84)}`, q[1]) + t(`left:90px;right:90px;top:840px;text-align:center;${it(96)}`, q[2]) + foot())
    return {
      0: () => box(1080, H, '#0B0B0B', ph(d, 'studio-marine', 'inset:0', '50% 16%') + vign + t(`left:0;right:0;top:90px;text-align:center;${os(22, W, 400, '.5em')}`, 'Tiziana Caci') + foot()),
      1: () => quote(Q1),
      2: () => box(1080, RH, '#0B0B0B', ph(d, 'balcon-telephone', 'inset:0', '50% 20%') + grad('rgba(0,0,0,.1) 30%', 'rgba(0,0,0,.92)') + t(`left:0;right:0;top:300px;text-align:center;${os(20, W, 400, '.5em')}`, 'Reel') + t(`left:80px;right:80px;top:1150px;text-align:center;${os(112, W, 300, '.08em')}`, REEL[0]) + t(`left:80px;right:80px;top:1440px;text-align:center;${it(88)}`, REEL[1])),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'Au bureau.'),
      4: () => box(1080, H, '#0B0B0B', ph(d, 'bibliotheque-sourire', 'left:540px;top:0;width:540px;height:1440px', '50% 25%') + grad('#0B0B0B', 'rgba(11,11,11,0)', '90deg').replace('inset:0', 'left:540px;top:0;width:300px;height:1440px') + t(`left:80px;top:180px;${os(18, '#A8A8A8', 400, '.36em')}`, CAR[0]) + t(`left:80px;top:300px;width:520px;${os(92, W, 300, '.06em')}`, '5 questions') + t(`left:80px;top:430px;width:500px;${it(70)}`, 'avant de choisir sa banque à l’étranger') + foot()),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'Coulisses du cabinet.'),
      6: () => quote(Q2),
      7: () => photo('dejeuner-affaires', '50% 30%', 'Entre deux rendez-vous.'),
      8: () => box(1080, H, '#0B0B0B', t(`left:-20px;right:-20px;top:160px;text-align:center;font:200 380px/1 Oswald;color:transparent;-webkit-text-stroke:2px #3a3a3a`, '2026') + t(`left:0;right:0;top:190px;text-align:center;${os(18, '#A8A8A8', 400, '.4em')}`, ACT[0]) + t(`left:80px;right:80px;top:600px;text-align:center;${os(96)}`, ACT[1]) + t(`left:160px;right:160px;top:860px;text-align:center;font:300 30px/1.6 Inter;color:#cfcfcf`, ACT[2]) + t(`left:0;right:0;bottom:150px;text-align:center;${os(16, '#777', 400, '.3em')}`, ACT[3]) + foot()),
      9: () => photo('voyage-valise-fenetre', '50% 40%', 'En déplacement.'),
      10: () => box(1080, H, '#0B0B0B', ph(d, 'table-reflexion', 'inset:0', '50% 25%') + grad('rgba(0,0,0,.2)', 'rgba(0,0,0,.85)') + t(`left:90px;right:90px;top:760px;text-align:center;${os(60)}`, Q3[1]) + t(`left:90px;right:90px;top:1000px;text-align:center;${it(70)}`, Q3[2]) + foot()),
      11: () => box(1080, H, '#0B0B0B', ph(d, 'studio-marine-reflexion', 'inset:0', '50% 18%') + vign + t(`left:0;right:0;top:1060px;text-align:center;${os(56, W, 300, '.3em')}`, 'The reality') + t(`left:0;right:0;top:1130px;text-align:center;${it(92, W)}`, 'behind business') + foot()),
      hl: ['TRB', 'Cabinet', 'Notes'], hlStyle: (s) => `font:300 ${s * 0.8}px Oswald;letter-spacing:.12em;color:#fff`, hlBg: '#0B0B0B',
    }
  }

  /* D — Graphite studio (détourages) */
  B.D = (d) => {
    const bb = (s, c = W, extra = '') => `font:400 ${s}px/.86 'Bebas Neue';color:${c};${extra}`
    const i6 = (s, c = W) => `font:600 ${s}px/1.3 Inter;letter-spacing:.08em;text-transform:uppercase;color:${c}`
    const studio = (h = H) => A('inset:0;background:radial-gradient(90% 70% at 50% 40%,#a4a4a4,#6a6a6a 70%,#4e4e4e)') + noise(0.07, 'soft-light')
    const sh = 'drop-shadow(0 40px 50px rgba(0,0,0,.45))'
    const tag = (s, css) => t(`${css};padding:10px 20px 8px;background:#141414;${i6(20)}`, s)
    const photo = (k, pos, cap) => box(1080, H, '#5a5a5a', ph(d, k, 'inset:0', pos) + grad('rgba(0,0,0,0) 60%', 'rgba(0,0,0,.7)') + t(`left:70px;bottom:80px;${bb(110, 'rgb(255,255,255)')}`, cap))
    return {
      0: () => box(1080, H, '#7a7a7a', studio() + t(`left:-30px;right:-30px;top:150px;text-align:center;${bb(330, 'rgba(255,255,255,.92)')}`, 'TIZIANA') + cut(d, 'studio-marine', 'left:90px;top:300px;width:900px', sh) + tag('Fondatrice · Fynovates', 'left:70px;bottom:80px')),
      1: () => box(1080, H, '#7a7a7a', studio() + t(`left:70px;top:120px;width:900px;${bb(170)}`, 'JE PRÉFÈRE<br>COMPRENDRE<br>LE PROBLÈME') + cut(d, 'studio-vert-reflexion', 'left:430px;top:620px;width:720px', sh) + t(`left:70px;top:820px;width:420px;${bb(96, '#141414')}`, 'AVANT DE CHERCHER LA SOLUTION.') + tag(Q1[0], 'left:70px;bottom:80px')),
      2: () => box(1080, RH, '#7a7a7a', studio() + t(`left:-20px;right:-20px;top:420px;text-align:center;${bb(300, 'rgba(255,255,255,.92)')}`, 'RÉSIDENCE<br>FISCALE') + cut(d, 'studio-vert-bras-croises', 'left:60px;top:740px;width:960px', sh) + tag('Reel', 'left:70px;top:290px') + t(`left:70px;right:70px;top:1560px;text-align:center;${bb(90, '#141414')};background:rgba(255,255,255,.92);padding:20px 0 10px`, 'CE QUE L’ADRESSE NE PROUVE PAS')),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'AU BUREAU.'),
      4: () => box(1080, H, '#7a7a7a', studio() + t(`left:40px;top:40px;${bb(900, 'rgba(255,255,255,.9)')}`, '5') + cut(d, 'bibliotheque-sourire', 'left:380px;top:360px;width:760px', sh) + t(`left:70px;top:960px;width:500px;${bb(92, '#141414')}`, 'QUESTIONS AVANT DE CHOISIR SA BANQUE À L’ÉTRANGER') + tag(CAR[0], 'left:70px;bottom:80px')),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'COULISSES.'),
      6: () => box(1080, H, '#141414', t(`left:70px;top:170px;width:940px;${bb(210)}`, 'UNE STRUCTURE DOIT SERVIR UN PROJET,') + t(`left:70px;top:940px;${bb(210, '#8a8a8a')}`, 'PAS L’INVERSE.') + tag(Q2[0], 'left:70px;bottom:80px').replace('background:#141414', 'background:#5a5a5a')),
      7: () => photo('dejeuner-affaires', '50% 30%', 'ENTRE DEUX RENDEZ-VOUS.'),
      8: () => box(1080, H, '#7a7a7a', studio() + tag(ACT[0], 'left:70px;top:90px') + t(`left:70px;right:70px;top:240px;${bb(250)}`, 'FACTURES<br>ÉLECTRO&shy;NIQUES') + t(`left:70px;right:150px;top:900px;font:500 34px/1.45 Inter;color:#141414`, ACT[2]) + t(`left:70px;bottom:80px;${i6(18, '#141414')}`, ACT[3])),
      9: () => box(1080, H, '#7a7a7a', studio() + t(`left:-20px;right:-20px;top:120px;text-align:center;${bb(240, 'rgba(255,255,255,.92)')}`, 'EN<br>DÉPLACEMENT') + cut(d, 'voyage-valise', 'left:180px;top:380px;width:720px', sh)),
      10: () => box(1080, H, '#7a7a7a', studio() + cut(d, 'restaurant-bras-croises', 'left:-60px;top:330px;width:760px', sh) + t(`left:560px;right:50px;top:240px;${bb(100)}`, 'CE QUI EST ADAPTÉ À UN ENTREPRENEUR') + t(`left:560px;right:60px;top:820px;${bb(88, '#141414')}`, 'NE L’EST PAS NÉCESSAIREMENT À UN AUTRE.') + tag(Q3[0], 'right:60px;bottom:80px')),
      11: () => box(1080, H, '#7a7a7a', studio() + t(`left:-30px;right:-30px;top:190px;text-align:center;${bb(330, 'rgba(255,255,255,.92)')}`, 'THE<br>REALITY') + cut(d, 'studio-marine-reflexion', 'left:120px;top:420px;width:840px', sh) + t(`left:0;right:0;bottom:90px;text-align:center;${bb(96)}`, 'BEHIND BUSINESS')),
      hl: ['TC', 'CABINET', 'NOTES'], hlStyle: (s) => `font:400 ${s}px 'Bebas Neue';color:#fff`, hlBg: '#6a6a6a',
    }
  }

  /* E — Architecture gris */
  B.E = (d) => {
    const th = (s, c = '#2E3135', w = 300) => `font:${w} ${s}px/1.12 Inter;letter-spacing:-.02em;color:${c}`
    const lb = (c = '#2E3135') => `font:500 17px/1.3 Inter;letter-spacing:.24em;text-transform:uppercase;color:${c}`
    const env = (k, css, pos = '50% 50%') => ph(d, 'env:' + k, css, pos)
    const rule = (css, c = '#2E3135') => A(`${css};background:${c}`)
    const photo = (k, pos, cap, n) => box(1080, H, d.bg, ph(d, k, 'left:120px;top:120px;width:840px;height:1060px', pos) + rule('left:120px;top:1230px;width:2px;height:90px') + t(`left:150px;top:1236px;${th(44)}`, cap) + t(`left:150px;top:1300px;${lb('#8C9096')}`, `${FIG(n)} · ${SERIES}`))
    const quote = (q, k, dark) => box(1080, H, dark ? '#2E3135' : d.bg, env(k, 'left:0;top:0;width:1080px;height:460px') + A(`left:0;top:0;width:1080px;height:460px;background:${dark ? 'rgba(46,49,53,.35)' : 'rgba(230,231,232,.25)'}`) + t(`left:120px;top:540px;${lb(dark ? '#B8BCC2' : '#8C9096')}`, q[0]) + t(`left:120px;right:120px;top:620px;${th(76, dark ? W : '#2E3135')}`, `${q[1]} <span style="font-weight:500">${q[2]}</span>`) + rule('left:120px;bottom:120px;width:120px;height:2px', dark ? W : '#2E3135') + t(`left:270px;bottom:111px;${lb(dark ? W : '#2E3135')}`, 'Tiziana Caci'))
    return {
      0: () => box(1080, H, d.bg, ph(d, 'studio-marine', 'left:0;top:0;width:1080px;height:1180px', '50% 16%') + t(`left:120px;top:1230px;${th(64)}`, 'Tiziana Caci') + t(`left:120px;top:1320px;${lb('#8C9096')}`, 'Fondatrice & directrice de Fynovates')),
      1: () => quote(Q1, 'escalier-beton', false),
      2: () => box(1080, RH, '#2E3135', ph(d, 'balcon-telephone', 'inset:0', '50% 20%') + A('left:0;right:0;bottom:0;height:720px;background:linear-gradient(180deg,rgba(46,49,53,0),rgba(46,49,53,.95) 45%)') + t(`left:120px;top:300px;${lb(W)}`, 'Reel') + t(`left:120px;right:120px;top:1300px;${th(110, W)}`, REEL[0]) + t(`left:120px;right:120px;top:1570px;${th(64, '#B8BCC2')}`, REEL[1])),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'Au bureau.', 4),
      4: () => box(1080, H, d.bg, env('tour-blanche', 'left:620px;top:0;width:460px;height:1440px') + t(`left:120px;top:180px;${lb('#8C9096')}`, CAR[0]) + t(`left:120px;top:260px;width:460px;${th(220, '#2E3135', 200)}`, '05') + t(`left:120px;top:540px;width:440px;${th(62)}`, 'questions avant de choisir sa banque à l’étranger') + t(`left:120px;bottom:120px;${lb()}`, '→')),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'Coulisses du cabinet.', 6),
      6: () => quote(Q2, 'colonnes-beton', true),
      7: () => photo('dejeuner-affaires', '50% 30%', 'Entre deux rendez-vous.', 8),
      8: () => box(1080, H, d.bg, t(`left:120px;top:160px;${lb('#8C9096')}`, 'Actualité') + t(`left:110px;top:240px;${th(200, '#2E3135', 200)}`, '01.09.26') + rule('left:120px;top:520px;width:840px;height:2px') + t(`left:120px;right:120px;top:580px;${th(96)}`, ACT[1]) + t(`left:120px;right:200px;top:860px;font:400 32px/1.55 Inter;color:#2E3135`, ACT[2]) + t(`left:120px;bottom:120px;${lb('#8C9096')}`, ACT[3])),
      9: () => photo('voyage-valise-fenetre', '50% 40%', 'En déplacement.', 10),
      10: () => box(1080, H, d.bg, ph(d, 'table-reflexion', 'left:0;top:0;width:540px;height:1440px', '50% 25%') + t(`left:620px;top:200px;${lb('#8C9096')}`, Q3[0]) + t(`left:620px;right:90px;top:280px;${th(60)}`, `${Q3[1]} <span style="font-weight:500">${Q3[2]}</span>`) + env('facade-ondulee', 'left:620px;right:90px;bottom:120px;height:420px')),
      11: () => box(1080, H, '#2E3135', ph(d, 'studio-marine-reflexion', 'inset:0', '50% 18%') + A('inset:0;background:linear-gradient(180deg,rgba(46,49,53,0) 55%,rgba(46,49,53,.85))') + t(`left:120px;right:120px;bottom:150px;${th(92, W, 200)}`, 'The reality <span style="font-weight:500">behind business</span>') + rule('left:120px;bottom:110px;width:120px;height:2px', W)),
      hl: ['TC', 'Cabinet', 'Notes'], hlStyle: (s) => `font:300 ${s * 0.8}px Inter;color:#2E3135`,
    }
  }

  /* F — Statement noir/blanc */
  B.F = (d) => {
    const bk = (s, c = '#000') => `font:900 ${s}px/.95 Inter;letter-spacing:-.04em;text-transform:uppercase;color:${c}`
    const hi = (txt, s, bg = W, c = '#000') => txt.split('<br>').map((l) => `<span style="display:inline;background:${bg};color:${c};padding:4px 14px 0;box-decoration-break:clone;-webkit-box-decoration-break:clone;${bk(s, c)};line-height:1.25">${l}</span>`).join('<br>')
    const lab = (s, c = '#000', bg = W) => `<span style="display:inline-block;background:${bg};color:${c};padding:12px 18px 10px;font:800 20px/1 Inter;letter-spacing:.14em;text-transform:uppercase">${s}</span>`
    const photo = (k, pos, cap, series) => box(1080, H, '#000', ph(d, k, 'inset:0', pos) + A('left:60px;top:60px', lab(series)) + t('left:60px;right:60px;bottom:70px', hi(cap, 70)))
    const quote = (q, dark) => box(1080, H, dark ? '#000' : W, t(`left:40px;top:-60px;font:900 520px/1 Inter;color:${dark ? '#2a2a2a' : '#E6E6E6'}`, '«') + A('left:70px;top:90px', lab(q[0], dark ? '#000' : W, dark ? W : '#000')) + t(`left:70px;right:70px;top:420px;${bk(104, dark ? W : '#000')}`, q[1]) + t(`left:70px;right:70px;top:900px;${bk(104, dark ? '#8a8a8a' : '#8a8a8a')}`, q[2]) + t(`left:70px;bottom:70px;font:800 22px Inter;letter-spacing:.14em;color:${dark ? W : '#000'}`, 'TIZIANA CACI'))
    return {
      0: () => box(1080, H, '#000', ph(d, 'studio-marine', 'inset:0', '50% 16%') + t('left:60px;right:60px;bottom:70px', hi('Tiziana Caci', 90))),
      1: () => quote(Q1, true),
      2: () => box(1080, RH, '#000', ph(d, 'balcon-telephone', 'inset:0', '50% 20%') + A('left:60px;top:300px', lab('Reel')) + t('left:60px;right:60px;top:1120px', hi('Résidence<br>fiscale :', 120) + '<br><br>' + hi('ce que l’adresse<br>ne prouve pas', 70, '#000', W))),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'Au bureau.', 'Coulisses'),
      4: () => box(1080, H, W, t(`left:50px;top:20px;${bk(900)}`, '5') + A('left:70px;top:90px', lab(CAR[0], W, '#000')) + t(`left:600px;right:60px;top:240px;${bk(76)}`, 'questions avant de choisir sa banque à l’étranger') + ph(d, 'bibliotheque-sourire', 'left:560px;right:70px;top:820px;height:540px', '50% 25%')),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'Coulisses<br>du cabinet.', 'Coulisses'),
      6: () => quote(Q2, false),
      7: () => photo('dejeuner-affaires', '50% 30%', 'Entre deux<br>rendez-vous.', 'Spontané'),
      8: () => box(1080, H, W, A('left:70px;top:90px', lab('Actualité', W, '#000')) + t(`left:70px;top:190px;font:800 26px Inter;letter-spacing:.1em;color:#000`, '1<sup>ER</sup> SEPTEMBRE 2026') + t(`left:70px;right:70px;top:300px;${bk(150)}`, 'Factures électro&shy;niques') + A('left:70px;right:70px;top:820px;height:10px;background:#000') + t('left:70px;right:120px;top:880px;font:500 36px/1.45 Inter;color:#000', ACT[2]) + t('left:70px;bottom:70px;font:700 20px Inter;letter-spacing:.12em;color:#8a8a8a', ACT[3].toUpperCase())),
      9: () => photo('voyage-valise-fenetre', '50% 40%', 'En déplacement.', 'International'),
      10: () => box(1080, H, '#000', ph(d, 'table-reflexion', 'inset:0', '50% 25%') + A('left:60px;top:60px', lab(Q3[0])) + t('left:60px;right:60px;top:760px', hi('Ce qui est adapté<br>à un entrepreneur', 66) + '<br>' + hi('ne l’est pas<br>nécessairement<br>à un autre.', 66, '#000', W))),
      11: () => box(1080, H, '#000', ph(d, 'studio-marine-reflexion', 'inset:0', '50% 18%') + t('left:60px;right:60px;bottom:70px', hi('The reality<br>behind<br>business', 104))),
      hl: ['TC', '!', '«'], hlStyle: (s) => `font:900 ${s}px Inter;color:#000`,
    }
  }

  /* G — Bleu nuit corporate */
  B.G = (d) => {
    const N = '#13203A', S = '#5B6B82', AC = '#9DB0C8', LG = '#F2F4F7'
    const m = (s, c = N, w = 700) => `font:${w} ${s}px/1.12 Manrope;letter-spacing:-.02em;color:${c}`
    const pill = (s, bg = W, c = N) => `<span style="display:inline-block;background:${bg};color:${c};border-radius:40px;padding:12px 26px;font:700 20px/1 Manrope;letter-spacing:.06em">${s}</span>`
    const mono = (bg = N, c = W, s = 70) => `<div style="width:${s}px;height:${s}px;border-radius:16px;background:${bg};color:${c};display:flex;align-items:center;justify-content:center;font:800 ${s * 0.4}px Manrope;letter-spacing:-.04em">TC</div>`
    const sig = (c = N) => A(`left:80px;bottom:70px;display:flex;align-items:center;gap:20px`, `${mono(c === W ? W : N, c === W ? N : W, 64)}<div style="${m(22, c, 600)}">Tiziana Caci<br><span style="font-weight:400;opacity:.75">Fondatrice & directrice de Fynovates</span></div>`)
    const photo = (k, pos, cap, lab) => box(1080, H, N, ph(d, k, 'inset:0', pos) + A('inset:0;background:linear-gradient(180deg,rgba(19,32,58,0) 55%,rgba(19,32,58,.9))') + A('left:80px;top:80px', pill(lab)) + t(`left:80px;bottom:110px;${m(60, W)}`, cap))
    const quote = (q, dark) => box(1080, H, dark ? N : LG, A('left:80px;top:80px', mono(dark ? W : N, dark ? N : W)) + A('right:80px;top:92px', pill(q[0], dark ? S : W, dark ? W : N)) + t(`left:80px;right:80px;top:400px;${m(86, dark ? W : N)}`, q[1]) + t(`left:80px;right:80px;top:820px;${m(86, dark ? AC : S)}`, q[2]) + sig(dark ? W : N))
    return {
      0: () => box(1080, H, N, ph(d, 'studio-marine', 'inset:0', '50% 16%') + A('inset:0;background:linear-gradient(180deg,rgba(19,32,58,0) 60%,rgba(19,32,58,.85))') + sig(W)),
      1: () => quote(Q1, false),
      2: () => box(1080, RH, N, ph(d, 'balcon-telephone', 'inset:0', '50% 20%') + A('left:0;right:0;bottom:0;height:760px;background:linear-gradient(180deg,rgba(19,32,58,0),rgba(19,32,58,.95) 40%)') + A('left:80px;top:300px', pill('▶ Reel')) + t(`left:80px;right:80px;top:1300px;${m(100, W)}`, REEL[0]) + t(`left:80px;right:80px;top:1430px;${m(64, AC, 600)}`, REEL[1])),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'Au bureau.', 'Coulisses'),
      4: () => box(1080, H, LG, A('left:80px;top:80px', pill(CAR[0], N, W)) + t(`left:80px;right:80px;top:200px;${m(78)}`, CAR[1]) + A('left:80px;right:80px;top:560px;display:grid;gap:18px', ['Quels flux, quelles devises ?', 'Où êtes-vous résident, où est la société ?', 'Pouvez-vous documenter votre activité ?'].map((x, i) => `<div style="background:#fff;border-radius:22px;padding:30px 34px;display:flex;gap:28px;align-items:center;box-shadow:0 10px 30px -18px rgba(19,32,58,.4)"><span style="${m(44, AC, 800)}">0${i + 1}</span><span style="${m(36, N, 600)}">${x}</span></div>`).join('')) + t(`left:80px;bottom:80px;${m(24, S, 600)}`, 'Glisser pour la suite →')),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'Coulisses du cabinet.', 'Coulisses'),
      6: () => quote(Q2, true),
      7: () => photo('dejeuner-affaires', '50% 30%', 'Entre deux rendez-vous.', 'Spontané'),
      8: () => box(1080, H, LG, A('left:80px;top:80px', pill('Actualité', N, W)) + t(`left:80px;right:80px;top:210px;${m(104)}`, ACT[1]) + A('left:120px;right:120px;top:640px;height:4px;background:' + AC) + [[0, '1<sup>er</sup> sept. 2026', 'Réception obligatoire pour toutes les entreprises'], [1, '1<sup>er</sup> sept. 2027', 'Émission obligatoire pour les PME']].map(([i, dt, x]) => A(`left:${120 + i * 460}px;top:620px;width:400px`, `<div style="width:44px;height:44px;border-radius:50%;background:${N};border:8px solid ${LG}"></div><div style="margin-top:26px;${m(40)}">${dt}</div><div style="margin-top:12px;${m(30, S, 500)}">${x}</div>`)).join('') + t(`left:80px;bottom:80px;${m(22, S, 600)}`, ACT[3])),
      9: () => photo('voyage-valise-fenetre', '50% 40%', 'En déplacement.', 'International'),
      10: () => box(1080, H, N, ph(d, 'table-reflexion', 'left:0;top:0;width:1080px;height:700px', '50% 25%') + A('left:80px;top:80px', pill(Q3[0])) + t(`left:80px;right:80px;top:770px;${m(64, W)}`, Q3[1]) + t(`left:80px;right:80px;top:940px;${m(64, AC)}`, Q3[2]) + sig(W)),
      11: () => box(1080, H, N, ph(d, 'studio-marine-reflexion', 'inset:0', '50% 18%') + A('inset:0;background:linear-gradient(90deg,rgba(19,32,58,.85),rgba(19,32,58,0) 60%)') + t(`left:80px;top:500px;width:520px;${m(104, W)}`, 'The reality behind business') + sig(W)),
      hl: ['TC', 'Cabinet', 'Actu'], hlStyle: (s) => `font:800 ${s * 0.8}px Manrope;color:#fff`, hlBg: '#13203A',
    }
  }

  /* H — Split duotone */
  B.H = (d) => {
    const C = '#2B2B2B', IV = '#F3F1EC', P = '#B9B6B0'
    const se = (s, c = C) => `font:400 ${s}px/1.04 'Instrument Serif';color:${c}`
    const lb = (c = C) => `font:500 18px/1.3 Inter;letter-spacing:.2em;text-transform:uppercase;color:${c}`
    const panelH = (k, pos, top, bg, inner) => box(1080, H, bg, (top ? ph(d, k, 'left:0;top:0;width:1080px;height:760px', pos) : ph(d, k, 'left:0;top:680px;width:1080px;height:760px', pos)) + inner)
    const photo = (k, pos, cap, n, dark) => panelH(k, pos, true, dark ? C : IV, t(`left:80px;top:830px;${lb(dark ? P : '#8a877f')}`, `${FIG(n)} — ${SERIES}`) + t(`left:80px;right:80px;top:900px;${se(110, dark ? IV : C)}`, cap) + t(`left:80px;bottom:80px;${lb(dark ? IV : C)}`, 'Tiziana Caci'))
    const quote = (q, k, pos, dark) => box(1080, H, dark ? C : IV, ph(d, k, 'left:680px;top:0;width:400px;height:1440px', pos) + t(`left:80px;top:120px;${lb(dark ? P : '#8a877f')}`, q[0]) + t(`left:80px;width:540px;top:300px;${se(92, dark ? IV : C)}`, `${q[1]} <i style="color:${P}">${q[2]}</i>`) + t(`left:80px;bottom:80px;${lb(dark ? IV : C)}`, 'Tiziana Caci'))
    return {
      0: () => box(1080, H, C, ph(d, 'studio-marine', 'left:0;top:0;width:540px;height:1440px', '50% 16%') + ph(d, 'studio-marine-reflexion', 'left:540px;top:0;width:540px;height:1440px', '40% 18%') + A('left:0;right:0;bottom:0;height:200px;background:' + C) + t(`left:80px;bottom:60px;${se(96, IV)}`, 'Tiziana <i>Caci</i>')),
      1: () => quote(Q1, 'studio-vert-reflexion', '50% 18%', false),
      2: () => box(1080, RH, C, ph(d, 'balcon-telephone', 'left:0;top:0;width:1080px;height:1100px', '50% 20%') + t(`left:80px;top:1180px;${lb(P)}`, 'Reel') + t(`left:80px;right:80px;top:1250px;${se(130, IV)}`, `${REEL[0]}<br><i style="color:${P}">${REEL[1]}</i>`)),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'Au bureau.', 4, true),
      4: () => box(1080, H, IV, ph(d, 'bibliotheque-sourire', 'left:0;top:0;width:540px;height:1440px', '50% 25%') + t(`left:620px;top:120px;${lb('#8a877f')}`, CAR[0]) + t(`left:620px;right:70px;top:240px;${se(130)}`, '5<br>questions') + t(`left:620px;right:70px;top:560px;${se(76, '#8a877f')}`, '<i>avant de choisir sa banque à l’étranger</i>') + t(`left:620px;bottom:80px;${lb()}`, '1 / 5 →')),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'Coulisses du cabinet.', 6, false),
      6: () => quote(Q2, 'studio-vert-bras-croises', '50% 20%', true),
      7: () => photo('dejeuner-affaires', '50% 30%', 'Entre deux rendez-vous.', 8, false),
      8: () => box(1080, H, IV, A('left:0;top:0;width:1080px;height:520px;background:' + C) + t(`left:80px;top:110px;${lb(P)}`, ACT[0]) + t(`left:80px;right:80px;top:190px;${se(140, IV)}`, 'Factures <i>électroniques</i>') + t(`left:80px;right:160px;top:620px;font:400 36px/1.5 Inter;color:${C}`, ACT[2]) + t(`left:80px;bottom:80px;${lb('#8a877f')}`, ACT[3])),
      9: () => photo('voyage-valise-fenetre', '50% 40%', 'En déplacement.', 10, true),
      10: () => panelH('table-reflexion', '50% 25%', false, IV, t(`left:80px;top:110px;${lb('#8a877f')}`, Q3[0]) + t(`left:80px;right:80px;top:180px;${se(70)}`, `${Q3[1]} <i style="color:#8a877f">${Q3[2]}</i>`)),
      11: () => box(1080, H, C, ph(d, 'studio-marine-reflexion', 'left:0;top:0;width:1080px;height:1000px', '50% 18%') + t(`left:80px;top:1060px;${se(120, IV)}`, 'The reality <i style="color:' + P + '">behind business</i>')),
      hl: ['T', 'C', '—'], hlStyle: (s) => `font:400 ${s * 1.2}px 'Instrument Serif';color:#2B2B2B`,
    }
  }

  /* I — Documentaire argentique */
  B.I = (d) => {
    const PA = '#F4F3EF', K = '#141414'
    const fr = (s, c = K) => `font:300 ${s}px/1.12 Fraunces;color:${c}`
    const cap = (c = K) => `font:500 18px/1.3 Inter;letter-spacing:.18em;text-transform:uppercase;color:${c}`
    const holes = (y) => A(`left:0;right:0;top:${y}px;height:30px;display:flex;justify-content:space-around`, Array.from({ length: 14 }, () => '<span style="width:34px;height:22px;border-radius:5px;background:#F4F3EF;opacity:.9"></span>').join(''))
    const film = (k, pos, n, cap2, h = H) => box(1080, h, K, holes(28) + holes(h - 58) + ph(d, k, `left:40px;top:90px;width:1000px;height:${h - 300}px`, pos) + noise(0.12) + t(`left:50px;bottom:120px;${cap('#d9d6cf')}`, `▸ ${FIG(n)}A &nbsp; ${cap2}`) + t(`right:50px;bottom:120px;${cap('#d9d6cf')}`, 'TC · 2026'))
    const note = (q, n) => box(1080, H, PA, noise(0.08, 'multiply') + t(`left:90px;top:110px;${cap('#7C7C78')}`, `Note ${FIG(n)} — ${q[0]}`) + t(`left:90px;right:110px;top:330px;${fr(88)}`, `${q[1]}<br><span style="color:#7C7C78">${q[2]}</span>`) + A('left:90px;bottom:120px;width:900px;height:1px;background:#141414') + t(`left:90px;bottom:70px;${cap()}`, 'Tiziana Caci') + t(`right:90px;bottom:70px;${cap('#7C7C78')}`, SERIES))
    return {
      0: () => film('studio-marine', '50% 16%', 1, 'Portrait'),
      1: () => note(Q1, 2),
      2: () => box(1080, RH, K, ph(d, 'balcon-telephone', 'inset:0', '50% 20%') + noise(0.14) + grad('rgba(0,0,0,0) 50%', 'rgba(0,0,0,.85)') + t(`left:80px;top:300px;${cap('#fff')}`, '● REC &nbsp; Reel') + t(`left:80px;right:80px;top:1260px;${fr(110, '#fff')}`, `${REEL[0]}<br><span style="color:#bdbab3">${REEL[1]}</span>`)),
      3: () => film('bibliotheque-ordinateur', '40% 35%', 4, 'Au bureau'),
      4: () => box(1080, H, PA, noise(0.08, 'multiply') + ph(d, 'bibliotheque-sourire', 'left:90px;top:520px;width:600px;height:780px', '50% 25%') + A('left:90px;top:520px;width:600px;height:780px;box-shadow:0 0 0 24px #fff,0 30px 50px rgba(0,0,0,.25);transform:rotate(-2deg)') + t(`left:90px;top:110px;${cap('#7C7C78')}`, CAR[0]) + t(`left:90px;right:90px;top:180px;${fr(80)}`, CAR[1]) + t(`right:90px;bottom:100px;${cap()}`, '1 / 5 →')),
      5: () => film('fenetre-ronde-ordinateur', '50% 40%', 6, 'Coulisses'),
      6: () => box(1080, H, K, noise(0.1) + t(`left:90px;top:110px;${cap('#9a978f')}`, `Note 07 — ${Q2[0]}`) + t(`left:90px;right:110px;top:360px;${fr(96, PA)}`, `${Q2[1]}<br><span style="color:#9a978f">${Q2[2]}</span>`) + t(`left:90px;bottom:70px;${cap(PA)}`, 'Tiziana Caci')),
      7: () => film('dejeuner-affaires', '50% 30%', 8, 'Entre deux rendez-vous'),
      8: () => box(1080, H, PA, noise(0.08, 'multiply') + t(`left:90px;top:110px;${cap('#7C7C78')}`, ACT[0]) + t(`left:90px;right:90px;top:200px;${fr(130)}`, ACT[1]) + A('left:90px;top:560px;width:900px;height:1px;background:#141414') + t(`left:90px;right:180px;top:610px;font:400 34px/1.6 Inter;color:${K}`, ACT[2]) + t(`left:90px;bottom:70px;${cap('#7C7C78')}`, ACT[3])),
      9: () => film('voyage-valise-fenetre', '50% 40%', 10, 'En déplacement'),
      10: () => box(1080, H, PA, noise(0.08, 'multiply') + ph(d, 'table-reflexion', 'left:90px;top:90px;width:900px;height:640px', '50% 25%') + t(`left:90px;top:790px;${cap('#7C7C78')}`, `Note 11 — ${Q3[0]}`) + t(`left:90px;right:90px;top:850px;${fr(62)}`, `${Q3[1]} <span style="color:#7C7C78">${Q3[2]}</span>`)),
      11: () => box(1080, H, K, ph(d, 'studio-marine-reflexion', 'inset:0', '50% 18%') + noise(0.14) + grad('rgba(0,0,0,0) 55%', 'rgba(0,0,0,.8)') + t(`left:80px;right:80px;bottom:110px;${fr(104, '#fff')}`, 'The reality<br><span style="color:#bdbab3">behind business</span>')),
      hl: ['01', '02', '03'], hlStyle: (s) => `font:300 ${s}px Fraunces;color:#141414`,
    }
  }

  /* J — Greige signature */
  B.J = (d) => {
    const G = '#D8D5CF', TP = '#8E877D', CH = '#3A3733', WH = '#FAF9F7'
    const fr = (s, c = CH) => `font:300 ${s}px/1.1 Fraunces;letter-spacing:-.01em;color:${c}`
    const mn = (s, c = CH) => `font:500 ${s}px/1.35 Manrope;letter-spacing:.12em;text-transform:uppercase;color:${c}`
    const pill = (s, c = CH) => `<span style="display:inline-block;border:2px solid ${c};border-radius:40px;padding:12px 26px;${mn(18, c)}">${s}</span>`
    const sig = (c = CH) => t(`left:90px;bottom:80px;${mn(20, c)}`, 'Tiziana Caci')
    const photo = (k, pos, cap, lab) => box(1080, H, G, ph(d, k, 'left:60px;top:60px;width:960px;height:1120px;border-radius:44px', pos) + A('left:110px;top:110px', pill(lab, WH)) + t(`left:90px;top:1220px;${fr(64)}`, cap) + t(`right:90px;top:1240px;${mn(18, TP)}`, 'TC'))
    const quote = (q, dark) => box(1080, H, dark ? CH : G, A('left:90px;top:100px', pill(q[0], dark ? G : CH)) + t(`left:90px;right:90px;top:380px;${fr(96, dark ? WH : CH)}`, q[1]) + t(`left:90px;right:90px;top:800px;${fr(96, dark ? '#B9B2A7' : TP)}`, q[2]) + sig(dark ? WH : CH))
    return {
      0: () => box(1080, H, G, ph(d, 'studio-marine', 'left:60px;top:60px;width:960px;height:1320px;border-radius:44px', '50% 16%') + t(`left:110px;bottom:120px;${fr(84, WH)}`, 'Tiziana Caci')),
      1: () => quote(Q1, false),
      2: () => box(1080, RH, CH, ph(d, 'balcon-telephone', 'inset:0', '50% 20%') + grad('rgba(58,55,51,0) 45%', 'rgba(58,55,51,.9)') + A('left:90px;top:300px', pill('Reel', WH)) + t(`left:90px;right:90px;top:1260px;${fr(110, WH)}`, REEL[0]) + t(`left:90px;right:90px;top:1400px;${fr(70, '#D8D5CF')}`, REEL[1])),
      3: () => photo('bibliotheque-ordinateur', '40% 35%', 'Au bureau.', 'Coulisses'),
      4: () => box(1080, H, WH, ph(d, 'bibliotheque-sourire', 'left:540px;top:60px;width:480px;height:1320px;border-radius:44px', '50% 25%') + A('left:90px;top:100px', pill(CAR[0])) + t(`left:90px;top:300px;width:420px;${fr(150)}`, '5') + t(`left:90px;top:480px;width:420px;${fr(64)}`, 'questions avant de choisir sa banque à l’étranger') + sig()),
      5: () => photo('fenetre-ronde-ordinateur', '50% 40%', 'Coulisses du cabinet.', 'Coulisses'),
      6: () => quote(Q2, true),
      7: () => photo('dejeuner-affaires', '50% 30%', 'Entre deux rendez-vous.', 'Spontané'),
      8: () => box(1080, H, WH, A('left:90px;top:100px', pill('Actualité')) + t(`left:90px;top:220px;${mn(22, TP)}`, '1er septembre 2026') + t(`left:90px;right:90px;top:290px;${fr(120)}`, ACT[1]) + A(`left:90px;right:90px;top:640px;height:560px;border-radius:44px;background:${G}`) + t(`left:150px;right:150px;top:720px;font:400 38px/1.55 Manrope;color:${CH}`, ACT[2]) + t(`left:90px;bottom:80px;${mn(18, TP)}`, ACT[3])),
      9: () => photo('voyage-valise-fenetre', '50% 40%', 'En déplacement.', 'International'),
      10: () => box(1080, H, G, ph(d, 'table-reflexion', 'left:60px;top:60px;width:960px;height:700px;border-radius:44px', '50% 25%') + t(`left:90px;right:90px;top:830px;${fr(64)}`, `${Q3[1]} <span style="color:${TP}">${Q3[2]}</span>`) + sig()),
      11: () => box(1080, H, G, ph(d, 'studio-marine-reflexion', 'left:60px;top:60px;width:960px;height:1320px;border-radius:44px', '50% 18%') + A('left:60px;top:60px;width:960px;height:1320px;border-radius:44px;background:linear-gradient(180deg,rgba(58,55,51,0) 55%,rgba(58,55,51,.8))') + t(`left:120px;right:120px;bottom:140px;${fr(100, WH)}`, 'The reality behind business')),
      hl: ['TC', 'Cabinet', 'Notes'], hlStyle: (s) => `font:300 ${s * 0.8}px Fraunces;color:#3A3733`,
    }
  }

  window.DA_POST = (d, i) => B[d.id](d)[i]()
  window.DA_AVATAR = (d) => box(800, 800, d.bg, E.photo(d, 'studio-marine', 'left:-60px;top:-30px;width:920px;height:1230px', '50% 12%'))
  window.DA_HL = (d, k) => { const b = B[d.id](d); const lab = b.hl[k]; return box(300, 300, k === 0 ? d.bg : b.hlBg || d.pal[3][1], k === 0 ? E.photo(d, 'bibliotheque-sourire', 'inset:0', '50% 25%') : A('inset:0;display:flex;align-items:center;justify-content:center;text-align:center', `<div style="${b.hlStyle(lab.length > 3 ? 56 : 120)}">${lab}</div>`)) }
  window.DA_HLNAMES = ['À propos', 'Le cabinet', 'Réflexions']
})()
