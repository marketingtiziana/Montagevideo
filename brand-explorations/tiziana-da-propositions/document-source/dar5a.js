/* 10 DA « personnalité des affaires et des médias » dans la lignée V2 (dossier) / V3 (point de contrôle) :
   matières (velours, cuir, marbre, papier coton, bois, plâtre, papier journal), dorure, typographies éditoriales de luxe. */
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
  const tile = (bg, inner) => `<div style="position:relative;width:1080px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>`
  const span = (bg, inner) => ({ span: `<div style="position:relative;width:3240px;height:1440px;overflow:hidden;background:${bg}">${inner}</div>` })
  const ph = (d, k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const sh = 'drop-shadow(0 40px 60px rgba(0,0,0,.5))'
  const cut = (d, k, css, s = sh) => E.cut(d, k, css, s)
  const X = E.tex
  /* matières */
  const GOLDG = 'linear-gradient(115deg,#8a6a35 0%,#e9d39a 26%,#b48a45 44%,#f6e6b6 60%,#9a7438 78%,#d8bd7d 100%)'
  const gold = `background:${GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent`
  const leather = (c) => A(`inset:0;background:${c}`) + L.noise({ alpha: 0.22, freq: 0.85, oct: 3, blend: 'multiply', rgb: [0.3, 0.25, 0.2] }) + L.relief({ alpha: 0.35, freq: 0.22, scale: 1.1, light: '#fff' }) + A('inset:0;background:radial-gradient(80% 90% at 50% 40%,rgba(255,255,255,.06),rgba(0,0,0,.35))')
  const cotton = (c = '#F3EDE4') => X.paper(c, 0.32)
  const marble = (c = '#EAD6C8') => X.travertine(c)
  const plaster = (c = '#ECDDD2') => X.plaster(c, 0.35)
  const newsprint = (c = '#F1E6DC') => A(`inset:0;background:${c}`) + L.noise({ alpha: 0.09, freq: 0.7, oct: 3, blend: 'multiply' }) + L.film(0.05)
  const grain = (a = 0.08) => L.film(a)
  const stitch = (c, ins = 42) => A(`inset:${ins}px;border:3px dashed ${c};border-radius:24px;opacity:.55`)
  const halftone = A('inset:0;background-image:radial-gradient(rgba(0,0,0,.35) 30%,transparent 32%);background-size:9px 9px;mix-blend-mode:multiply;opacity:.45')
  const mo = (s, c) => `font:400 ${s}px/1.45 'Tenor Sans';color:${c};letter-spacing:.24em`
  const ten = (s, c, ls = '.24em') => `font:400 ${s}px/1.3 'Tenor Sans';color:${c};letter-spacing:${ls}`
  const gar = (s, c, st = 'normal', w = 400) => `font:${st} ${w} ${s}px/1.12 'EB Garamond';color:${c}`
  const dm = (s, c, st = 'normal') => `font:${st} 400 ${s}px/1.02 'DM Serif Display';color:${c}`
  const cin = (s, c, w = 600, ls = '.18em') => `font:${w} ${s}px/1.1 Cinzel;color:${c};letter-spacing:${ls}`
  const ita = (s, c, ls = '.02em') => `font:400 ${s}px/1 Italiana;color:${c};letter-spacing:${ls}`
  const glo = (s, c) => `font:400 ${s}px/1.02 Gloock;color:${c}`
  const mono = { f: 'grayscale(1) contrast(1.1) brightness(1.04)' }
  const warm = { f: 'grayscale(1) sepia(.22) contrast(1.06) brightness(1.04)' }
  const col = { f: 'saturate(.88) contrast(1.05) brightness(1.02)' }
  const nat = { f: 'saturate(.78) contrast(1.06) brightness(1.02)' }

  const D = (window.DAR_Z = [
    { id: 'Z1', fam: 'Dossier', slug: 'la-couverture', name: 'La couverture', grade: col, pal: [['Velours denim', '#0B162B'], ['Peau clair', '#EDC9B4'], ['Ivoire', '#F3EDE4'], ['Or', '#D5AB74']],
      logic: 'Chaque ligne est composée comme une couverture de magazine de personnalité : son nom en titre de une, Tiziana devant le titre, ses phrases en accroches. Fond velours, détails dorés.', typo: 'DM Serif Display (titre de une) · EB Garamond · Tenor Sans',
      spec: ["font:400 30pt/1 'DM Serif Display'", 'TIZIANA CACI', "font:italic 400 15pt 'EB Garamond';color:#EDC9B4", 'The Whole Picture — n° 01'], risk: 'Le code « couverture » ne doit jamais faire croire à une vraie parution : aucun nom de média, aucune mention de presse.' },
    { id: 'Z2', fam: 'Dossier', slug: 'le-porte-documents', name: 'Le porte-documents', grade: col, pal: [['Cuir denim', '#1B2747'], ['Dorure', '#D5AB74'], ['Papier coton', '#F3EDE4'], ['Encre', '#0B162B']],
      logic: 'Le dossier V2 en version maison de luxe : cuir marine surpiqué, monogramme TC doré à chaud, feuilles de papier coton glissées dans le porte-documents.', typo: 'Cinzel (dorure) · EB Garamond · Tenor Sans',
      spec: ['font:600 26pt/1 Cinzel;letter-spacing:.18em;' + 'background:' + 'linear-gradient(115deg,#8a6a35,#e9d39a,#b48a45,#f6e6b6,#9a7438);-webkit-background-clip:text;color:transparent', 'TIZIANA CACI', "font:italic 400 16pt 'EB Garamond'", 'Je préfère comprendre le problème…'], risk: 'La dorure doit rester rare (monogramme, filets) pour rester élégante et non ostentatoire.' },
    { id: 'Z3', fam: 'Contrôle', slug: 'marbre-et-laiton', name: 'Marbre & laiton', grade: col, pal: [['Marbre', '#EAD6C8'], ['Laiton', '#C0955F'], ['Nuit', '#0B162B'], ['Pierre', '#D9B8A4']],
      logic: 'Le point de contrôle V3 gravé dans la matière : grands chiffres romains I à IV gravés dans le marbre, plaques de laiton pour les étapes et les phrases.', typo: 'Cinzel (gravure) · EB Garamond italique · Tenor Sans',
      spec: ['font:400 30pt/1 Cinzel;letter-spacing:.2em', 'I · II · III · IV', "font:italic 400 17pt 'EB Garamond'", 'Voir. Vérifier. Comprendre. Décider.'], risk: 'Très institutionnel : il faut des photos chaleureuses pour ne pas paraître figé.' },
    { id: 'Z4', fam: 'Dossier', slug: 'l-entretien', name: 'L’entretien', grade: col, pal: [['Papier couché', '#F5EEE7'], ['Encre', '#111114'], ['Nuit', '#0B162B'], ['Beige peau', '#E0A88C']],
      logic: 'Le profil se lit comme un grand entretien de presse : questions en capitales, réponses tirées de ses phrases validées, citation exergue géante, portrait pleine page.', typo: 'Gloock (titres) · EB Garamond (texte) · Tenor Sans (questions)',
      spec: ["font:400 30pt/1 Gloock", 'Tiziana Caci', "font:400 11pt 'Tenor Sans';letter-spacing:.2em", 'Q. PAR OÙ COMMENCEZ-VOUS ?'], risk: 'Les questions sont des propositions éditoriales : les réponses doivent rester mot pour mot ses phrases validées.' },
    { id: 'Z5', fam: 'Contrôle', slug: 'la-scene', name: 'La scène', grade: col, pal: [['Noir scène', '#151618'], ['Lumière', '#F3E2D6'], ['Nuit', '#0B162B'], ['Or', '#D5AB74']],
      logic: 'Le registre de la prise de parole : scène sombre, douche de lumière sur Tiziana, phrases projetées comme sur un écran de conférence. La personnalité publique.', typo: 'Tenor Sans (lettrage large) · DM Serif Display italique',
      spec: ["font:400 22pt 'Tenor Sans';letter-spacing:.3em", 'TIZIANA CACI', "font:italic 400 20pt 'DM Serif Display';color:#F3E2D6", 'The Whole Picture'], risk: 'Aucune conférence ne doit être sous-entendue sans source : le décor reste abstrait.' },
    { id: 'Z6', fam: 'Dossier', slug: 'la-maison', name: 'La maison', grade: col, pal: [['Lin rosé', '#E8CDBD'], ['Velours nuit', '#0B162B'], ['Or', '#D5AB74'], ['Ivoire', '#F7F1EA']],
      logic: 'Le code d’une maison de luxe : monogramme TC géant doré qui traverse la ligne, toile de lin, velours bleu nuit, filets d’or. Très peu de mots, beaucoup de matière.', typo: 'Italiana (monogramme) · Cinzel · EB Garamond italique',
      spec: ["font:400 40pt/1 Italiana", 'T · C', "font:600 11pt Cinzel;letter-spacing:.3em", 'TIZIANA CACI'], risk: 'Le plus « luxe » : le cabinet fiscal doit rester lisible dans les textes.' },
    { id: 'Z7', fam: 'Contrôle', slug: 'la-une', name: 'La une', grade: col, pal: [['Papier journal', '#F1E6DC'], ['Encre', '#141414'], ['Nuit', '#0B162B'], ['Gris trame', '#8C8C8C']],
      logic: 'Le profil comme la une d’un quotidien économique dont le titre est son concept, The Whole Picture : filets, colonnes, photos tramées, l’actualité sourcée en manchette.', typo: 'Gloock (titres) · EB Garamond (colonnes) · Tenor Sans',
      spec: ["font:400 28pt/1 Gloock", 'The Whole Picture', "font:400 12pt 'EB Garamond'", 'Factures électroniques : 2026, 2027'], risk: 'Le titre est son concept, jamais un vrai journal ; les contenus restent sourcés.' },
    { id: 'Z8', fam: 'Contrôle', slug: 'le-sceau', name: 'Le sceau', grade: col, pal: [['Papier coton', '#F4ECE3'], ['Cire nuit', '#233159'], ['Ruban', '#2E3A5C'], ['Or', '#D5AB74']],
      logic: 'Chaque pièce validée est scellée : cachets de cire bleu nuit au monogramme TC, rubans de soie, papier coton. Le point de contrôle en version solennelle.', typo: 'EB Garamond · Cinzel (sceaux) · Tenor Sans',
      spec: ["font:500 italic 22pt 'EB Garamond'", 'Une structure doit servir un projet', 'font:600 13pt Cinzel;letter-spacing:.3em', 'SCELLÉ · T C'], risk: 'Le sceau évoque l’officiel : à réserver aux phrases signature, pas à chaque post.' },
    { id: 'Z9', fam: 'Dossier', slug: 'le-bureau-de-direction', name: 'Le bureau de direction', grade: col, pal: [['Noyer', '#3B2A1E'], ['Sous-main cuir', '#1B2747'], ['Papier', '#F3EDE4'], ['Laiton', '#D5AB74']],
      logic: 'Le dossier V2 posé sur son bureau de direction : noyer, sous-main en cuir, carte de visite, tirages photo, dossier marqué The Whole Picture.', typo: 'EB Garamond · Tenor Sans · Allura (annotation)',
      spec: ["font:400 26pt/1 'EB Garamond'", 'Tiziana Caci', "font:400 10pt 'Tenor Sans';letter-spacing:.25em", 'FONDATRICE & DIRECTRICE · FYNOVATES'], risk: 'Les objets doivent rester peu nombreux et plausibles : un bureau, pas un décor.' },
    { id: 'Z10', fam: 'Contrôle', slug: 'la-galerie', name: 'La galerie', grade: col, pal: [['Plâtre', '#ECDDD2'], ['Cadre noir', '#141414'], ['Nuit', '#0B162B'], ['Lumière', '#FFF6E2']],
      logic: 'The Whole Picture comme une exposition : portraits encadrés sous lumière de galerie, cartels, phrases en lettrage mural sur plâtre. Regarder l’ensemble.', typo: 'Italiana (lettrage mural) · EB Garamond (cartels) · Tenor Sans',
      spec: ["font:400 30pt/1 Italiana", 'The Whole Picture', "font:italic 400 13pt 'EB Garamond'", 'Tiziana Caci — portrait, studio'], risk: 'Beaucoup de blanc : la force vient des photos, il en faut d’excellentes.' },
  ])
  D.forEach((d) => { d.bio = ['Fondatrice & directrice de @fynovates', 'The reality behind business.']; d.ring = d.pal[0][1]; d.bg = d.pal[0][1] })
  const R = {}

  /* Y1 — La couverture */
  R.Z1 = (d) => {
    const N = '#0B162B', C = '#EDC9B4', I = '#F3EDE4'
    const vel = (c = N) => X.velvet(c) + A('inset:0;background:radial-gradient(70% 80% at 50% 35%,rgba(60,95,160,.3),transparent 70%)') + grain(0.06)
    const line = (k, txt, css, s = 54) => t(`${css}`, `<div style="${ten(22, C)}">${k}</div><div style="${gar(s, I, 'italic')};margin-top:14px">${txt}</div>`)
    const drop = (txt, c = N) => `<span style="float:left;${dm(260, c)};line-height:.8;margin:14px 22px 0 0">${txt[0]}</span>${txt.slice(1)}`
    return [
      span(N, vel() + t(`left:0;right:0;top:70px;text-align:center;white-space:nowrap;${dm(420, C)};letter-spacing:.02em`, 'TIZIANA CACI') + cut(d, 'denim-portrait', 'left:1150px;top:300px;width:960px') + t(`left:110px;top:90px;${ten(24, C)}`, 'N° 01') + line('THE WHOLE PICTURE', 'Fondatrice &amp; directrice<br>de Fynovates', 'left:120px;top:760px;width:900px', 70) + line('POINT DE VUE', '« Une structure doit servir un projet, pas l’inverse. »', 'left:2260px;top:760px;width:860px', 62) + A('left:120px;right:120px;bottom:110px;height:2px;background:#D5AB74;opacity:.6')),
      [tile(N, ph(d, 'bibliotheque-sourire', 'inset:0', '50% 30%') + A('inset:0;background:linear-gradient(180deg,rgba(13,8,46,.0) 50%,rgba(13,8,46,.85))') + grain(0.08) + t(`left:80px;right:80px;bottom:110px;${dm(86, I)}`, 'Au bureau,<br><i>à la bibliothèque.</i>')), tile(I, cotton(I) + t(`left:90px;top:120px;${ten(22, '#9A6E58')}`, 'RÉFLEXION') + t(`left:90px;right:90px;top:230px;${gar(84, N)}`, drop(Q3))), tile(N, ph(d, 'restaurant-bras-croises', 'inset:0', '50% 25%') + A('inset:0;background:linear-gradient(180deg,rgba(13,8,46,.0) 50%,rgba(13,8,46,.85))') + grain(0.08) + t(`left:80px;right:80px;bottom:110px;${dm(86, I)}`, 'Entre deux<br><i>rendez-vous.</i>'))],
      span(N, vel('#142039') + t(`left:120px;top:140px;${ten(24, C)}`, 'L’ACTUALITÉ') + t(`left:120px;top:220px;width:1100px;${dm(150, I)}`, 'Factures électroniques') + t(`left:124px;top:620px;width:980px;${gar(46, '#D6DCEA')}`, ACT) + cut(d, 'studio-marine-reflexion', 'left:1240px;top:260px;width:860px') + t(`left:2260px;top:260px;width:860px;${dm(110, C, 'italic')}`, QQ) + t(`left:2260px;bottom:120px;${ten(22, C)}`, 'LA QUESTION SIGNATURE')),
      [tile(I, cotton(I) + t(`left:90px;top:120px;${ten(22, '#9A6E58')}`, 'POINT DE VUE') + t(`left:90px;right:90px;top:230px;${gar(80, N)}`, drop(Q4))), tile(N, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + A('inset:0;background:linear-gradient(180deg,rgba(13,8,46,.0) 50%,rgba(13,8,46,.85))') + grain(0.08) + t(`left:80px;right:80px;bottom:110px;${dm(86, I)}`, 'En<br><i>déplacement.</i>')), tile(N, vel() + t(`left:90px;right:90px;top:300px;${dm(120, C)}`, '« Avant de choisir une structure, il faut comprendre la situation. »') + t(`left:90px;bottom:110px;${ten(22, C)}`, 'TIZIANA CACI'))],
    ]
  }

  /* Y2 — Le porte-documents */
  R.Z2 = (d) => {
    const LE = '#1B2747', P = '#F3EDE4', N = '#0B162B'
    const mono2 = (x, y, r) => A(`left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:50%;border:6px solid #C0955F;box-shadow:inset 0 4px 8px rgba(0,0,0,.5),0 2px 0 rgba(255,255,255,.08)`, t(`inset:0;display:flex;align-items:center;justify-content:center;${cin(r * 0.36, '', 400, '.06em')};${gold}`, 'TC'))
    const sheet = (css, inner, rot = 0) => A(`${css};box-shadow:0 40px 70px -30px rgba(0,0,0,.8);transform:rotate(${rot}deg);overflow:hidden`, cotton(P) + inner)
    const corner = (css) => A(`${css};width:120px;height:120px;background:${GOLDG};clip-path:polygon(0 0,100% 0,0 100%)`)
    return [
      span(LE, leather(LE) + stitch('#D5AB74') + mono2(300, 360, 520) + t(`left:1180px;top:300px;${cin(120, '', 600)};${gold}`, 'TIZIANA<br>CACI') + t(`left:1186px;top:640px;${ten(30, '#E7C3AE')}`, ROLE.toUpperCase()) + A('left:1186px;top:740px;width:700px;height:3px;background:' + GOLDG) + t(`left:1186px;top:800px;${gar(70, '#EDC9B4', 'italic')}`, 'The Whole Picture') + cut(d, 'denim-portrait', 'left:2240px;top:220px;width:920px')),
      span(LE, leather(LE) + stitch('#D5AB74') + sheet('left:160px;top:170px;width:1900px;height:1100px', t(`left:110px;top:100px;${ten(24, '#9A6E58')}`, 'NOTE · RÉFLEXION') + t(`left:110px;right:140px;top:200px;${gar(126, N)}`, Q3) + t(`left:110px;bottom:100px;${cin(26, '#9A6E58')}`, 'T · C'), -0.8) + corner('left:160px;top:170px;transform:rotate(-0.8deg)') + cut(d, 'studio-marine-reflexion', 'left:2240px;top:300px;width:860px')),
      [tile(LE, leather(LE) + sheet('left:90px;top:110px;width:900px;height:1220px', t(`left:80px;top:90px;${ten(22, '#9A6E58')}`, 'ACTUALITÉ') + t(`left:80px;right:80px;top:170px;${gar(108, N)}`, 'Factures électroniques') + t(`left:80px;right:90px;top:560px;${gar(42, N)}`, ACT), 1)), tile(LE, leather(LE) + stitch('#D5AB74') + A('left:130px;top:170px;width:820px;height:1100px;padding:22px;background:' + GOLDG + ';box-sizing:border-box;box-shadow:0 30px 50px -20px rgba(0,0,0,.8)', ph(d, 'bibliotheque-ordinateur', 'inset:22px', '40% 35%'))), tile(LE, leather(LE) + sheet('left:90px;top:110px;width:900px;height:1220px', t(`left:80px;top:90px;${ten(22, '#9A6E58')}`, 'POINT DE VUE') + t(`left:80px;right:80px;top:200px;${gar(116, N)}`, Q2), -1))],
      span(LE, leather(LE) + stitch('#D5AB74') + sheet('left:150px;top:180px;width:1250px;height:1080px', t(`left:100px;top:100px;${ten(24, '#9A6E58')}`, 'RÉFLEXION') + t(`left:100px;right:100px;top:200px;${gar(96, N)}`, Q4), 1) + cut(d, 'restaurant-bras-croises', 'left:1380px;top:240px;width:880px') + t(`left:2300px;top:300px;width:820px;${gar(100, '#EDC9B4', 'italic')}`, QQ) + mono2(2300, 900, 300)),
    ]
  }

  /* Y3 — Marbre & laiton */
  R.Z3 = (d) => {
    const N = '#0B162B', BR = '#C0955F'
    const eng = (s, a = 0.32) => `font:400 ${s}px/1 Cinzel;color:rgba(70,55,35,${a});text-shadow:0 3px 0 rgba(255,255,255,.75),0 -2px 1px rgba(0,0,0,.18);letter-spacing:.02em`
    const plaque = (css, inner) => A(`${css};background:${GOLDG};box-shadow:inset 0 0 0 3px rgba(255,255,255,.35),inset 0 0 0 12px rgba(120,90,40,.25),0 30px 50px -20px rgba(0,0,0,.45);border-radius:6px`, L.noise({ alpha: 0.12, freq: 1.2, blend: 'multiply' }) + inner)
    const pt = (s, c = '#3A2A12') => `font:600 ${s}px/1.15 Cinzel;color:${c};letter-spacing:.08em;text-shadow:0 1px 0 rgba(255,255,255,.5)`
    const row = (bg, num, word, k, css, plaqueTxt, sub, dark) => span(bg, (dark ? X.stone('#1B1A2A') : marble()) + t(`left:60px;top:30px;${dark ? 'font:400 1100px/1 Cinzel;color:rgba(255,255,255,.06)' : eng(1100)}`, num) + t(`left:140px;top:240px;${gar(190, dark ? '#F1E9D8' : N, 'italic')}`, word) + cut(d, k, css) + plaque('left:2220px;top:260px;width:900px;height:auto;padding:60px 60px 70px', `<div style="${pt(26)};opacity:.8">POINT DE CONTRÔLE ${num}</div><div style="${pt(54)};margin-top:30px">${plaqueTxt}</div>`) + t(`left:2230px;top:1060px;width:880px;${gar(44, dark ? '#D9D2C2' : '#4a4030', 'italic')}`, sub))
    return [
      row('#EAD6C8', 'I', 'Voir.', 'denim-portrait', 'left:1180px;top:200px;width:920px', 'TIZIANA CACI', ROLE + '. The Whole Picture.'),
      row('#EAD6C8', 'II', 'Vérifier.', 'studio-marine-reflexion', 'left:1220px;top:260px;width:860px', 'JE PRÉFÈRE COMPRENDRE LE PROBLÈME', 'avant de chercher la solution.', true),
      row('#EAD6C8', 'III', 'Comprendre.', 'restaurant-bras-croises', 'left:1260px;top:250px;width:820px', 'FACTURES ÉLECTRONIQUES', ACT),
      row('#EAD6C8', 'IV', 'Décider.', 'restaurant-bras-croises', 'left:1200px;top:230px;width:900px', 'UNE STRUCTURE DOIT SERVIR UN PROJET, PAS L’INVERSE.', QQ, true),
    ]
  }

  /* Y4 — L’entretien */
  R.Z4 = (d) => {
    const P = '#F5EEE7', K = '#111114', N = '#0B162B', S = '#E0A88C'
    const pap = () => X.paper(P, 0.18) + grain(0.04)
    const qa = (q, r, s = 64) => `<div style="${ten(26, '#6b675f', '.16em')};text-transform:uppercase">Q. ${q}</div><div style="${gar(s, K)};margin-top:30px"><span style="${glo(s * 1.1, N)}">R.</span> ${r}</div>`
    return [
      span(P, pap() + ph(d, 'denim-portrait', 'left:0;top:0;width:1620px;height:1440px', '50% 18%') + grain(0.07) + t(`left:1760px;top:150px;${ten(26, '#6b675f')}`, 'ENTRETIEN') + t(`left:1750px;top:230px;${glo(250, K)}`, 'Tiziana<br>Caci') + A(`left:1760px;top:770px;width:1360px;height:3px;background:${K}`) + t(`left:1760px;top:820px;width:1320px;${gar(62, K, 'italic')}`, ROLE + ' — The Whole Picture.') + t(`left:1760px;bottom:110px;${ten(22, '#6b675f')}`, 'QUESTIONS : PROPOSITION ÉDITORIALE · RÉPONSES : SES MOTS')),
      [tile(P, pap() + t('left:90px;right:90px;top:150px', qa('Par où commencez-vous ?', Q1, 66))), tile(K, ph(d, 'table-reflexion', 'inset:0', '50% 35%') + grain(0.08)), tile(P, pap() + t('left:90px;right:90px;top:150px', qa('Et quand la structure existe déjà ?', Q2, 72)))],
      span(P, pap() + t(`left:90px;top:-60px;${glo(900, S)};opacity:.5`, '«') + t(`left:300px;top:260px;width:1700px;${gar(150, K, 'italic')}`, Q3) + t(`left:306px;top:1110px;${ten(24, '#6b675f')}`, '— TIZIANA CACI') + cut(d, 'studio-marine-reflexion', 'left:2200px;top:300px;width:860px', 'drop-shadow(0 30px 40px rgba(0,0,0,.25))')),
      [tile(P, pap() + t('left:90px;right:90px;top:150px', qa('Une même solution pour tous ?', Q4, 64))), tile(K, ph(d, 'fenetre-ronde-lecture', 'inset:0', '50% 35%') + grain(0.08)), tile(N, grain(0.06) + t(`left:90px;top:150px;${ten(26, S, '.16em')}`, 'SA QUESTION') + t(`left:90px;right:90px;top:280px;${glo(132, '#F5EEE7')}`, QQ))],
    ]
  }

  /* Y5 — La scène */
  R.Z5 = (d) => {
    const K = '#151618', LI = '#F3E2D6', G = '#D5AB74'
    const stage = (x = '50%') => A(`inset:0;background:${K}`) + A(`inset:0;background:radial-gradient(28% 70% at ${x} 0%,rgba(255,240,210,.32),transparent 70%),radial-gradient(40% 18% at ${x} 92%,rgba(255,240,210,.18),transparent 70%)`) + grain(0.09)
    const screen = (css, inner) => A(`${css};background:#13121C;box-shadow:0 0 120px rgba(244,233,210,.12),inset 0 0 0 2px rgba(244,233,210,.12)`, inner)
    return [
      span(K, stage('50%') + cut(d, 'denim-portrait', 'left:1150px;top:160px;width:940px') + t(`left:130px;top:220px;${ten(110, LI, '.22em')}`, 'TIZIANA<br>CACI') + t(`left:136px;top:560px;${ten(26, G)}`, ROLE.toUpperCase()) + t(`left:2280px;top:240px;${ten(26, G)}`, 'PRISE DE PAROLE') + t(`left:2270px;top:320px;width:860px;${dm(130, LI, 'italic')}`, 'The Whole Picture')),
      span(K, stage('80%') + screen('left:120px;top:160px;width:2000px;height:1120px', t(`left:120px;right:140px;top:220px;${dm(150, LI)}`, Q1) + t(`left:120px;bottom:90px;${ten(22, G)}`, 'TIZIANA CACI · FYNOVATES')) + cut(d, 'studio-marine-reflexion', 'left:2260px;top:300px;width:860px')),
      [tile(K, ph(d, 'studio-marine-reflexion', 'inset:0', '50% 20%') + A('inset:0;background:radial-gradient(70% 60% at 50% 30%,transparent,rgba(9,8,15,.75))') + grain(0.1)), tile(K, stage('50%') + t(`left:90px;right:90px;top:320px;${dm(118, LI)}`, Q2) + t(`left:90px;bottom:120px;${ten(22, G)}`, 'POINT DE VUE')), tile(K, ph(d, 'salle-restaurant', 'inset:0', '50% 40%') + A('inset:0;background:radial-gradient(70% 60% at 50% 30%,transparent,rgba(9,8,15,.75))') + grain(0.1))],
      span(K, stage('62%') + t(`left:120px;top:260px;width:1500px;${dm(190, LI, 'italic')}`, QQ) + t(`left:126px;bottom:130px;${ten(24, G)}`, 'LA QUESTION SIGNATURE') + cut(d, 'denim-portrait', 'left:1650px;top:200px;width:960px') + t(`left:2620px;top:900px;width:520px;${gar(44, '#E2C3B1', 'italic')}`, Q4)),
    ]
  }

  /* Y6 — La maison */
  R.Z6 = (d) => {
    const LN = '#E8CDBD', N = '#0B162B', I = '#F7F1EA'
    const lin = () => X.linen(LN) + grain(0.04)
    const vel = () => X.velvet(N) + A('inset:0;background:radial-gradient(70% 80% at 50% 35%,rgba(60,95,160,.28),transparent 70%)') + grain(0.05)
    const rule = (css) => A(`${css};height:3px;background:${GOLDG}`)
    const frame = (k, pos) => A('left:150px;top:170px;width:780px;height:1100px;padding:16px;background:' + GOLDG + ';box-sizing:border-box;box-shadow:0 30px 50px -24px rgba(0,0,0,.5)', A('inset:16px;background:' + I + ';padding:40px;box-sizing:border-box', ph(d, k, 'inset:40px', pos)))
    return [
      span(LN, lin() + t(`left:0;right:0;top:-40px;text-align:center;white-space:nowrap;${ita(1500, '', '-.02em')};${gold};opacity:.95`, 'TC') + cut(d, 'denim-portrait', 'left:1160px;top:260px;width:940px') + t(`left:120px;bottom:130px;${cin(34, N, 600, '.4em')}`, 'TIZIANA CACI') + t(`right:120px;bottom:130px;${gar(44, N, 'italic')}`, ROLE)),
      [tile(N, vel() + rule('left:90px;width:200px;top:220px') + t(`left:90px;right:90px;top:300px;${gar(94, '#EDC9B4', 'italic')}`, Q3)), tile(LN, lin() + frame('bibliotheque-sourire', '50% 30%')), tile(LN, lin() + rule('left:90px;width:200px;top:220px') + t(`left:90px;right:90px;top:300px;${gar(104, N)}`, Q2))],
      span(N, vel() + t(`left:130px;top:200px;${cin(28, '#D5AB74', 600, '.4em')}`, 'L’ACTUALITÉ') + t(`left:124px;top:290px;width:1100px;${ita(170, '#F3E2D6')}`, 'Factures électroniques') + rule('left:130px;width:400px;top:720px') + t(`left:130px;top:780px;width:980px;${gar(46, '#D6DCEA')}`, ACT) + cut(d, 'studio-marine-reflexion', 'left:1240px;top:260px;width:860px') + t(`left:2260px;top:300px;width:860px;${ita(120, '', '0')};${gold}`, 'The Whole Picture') + t(`left:2260px;top:900px;width:860px;${gar(54, '#EDC9B4', 'italic')}`, QQ)),
      [tile(LN, lin() + frame('voyage-valise-fenetre', '50% 40%')), tile(N, vel() + t(`left:0;right:0;top:380px;text-align:center;${ita(520, '')};${gold}`, 'TC') + t(`left:0;right:0;top:1040px;text-align:center;${cin(30, '#EDC9B4', 600, '.4em')}`, 'FYNOVATES')), tile(LN, lin() + rule('left:90px;width:200px;top:220px') + t(`left:90px;right:90px;top:300px;${gar(90, N)}`, Q4))],
    ]
  }

  /* Y7 — La une */
  R.Z7 = (d) => {
    const P = '#F1E6DC', K = '#141414', N = '#0B162B'
    const pap = () => newsprint(P)
    const hr = (y, w = 6, x = 100, r = 100) => A(`left:${x}px;right:${r}px;top:${y}px;height:${w}px;background:${K}`)
    const tram = (k, css, pos) => A(`${css};overflow:hidden`, ph(d, k, 'inset:0', pos) + halftone)
    const col = (s = 40) => `font:400 ${s}px/1.42 'EB Garamond';color:${K};text-align:justify;hyphens:auto`
    return [
      span(P, pap() + hr(110, 3) + hr(124, 9) + t(`left:0;right:0;top:170px;text-align:center;white-space:nowrap;${glo(300, K)}`, 'The Whole Picture') + hr(500, 9) + hr(518, 3) + t(`left:100px;top:545px;${ten(24, K)}`, 'PAR TIZIANA CACI') + t(`right:100px;top:545px;${ten(24, K)}`, ROLE.toUpperCase()) + tram('denim-portrait', 'left:100px;top:640px;width:1500px;height:700px', '50% 18%') + t(`left:1700px;top:650px;width:1440px;${glo(96, K)}`, '« Avant de choisir une structure, il faut comprendre la situation. »') + t(`left:1700px;top:1180px;${ten(22, '#555')}`, 'TRIBUNE · SES MOTS')),
      span(P, pap() + t(`left:100px;top:110px;${ten(26, K)}`, 'ACTUALITÉ · FISCALITÉ DES ENTREPRISES') + hr(160, 4) + t(`left:100px;top:200px;width:3040px;${glo(170, K)}`, 'Factures électroniques : 2026, puis 2027') + hr(600, 3) + t(`left:100px;top:650px;width:960px;${col(44)}`, ACT) + tram('restaurant-bras-croises', 'left:1160px;top:650px;width:900px;height:680px', '50% 25%') + t(`left:2160px;top:650px;width:980px;${col(46)}`, '<b>Sa question.</b> ' + QQ + '<br><br><b>Sa méthode.</b> The Whole Picture.')),
      [tile(P, pap() + hr(120, 4, 80, 80) + t(`left:80px;top:160px;${ten(22, K)}`, 'TRIBUNE') + t(`left:80px;right:80px;top:240px;${glo(96, K)}`, Q3) + hr(1240, 2, 80, 80)), tile(P, pap() + tram('bibliotheque-sourire', 'left:80px;top:120px;right:80px;height:1060px', '50% 30%') + t(`left:80px;top:1210px;right:80px;${gar(38, K, 'italic')}`, 'Tiziana Caci, fondatrice et directrice de Fynovates.')), tile(P, pap() + hr(120, 4, 80, 80) + t(`left:80px;top:160px;${ten(22, K)}`, 'POINT DE VUE') + t(`left:80px;right:80px;top:240px;${glo(104, K)}`, Q2) + hr(1240, 2, 80, 80))],
      span(P, pap() + hr(110, 9) + t(`left:100px;top:170px;width:1600px;${glo(160, K)}`, QQ) + hr(700, 3, 100, 1600) + t(`left:100px;top:750px;width:1500px;${col(54)}`, Q4) + A('left:1700px;top:110px;width:3px;height:1220px;background:' + K) + cut(d, 'restaurant-bras-croises', 'left:1900px;top:210px;width:900px', 'drop-shadow(0 20px 30px rgba(0,0,0,.2))')),
    ]
  }

  /* Y8 — Le sceau */
  R.Z8 = (d) => {
    const P = '#F4ECE3', W = '#233159', RB = '#2E3A5C', N = '#0B162B'
    const pap = () => cotton(P)
    const seal = (x, y, r = 260) => A(`left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:47% 53% 50% 50% / 52% 48% 52% 48%;background:radial-gradient(circle at 38% 32%,#4A5A86,${W} 55%,#08101F);box-shadow:0 12px 24px rgba(0,0,0,.35),inset 0 -8px 16px rgba(0,0,0,.4),inset 0 8px 12px rgba(255,255,255,.12)`, A(`inset:${r * 0.14}px;border-radius:50%;border:4px solid rgba(255,255,255,.14);box-shadow:inset 0 3px 6px rgba(0,0,0,.4)`) + t(`inset:0;display:flex;align-items:center;justify-content:center;font:600 ${r * 0.3}px Cinzel;color:#3a4a74;text-shadow:0 -2px 1px rgba(0,0,0,.5),0 2px 1px rgba(255,255,255,.18)`, 'TC'))
    const ribbon = (css) => A(`${css};background:linear-gradient(90deg,${RB},#45547E 50%,${RB});box-shadow:0 6px 12px rgba(0,0,0,.25)`)
    return [
      span(P, pap() + ribbon('left:0;right:0;top:640px;height:90px') + seal(1440, 520, 360) + t(`left:130px;top:170px;${gar(210, N)}`, 'Tiziana Caci') + t(`left:136px;top:430px;${cin(30, N, 600, '.3em')}`, ROLE.toUpperCase()) + t(`left:136px;top:860px;width:1100px;${gar(80, '#5a5148', 'italic')}`, 'The Whole Picture') + cut(d, 'denim-portrait', 'left:2160px;top:200px;width:960px', 'drop-shadow(0 30px 40px rgba(0,0,0,.3))')),
      [tile(P, pap() + t(`left:90px;top:130px;${cin(24, '#7a6e5e', 600, '.3em')}`, 'PIÈCE SCELLÉE · I') + t(`left:90px;right:90px;top:230px;${gar(96, N)}`, Q3) + ribbon('left:0;right:0;top:1120px;height:70px') + seal(720, 1030, 250)), tile(N, ph(d, 'bibliotheque-ordinateur', 'inset:0', '40% 35%') + grain(0.06)), tile(P, pap() + t(`left:90px;top:130px;${cin(24, '#7a6e5e', 600, '.3em')}`, 'PIÈCE SCELLÉE · II') + t(`left:90px;right:90px;top:230px;${gar(104, N)}`, Q2) + ribbon('left:0;right:0;top:1120px;height:70px') + seal(110, 1030, 250))],
      span(P, pap() + A('left:120px;top:150px;width:1700px;height:1140px;border:3px solid rgba(13,8,46,.25)', t(`left:80px;top:80px;${cin(26, '#7a6e5e', 600, '.3em')}`, 'ACTE · ACTUALITÉ') + t(`left:80px;top:170px;width:1500px;${gar(140, N)}`, 'Factures électroniques') + t(`left:80px;top:500px;width:1480px;${gar(52, N)}`, ACT) + t(`left:80px;top:850px;width:1500px;${gar(64, '#5a5148', 'italic')}`, QQ)) + ribbon('left:1960px;top:0;width:80px;height:1440px') + seal(1840, 1020, 320) + cut(d, 'studio-marine-reflexion', 'left:2260px;top:300px;width:860px', 'drop-shadow(0 30px 40px rgba(0,0,0,.3))')),
      [tile(N, ph(d, 'voyage-valise-fenetre', 'inset:0', '50% 40%') + grain(0.06)), tile(P, pap() + t(`left:90px;top:130px;${cin(24, '#7a6e5e', 600, '.3em')}`, 'PIÈCE SCELLÉE · III') + t(`left:90px;right:90px;top:230px;${gar(88, N)}`, Q4) + ribbon('left:0;right:0;top:1120px;height:70px') + seal(720, 1030, 250)), tile(W, X.velvet(W) + seal(330, 330, 420) + t(`left:90px;right:90px;top:900px;text-align:center;${cin(34, '#EDC9B4', 600, '.35em')}`, 'TIZIANA CACI') + t(`left:90px;right:90px;top:980px;text-align:center;${gar(44, '#C6CDDF', 'italic')}`, 'Fynovates'))],
    ]
  }

  /* Y9 — Le bureau de direction */
  R.Z9 = (d) => {
    const WD = '#3B2A1E', LE = '#1B2747', P = '#F3EDE4', N = '#0B162B'
    const wood = () => X.wood('#4A3424', '#2E2018') + A('inset:0;background:radial-gradient(80% 80% at 50% 40%,rgba(255,220,170,.08),rgba(0,0,0,.35))')
    const blot = (css) => A(`${css};border-radius:10px;overflow:hidden;box-shadow:0 30px 60px -20px rgba(0,0,0,.7);border:10px solid #2a1c12`, leather(LE))
    const sheet = (css, inner, rot = 0) => A(`${css};box-shadow:0 30px 50px -20px rgba(0,0,0,.6);transform:rotate(${rot}deg);overflow:hidden`, cotton(P) + inner)
    const print = (k, css, rot, pos) => A(`${css};background:#FAF5EF;padding:26px;box-sizing:border-box;box-shadow:0 26px 40px -16px rgba(0,0,0,.6);transform:rotate(${rot}deg)`, ph(d, k, 'inset:26px', pos))
    const card = (css, rot) => A(`${css};width:820px;height:470px;box-shadow:0 20px 30px -12px rgba(0,0,0,.6);transform:rotate(${rot}deg);overflow:hidden`, cotton('#FAF5EF') + t(`left:70px;top:90px;${gar(84, N)}`, 'Tiziana Caci') + t(`left:72px;top:210px;${ten(22, '#6b675f')}`, 'FONDATRICE & DIRECTRICE') + t(`left:72px;bottom:80px;${cin(30, N, 600, '.3em')}`, 'FYNOVATES'))
    return [
      span(WD, wood() + blot('left:260px;top:140px;width:2720px;height:1160px') + card('left:420px;top:360px', -4) + print('denim-portrait', 'left:1400px;top:220px;width:820px;height:1000px', 2, '50% 20%') + sheet('left:2340px;top:260px;width:560px;height:760px', t(`left:50px;top:60px;${ten(18, '#9A6E58')}`, 'NOTE') + t(`left:50px;right:40px;top:120px;font:400 92px/1 Allura;color:${N}`, 'The Whole Picture'), 5)),
      [tile(WD, wood() + sheet('left:90px;top:120px;width:900px;height:1200px', t(`left:80px;top:90px;${ten(22, '#9A6E58')}`, 'RÉFLEXION') + t(`left:80px;right:80px;top:190px;${gar(96, N)}`, Q3), -1.5)), tile(WD, wood() + print('bibliotheque-ordinateur', 'left:130px;top:170px;width:820px;height:1100px', 2, '40% 35%')), tile(WD, wood() + sheet('left:90px;top:120px;width:900px;height:1200px', t(`left:80px;top:90px;${ten(22, '#9A6E58')}`, 'POINT DE VUE') + t(`left:80px;right:80px;top:190px;${gar(104, N)}`, Q2), 1.2))],
      span(WD, wood() + A('left:180px;top:170px;width:1700px;height:1100px;background:#1B2747;border-radius:8px;box-shadow:0 30px 60px -20px rgba(0,0,0,.7)', leather('#1B2747') + A('left:120px;top:110px;width:820px;height:150px;border:3px solid #D5AB74;display:flex;align-items:center;justify-content:center', `<div style="${cin(40, '', 600, '.2em')};${gold}">THE WHOLE PICTURE</div>`)) + sheet('left:820px;top:380px;width:1360px;height:900px', t(`left:80px;top:80px;${ten(22, '#9A6E58')}`, 'ACTUALITÉ') + t(`left:80px;top:150px;${gar(110, N)}`, 'Factures électroniques') + t(`left:80px;right:80px;top:340px;${gar(46, N)}`, ACT), -2) + print('restaurant-bras-croises', 'left:2340px;top:200px;width:760px;height:1000px', 3, '50% 25%')),
      span(WD, wood() + blot('left:180px;top:150px;width:2880px;height:1140px') + sheet('left:320px;top:280px;width:1300px;height:900px', t(`left:80px;top:80px;${ten(22, '#9A6E58')}`, 'RÉFLEXION') + t(`left:80px;right:80px;top:170px;${gar(92, N)}`, Q4), -1) + A('left:1800px;top:330px;width:1100px;height:700px;box-shadow:0 20px 30px -12px rgba(0,0,0,.6);transform:rotate(3deg);overflow:hidden', cotton('#FAF5EF') + t(`left:80px;right:80px;top:120px;font:400 130px/1.05 Allura;color:${N}`, QQ) + t(`left:80px;bottom:70px;${ten(22, '#9A6E58')}`, 'T.C.'))),
    ]
  }

  /* Y10 — La galerie */
  R.Z10 = (d) => {
    const PL = '#ECDDD2', K = '#141414', N = '#0B162B'
    const wall = (x = '50%') => plaster(PL) + A(`inset:0;background:radial-gradient(30% 55% at ${x} 0%,rgba(255,246,226,.85),transparent 75%),linear-gradient(180deg,transparent 70%,rgba(0,0,0,.07))`)
    const framed = (k, css, pos, mat = 70) => A(`${css};background:${K};padding:22px;box-sizing:border-box;box-shadow:0 40px 60px -26px rgba(0,0,0,.55)`, A(`inset:22px;background:#FAF6F1;padding:${mat}px;box-sizing:border-box`, ph(d, k, `inset:${mat}px`, pos)))
    const cartel = (css, a, b, c) => A(`${css};width:460px;padding:36px 40px;background:#FAF6F1;box-shadow:0 8px 16px -6px rgba(0,0,0,.25)`, `<div style="${gar(40, K)}">${a}</div><div style="${gar(30, '#555', 'italic')};margin-top:10px">${b}</div><div style="${ten(18, '#777')};margin-top:22px">${c}</div>`)
    return [
      span(PL, wall('50%') + framed('denim-portrait', 'left:1060px;top:150px;width:1120px;height:1160px', '50% 18%', 80) + t(`left:140px;top:300px;${ita(180, N)}`, 'The Whole<br>Picture') + t(`left:146px;top:760px;${ten(26, '#555')}`, 'TIZIANA CACI') + cartel('left:2380px;top:820px', 'Tiziana Caci', ROLE, 'PORTRAIT · STUDIO')),
      [tile(PL, wall('50%') + framed('fenetre-ronde-lecture', 'left:150px;top:200px;width:780px;height:1000px', '50% 35%', 56) + cartel('left:150px;top:1240px', 'Lecture', 'Fenêtre ronde', 'N° 02')), tile(PL, wall('50%') + t(`left:100px;right:100px;top:300px;${ita(116, N, '.01em')}`, Q3)), tile(PL, wall('50%') + framed('bibliotheque-sourire', 'left:150px;top:200px;width:780px;height:1000px', '50% 30%', 56) + cartel('left:150px;top:1240px', 'Bibliothèque', 'Au bureau', 'N° 03'))],
      span(PL, wall('30%') + t(`left:140px;top:260px;width:1900px;${ita(150, N, '.01em')}`, Q1) + framed('restaurant-bras-croises', 'left:2240px;top:200px;width:860px;height:1060px', '50% 20%', 60)),
      [tile(PL, wall('50%') + framed('voyage-valise-fenetre', 'left:150px;top:200px;width:780px;height:1000px', '50% 40%', 56) + cartel('left:150px;top:1240px', 'En déplacement', 'Voyage', 'N° 07')), tile(N, X.velvet(N) + A('inset:0;background:radial-gradient(40% 60% at 50% 0%,rgba(255,246,226,.25),transparent 75%)') + t(`left:100px;right:100px;top:340px;${ita(130, '#F3E2D6', '.01em')}`, QQ)), tile(PL, wall('50%') + t(`left:100px;right:100px;top:300px;${ita(110, N, '.01em')}`, Q2))],
    ]
  }

  window.DARZ_POSTS = (d) => {
    const out = []
    for (const row of R[d.id](d)) {
      if (row.span) for (let j = 0; j < 3; j++) out.push(`<div style="position:relative;width:1080px;height:1440px;overflow:hidden"><div style="position:absolute;left:${-1080 * j}px;top:0;width:3240px;height:1440px">${E.fr(row.span)}</div></div>`)
      else out.push(...row.map(E.fr))
    }
    return out
  }
  window.DARZ_AVATAR = (d) => `<div style="position:relative;width:800px;height:800px;overflow:hidden;background:${d.bg}">${E.photo(d, 'denim-portrait', 'left:-60px;top:-30px;width:920px;height:1230px', '50% 12%')}</div>`
})()
