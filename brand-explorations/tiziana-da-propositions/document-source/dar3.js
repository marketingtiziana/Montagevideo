/* 10 DA dans la lignée de V2 (le dossier annoté) et V3 (le point de contrôle), + V2 et V3 repris de dar2.js.
   Chargé APRÈS dar2.js : récupère V2/V3 et leur rendu, puis ajoute W1–W10. */
;(function () {
  const E = window.ENG, L = window.LIB, { A, T } = E
  const t = (c, h) => T(c, h)
  const nz = (a = 0.04, bl = 'multiply') => L.noise({ alpha: a, blend: bl, rgb: [0.5, 0.5, 0.5] })
  const PREV = window.DAR_POSTS
  const V2 = window.DAR.find((d) => d.id === 'V2'), V3 = window.DAR.find((d) => d.id === 'V3')
  const ROLE = 'Fondatrice & directrice de Fynovates'
  const Q1 = 'Avant de choisir une structure, il faut comprendre la situation.'
  const Q2 = 'Une structure doit servir un projet, pas l’inverse.'
  const Q3 = 'Je préfère comprendre le problème avant de chercher la solution.'
  const Q4 = 'Ce qui est adapté à un entrepreneur ne l’est pas nécessairement à un autre.'
  const QQ = 'Qu’est-ce que cela change pour le reste ?'
  const ACT = 'Réception obligatoire pour toutes les entreprises au 1<sup>er</sup> septembre 2026 ; émission pour les PME au 1<sup>er</sup> septembre 2027. Source : impots.gouv.fr'
  const tile = (bg, inner) => `<div style="position:relative;width:1080px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>`
  const span = (bg, inner) => ({ span: `<div style="position:relative;width:3240px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>` })
  const mono = { f: 'grayscale(1) contrast(1.1) brightness(1.04)' }
  const warm = { f: 'grayscale(1) sepia(.25) contrast(1.06) brightness(1.04)' }
  const cool = { f: 'grayscale(1) sepia(.2) hue-rotate(185deg) saturate(1.3) contrast(1.08) brightness(1.04)' }
  const nat = { f: 'saturate(.8) contrast(1.05) brightness(1.02)' }
  const sh = 'drop-shadow(0 40px 60px rgba(0,0,0,.45))'
  const ph = (d, k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const cut = (d, k, css, s = sh) => E.cut(d, k, css, s)
  const mo = (s, c) => `font:400 ${s}px/1.45 'IBM Plex Mono';color:${c}`
  const lab = (x, c, css, s = 22) => t(`${css};font:600 ${s}px Inter;letter-spacing:.3em;color:${c}`, x)

  const NEW = [
    { id: 'W1', fam: 'Dossier', slug: 'le-classeur', name: 'Le classeur', grade: warm,
      pal: [['Kraft', '#C8A27A'], ['Papier', '#F7F2E8'], ['Bleu nuit', '#0D082E'], ['Encre bleue', '#2B3F8C']],
      logic: 'Le profil est un classeur : chemises kraft, étiquettes, trombones. Un onglet d’index A, B, C, D descend le long du bord droit, une lettre par ligne.',
      typo: 'Bodoni Moda · IBM Plex Mono (étiquettes) · Allura (post-it)',
      spec: ["font:700 30pt/1 'Bodoni Moda'", 'Tiziana Caci', "font:400 11pt 'IBM Plex Mono'", 'A · PRÉSENTATION — B · RÉFLEXION'],
      risk: 'Un univers d’objets de bureau : il doit rester net et sobre pour ne pas tomber dans le décor « papeterie ».' },
    { id: 'W2', fam: 'Dossier', slug: 'le-plan', name: 'Le plan', grade: cool,
      pal: [['Bleu plan', '#17386B'], ['Trait', '#9DB7DE'], ['Blanc', '#FEFEFE'], ['Bleu nuit', '#0D082E']],
      logic: 'Le profil est un plan d’architecte : quadrillage, cotes, cartouche. The Whole Picture devient littéralement la vue d’ensemble d’un projet.',
      typo: 'Space Grotesk · IBM Plex Mono (cotes et cartouche)',
      spec: ["font:500 28pt/1 'Space Grotesk'", 'THE WHOLE PICTURE', "font:400 11pt 'IBM Plex Mono'", '← 3 POSTS · ÉCHELLE 1:1 →'],
      risk: 'Bleu plan hors charte et esthétique technique : à doser pour garder la chaleur du personnage.' },
    { id: 'W3', fam: 'Dossier', slug: 'la-loupe', name: 'La loupe', grade: mono,
      pal: [['Nuit', '#0B0A1F'], ['Sable', '#D4B98C'], ['Lin', '#E7E4DD'], ['Blanc', '#FEFEFE']],
      logic: 'Les photos panoramiques sont assombries ; une loupe cerclée de sable révèle un détail net. Regarder de près pour comprendre l’ensemble.',
      typo: 'Fraunces italique · Inter · IBM Plex Mono',
      spec: ["font:italic 300 30pt/1 Fraunces", 'The Whole Picture', "font:400 11pt 'IBM Plex Mono'", '× 2 · DÉTAIL'],
      risk: 'Les photos sombres demandent des images bien exposées ; la loupe ne doit pas devenir un gadget.' },
    { id: 'W4', fam: 'Dossier', slug: 'le-tampon', name: 'Le tampon', grade: warm,
      pal: [['Papier', '#F2EDE3'], ['Encre rouge', '#B23A2E'], ['Bleu nuit', '#0D082E'], ['Carton', '#D9D2C4']],
      logic: 'Chaque pièce du dossier reçoit son tampon : VU, VÉRIFIÉ, COMPRIS. Les tampons chevauchent les cases et relient les posts entre eux.',
      typo: 'Instrument Serif · Anton (tampons) · IBM Plex Mono',
      spec: ["font:400 30pt/1 'Instrument Serif'", 'Tiziana Caci', "font:400 18pt Anton;color:#B23A2E;border:2px solid #B23A2E;display:inline-block;padding:0 8px;transform:rotate(-4deg)", 'VÉRIFIÉ'],
      risk: 'Le rouge tampon évoque l’administration : il faut que ce soit son regard qui valide, jamais un rappel à l’ordre.' },
    { id: 'W5', fam: 'Dossier', slug: 'le-carnet', name: 'Le carnet', grade: warm,
      pal: [['Crème', '#FBF7EE'], ['Bleu encre', '#1F3A8A'], ['Marge rouge', '#C7524A'], ['Bleu nuit', '#0D082E']],
      logic: 'Le profil est un carnet de réflexion : papier ligné continu, marge rouge, photos scotchées, annotations manuscrites. Le côté humain du dossier.',
      typo: 'Allura (manuscrit) · Instrument Serif · IBM Plex Mono',
      spec: ["font:400 40pt/1 Allura;color:#1F3A8A", 'Tiziana Caci', "font:400 15pt 'Instrument Serif'", 'Je préfère comprendre le problème…'],
      risk: 'Le plus intime et le moins « corporate » : très incarné, mais la stature doit venir des textes.' },
    { id: 'W6', fam: 'Contrôle', slug: 'la-carte', name: 'La carte', grade: warm,
      pal: [['Ardoise', '#23303B'], ['Sable', '#D4B98C'], ['Ivoire', '#F4EEE4'], ['Vert-de-gris', '#6F8F86']],
      logic: 'La méthode en itinéraire : courbes de niveau, tracé en pointillés et points 01 à 04 qui traversent le fil. La dimension internationale sans montrer de lieux inventés.',
      typo: 'Playfair Display italique · Unbounded 300 · IBM Plex Mono',
      spec: ["font:italic 400 30pt/1 'Playfair Display'", 'Tiziana Caci', "font:300 13pt Unbounded", '01 ··· 02 ··· 03 ··· 04'],
      risk: 'Ardoise et vert-de-gris hors charte ; les courbes de niveau doivent rester discrètes.' },
    { id: 'W7', fam: 'Contrôle', slug: 'le-tableau-de-bord', name: 'Le tableau de bord', grade: mono,
      pal: [['Anthracite', '#15171C'], ['Carte', '#22252C'], ['Vert contrôle', '#7FD6A4'], ['Blanc cassé', '#EDEDE8']],
      logic: 'Chaque ligne est un écran de contrôle : cartes arrondies, liste cochée, barre de progression 1/4 → 4/4. Le Point de Contrôle façon pilotage.',
      typo: 'Unbounded 800 · Space Grotesk · IBM Plex Mono',
      spec: ["font:800 24pt/1 Unbounded", 'CONTRÔLE 03 / 04', "font:500 13pt 'Space Grotesk';color:#7FD6A4", '✓ la situation  ✓ le projet  ○ le reste'],
      risk: 'Le plus « tech » : très distinctif pour un cabinet fiscal, mais il peut sembler froid sans photos chaleureuses.' },
    { id: 'W8', fam: 'Contrôle', slug: 'la-frise', name: 'La frise', grade: warm,
      pal: [['Ivoire', '#F4EEE4'], ['Bleu nuit', '#0D082E'], ['Cuivre', '#C8875A'], ['Pierre', '#CFC6B8']],
      logic: 'Une ligne de temps continue traverse tout le profil, avec repères et échéances sourcées (2026, 2027). Le contrôle comme anticipation.',
      typo: 'Bodoni Moda (chiffres au trait) · IBM Plex Mono · Inter',
      spec: ["font:700 32pt/1 'Bodoni Moda';color:transparent;-webkit-text-stroke:1px #E7E4DD", '2026 → 2027', "font:400 11pt 'IBM Plex Mono'", 'REPÈRE 02 · SOURCE IMPOTS.GOUV.FR'],
      risk: 'Repose sur des dates réelles : chaque repère doit être sourcé, et la frise mise à jour.' },
    { id: 'W9', fam: 'Contrôle', slug: 'l-organigramme', name: 'L’organigramme', grade: mono,
      pal: [['Blanc', '#FEFEFE'], ['Noir', '#111114'], ['Bleu nuit', '#0D082E'], ['Sable', '#D4B98C']],
      logic: 'Ses phrases sur la structure deviennent des schémas : cases, flèches, nœuds. « Une structure doit servir un projet » se dessine littéralement.',
      typo: 'Instrument Serif · Space Grotesk · IBM Plex Mono',
      spec: ["font:500 18pt 'Space Grotesk';border:2px solid #E7E4DD;padding:2px 10px;display:inline-block", 'PROJET  ↑  STRUCTURE', "font:italic 400 18pt 'Instrument Serif'", 'pas l’inverse.'],
      risk: 'Schémas très lisibles mais austères : un post sur deux doit rester une photo.' },
    { id: 'W10', fam: 'Contrôle', slug: 'la-planche-contact', name: 'La planche contact', grade: mono,
      pal: [['Noir film', '#111111'], ['Rouge marqueur', '#D2452E'], ['Blanc', '#FEFEFE'], ['Gris film', '#2A2A2A']],
      logic: 'Le profil est une planche contact : bandes de film, numéros d’image, cercles au marqueur rouge sur l’image retenue. Vérifier, choisir.',
      typo: 'Bebas Neue · IBM Plex Mono (numéros) · Allura (annotations)',
      spec: ["font:400 32pt/1 'Bebas Neue'", 'QU’EST-CE QUE CELA CHANGE', "font:400 11pt 'IBM Plex Mono';color:#D2452E", '12A ▸ 13A ▸ 14A'],
      risk: 'Très photographique : demande assez de photos variées de Tiziana pour remplir les bandes.' },
  ]
  NEW.forEach((d) => { d.bio = ['Fondatrice & directrice de @fynovates', 'The reality behind business.']; d.ring = d.pal[0][1]; d.bg = d.pal[0][1] })
  Object.assign(V2, { fam: 'Dossier', spec: ["font:400 30pt/1 'Instrument Serif'", 'Dossier TC-001', 'font:400 22pt Allura;color:#C8875A', 'vu, vérifié.'], risk: 'Une mise en scène (bureau, feuilles, onglets) très construite : demande de la rigueur pour rester crédible et ne pas devenir décorative.' })
  Object.assign(V3, { fam: 'Contrôle', spec: ["font:300 30pt/1 Unbounded", '01 · 02 · 03 · 04', "font:italic 400 18pt 'Playfair Display'", 'Voir. Vérifier. Comprendre. Décider.'], risk: 'Un fil entièrement en panoramas : chaque post isolé est un fragment ; palette pétrole & cuivre hors charte Fynovates, à valider.' })
  window.DAR = [V2, ...NEW.slice(0, 5), V3, ...NEW.slice(5)]
  const R = {}

  /* W1 — Le classeur */
  R.W1 = (d) => {
    const K = '#C8A27A', P = '#F7F2E8', N = '#0D082E', B = '#2B3F8C', S = '#E9D27A'
    const bo = (s, c = N, st = 'normal', w = 700) => `font:${st} ${w} ${s}px/1 'Bodoni Moda';color:${c}`
    const kraft = (c = K) => A(`inset:0;background:${c}`) + nz(0.08) + L.noise({ alpha: 0.05, freq: 0.9, blend: 'multiply', rgb: [0.45, 0.35, 0.2] })
    const idx = (L0, y, txt) => A(`right:0;top:${y}px;width:96px;height:320px;background:${N};border-radius:22px 0 0 22px;display:flex;align-items:center;justify-content:center`, `<div style="writing-mode:vertical-rl;transform:rotate(180deg);${mo(22, '#E7E4DD')};letter-spacing:.2em;white-space:nowrap">${L0} · ${txt}</div>`)
    const sheet = (css, inner, rot = 0) => A(`${css};background:${P};box-shadow:0 30px 50px -20px rgba(60,40,20,.55);transform:rotate(${rot}deg)`, nz(0.03) + inner)
    const label = (x) => `<div style="display:inline-block;background:${P};border:2px solid ${N};padding:10px 26px;${mo(24, N)};letter-spacing:.15em">${x}</div>`
    const clip = (x, y) => A(`left:${x}px;top:${y}px;width:60px;height:190px;border:9px solid #8d8d95;border-radius:30px;transform:rotate(-8deg)`)
    const ul = (x) => `<span style="border-bottom:7px solid ${B}">${x}</span>`
    return [
      span(K, kraft() + A('left:120px;top:150px;width:2240px;height:1180px;background:#B88F65;border-radius:0 30px 0 0;box-shadow:0 40px 60px -30px rgba(0,0,0,.5)', nz(0.06) + A(`left:0;top:-70px;width:620px;height:80px;background:#B88F65;border-radius:26px 26px 0 0`)) + t('left:150px;top:96px;' + mo(24, '#5a3f24'), 'TIZIANA CACI · DOSSIER') + sheet('left:200px;top:260px;width:1600px;height:960px', t(`left:90px;top:110px;${bo(220)}`, 'Tiziana Caci') + t('left:96px;top:420px', label(ROLE.toUpperCase())) + t(`left:96px;top:600px;width:1300px;${bo(70, B, 'italic', 400)}`, 'The Whole Picture.'), -1) + clip(1700, 220) + cut(d, 'studio-marine', 'left:2050px;top:180px;width:1000px') + idx('A', 140, 'PRÉSENTATION')),
      [tile(K, kraft() + sheet('left:80px;top:120px;width:920px;height:1180px', t(`left:70px;top:70px`, label('B · RÉFLEXION')) + t(`left:70px;right:70px;top:280px;${bo(104)}`, `Je préfère ${ul('comprendre')} le problème avant de chercher la solution.`), 1.2)), tile(K, kraft() + sheet('left:110px;top:170px;width:860px;height:1100px', ph(d, 'bibliotheque-ordinateur', 'left:36px;top:36px;right:36px;height:880px', '40% 35%') + t(`left:40px;bottom:46px;${mo(26, N)}`, 'PIÈCE B-02 · AU BUREAU'), -2) + clip(800, 120)), tile(K, kraft() + sheet('left:80px;top:120px;width:920px;height:1180px', t(`left:70px;top:70px`, label('B · POINT DE VUE')) + t(`left:70px;right:70px;top:280px;${bo(110)}`, `Une structure doit servir ${ul('un projet')}, pas l’inverse.`), -0.8) + idx('B', 480, 'RÉFLEXION'))],
      span(K, kraft() + sheet('left:140px;top:170px;width:1640px;height:1100px', t('left:80px;top:80px', label('C · ACTUALITÉ')) + t(`left:80px;top:250px;${bo(150)}`, 'Factures électroniques') + t(`left:84px;right:120px;top:560px;font:500 38px/1.55 Inter;color:${N}`, ACT), 0.6) + cut(d, 'studio-vert-reflexion', 'left:1720px;top:300px;width:820px') + A(`left:2440px;top:330px;width:620px;height:620px;background:${S};box-shadow:0 30px 40px -20px rgba(0,0,0,.4);transform:rotate(3deg)`, t(`left:50px;right:40px;top:70px;font:400 96px/1.05 Allura;color:${N}`, QQ)) + idx('C', 820, 'ACTUALITÉ')),
      [tile(K, kraft() + sheet('left:110px;top:170px;width:860px;height:1100px', ph(d, 'voyage-valise-fenetre', 'left:36px;top:36px;right:36px;height:880px', '50% 40%') + t(`left:40px;bottom:46px;${mo(26, N)}`, 'PIÈCE D-01 · EN DÉPLACEMENT'), 1.5) + clip(180, 120)), tile(K, kraft() + sheet('left:80px;top:120px;width:920px;height:1180px', t('left:70px;top:70px', label('D · RÉFLEXION')) + t(`left:70px;right:70px;top:280px;${bo(92)}`, `Ce qui est adapté à un entrepreneur ne l’est pas ${ul('nécessairement')} à un autre.`), -1)), tile(K, kraft() + sheet('left:110px;top:170px;width:860px;height:1100px', ph(d, 'fenetre-ronde-lecture', 'left:36px;top:36px;right:36px;height:880px', '50% 35%') + t(`left:40px;bottom:46px;${mo(26, N)}`, 'PIÈCE D-03 · LECTURE'), -1.2) + idx('D', 1060, 'POINT DE VUE'))],
    ]
  }

  /* W2 — Le plan */
  R.W2 = (d) => {
    const B = '#17386B', TR = '#9DB7DE', W = '#FEFEFE', N = '#0D082E'
    const grid = A(`inset:0;background:${B};background-image:linear-gradient(rgba(255,255,255,.15) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.15) 2px,transparent 2px),linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);background-size:360px 360px,360px 360px,60px 60px,60px 60px`) + nz(0.05, 'soft-light')
    const sg = (s, c = W) => `font:500 ${s}px/1.02 'Space Grotesk';color:${c};letter-spacing:-.02em`
    const dim = (x, y, w, txt) => A(`left:${x}px;top:${y}px;width:${w}px;height:3px;background:${TR}`) + A(`left:${x}px;top:${y - 22}px;width:3px;height:48px;background:${TR}`) + A(`left:${x + w}px;top:${y - 22}px;width:3px;height:48px;background:${TR}`) + t(`left:${x}px;width:${w}px;top:${y - 60}px;text-align:center;${mo(24, TR)};letter-spacing:.2em`, txt)
    const room = (x, y, w, h, txt) => A(`left:${x}px;top:${y}px;width:${w}px;height:${h}px;border:4px solid ${W};display:flex;align-items:center;justify-content:center;${mo(28, W)};letter-spacing:.2em`, txt)
    const frame = (inner) => A('left:80px;top:80px;right:80px;bottom:80px;border:3px solid rgba(157,183,222,.7)', inner)
    return [
      span(B, grid + t(`left:120px;top:200px;${sg(240)}`, 'Tiziana Caci') + t(`left:126px;top:470px;${mo(28, TR)};letter-spacing:.2em`, `PLAN 01 — ${ROLE.toUpperCase()}`) + t(`left:120px;top:620px;width:1100px;${sg(76, TR)}`, 'The Whole Picture') + cut(d, 'studio-marine', 'left:1250px;top:220px;width:900px') + dim(120, 1260, 3000, 'THE WHOLE PICTURE · 3 POSTS · ÉCHELLE 1:1') + A('left:2300px;top:300px;width:3px;height:760px;background:' + TR) + t(`left:2340px;top:300px;width:800px;${mo(26, TR)}`, 'VUE D’ENSEMBLE<br>AVANT LE DÉTAIL') ),
      span(B, grid + t(`left:120px;top:180px;width:1400px;${sg(110)}`, Q1) + room(1720, 260, 520, 260, 'SITUATION') + room(1720, 640, 520, 260, 'PROJET') + room(1720, 1020, 520, 220, 'STRUCTURE') + A(`left:1975px;top:520px;width:4px;height:120px;background:${W}`) + A(`left:1975px;top:900px;width:4px;height:120px;background:${W}`) + cut(d, 'studio-vert-reflexion', 'left:2380px;top:330px;width:820px') + t(`left:120px;bottom:120px;${mo(24, TR)};letter-spacing:.2em`, 'PLAN 02 · RÉFLEXION')),
      [tile(B, grid + frame(ph(d, 'bibliotheque-plan-large', 'inset:24px', '50% 40%')) + t(`left:110px;bottom:110px;${mo(24, W)};letter-spacing:.2em;background:${B};padding:6px 14px`, 'DÉTAIL A · AU BUREAU')), tile(B, grid + t(`left:100px;right:100px;top:260px;${sg(116)}`, 'Une structure doit servir un projet,') + t(`left:100px;right:100px;top:980px;${sg(90, TR)}`, 'pas l’inverse.') + dim(100, 900, 880, 'PROJET ≥ STRUCTURE')), tile(B, grid + t(`left:100px;top:140px;${mo(24, TR)};letter-spacing:.2em`, 'NOTE TECHNIQUE · ACTUALITÉ') + t(`left:100px;right:100px;top:260px;${sg(118)}`, 'Factures électroniques') + t(`left:100px;right:110px;top:700px;font:500 34px/1.55 Inter;color:${W}`, ACT))],
      span(B, grid + t(`left:120px;top:200px;width:1300px;${sg(100)}`, Q3) + t(`left:120px;top:900px;width:1200px;${sg(64, TR)}`, QQ) + cut(d, 'studio-vert-bras-croises', 'left:1300px;top:230px;width:900px') + A(`left:2300px;top:860px;width:840px;height:460px;border:4px solid ${W};display:grid;grid-template-rows:repeat(4,1fr)`, ['PROJET · THE WHOLE PICTURE', 'AUTEURE · TIZIANA CACI', 'CABINET · FYNOVATES', 'PLANCHE 04 / 04'].map((x, i) => `<div style="border-top:${i ? 3 : 0}px solid ${TR};display:flex;align-items:center;padding:0 30px;${mo(26, W)};letter-spacing:.12em">${x}</div>`).join(''))),
    ]
  }

  /* W3 — La loupe */
  R.W3 = (d) => {
    const N = '#0B0A1F', S = '#D4B98C', L0 = '#E7E4DD', W = '#FEFEFE'
    const fr = (s, c, w = 300) => `font:italic ${w} ${s}px/1.08 Fraunces;color:${c}`
    const lens = (k, pos, x, y, r, W0 = 3240) => ph(d, k, 'inset:0', pos) + A(`inset:0;background:rgba(11,10,31,.74)`) + A(`left:${x + r * 0.78}px;top:${y + r * 0.78}px;width:300px;height:56px;background:${S};border-radius:28px;transform-origin:0 50%;transform:rotate(45deg)`) + A(`left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:50%;overflow:hidden;border:14px solid ${S};box-sizing:border-box;box-shadow:0 30px 60px rgba(0,0,0,.6)`, ph(d, k, `left:${-x - 14}px;top:${-y - 14}px;width:${W0}px;height:1440px`, pos))
    const ring = (x) => `<span style="border:4px solid ${S};border-radius:50%;padding:0 20px;margin:0 -10px">${x}</span>`
    return [
      span(N, lens('bibliotheque-plan-large', '50% 45%', 1170, 260, 900) + t(`left:110px;top:240px;${fr(220, W)}`, 'Tiziana<br>Caci') + t(`left:116px;top:800px;${mo(26, S)};letter-spacing:.2em`, ROLE.toUpperCase()) + t(`left:2300px;top:300px;width:840px;${fr(130, S)}`, 'The Whole Picture') + t(`left:2300px;bottom:110px;${mo(24, L0)};letter-spacing:.2em`, 'DÉTAIL × 2')),
      [tile(N, t(`left:90px;right:90px;top:280px;${fr(110, W)}`, `Je préfère comprendre ${ring('le problème')} avant de chercher la solution.`) + lab('RÉFLEXION', S, 'left:90px;top:130px')), tile(N, A(`left:90px;top:220px;width:900px;height:900px;border-radius:50%;overflow:hidden;border:14px solid ${S};box-sizing:border-box`, ph(d, 'fenetre-ronde-lecture', 'inset:0', '50% 35%')) + t(`left:90px;bottom:120px;${fr(64, L0)}`, 'Lecture.')), tile(L0, t(`left:90px;right:90px;top:280px;${fr(116, N, 400)}`, `Une structure doit servir un projet, ${ring('pas l’inverse.')}`) + lab('POINT DE VUE', '#8a7a5a', 'left:90px;top:130px'))],
      span(N, lens('dejeuner-affaires', '50% 35%', 1180, 200, 880) + t(`left:110px;top:200px;${fr(140, W)}`, 'Factures électroniques') + t(`left:116px;right:2240px;top:560px;font:500 34px/1.55 Inter;color:${L0}`, ACT) + t(`left:2300px;top:300px;width:850px;${fr(104, S)}`, QQ)),
      [tile(N, ph(d, 'table-reflexion', 'inset:0', '50% 35%') + A('inset:0;background:linear-gradient(180deg,transparent 55%,rgba(11,10,31,.85))') + t(`left:80px;bottom:90px;${fr(64, W)}`, 'Réflexion.')), tile(N, t(`left:90px;right:90px;top:280px;${fr(98, W)}`, `Ce qui est adapté à un entrepreneur ne l’est pas ${ring('nécessairement')} à un autre.`) + lab('RÉFLEXION', S, 'left:90px;top:130px')), tile(N, A(`left:90px;top:220px;width:900px;height:900px;border-radius:50%;overflow:hidden;border:14px solid ${S};box-sizing:border-box`, ph(d, 'fenetre-ronde-contre-jour', 'inset:0', '50% 40%')) + t(`left:90px;bottom:120px;${fr(64, L0)}`, 'Contre-jour.'))],
    ]
  }

  /* W4 — Le tampon */
  R.W4 = (d) => {
    const P = '#F2EDE3', RD = '#B23A2E', N = '#0D082E', C = '#D9D2C4'
    const is = (s, c = N) => `font:400 ${s}px/1.05 'Instrument Serif';color:${c}`
    const paper = (c = P) => A(`inset:0;background:${c}`) + nz(0.06) + L.noise({ alpha: 0.04, freq: 0.9, blend: 'multiply' })
    const stamp = (x, css, s = 90, rot = -8) => A(`${css};transform:rotate(${rot}deg);border:9px solid ${RD};outline:3px solid ${RD};outline-offset:9px;padding:18px 38px 10px;font:400 ${s}px/1 Anton;color:${RD};letter-spacing:.05em;white-space:nowrap;opacity:.8;mix-blend-mode:multiply`, x)
    const field = (k, v) => `<div style="display:flex;gap:30px;border-bottom:2px solid ${N};padding:22px 0"><div style="${mo(24, '#6b675f')};width:260px;letter-spacing:.15em">${k}</div><div style="flex:1;font:500 34px/1.45 Inter;color:${N}">${v}</div></div>`
    return [
      span(P, paper() + t(`left:120px;top:170px;${is(280)}`, 'Tiziana Caci') + t(`left:128px;top:500px;${mo(28, N)};letter-spacing:.2em`, ROLE.toUpperCase()) + t(`left:128px;top:600px;${mo(24, '#6b675f')};letter-spacing:.2em`, 'PIÈCE 01 · PRÉSENTATION') + cut(d, 'studio-marine', 'left:1280px;top:220px;width:900px') + stamp('THE WHOLE PICTURE', 'left:2160px;top:1060px', 92, -6)),
      [tile(P, paper() + lab('PIÈCE 02 · RÉFLEXION', '#6b675f', 'left:90px;top:120px') + t(`left:90px;right:90px;top:270px;${is(118)}`, Q3) + stamp('VU', 'left:640px;top:1110px', 110, -10)), tile(N, ph(d, 'bibliotheque-sourire', 'inset:0', '50% 30%') + stamp('PIÈCE 03', 'left:90px;top:1170px', 70, 4)), tile(C, paper(C) + lab('PIÈCE 04 · POINT DE VUE', '#6b675f', 'left:90px;top:120px') + t(`left:90px;right:90px;top:270px;${is(124)}`, Q2) + stamp('VÉRIFIÉ', 'left:440px;top:1110px', 110, -6))],
      span(P, paper() + A('left:120px;top:150px;width:1700px;height:1140px', t(`left:0;top:0;${mo(26, '#6b675f')};letter-spacing:.2em`, 'FICHE D’ANALYSE · ACTUALITÉ') + `<div style="position:absolute;left:0;right:0;top:90px">${field('OBJET', 'Factures électroniques')}${field('RÉCEPTION', 'Toutes les entreprises · 1<sup>er</sup> septembre 2026')}${field('ÉMISSION', 'PME · 1<sup>er</sup> septembre 2027')}${field('SOURCE', 'impots.gouv.fr')}${field('QUESTION', QQ)}</div>`) + cut(d, 'studio-vert-reflexion', 'left:2120px;top:320px;width:860px') + stamp('À COMPRENDRE', 'left:1300px;top:1120px', 96, -5)),
      [tile(N, ph(d, 'voyage-valise', 'inset:0', '50% 30%') + stamp('PIÈCE 06', 'left:90px;top:1170px', 70, 4)), tile(P, paper() + lab('PIÈCE 07 · RÉFLEXION', '#6b675f', 'left:90px;top:120px') + t(`left:90px;right:90px;top:270px;${is(104)}`, Q4) + stamp('COMPRIS', 'left:420px;top:1110px', 110, -8)), tile(C, paper(C) + lab('PIÈCE 08 · CONCLUSION', '#6b675f', 'left:90px;top:120px') + t(`left:90px;right:90px;top:270px;${is(140)}`, QQ) + stamp('À DÉCIDER', 'left:300px;top:1110px', 110, -6))],
    ]
  }

  /* W5 — Le carnet */
  R.W5 = (d) => {
    const C = '#FBF7EE', B = '#1F3A8A', RD = '#C7524A', N = '#0D082E'
    const is = (s, c = N) => `font:400 ${s}px/1.08 'Instrument Serif';color:${c}`
    const al = (s, c = B) => `font:400 ${s}px/1 Allura;color:${c}`
    const ruled = (m = [200]) => A(`inset:0;background:${C};background-image:repeating-linear-gradient(180deg,transparent 0 70px,rgba(31,58,138,.17) 70px 72px)`) + m.map((x) => A(`left:${x}px;top:0;bottom:0;width:4px;background:${RD};opacity:.6`)).join('') + nz(0.035)
    const tape = (css) => A(`${css};width:220px;height:66px;background:rgba(214,200,160,.65);box-shadow:0 2px 4px rgba(0,0,0,.1)`)
    const polar = (k, x, y, w, h, rot, cap, pos = '50% 30%') => A(`left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#fff;padding:26px 26px 110px;box-sizing:border-box;box-shadow:0 30px 50px -20px rgba(0,0,0,.45);transform:rotate(${rot}deg)`, ph(d, k, `left:26px;top:26px;right:26px;bottom:110px`, pos) + t(`left:30px;bottom:26px;${al(64)}`, cap) + tape(`left:${w / 2 - 110}px;top:-30px;transform:rotate(-4deg)`))
    const ul = (x) => `<span style="background:linear-gradient(transparent 70%,rgba(199,82,74,.35) 70%)">${x}</span>`
    return [
      span(C, ruled([200]) + t(`left:260px;top:180px;${al(330)}`, 'Tiziana Caci') + t(`left:270px;top:560px;${is(64)}`, ROLE) + t(`left:270px;top:720px;width:1300px;${al(130, RD)}`, 'the whole picture') + A(`left:270px;top:860px;width:760px;height:6px;background:${RD};border-radius:3px;transform:rotate(-1.5deg)`) + polar('studio-marine', 2120, 180, 860, 1100, 3, 'Tiziana')),
      span(C, ruled([200]) + t(`left:260px;top:200px;width:1700px;${is(150)}`, `Je préfère ${ul('comprendre le problème')} avant de chercher la solution.`) + t(`left:40px;top:180px;width:150px;${al(70, RD)}`, '→') + t(`left:270px;top:1080px;${al(110, RD)}`, 'à retenir') + polar('bibliotheque-ordinateur', 2180, 220, 820, 1040, -2.5, 'au bureau', '40% 35%')),
      [tile(C, ruled([120]) + polar('dejeuner-affaires', 150, 170, 800, 1080, -2, 'entre deux rendez-vous')), tile(C, ruled([120]) + t(`left:180px;right:80px;top:250px;${is(124)}`, `Une structure doit servir ${ul('un projet')},`) + t(`left:180px;right:80px;top:900px;${al(150, B)}`, 'pas l’inverse.')), tile(C, ruled([120]) + t(`left:180px;top:150px;${mo(24, RD)};letter-spacing:.2em`, 'ACTUALITÉ') + t(`left:180px;right:80px;top:250px;${is(120)}`, 'Factures électroniques') + t(`left:180px;right:90px;top:620px;font:500 34px/1.55 Inter;color:${N}`, ACT) + t(`left:180px;top:1110px;${al(110, RD)}`, '2026 → 2027'))],
      span(C, ruled([200]) + t(`left:260px;top:190px;width:1500px;${is(116)}`, Q4) + t(`left:250px;top:830px;width:1600px;${al(140, B)}`, QQ) + A(`left:220px;top:800px;width:1650px;height:330px;border:6px solid ${RD};border-radius:50%;transform:rotate(-2deg);opacity:.7`) + cut(d, 'studio-vert-bras-croises', 'left:2120px;top:230px;width:900px', 'drop-shadow(0 30px 40px rgba(0,0,0,.25))')),
    ]
  }

  /* W6 — La carte */
  R.W6 = (d) => {
    const AR = '#23303B', S = '#D4B98C', I = '#F4EEE4', V = '#6F8F86'
    const pf = (s, c, st = 'italic') => `font:${st} 400 ${s}px/1.08 'Playfair Display';color:${c}`
    const ub = (s, c) => `font:300 ${s}px/1 Unbounded;color:${c};letter-spacing:-.02em`
    const topo = (bg, ln) => A(`inset:0;background:${bg};background-image:repeating-radial-gradient(circle at 22% 78%,transparent 0 52px,${ln} 53px 55px),repeating-radial-gradient(circle at 82% 18%,transparent 0 70px,${ln} 71px 73px)`) + nz(0.04, 'soft-light')
    const route = (y, c, pts) => A(`left:0;right:0;top:${y}px;border-top:6px dotted ${c}`) + pts.map(([x, n, w]) => A(`left:${x - 34}px;top:${y - 31}px;width:68px;height:68px;border-radius:50%;background:${c};box-shadow:0 0 0 14px ${c}33`) + t(`left:${x - 34}px;top:${y + 60}px;${mo(26, c)};letter-spacing:.2em;white-space:nowrap`, `${n} · ${w}`)).join('')
    const compass = (x, y, c) => A(`left:${x}px;top:${y}px;width:220px;height:220px;border:4px solid ${c};border-radius:50%`, A(`left:106px;top:10px;width:0;height:0;border-left:4px solid transparent`) + t(`left:0;right:0;top:-56px;text-align:center;${mo(30, c)}`, 'N') + A(`left:107px;top:20px;width:6px;height:180px;background:${c}`) + A(`left:20px;top:107px;width:180px;height:6px;background:${c}`))
    return [
      span(AR, topo(AR, 'rgba(212,185,140,.14)') + t(`left:120px;top:170px;${pf(230, I)}`, 'Tiziana Caci') + t(`left:126px;top:460px;${mo(28, S)};letter-spacing:.2em`, ROLE.toUpperCase()) + t(`left:126px;top:560px;${ub(60, V)}`, 'The Whole Picture') + cut(d, 'studio-en-pied', 'left:1700px;top:90px;height:1380px') + compass(2820, 180, S) + route(1180, S, [[300, '01', 'VOIR']])),
      [tile(AR, topo(AR, 'rgba(212,185,140,.12)') + A('left:90px;top:120px;right:90px;bottom:300px;border:4px solid ' + S, ph(d, 'voyage-valise-fenetre', 'inset:18px', '50% 40%')) + t(`left:90px;bottom:170px;${pf(64, I)}`, 'En déplacement.')), tile(I, topo(I, 'rgba(35,48,59,.10)') + t(`left:90px;right:90px;top:250px;${pf(104, AR)}`, Q4) + lab('RÉFLEXION', V, 'left:90px;top:130px')), tile(AR, topo(AR, 'rgba(212,185,140,.12)') + A('left:90px;top:120px;right:90px;bottom:300px;border:4px solid ' + S, ph(d, 'balcon-telephone', 'inset:18px', '50% 30%')) + t(`left:90px;bottom:170px;${pf(64, I)}`, 'Entre deux appels.'))],
      span(I, topo(I, 'rgba(35,48,59,.10)') + t(`left:120px;top:200px;width:1300px;${pf(130, AR)}`, Q1) + cut(d, 'studio-vert-reflexion', 'left:1500px;top:300px;width:820px', 'drop-shadow(0 30px 40px rgba(0,0,0,.25))') + t(`left:2400px;top:300px;width:760px;${ub(70, AR)}`, 'Vérifier,<br>comprendre.') + route(1200, V, [[500, '02', 'VÉRIFIER'], [2600, '03', 'COMPRENDRE']])),
      span(AR, topo(AR, 'rgba(212,185,140,.14)') + t(`left:120px;top:200px;width:1300px;${pf(120, I)}`, QQ) + t(`left:126px;top:780px;width:1200px;${pf(70, S)}`, Q2) + cut(d, 'voyage-valise', 'left:1640px;top:120px;height:1320px') + t(`left:2450px;top:300px;width:700px;${ub(90, S)}`, 'Décider.') + route(1220, S, [[2700, '04', 'DÉCIDER']])),
    ]
  }

  /* W7 — Le tableau de bord */
  R.W7 = (d) => {
    const K = '#15171C', CA = '#22252C', G = '#7FD6A4', W = '#EDEDE8'
    const ub = (s, c, w = 800) => `font:${w} ${s}px/1 Unbounded;color:${c};letter-spacing:-.03em`
    const sg = (s, c = W) => `font:500 ${s}px/1.2 'Space Grotesk';color:${c}`
    const card = (css, inner) => A(`${css};background:${CA};border-radius:44px;border:2px solid #2f333b`, inner)
    const bar = (n, x = 120, w = 3000, y = 1300) => A(`left:${x}px;top:${y}px;width:${w}px;height:22px;display:flex;gap:18px`, [1, 2, 3, 4].map((i) => `<div style="flex:1;border-radius:11px;background:${i <= n ? G : '#2f333b'}"></div>`).join('')) + t(`left:${x}px;top:${y - 64}px;${mo(24, G)};letter-spacing:.2em`, `CONTRÔLE ${String(n).padStart(2, '0')} / 04`)
    const chk = (items) => items.map(([on, x]) => `<div style="display:flex;align-items:center;gap:26px;margin:26px 0;${sg(46)}"><span style="width:50px;height:50px;border-radius:14px;border:4px solid ${G};background:${on ? G : 'transparent'};color:${K};display:flex;align-items:center;justify-content:center;font:700 34px Inter">${on ? '✓' : ''}</span>${x}</div>`).join('')
    const tb = (bg, inner, n) => tile(bg, inner + bar(n, 80, 920))
    return [
      span(K, card('left:100px;top:120px;width:1080px;height:1000px', t(`left:70px;top:80px;${mo(24, G)};letter-spacing:.2em`, 'PROFIL') + t(`left:70px;top:170px;${ub(118, W)}`, 'Tiziana<br>Caci') + t(`left:70px;top:520px;width:900px;${sg(44, '#a9abb3')}`, ROLE) + t(`left:70px;bottom:80px;${ub(46, G, 300)}`, 'The Whole Picture')) + cut(d, 'studio-marine', 'left:1180px;top:200px;width:880px') + card('left:2140px;top:120px;width:1000px;height:1000px', t(`left:70px;top:80px;${mo(24, G)};letter-spacing:.2em`, 'AVANT DE DÉCIDER') + `<div style="position:absolute;left:70px;right:60px;top:170px">${chk([[1, 'la situation'], [0, 'le problème'], [0, 'le projet'], [0, 'le reste']])}</div>`) + bar(1)),
      [tb(K, card('left:60px;top:80px;right:60px;height:1080px', t(`left:60px;top:70px;${mo(24, G)};letter-spacing:.2em`, 'RÉFLEXION') + t(`left:60px;right:60px;top:180px;${sg(92)}`, Q3)), 2), tb(K, card('left:60px;top:80px;right:60px;height:1080px;overflow:hidden', ph(d, 'fenetre-ronde-ordinateur', 'inset:0', '50% 35%')), 2), tb(K, card('left:60px;top:80px;right:60px;height:1080px', t(`left:60px;top:70px;${mo(24, G)};letter-spacing:.2em`, 'POINT DE VUE') + t(`left:60px;right:60px;top:180px;${sg(100)}`, Q2)), 2)],
      span(K, card('left:100px;top:120px;width:1180px;height:1000px', t(`left:70px;top:80px;${mo(24, G)};letter-spacing:.2em`, 'ACTUALITÉ') + t(`left:70px;top:170px;${ub(80, W)}`, 'Factures<br>électroniques') + A(`left:70px;right:70px;top:500px;height:120px;display:grid;grid-template-columns:1fr 1fr;gap:20px`, `<div style="background:${G};border-radius:20px;padding:18px 24px;${sg(32, K)}">Réception<br><b>sept. 2026</b></div><div style="border:3px solid ${G};border-radius:20px;padding:18px 24px;${sg(32, G)}">Émission PME<br><b>sept. 2027</b></div>`) + t(`left:70px;right:70px;top:700px;${sg(30, '#a9abb3')}`, ACT)) + cut(d, 'studio-vert-bras-croises', 'left:1280px;top:220px;width:860px') + card('left:2200px;top:120px;width:940px;height:1000px', t(`left:70px;top:80px;${mo(24, G)};letter-spacing:.2em`, 'QUESTION') + t(`left:70px;right:60px;top:190px;${sg(96)}`, QQ)) + bar(3)),
      [tb(K, card('left:60px;top:80px;right:60px;height:1080px;overflow:hidden', ph(d, 'balcon-message', 'inset:0', '50% 30%')), 4), tb(K, card('left:60px;top:80px;right:60px;height:1080px', t(`left:60px;top:70px;${mo(24, G)};letter-spacing:.2em`, 'RÉFLEXION') + t(`left:60px;right:60px;top:180px;${sg(84)}`, Q4)), 4), tb(K, card('left:60px;top:80px;right:60px;height:1080px', A(`left:60px;top:120px;width:220px;height:220px;border-radius:50%;background:${G};display:flex;align-items:center;justify-content:center;font:700 130px Inter;color:${K}`, '✓') + t(`left:60px;top:440px;${ub(150, W)}`, '04/04') + t(`left:60px;top:650px;${ub(90, G, 300)}`, 'Décider.')), 4)],
    ]
  }

  /* W8 — La frise */
  R.W8 = (d) => {
    const I = '#F4EEE4', N = '#0D082E', C = '#C8875A', P = '#CFC6B8'
    const bo = (s, c, st = 'normal', w = 700) => `font:${st} ${w} ${s}px/1 'Bodoni Moda';color:${c}`
    const out = (s, c) => `font:700 ${s}px/1 'Bodoni Moda';color:transparent;-webkit-text-stroke:3px ${c}`
    const Y = 760
    const line = (c, w = 3240, ticks = []) => A(`left:0;width:${w}px;top:${Y}px;height:6px;background:${c}`) + Array.from({ length: Math.floor(w / 120) + 1 }, (_, i) => A(`left:${i * 120}px;top:${Y - (i % 5 ? 10 : 24)}px;width:3px;height:${i % 5 ? 26 : 54}px;background:${c}`)).join('') + ticks.map(([x, n]) => A(`left:${x - 30}px;top:${Y - 27}px;width:60px;height:60px;border-radius:50%;background:${C};border:8px solid ${I};box-sizing:border-box`) + t(`left:${x - 30}px;top:${Y + 60}px;${mo(24, C)};letter-spacing:.2em;white-space:nowrap`, n)).join('')
    const tl = (bg, fg, inner, n) => tile(bg, nz(0.03) + inner + line(fg, 1080, n ? [[540, n]] : []))
    return [
      span(I, nz(0.03) + t(`left:120px;top:300px;${bo(250, N)}`, 'Tiziana Caci') + t(`left:126px;top:${Y + 140}px;${mo(28, N)};letter-spacing:.2em`, ROLE.toUpperCase()) + t(`left:126px;top:${Y + 220}px;${bo(64, C, 'italic', 400)}`, 'The Whole Picture') + cut(d, 'studio-marine', 'left:2180px;top:170px;width:960px') + line(N, 3240, [[160, 'REPÈRE 01']])),
      span(N, t(`left:120px;top:200px;${out(380, I)}`, '2026') + t(`left:130px;top:${Y + 120}px;width:1000px;font:500 40px/1.45 Inter;color:${I}`, 'Réception obligatoire des factures électroniques pour toutes les entreprises.') + cut(d, 'studio-vert-reflexion', 'left:1200px;top:250px;width:860px') + t(`left:2200px;top:200px;${out(380, C)}`, '2027') + t(`left:2210px;top:${Y + 120}px;width:940px;font:500 40px/1.45 Inter;color:${I}`, 'Émission obligatoire pour les PME.<br><span style="font:400 28px \'IBM Plex Mono\';color:#a9a6c8">SOURCE : IMPOTS.GOUV.FR</span>') + line(I, 3240, [[260, '1ER SEPT. 2026'], [2340, '1ER SEPT. 2027']])),
      [tl(I, N, ph(d, 'bibliotheque-ordinateur', 'left:0;right:0;top:0;height:700px', '40% 35%') + t(`left:80px;top:${Y + 120}px;${bo(64, N, 'italic', 400)}`, 'Au bureau.'), 'REPÈRE 03'), tl(P, N, t(`left:80px;right:80px;top:150px;${bo(84, N)}`, 'Je préfère comprendre le problème') + t(`left:80px;right:80px;top:${Y + 120}px;${bo(66, C, 'italic', 400)}`, 'avant de chercher la solution.'), ''), tl(I, N, ph(d, 'fenetre-ronde-contre-jour', 'left:0;right:0;top:0;height:700px', '50% 40%') + t(`left:80px;top:${Y + 120}px;${bo(64, N, 'italic', 400)}`, 'Contre-jour.'), 'REPÈRE 04')],
      span(I, nz(0.03) + t(`left:120px;top:180px;width:1200px;${bo(96, N)}`, Q1) + t(`left:2180px;top:${Y + 110}px;width:960px;${bo(82, C, 'italic', 400)}`, QQ) + cut(d, 'studio-vert-bras-croises', 'left:1380px;top:220px;width:820px', 'drop-shadow(0 30px 40px rgba(0,0,0,.25))') + line(N, 3060, [[300, 'REPÈRE 05']]) + A(`left:3050px;top:${Y - 30}px;width:0;height:0;border-top:33px solid transparent;border-bottom:33px solid transparent;border-left:60px solid ${N}`)),
    ]
  }

  /* W9 — L’organigramme */
  R.W9 = (d) => {
    const W = '#FEFEFE', K = '#111114', N = '#0D082E', S = '#D4B98C'
    const is = (s, c = K) => `font:400 ${s}px/1.05 'Instrument Serif';color:${c}`
    const sg = (s, c = K) => `font:500 ${s}px/1.1 'Space Grotesk';color:${c};letter-spacing:.06em`
    const box = (x, y, w, h, txt, c = K, fill = 'transparent', tc = c) => A(`left:${x}px;top:${y}px;width:${w}px;height:${h}px;border:5px solid ${c};background:${fill};box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;${sg(34, tc)}`, txt)
    const hl = (x, y, w, c = K) => A(`left:${x}px;top:${y}px;width:${w}px;height:5px;background:${c}`)
    const vl = (x, y, h, c = K) => A(`left:${x}px;top:${y}px;width:5px;height:${h}px;background:${c}`)
    const node = (k, x, y, r, c = K) => A(`left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:50%;border:6px solid ${c};overflow:hidden;box-sizing:border-box;background:#F1F1F3`, cut(d, k, `left:${r * 0.1}px;top:${r * 0.08}px;width:${r * 0.8}px`, 'none'))
    return [
      span(W, node('studio-marine', 1220, 110, 800) + vl(1617, 910, 120) + hl(540, 1030, 2160) + vl(540, 1030, 70) + vl(1617, 1030, 70) + vl(2697, 1030, 70) + box(240, 1100, 600, 160, 'LA SITUATION') + box(1320, 1100, 600, 160, 'LE PROJET') + box(2400, 1100, 600, 160, 'LA STRUCTURE') + t(`left:120px;top:180px;${is(200)}`, 'Tiziana<br>Caci') + t(`left:126px;top:640px;${sg(30)}`, ROLE.toUpperCase()) + t(`left:2300px;top:200px;width:840px;${is(110, N)}`, '<i>The Whole Picture</i>')),
      span(N, t(`left:120px;top:200px;width:1400px;${is(150, W)}`, 'Une structure doit servir un projet,') + t(`left:120px;top:760px;${is(120, S)}`, '<i>pas l’inverse.</i>') + box(1700, 220, 640, 200, 'PROJET', W, W, N) + vl(2017, 420, 360, W) + A(`left:1992px;top:400px;width:0;height:0;border-left:28px solid transparent;border-right:28px solid transparent;border-bottom:44px solid ${W}`) + t(`left:2050px;top:560px;${sg(30, S)}`, 'SERT') + box(1700, 780, 640, 200, 'STRUCTURE', W) + cut(d, 'studio-vert-bras-croises', 'left:2420px;top:300px;width:780px')),
      [tile(W, box(90, 90, 900, 1080, '') + ph(d, 'bibliotheque-sourire', 'left:115px;top:115px;width:850px;height:1030px', '50% 30%') + t(`left:90px;bottom:100px;${sg(28)}`, 'NŒUD 01 · AU BUREAU')), tile('#F1F1F3', t(`left:90px;right:90px;top:200px;${is(112)}`, Q3) + box(90, 1080, 900, 160, 'PROBLÈME → SOLUTION')), tile(W, t(`left:90px;top:120px;${sg(26)}`, 'ACTUALITÉ') + t(`left:90px;right:90px;top:200px;${is(118)}`, 'Factures électroniques') + box(90, 560, 420, 150, 'RÉCEPTION<br>2026') + box(570, 560, 420, 150, 'ÉMISSION PME<br>2027', N, N, W) + t(`left:90px;right:90px;top:800px;font:500 32px/1.55 Inter;color:${K}`, ACT))],
      span(W, box(1320, 560, 600, 300, '', K, K, W) + t(`left:1320px;top:560px;width:600px;height:300px;display:flex;align-items:center;justify-content:center;${is(200, W)}`, '?') + [[300, 220], [300, 1120], [2400, 220], [2400, 1120]].map(([x, y]) => box(x, y, 540, 130, 'LE RESTE', '#8a8a92', 'transparent', '#8a8a92')).join('') + hl(840, 285, 480, '#8a8a92') + hl(840, 1185, 480, '#8a8a92') + hl(1920, 285, 480, '#8a8a92') + hl(1920, 1185, 480, '#8a8a92') + vl(1320, 285, 280, '#8a8a92') + vl(1320, 860, 330, '#8a8a92') + vl(1915, 285, 280, '#8a8a92') + vl(1915, 860, 330, '#8a8a92') + t(`left:300px;top:460px;width:960px;${is(96)}`, QQ) + cut(d, 'studio-marine-reflexion', 'left:2240px;top:380px;width:760px')),
    ]
  }

  /* W10 — La planche contact */
  R.W10 = (d) => {
    const K = '#111111', RD = '#D2452E', W = '#FEFEFE', G = '#2A2A2A'
    const be = (s, c = W) => `font:400 ${s}px/.95 'Bebas Neue';color:${c};letter-spacing:.01em`
    const holes = (y) => A(`left:0;right:0;top:${y}px;height:56px;background:repeating-linear-gradient(90deg,transparent 0 34px,#3a3732 34px 84px,transparent 84px 120px)`)
    const strip = (y, h) => A(`left:0;right:0;top:${y}px;height:${h}px;background:#1c1b19`) + holes(y + 22) + holes(y + h - 78)
    const fnum = (x, y, n) => t(`left:${x}px;top:${y}px;${mo(26, '#E8A04B')}`, n)
    const circle = (css, rot = -4) => A(`${css};border:10px solid ${RD};border-radius:50%;transform:rotate(${rot}deg);opacity:.9`)
    const frames = (y, list) => list.map(([x, w, inner], i) => A(`left:${x}px;top:${y + 110}px;width:${w}px;height:820px;overflow:hidden;background:${G}`, inner) + fnum(x, y + 950, `${12 + i}A ▸`)).join('')
    return [
      span(K, strip(120, 1180) + frames(120, [[90, 740, ph(d, 'studio-marine', 'inset:0', '50% 20%')], [880, 740, ph(d, 'studio-marine-reflexion', 'inset:0', '50% 20%')], [1670, 740, ph(d, 'studio-vert-reflexion', 'inset:0', '50% 20%')], [2460, 690, ph(d, 'studio-vert-bras-croises', 'inset:0', '50% 20%')]]) + circle('left:840px;top:190px;width:820px;height:960px', 3) + t(`left:1700px;top:1150px;font:400 90px/1 Allura;color:${RD}`, 'celle-ci') + t(`left:90px;top:30px;${be(80)}`, 'Tiziana Caci — ' + ROLE)),
      [tile(K, strip(140, 1160) + A(`left:70px;top:250px;width:940px;height:820px;background:${G}`, t(`left:60px;right:60px;top:70px;${be(116)}`, Q3)) + fnum(70, 1090, '16A ▸')), tile(K, strip(140, 1160) + A(`left:70px;top:250px;width:940px;height:820px;overflow:hidden`, ph(d, 'bibliotheque-ordinateur', 'inset:0', '40% 35%')) + fnum(70, 1090, '17A ▸') + circle('left:40px;top:200px;width:1000px;height:920px', -3)), tile(K, strip(140, 1160) + A(`left:70px;top:250px;width:940px;height:820px;background:${G}`, t(`left:60px;right:60px;top:70px;${be(126)}`, Q2)) + fnum(70, 1090, '18A ▸'))],
      span(K, strip(120, 1180) + frames(120, [[90, 1000, A('inset:0;padding:60px', t(`left:60px;right:60px;top:60px;${be(120)}`, 'Factures électroniques') + t(`left:60px;right:60px;top:340px;font:500 34px/1.5 Inter;color:#cfcfcf`, ACT))], [1140, 980, ph(d, 'dejeuner-affaires', 'inset:0', '50% 30%')], [2170, 980, ph(d, 'salle-restaurant', 'inset:0', '50% 40%')]]) + t(`left:1160px;top:30px;font:400 90px/1 Allura;color:${RD}`, 'à vérifier')),
      span(K, strip(120, 1180) + frames(120, [[90, 2020, t(`left:80px;right:80px;top:110px;${be(220)}`, `Qu’est-ce que cela change pour <span style="color:${RD}">le reste</span> ?`)], [2170, 980, ph(d, 'fenetre-ronde-contre-jour', 'inset:0', '50% 40%')]]) + circle('left:1100px;top:420px;width:1060px;height:440px', -3) + t(`left:90px;top:30px;${be(70, '#8a8a8a')}`, 'LA QUESTION SIGNATURE')),
    ]
  }

  window.DAR_POSTS = (d) => {
    if (!R[d.id]) return PREV(d)
    const out = []
    for (const row of R[d.id](d)) {
      if (row.span) for (let j = 0; j < 3; j++) out.push(`<div style="position:relative;width:1080px;height:1440px;overflow:hidden"><div style="position:absolute;left:${-1080 * j}px;top:0;width:3240px;height:1440px">${E.fr(row.span)}</div></div>`)
      else out.push(...row.map(E.fr))
    }
    return out
  }
})()
