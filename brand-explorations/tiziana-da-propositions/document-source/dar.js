/* 6 DA « prise de risque » — palette Fynovates (bleu nuit #0D082E, beige #E7E4DD, blanc, sable #D4B98C).
   Le risque porte sur la LOGIQUE DU FEED (la grille entière compose l’image) et sur la TYPOGRAPHIE.
   Chaque DA est décrite ligne par ligne : une ligne = 3 posts ; une ligne « span » est une seule composition de 3240 × 1440 découpée en 3. */
;(function () {
  const E = window.ENG, L = window.LIB, { A, T } = E
  const N = '#0D082E', NI = '#07051C', NM = '#221D52', B = '#E7E4DD', BS = '#D4B98C', W = '#FEFEFE', G = '#F1F1F3', MU = '#8E8CA8'
  const t = (c, h) => T(c, h)
  const nz = (a = 0.04, bl = 'multiply') => L.noise({ alpha: a, blend: bl, rgb: [0.5, 0.5, 0.5] })
  const ACT = 'Réception obligatoire pour toutes les entreprises au 1<sup>er</sup> septembre 2026 ; émission pour les PME au 1<sup>er</sup> septembre 2027.'
  const tile = (bg, inner) => `<div style="position:relative;width:1080px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>`
  const span = (bg, inner) => ({ span: `<div style="position:relative;width:3240px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>` })
  const mono = { f: 'grayscale(1) contrast(1.1) brightness(1.04)' }
  const tint = { f: 'grayscale(1) contrast(1.15) brightness(1.1)', overlay: `background:${N};mix-blend-mode:color;opacity:.55` }
  const sh = 'drop-shadow(0 40px 50px rgba(7,5,28,.5))'

  const D = (window.DAR = [
    { id: 'S1', slug: 'mosaique', name: 'La mosaïque', logic: 'La grille entière est une affiche : une ligne sur deux est une seule image de trois posts. Au milieu du fil, on lit « THE WHOLE PICTURE » en lettres de 900 px.', typo: 'Anton (ultra-condensé, géant) · Bodoni Moda italique', risk: 'Chaque nouveau post décale la mosaïque : il faut publier les lignes par 3, d’un coup.', grade: mono },
    { id: 'S2', slug: 'terminal', name: 'Le terminal', logic: 'Le feed devient un écran d’analyse : en-têtes de dossier, curseurs, marqueurs de visée, et une diagonale de photos qui traverse toute la grille.', typo: 'IBM Plex Mono · Unbounded 800', risk: 'Esthétique technique : à garder humaine par les portraits.', grade: tint },
    { id: 'S3', slug: 'colonnes', name: 'Les trois colonnes', logic: 'Chaque colonne a un rôle fixe : à gauche toujours Tiziana, au centre la méthode en un mot géant (VOIR · VÉRIFIER · COMPRENDRE · DÉCIDER), à droite toujours le texte.', typo: 'Bodoni Moda (contraste extrême) · Space Grotesk', risk: 'Discipline totale : un post mal placé casse les colonnes.', grade: mono },
    { id: 'S4', slug: 'debordement', name: 'Le débordement', logic: 'Les phrases sont trop grandes pour un seul post : elles débordent sur les trois cases d’une ligne. Une ligne de texte, une ligne de photos, en alternance.', typo: 'Bodoni Moda 700 et italique (taille 400 px)', risk: 'Lisible seulement en grille : chaque post seul est un fragment.', grade: mono },
    { id: 'S5', slug: 'bandes', name: 'Les bandes', logic: 'Chaque ligne de la grille est une bande de couleur pleine (bleu, beige, blanc, bleu) et Tiziana détourée traverse les trois cases de sa ligne.', typo: 'Anton · Playfair Display italique', risk: 'Très visible, très graphique : demande des détourages propres.', grade: mono },
    { id: 'S6', slug: 'catalogue', name: 'Le catalogue', logic: 'Le fil est indexé comme un catalogue d’exposition : un numéro géant par post, des pastilles, des flèches, des formes pleines. Un studio de design au service d’un cabinet.', typo: 'Unbounded 800 (très large) · Syne 800 · Space Grotesk', risk: 'Le plus audacieux : peut sembler « agence » plus que « dirigeante ».', grade: mono },
  ])
  D.forEach((d) => { d.bio = ['Fondatrice & directrice de @fynovates', 'The reality behind business.']; d.ring = N; d.bg = N })
  const ph = (d, k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const cut = (d, k, css, s = sh) => E.cut(d, k, css, s)
  const R = {}

  /* S1 — La mosaïque */
  R.S1 = (d) => {
    const an = (s, c = W) => `font:400 ${s}px/.92 Anton;color:${c};letter-spacing:-.01em`
    const bo = (s, c = W) => `font:italic 400 ${s}px/1.1 'Bodoni Moda';color:${c}`
    const q = (x, y, bg, c) => tile(bg, t(`left:80px;right:80px;top:300px;${an(150, c)}`, x) + t(`left:80px;right:80px;top:900px;${bo(70, c === W ? BS : N)}`, y) + t(`left:80px;bottom:70px;font:600 18px Inter;letter-spacing:.24em;color:${c === W ? B : MU}`, 'TIZIANA CACI'))
    return [
      span(N, A('inset:0;background:radial-gradient(60% 90% at 50% 40%,#221D52,#0D082E 70%)') + t(`left:-40px;right:-40px;top:200px;text-align:center;white-space:nowrap;${an(700, 'rgba(231,228,221,.95)')}`, 'THE WHOLE') + cut(d, 'studio-marine', 'left:1180px;top:330px;width:900px') + t(`left:120px;bottom:90px;${bo(64, BS)}`, 'par Tiziana Caci') + t(`right:120px;bottom:100px;font:600 20px Inter;letter-spacing:.3em;color:${B}`, 'FONDATRICE & DIRECTRICE · FYNOVATES')),
      [q('JE PRÉFÈRE COMPRENDRE LE PROBLÈME', 'avant de chercher la solution.', B, N), tile(N, ph(d, 'bibliotheque-ordinateur', 'inset:0', '40% 35%') + t(`left:70px;bottom:70px;${bo(66)}`, 'Au bureau.')), q('UNE STRUCTURE DOIT SERVIR UN PROJET,', 'pas l’inverse.', N, W)],
      span(N, ph(d, 'studio-marine-reflexion', 'inset:0', '50% 20%') + A('inset:0;background:linear-gradient(90deg,rgba(13,8,46,.92) 0%,rgba(13,8,46,.2) 45%,rgba(13,8,46,.2) 55%,rgba(13,8,46,.92) 100%)') + t(`left:-30px;right:-30px;bottom:-70px;text-align:center;${an(820, 'rgba(254,254,254,.92)')}`, 'PICTURE')),
      [tile(W, t(`left:80px;top:120px;font:600 18px Inter;letter-spacing:.24em;color:${MU}`, 'ACTUALITÉ · 1<sup>ER</sup> SEPT. 2026') + t(`left:80px;right:80px;top:220px;${an(210, N)}`, 'FACTURES ÉLECTRO&shy;NIQUES') + t(`left:80px;right:120px;top:880px;font:500 34px/1.5 Inter;color:${N}`, ACT) + t(`left:80px;bottom:70px;font:600 16px Inter;letter-spacing:.2em;color:${MU}`, 'SOURCE : IMPOTS.GOUV.FR')), tile(N, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + t(`left:70px;bottom:70px;${bo(66)}`, 'En déplacement.')), q('CE QUI EST ADAPTÉ À UN ENTREPRENEUR', 'ne l’est pas nécessairement à un autre.', BS, N)],
    ]
  }

  /* S2 — Le terminal */
  R.S2 = (d) => {
    const mo = (s, c = BS, w = 400) => `font:${w} ${s}px/1.45 'IBM Plex Mono';color:${c}`
    const ub = (s, c = W) => `font:800 ${s}px/1 Unbounded;color:${c};letter-spacing:-.02em`
    const scan = A('inset:0;background:repeating-linear-gradient(0deg,rgba(7,5,28,.18) 0 2px,rgba(7,5,28,0) 2px 6px);pointer-events:none')
    const hdr = (n, x) => t(`left:60px;right:60px;top:56px;display:flex;justify-content:space-between;${mo(20, MU)}`, `<span>TC/WP ▸ DOSSIER_${String(n).padStart(3, '0')}</span><span>${x}</span>`)
    const ft = t(`left:60px;bottom:56px;${mo(20, MU)}`, '> qu’est-ce que cela change pour le reste ?<span style="display:inline-block;width:14px;height:26px;background:#D4B98C;vertical-align:-5px;margin-left:6px"></span>')
    const cross = (x, y) => A(`left:${x}px;top:${y}px;width:120px;height:120px`, `<div style="position:absolute;left:58px;top:0;width:4px;height:120px;background:${BS}"></div><div style="position:absolute;left:0;top:58px;width:120px;height:4px;background:${BS}"></div><div style="position:absolute;left:30px;top:30px;width:60px;height:60px;border:3px solid ${BS};border-radius:50%"></div>`)
    const pic = (k, pos, n, lab, cx, cy) => tile(NI, ph(d, k, 'inset:0', pos) + scan + hdr(n, lab) + cross(cx, cy) + t(`left:60px;bottom:130px;${mo(26, W)}`, `[ ${lab} ]`) + ft)
    const txt = (n, lab, big, rest) => tile(NI, hdr(n, lab) + t(`left:60px;top:200px;${mo(24, MU)}`, '> analyse --whole-picture') + t(`left:60px;right:60px;top:300px;${ub(86)}`, big) + t(`left:60px;right:60px;top:820px;${mo(34)}`, rest) + ft)
    const r = (a) => a
    return [
      r([pic('studio-marine', '50% 16%', 1, 'PORTRAIT · TIZIANA CACI', 470, 380), txt(2, 'RÉFLEXION', 'JE PRÉFÈRE COMPRENDRE LE PROBLÈME', '// avant de chercher la solution.'), txt(3, 'MÉTHODE', 'VOIR. VÉRIFIER. COMPRENDRE. DÉCIDER.', '01 person\n02 structure\n03 money\n04 rules\n05 reality'.replace(/\n/g, '<br>'))]),
      r([txt(4, 'POINT DE VUE', 'UNE STRUCTURE DOIT SERVIR UN PROJET,', '// pas l’inverse.'), pic('bibliotheque-ordinateur', '40% 35%', 5, 'AU BUREAU', 400, 300), txt(6, 'BRIEF INTERNATIONAL', '5 QUESTIONS AVANT DE CHOISIR SA BANQUE', '[1] flux, devises<br>[2] résidence, société<br>[3] documentation<br>[4] usage<br>[5] le reste →')]),
      r([txt(7, 'ACTUALITÉ', 'FACTURES ÉLECTRONIQUES', '2026-09-01 réception : toutes<br>2027-09-01 émission : PME<br>// source impots.gouv.fr'), txt(8, 'RÉFLEXION', 'CE QUI EST ADAPTÉ À UN ENTREPRENEUR', '// ne l’est pas nécessairement à un autre.'), pic('dejeuner-affaires', '50% 30%', 9, 'ENTRE DEUX RENDEZ-VOUS', 460, 340)]),
      r([pic('voyage-valise-fenetre', '50% 40%', 10, 'EN DÉPLACEMENT', 440, 380), txt(11, 'SIGNATURE', 'THE REALITY BEHIND BUSINESS', '> tiziana caci<br>> fondatrice & directrice · fynovates'), pic('studio-marine-reflexion', '50% 18%', 12, 'ÉDITORIAL', 470, 330)]),
    ]
  }

  /* S3 — Les trois colonnes */
  R.S3 = (d) => {
    const bo = (s, c = N, st = 'normal', w = 400) => `font:${st} ${w} ${s}px/.95 'Bodoni Moda';color:${c}`
    const gr = (s, c = N) => `font:500 ${s}px/1.3 'Space Grotesk';color:${c}`
    const left = (k, pos, cap) => tile(N, ph(d, k, 'inset:0', pos) + t(`left:60px;bottom:60px;${gr(26, W)}`, cap))
    const mid = (word, n, bg = B, c = N) => tile(bg, nz(0.035) + t(`left:60px;top:60px;${gr(22, c)}`, `0${n} / 04 · LA MÉTHODE`) + t(`left:-20px;right:-20px;top:340px;text-align:center;${bo(word.length > 8 ? 168 : word.length > 6 ? 210 : 320, c, 'italic', 700)}`, word) + t(`left:60px;bottom:60px;${gr(22, MU)}`, 'The Whole Picture'))
    const right = (lab, big, end, bg = W, c = N) => tile(bg, t(`left:70px;top:70px;${gr(22, c === W ? BS : MU)}`, lab.toUpperCase()) + t(`left:70px;right:70px;top:300px;${bo(96, c, 'normal', 400)}`, `${big} <i style="color:${c === W ? BS : '#8a7a5a'}">${end}</i>`) + t(`left:70px;bottom:70px;${gr(22, c)}`, 'Tiziana Caci'))
    return [
      [left('studio-marine', '50% 16%', 'Tiziana Caci, fondatrice & directrice de Fynovates'), mid('Voir', 1), right('Réflexion', 'Je préfère comprendre le problème', 'avant de chercher la solution.')],
      [left('bibliotheque-ordinateur', '40% 35%', 'Au bureau'), mid('Vérifier', 2, N, B), right('Point de vue', 'Une structure doit servir un projet,', 'pas l’inverse.', N, W)],
      [left('dejeuner-affaires', '50% 30%', 'Entre deux rendez-vous'), mid('Comprendre', 3), right('Actualité · factures électroniques', 'Réception 2026, émission 2027 :', 'qu’est-ce que cela change pour le reste ?')],
      [left('studio-marine-reflexion', '50% 18%', 'The reality behind business'), mid('Décider', 4, BS, N), right('Réflexion', 'Ce qui est adapté à un entrepreneur', 'ne l’est pas nécessairement à un autre.', N, W)],
    ]
  }

  /* S4 — Le débordement */
  R.S4 = (d) => {
    const bo = (s, c = N, st = 'normal', w = 700) => `font:${st} ${w} ${s}px/.9 'Bodoni Moda';color:${c};letter-spacing:-.02em`
    const cap = (x, c = N) => t(`left:60px;bottom:60px;font:italic 400 44px 'Bodoni Moda';color:${c}`, x)
    return [
      span(W, t(`left:90px;right:90px;top:150px;${bo(330)}`, 'Je préfère comprendre <i style="font-weight:400;color:#8a7a5a">le problème</i>') + t(`left:96px;bottom:110px;font:600 22px Inter;letter-spacing:.3em;color:${N}`, '— AVANT DE CHERCHER LA SOLUTION. TIZIANA CACI') + cut(d, 'studio-marine-reflexion', 'left:2380px;top:420px;width:820px')),
      [tile(N, ph(d, 'studio-marine', 'inset:0', '50% 16%') + cap('Tiziana Caci.', W)), tile(N, ph(d, 'bibliotheque-ordinateur', 'inset:0', '40% 35%') + cap('Au bureau.', W)), tile(N, ph(d, 'dejeuner-affaires', 'inset:0', '50% 30%') + cap('Entre deux rendez-vous.', W))],
      span(N, t(`left:90px;right:90px;top:150px;${bo(330, W)}`, 'Une structure doit servir un projet, <i style="font-weight:400;color:#D4B98C">pas l’inverse.</i>') + t(`left:96px;bottom:110px;font:600 22px Inter;letter-spacing:.3em;color:${B}`, '— POINT DE VUE · TIZIANA CACI')),
      [tile(B, nz(0.035) + t(`left:70px;top:80px;font:600 20px Inter;letter-spacing:.26em;color:${MU}`, 'ACTUALITÉ') + t(`left:70px;right:70px;top:200px;${bo(150)}`, 'Factures <i style="font-weight:400">électroniques</i>') + t(`left:70px;right:100px;top:760px;font:500 34px/1.5 Inter;color:${N}`, ACT) + t(`left:70px;bottom:70px;font:600 16px Inter;letter-spacing:.2em;color:${MU}`, 'SOURCE : IMPOTS.GOUV.FR')), tile(N, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + cap('En déplacement.', W)), tile(N, ph(d, 'table-reflexion', 'inset:0', '50% 25%') + A('inset:0;background:linear-gradient(180deg,rgba(13,8,46,0) 45%,rgba(13,8,46,.85))') + t(`left:60px;right:60px;bottom:120px;${bo(70, W, 'italic', 400)}`, 'Ce qui est adapté à un entrepreneur ne l’est pas nécessairement à un autre.'))],
    ]
  }

  /* S5 — Les bandes */
  R.S5 = (d) => {
    const an = (s, c) => `font:400 ${s}px/.92 Anton;color:${c};letter-spacing:.005em`
    const pf = (s, c) => `font:italic 400 ${s}px/1.1 'Playfair Display';color:${c}`
    const lab = (x, c, css) => t(`${css};font:600 22px Inter;letter-spacing:.3em;color:${c}`, x)
    return [
      span(N, t(`left:90px;top:160px;${an(420, B)}`, 'TIZIANA<br>CACI') + cut(d, 'studio-marine', 'left:1250px;top:120px;width:1000px') + t(`left:2330px;top:300px;width:820px;${pf(96, BS)}`, 'la dirigeante qui regarde l’ensemble') + lab('FONDATRICE & DIRECTRICE · FYNOVATES', B, 'left:2330px;bottom:120px')),
      span(B, nz(0.035) + t(`left:90px;top:150px;width:1250px;${an(250, N)}`, 'JE PRÉFÈRE COMPRENDRE LE PROBLÈME') + cut(d, 'studio-vert-reflexion', 'left:1260px;top:260px;width:860px') + t(`left:2240px;top:300px;width:900px;${pf(110, N)}`, 'avant de chercher la solution.') + lab('RÉFLEXION', N, 'left:2240px;bottom:120px')),
      span(W, t(`left:90px;top:150px;width:1200px;${an(250, N)}`, 'UNE STRUCTURE DOIT SERVIR UN PROJET,') + cut(d, 'studio-vert-bras-croises', 'left:1220px;top:240px;width:920px') + t(`left:2240px;top:340px;width:900px;${pf(140, BS)}`, 'pas l’inverse.') + lab('POINT DE VUE', N, 'left:2240px;bottom:120px')),
      span(N, t(`left:90px;top:150px;width:1150px;${an(220, W)}`, 'FACTURES ÉLECTRONIQUES') + t(`left:90px;top:900px;width:1050px;font:500 36px/1.5 Inter;color:${B}`, ACT) + cut(d, 'restaurant-bras-croises', 'left:1240px;top:230px;width:900px') + t(`left:2240px;top:320px;width:900px;${pf(96, BS)}`, 'qu’est-ce que cela change pour le reste ?') + lab('ACTUALITÉ · SOURCE IMPOTS.GOUV.FR', B, 'left:2240px;bottom:120px')),
    ]
  }

  /* S6 — Le catalogue */
  R.S6 = (d) => {
    const ub = (s, c = N) => `font:800 ${s}px/.92 Unbounded;color:${c};letter-spacing:-.04em`
    const sy = (s, c = N) => `font:800 ${s}px/1 Syne;color:${c};letter-spacing:-.02em`
    const gr = (s, c = N) => `font:500 ${s}px/1.35 'Space Grotesk';color:${c}`
    const pill = (x, bg, c, css) => t(`${css};background:${bg};color:${c};border-radius:60px;padding:16px 32px 14px;font:700 22px 'Space Grotesk';letter-spacing:.06em`, x)
    const num = (n, c) => t(`right:50px;top:30px;${ub(220, c)}`, String(n).padStart(2, '0'))
    const pic = (k, pos, n, x, shape) => tile(W, num(n, B) + A(`left:70px;top:230px;width:940px;height:${shape === 'arc' ? 1000 : 900}px;overflow:hidden;border-radius:${shape === 'circle' ? '50%' : shape === 'arc' ? '470px 470px 0 0' : '0'}`, ph(d, k, 'inset:0', pos)) + pill(x, N, W, 'left:70px;bottom:70px') + t(`right:70px;bottom:84px;${gr(26)}`, '↗'))
    const txt = (n, bg, c, big, end, tag) => tile(bg, num(n, c === W ? NM : '#cfc9bc') + t(`left:70px;top:330px;right:70px;${sy(92, c)}`, big) + t(`left:70px;right:70px;top:900px;${gr(48, c === W ? BS : N)}`, end) + pill(tag, c === W ? BS : N, c === W ? N : W, 'left:70px;bottom:70px') + A(`right:70px;bottom:70px;width:110px;height:110px;border-radius:50%;background:${c === W ? B : BS}`))
    return [
      [pic('studio-marine', '50% 16%', 1, 'Tiziana Caci', 'arc'), txt(2, B, N, 'Je préfère comprendre le problème', '→ avant de chercher la solution.', 'Réflexion'), pic('bibliotheque-ordinateur', '40% 35%', 3, 'Au bureau', 'circle')],
      [txt(4, N, W, 'Une structure doit servir un projet,', '→ pas l’inverse.', 'Point de vue'), pic('fenetre-ronde-ordinateur', '50% 40%', 5, 'Coulisses', 'square'), tile(BS, num(6, N) + t(`left:70px;top:330px;right:70px;${ub(120)}`, 'FACTURES ÉLECTRO&shy;NIQUES') + t(`left:70px;right:110px;top:820px;${gr(34)}`, ACT) + pill('Actualité · impots.gouv.fr', N, W, 'left:70px;bottom:70px'))],
      [pic('dejeuner-affaires', '50% 30%', 7, 'Entre deux rendez-vous', 'circle'), txt(8, W, N, 'Ce qui est adapté à un entrepreneur', '→ ne l’est pas nécessairement à un autre.', 'Réflexion'), pic('voyage-valise-fenetre', '50% 40%', 9, 'En déplacement', 'arc')],
      [tile(N, num(10, NM) + t(`left:70px;top:300px;right:70px;${ub(104, W)}`, 'VOIR.<br>VÉRIFIER.<br>COMPRENDRE.<br>DÉCIDER.') + pill('La méthode', BS, N, 'left:70px;bottom:70px')), pic('studio-marine-reflexion', '50% 18%', 11, 'The reality behind business', 'square'), txt(12, B, N, 'Qu’est-ce que cela change pour le reste ?', '→ la question signature.', 'Signature')],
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
  window.DAR_AVATAR = (d) => `<div style="position:relative;width:800px;height:800px;overflow:hidden;background:${N}">${E.photo(d, 'studio-marine', 'left:-60px;top:-30px;width:920px;height:1230px', '50% 12%')}</div>`
})()
