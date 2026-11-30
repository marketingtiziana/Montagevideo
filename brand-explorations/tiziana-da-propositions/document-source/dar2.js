/* 6 DA dans l’axe S1 (mosaïque) et S5 (bandes) : lignes de 3 posts composées comme une seule image,
   Tiziana détourée qui traverse les cases. Palettes et typographies variées, ancrées dans l’univers du personnage :
   The Whole Picture, le dossier annoté, le Point de Contrôle, la question « Qu’est-ce que cela change pour le reste ? ». */
;(function () {
  const E = window.ENG, L = window.LIB, { A, T } = E
  const t = (c, h) => T(c, h)
  const nz = (a = 0.04, bl = 'multiply') => L.noise({ alpha: a, blend: bl, rgb: [0.5, 0.5, 0.5] })
  const ACT = 'Réception obligatoire pour toutes les entreprises au 1<sup>er</sup> septembre 2026 ; émission pour les PME au 1<sup>er</sup> septembre 2027. Source : impots.gouv.fr'
  const tile = (bg, inner) => `<div style="position:relative;width:1080px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>`
  const span = (bg, inner) => ({ span: `<div style="position:relative;width:3240px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>` })
  const mono = { f: 'grayscale(1) contrast(1.1) brightness(1.04)' }
  const warm = { f: 'grayscale(1) sepia(.25) contrast(1.06) brightness(1.04)' }
  const nat = { f: 'saturate(.8) contrast(1.05) brightness(1.02)' }
  const sh = 'drop-shadow(0 40px 60px rgba(0,0,0,.45))'
  const PALS = {
    V1: [['Bleu nuit', '#0D082E'], ['Lin', '#E7E4DD'], ['Sable', '#D4B98C'], ['Blanc', '#FEFEFE']],
    V2: [['Bureau nuit', '#0D082E'], ['Papier', '#F6F3EC'], ['Onglet lin', '#E7E4DD'], ['Annotation cuivre', '#C8875A']],
    V3: [['Pétrole', '#0F3A40'], ['Cuivre', '#E0915F'], ['Ivoire', '#F4EEE4'], ['Encre', '#06191C']],
    V4: [['Bordeaux', '#561D2A'], ['Crème', '#F3E6D8'], ['Noir chaud', '#1A0F0F'], ['Or pâle', '#D9B98A']],
    V5: [['Lin', '#E7E4DD'], ['Blanc', '#FEFEFE'], ['Bleu nuit', '#0D082E'], ['Gris perle', '#F1F1F3']],
    V6: [['Nuit', '#0D082E'], ['Sable', '#D4B98C'], ['Lin', '#E7E4DD'], ['Nuit profonde', '#07051C']],
  }
  const D = (window.DAR = [
    { id: 'V1', slug: 'grand-format', name: 'Le grand format', logic: 'La mosaïque S1 en version éditoriale : une ligne sur deux est un panorama ; les mots géants alternent lettres pleines et lettres au trait. Tiziana coupe les mots.', typo: 'Bodoni Moda 700 / italique · lettres au trait (contour) · Inter', grade: mono },
    { id: 'V2', slug: 'dossier-panoramique', name: 'Le dossier panoramique', logic: 'La grille est un bureau vu de dessus : des feuilles de dossier traversent les cases, annotées en cuivre ; Tiziana est posée sur le dossier comme une pièce maîtresse.', typo: 'Instrument Serif · IBM Plex Mono (références de dossier) · Allura (annotations)', grade: warm },
    { id: 'V3', slug: 'point-de-controle', name: 'Le point de contrôle', logic: 'Chaque ligne est une étape de sa méthode : 01 Voir, 02 Vérifier, 03 Comprendre, 04 Décider. Un chiffre géant traverse la ligne, une ligne de contrôle relie les cases.', typo: 'Unbounded 300 (très large et fin) · Playfair Display italique · Space Grotesk', grade: warm },
    { id: 'V4', slug: 'bandes-bordeaux', name: 'Les bandes bordeaux', logic: 'La logique S5 dans une autre charte : bandes bordeaux, crème et noir chaud ; détourages en couleur naturelle qui traversent chaque ligne.', typo: 'Syne 800 · Cormorant Garamond italique', grade: nat },
    { id: 'V5', slug: 'mosaique-lin', name: 'La mosaïque lin', logic: 'La mosaïque en version claire : fonds lin et blanc, mots géants bleu nuit, une seule bande bleue au milieu du fil comme point d’ancrage.', typo: 'Anton · Fraunces italique · Inter', grade: mono },
    { id: 'V6', slug: 'la-question', name: 'La question', logic: 'Le fil entier écrit sa question signature, une ligne par fragment : « QU’EST-CE QUE / CELA CHANGE / POUR LE / RESTE ? ». Chaque ligne mêle un fragment et Tiziana.', typo: 'Anton · Bodoni Moda italique · IBM Plex Mono', grade: mono },
  ])
  D.forEach((d) => { d.bio = ['Fondatrice & directrice de @fynovates', 'The reality behind business.']; d.ring = PALS[d.id][0][1]; d.bg = PALS[d.id][0][1]; d.pal = PALS[d.id] })
  const ph = (d, k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const cut = (d, k, css, s = sh) => E.cut(d, k, css, s)
  const R = {}

  /* V1 — Le grand format */
  R.V1 = (d) => {
    const N = '#0D082E', B = '#E7E4DD', S = '#D4B98C', W = '#FEFEFE'
    const bo = (s, c, st = 'normal', w = 700) => `font:${st} ${w} ${s}px/.88 'Bodoni Moda';color:${c};letter-spacing:-.02em`
    const out = (s, c) => `font:700 ${s}px/.88 'Bodoni Moda';color:transparent;-webkit-text-stroke:3px ${c};letter-spacing:-.02em`
    const lab = (x, c, css) => t(`${css};font:600 22px Inter;letter-spacing:.3em;color:${c}`, x)
    return [
      span(N, t(`left:60px;top:120px;white-space:nowrap;${bo(560, B)}`, 'Tiziana') + cut(d, 'studio-marine', 'left:1500px;top:250px;width:1000px') + t(`left:2380px;top:760px;white-space:nowrap;${out(330, S)}`, 'Caci') + lab('FONDATRICE & DIRECTRICE · FYNOVATES', B, 'left:70px;bottom:110px') + lab('THE WHOLE PICTURE', S, 'right:80px;bottom:110px')),
      [tile(B, nz() + t(`left:80px;top:110px;font:600 20px Inter;letter-spacing:.3em;color:#8a7a5a`, 'RÉFLEXION') + t(`left:80px;right:80px;top:330px;${bo(130, N)}`, 'Je préfère comprendre <i style="font-weight:400">le problème</i>') + t(`left:80px;right:80px;top:960px;${bo(64, '#8a7a5a', 'italic', 400)}`, 'avant de chercher la solution.')), tile(N, ph(d, 'bibliotheque-ordinateur', 'inset:0', '40% 35%') + t(`left:70px;bottom:70px;${bo(60, W, 'italic', 400)}`, 'Au bureau.')), tile(N, t(`left:80px;top:110px;font:600 20px Inter;letter-spacing:.3em;color:${S}`, 'POINT DE VUE') + t(`left:80px;right:80px;top:330px;${bo(130, W)}`, 'Une structure doit servir un projet,') + t(`left:80px;right:80px;top:1010px;${bo(90, S, 'italic', 400)}`, 'pas l’inverse.'))],
      span(W, t(`left:40px;top:90px;white-space:nowrap;${out(620, N)}`, 'Whole') + cut(d, 'studio-marine-reflexion', 'left:1180px;top:300px;width:920px') + t(`left:1640px;top:820px;white-space:nowrap;${bo(480, N)}`, 'Picture') + lab('— QU’EST-CE QUE CELA CHANGE POUR LE RESTE ?', N, 'left:70px;bottom:100px')),
      [tile(S, t(`left:80px;top:110px;font:600 20px Inter;letter-spacing:.3em;color:${N}`, 'ACTUALITÉ') + t(`left:80px;right:80px;top:300px;${bo(150, N)}`, 'Factures <i style="font-weight:400">électroniques</i>') + t(`left:80px;right:110px;top:820px;font:500 34px/1.5 Inter;color:${N}`, ACT)), tile(N, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + t(`left:70px;bottom:70px;${bo(60, W, 'italic', 400)}`, 'En déplacement.')), tile(N, t(`left:80px;right:80px;top:330px;${bo(108, W)}`, 'Ce qui est adapté à un entrepreneur') + t(`left:80px;right:80px;top:960px;${bo(70, S, 'italic', 400)}`, 'ne l’est pas nécessairement à un autre.'))],
    ]
  }

  /* V2 — Le dossier panoramique */
  R.V2 = (d) => {
    const N = '#0D082E', P = '#F6F3EC', B = '#E7E4DD', C = '#C8875A'
    const se = (s, c = N) => `font:400 ${s}px/1.05 'Instrument Serif';color:${c}`
    const mo = (s, c = N) => `font:400 ${s}px/1.4 'IBM Plex Mono';color:${c}`
    const al = (s, c = C) => `font:400 ${s}px/1 Allura;color:${c}`
    const desk = A('inset:0;background:radial-gradient(70% 90% at 50% 40%,#221D52,#0D082E 60%,#07051C)') + nz(0.05, 'soft-light')
    const sheet = (css, inner, rot) => A(`${css};background:${P};box-shadow:0 50px 70px -30px rgba(0,0,0,.7);transform:rotate(${rot}deg)`, nz(0.03) + inner)
    const tab = (x, l = 80) => `<div style="position:absolute;left:${l}px;top:-56px;background:${B};padding:14px 34px 12px;border-radius:14px 14px 0 0;${mo(22)}">${x}</div>`
    const circ = (x) => `<span style="border:4px solid ${C};border-radius:50%;padding:0 18px;margin:0 -8px">${x}</span>`
    const und = (x) => `<span style="border-bottom:7px solid ${C}">${x}</span>`
    return [
      span(N, desk + sheet('left:140px;top:200px;width:2000px;height:1060px', tab('DOSSIER TC-001 · PRÉSENTATION') + t(`left:90px;top:120px;${se(260)}`, 'Tiziana Caci') + t(`left:96px;top:450px;${mo(30, '#6b6890')}`, 'FONCTION : FONDATRICE & DIRECTRICE<br>CABINET : FYNOVATES<br>MÉTHODE : THE WHOLE PICTURE') + t(`left:90px;top:760px;${al(120)}`, 'vu, vérifié.'), -1.2) + cut(d, 'studio-marine', 'left:2050px;top:170px;width:1040px') + t(`left:2300px;bottom:70px;${mo(22, B)}`, 'PIÈCE 01 / 12')),
      span(N, desk + sheet('left:120px;top:190px;width:3000px;height:1080px', tab('NOTE 02 · RÉFLEXION') + t(`left:100px;right:900px;top:180px;${se(190)}`, `Je préfère ${circ('comprendre')} le problème ${und('avant')} de chercher la solution.`) + t(`right:120px;top:300px;width:620px;${al(110)}`, 'l’ordre compte.'), 0.6) + cut(d, 'studio-vert-reflexion', 'left:2280px;top:430px;width:800px')),
      [tile(N, desk + sheet('left:70px;top:150px;width:940px;height:1140px', tab('PJ 03') + ph(d, 'bibliotheque-ordinateur', 'left:40px;top:40px;right:40px;height:900px', '40% 35%') + t(`left:44px;bottom:50px;${se(60)}`, 'Au bureau.'), -2)), tile(N, desk + sheet('left:70px;top:150px;width:940px;height:1140px', tab('NOTE 04 · POINT DE VUE') + t(`left:60px;right:60px;top:110px;${se(104)}`, `Une structure doit servir ${und('un projet')}, ${circ('pas l’inverse.')}`), 1.5)), tile(N, desk + sheet('left:70px;top:150px;width:940px;height:1140px', tab('ACTUALITÉ') + t(`left:60px;right:60px;top:100px;${se(110)}`, `Factures ${und('électroniques')}`) + t(`left:60px;right:60px;top:420px;font:500 32px/1.55 Inter;color:${N}`, ACT) + t(`left:60px;bottom:80px;${al(80)}`, '2026 → 2027'), -1))],
      span(N, desk + ph(d, 'studio-marine-reflexion', 'left:1080px;top:0;width:1080px;height:1440px', '50% 18%') + sheet('left:120px;top:280px;width:900px;height:900px', tab('RÉFLEXION') + t(`left:60px;right:60px;top:90px;${se(92)}`, `Ce qui est ${circ('adapté')} à un entrepreneur ne l’est pas ${und('nécessairement')} à un autre.`), -2) + sheet('left:2240px;top:280px;width:880px;height:900px', tab('CONCLUSION') + t(`left:60px;right:60px;top:110px;${se(120)}`, 'Qu’est-ce que cela change pour le reste ?') + t(`left:60px;bottom:80px;${al(110)}`, 'Tiziana'), 1.8)),
    ]
  }

  /* V3 — Le point de contrôle */
  R.V3 = (d) => {
    const P = '#0F3A40', C = '#E0915F', I = '#F4EEE4', K = '#06191C'
    const ub = (s, c, w = 300) => `font:${w} ${s}px/.9 Unbounded;color:${c};letter-spacing:-.04em`
    const pf = (s, c) => `font:italic 400 ${s}px/1.1 'Playfair Display';color:${c}`
    const gr = (s, c) => `font:500 ${s}px/1.35 'Space Grotesk';color:${c}`
    const line = (c, y = 1180) => A(`left:120px;right:120px;top:${y}px;height:4px;background:${c}`) + [0, 1, 2].map((j) => A(`left:${540 + j * 1080 - 22}px;top:${y - 20}px;width:44px;height:44px;border-radius:50%;background:${c}`)).join('')
    const step = (bg, fg, ac, n, word, cutK, cutCss, right, cap) => span(bg, nz(0.03) + t(`left:40px;top:40px;white-space:nowrap;${ub(1100, ac === C ? 'rgba(224,145,95,.22)' : 'rgba(244,238,228,.12)')}`, n) + t(`left:110px;top:160px;${gr(26, ac)}`, `POINT DE CONTRÔLE · ${n} / 04`) + t(`left:110px;top:240px;${pf(200, fg)}`, word) + cut(d, cutK, cutCss) + t(`left:2240px;top:300px;width:880px;${ub(84, fg, 300)}`, right) + t(`left:2240px;top:900px;width:860px;${gr(32, fg)}`, cap) + line(ac))
    return [
      step(P, I, C, '01', 'Voir.', 'studio-marine', 'left:1180px;top:200px;width:900px', 'Tiziana Caci', 'Fondatrice & directrice de Fynovates. Avant toute décision : regarder l’ensemble.'),
      step(I, P, C, '02', 'Vérifier.', 'studio-vert-reflexion', 'left:1200px;top:260px;width:860px', 'Je préfère comprendre le problème', 'avant de chercher la solution.'),
      step(K, I, C, '03', 'Comprendre.', 'restaurant-bras-croises', 'left:1240px;top:250px;width:820px', 'Factures électroniques', ACT),
      step(C, K, K, '04', 'Décider.', 'studio-vert-bras-croises', 'left:1200px;top:230px;width:880px', 'Une structure doit servir un projet, pas l’inverse.', 'Qu’est-ce que cela change pour le reste ?'),
    ]
  }

  /* V4 — Les bandes bordeaux */
  R.V4 = (d) => {
    const R0 = '#561D2A', CR = '#F3E6D8', K = '#1A0F0F', O = '#D9B98A'
    const sy = (s, c) => `font:800 ${s}px/.9 Syne;color:${c};letter-spacing:-.03em`
    const cg = (s, c) => `font:italic 500 ${s}px/1.1 'Cormorant Garamond';color:${c}`
    const lab = (x, c, css) => t(`${css};font:600 22px Inter;letter-spacing:.3em;color:${c}`, x)
    const band = (bg, fg, ac, big, k, css, it, l, s = 200) => span(bg, nz(0.035) + t(`left:90px;top:170px;width:1180px;${sy(s, fg)}`, big) + cut(d, k, css) + t(`left:2240px;top:330px;width:900px;${cg(120, ac)}`, it) + lab(l, fg, 'left:2240px;bottom:120px'))
    return [
      band(R0, CR, O, 'TIZIANA CACI', 'studio-marine', 'left:1250px;top:150px;width:980px', 'la dirigeante qui regarde l’ensemble', 'FONDATRICE & DIRECTRICE · FYNOVATES'),
      band(CR, R0, R0, 'JE PRÉFÈRE COMPRENDRE LE PROBLÈME', 'bibliotheque-sourire', 'left:1260px;top:300px;width:900px', 'avant de chercher la solution.', 'RÉFLEXION', 128),
      [tile(K, ph(d, 'dejeuner-affaires', 'inset:0', '50% 30%') + t(`left:70px;bottom:80px;${cg(70, CR)}`, 'Entre deux rendez-vous.')), tile(K, ph(d, 'bibliotheque-ordinateur', 'inset:0', '40% 35%') + t(`left:70px;bottom:80px;${cg(70, CR)}`, 'Au bureau.')), tile(K, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + t(`left:70px;bottom:80px;${cg(70, CR)}`, 'En déplacement.'))],
      band(R0, CR, O, 'UNE STRUCTURE DOIT SERVIR UN PROJET,', 'studio-vert-bras-croises', 'left:1220px;top:240px;width:940px', 'pas l’inverse.', 'POINT DE VUE · TIZIANA CACI', 128),
    ]
  }

  /* V5 — La mosaïque lin */
  R.V5 = (d) => {
    const L0 = '#E7E4DD', W = '#FEFEFE', N = '#0D082E', G = '#F1F1F3'
    const an = (s, c) => `font:400 ${s}px/.9 Anton;color:${c}`
    const ano = (s, c) => `font:400 ${s}px/.9 Anton;color:transparent;-webkit-text-stroke:4px ${c}`
    const fr = (s, c) => `font:italic 300 ${s}px/1.1 Fraunces;color:${c}`
    const lab = (x, c, css) => t(`${css};font:600 22px Inter;letter-spacing:.3em;color:${c}`, x)
    return [
      span(L0, nz(0.035) + t(`left:-20px;right:-20px;top:120px;text-align:center;white-space:nowrap;${an(760, N)}`, 'THE WHOLE') + cut(d, 'studio-marine', 'left:1170px;top:330px;width:900px') + lab('TIZIANA CACI · FONDATRICE & DIRECTRICE DE FYNOVATES', N, 'left:80px;bottom:100px')),
      [tile(W, t(`left:80px;right:80px;top:300px;${an(150, N)}`, 'JE PRÉFÈRE COMPRENDRE LE PROBLÈME') + t(`left:80px;right:80px;top:950px;${fr(70, '#6b6890')}`, 'avant de chercher la solution.')), tile(N, ph(d, 'bibliotheque-ordinateur', 'inset:0', '40% 35%') + t(`left:70px;bottom:70px;${fr(60, W)}`, 'Au bureau.')), tile(G, t(`left:80px;right:80px;top:300px;${an(150, N)}`, 'UNE STRUCTURE DOIT SERVIR UN PROJET,') + t(`left:80px;right:80px;top:950px;${fr(80, '#6b6890')}`, 'pas l’inverse.'))],
      span(N, t(`left:-20px;right:-20px;top:110px;text-align:center;white-space:nowrap;${ano(760, L0)}`, 'PICTURE') + cut(d, 'studio-marine-reflexion', 'left:1180px;top:300px;width:880px') + lab('— QU’EST-CE QUE CELA CHANGE POUR LE RESTE ?', L0, 'left:80px;bottom:100px')),
      [tile(L0, nz(0.035) + t(`left:80px;top:110px;font:600 20px Inter;letter-spacing:.3em;color:#6b6890`, 'ACTUALITÉ') + t(`left:80px;right:80px;top:240px;${an(150, N)}`, 'FACTURES ÉLECTRONIQUES') + t(`left:80px;right:110px;top:900px;font:500 32px/1.5 Inter;color:${N}`, ACT)), tile(N, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + t(`left:70px;bottom:70px;${fr(60, W)}`, 'En déplacement.')), tile(W, t(`left:80px;right:80px;top:300px;${an(126, N)}`, 'CE QUI EST ADAPTÉ À UN ENTREPRENEUR') + t(`left:80px;right:80px;top:950px;${fr(66, '#6b6890')}`, 'ne l’est pas nécessairement à un autre.'))],
    ]
  }

  /* V6 — La question */
  R.V6 = (d) => {
    const N = '#0D082E', S = '#D4B98C', L0 = '#E7E4DD', NI = '#07051C'
    const an = (s, c) => `font:400 ${s}px/.88 Anton;color:${c}`
    const bo = (s, c) => `font:italic 400 ${s}px/1.1 'Bodoni Moda';color:${c}`
    const mo = (s, c) => `font:400 ${s}px/1.4 'IBM Plex Mono';color:${c}`
    const row = (bg, fg, word, k, css, side, sideTxt, n, alignRight) => span(bg, nz(0.03, 'soft-light') + t(`${alignRight ? 'right:80px;text-align:right' : 'left:80px'};top:200px;white-space:nowrap;${an(560, fg)}`, word) + cut(d, k, css) + t(`${side};top:1000px;width:900px;${bo(64, bg === S ? N : S)}`, sideTxt) + t(`${alignRight ? 'left:80px' : 'right:80px'};bottom:80px;${mo(24, fg)}`, `${n} / 04 — LA QUESTION SIGNATURE`))
    return [
      row(N, L0, 'QU’EST-CE QUE', 'studio-marine', 'left:2300px;top:300px;width:900px', 'left:2330px', '', '01', false),
      row(L0, N, 'CELA CHANGE', 'studio-vert-reflexion', 'left:80px;top:380px;width:780px', 'left:110px', '« Je préfère comprendre le problème avant de chercher la solution. »', '02', true),
      row(S, N, 'POUR LE', 'studio-vert-bras-croises', 'left:2100px;top:250px;width:980px', 'left:110px', '', '03', false),
      row(NI, L0, 'RESTE ?', 'studio-marine-reflexion', 'left:120px;top:300px;width:900px', 'left:1100px', '« Une structure doit servir un projet, pas l’inverse. »', '04', true),
    ]
  }

  window.DAR_POSTS = (d) => {
    const out = []
    for (const row of R[d.id](d)) {
      if (row.span) for (let j = 0; j < 3; j++) out.push(`<div style="position:relative;width:1080px;height:1440px;overflow:hidden"><div style="position:absolute;left:${-1080 * j}px;top:0;width:3240px;height:1440px">${row.span}</div></div>`)
      else out.push(...row)
    }
    return out
  }
  window.DAR_AVATAR = (d) => `<div style="position:relative;width:800px;height:800px;overflow:hidden;background:${d.bg}">${E.photo(d, 'studio-marine', 'left:-60px;top:-30px;width:920px;height:1230px', '50% 12%')}</div>`
})()
