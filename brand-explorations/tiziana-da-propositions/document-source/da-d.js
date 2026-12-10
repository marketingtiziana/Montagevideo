/* Proposition D — Graphite studio : visuels complémentaires pour la plaquette complète.
   Même grammaire que les 12 posts (fond studio gris, détourage réel de Tiziana, mots géants Bebas Neue derrière elle). */
;(function () {
  const E = window.ENG, L = window.LIB, { A, T, box } = E, full = E.full
  const d = window.DAS.find((x) => x.id === 'D')
  d.sign = { name: 'Monogramme TC' }
  const W = '#FFFFFF', K = '#141414', G1 = '#a4a4a4', G2 = '#6a6a6a', G3 = '#4e4e4e'
  const bb = (s, c = W, extra = '') => `font:400 ${s}px/.86 'Bebas Neue';color:${c};${extra}`
  const i6 = (s, c = W, w = 600) => `font:${w} ${s}px/1.35 Inter;letter-spacing:.08em;text-transform:uppercase;color:${c}`
  const tx = (s, c = K, w = 500) => `font:${w} ${s}px/1.45 Inter;color:${c}`
  const studio = (x = 50, y = 40) => A(`inset:0;background:radial-gradient(90% 70% at ${x}% ${y}%,${G1},${G2} 70%,${G3})`) + L.noise({ alpha: 0.07, blend: 'soft-light', rgb: [0.5, 0.5, 0.5] })
  const sh = 'drop-shadow(0 40px 50px rgba(0,0,0,.45))'
  const cut = (k, css) => E.cut(d, k, css, sh)
  const ph = (k, css, pos = '50% 25%') => E.photo(d, k, css, pos)
  const tag = (s, css, bg = K, c = W) => T(`${css};padding:10px 20px 8px;background:${bg};${i6(20, c)}`, s)
  const mono = (s = 120, c = W, bg = 'transparent') => `<div style="width:${s}px;height:${s}px;background:${bg};display:flex;align-items:center;justify-content:center;border:${Math.max(2, s / 40)}px solid ${c};font:400 ${s * 0.62}px/1 'Bebas Neue';color:${c};letter-spacing:.02em;padding-top:${s * 0.08}px">TC</div>`
  const items = []
  const add = (out, w, h, html, scale = 1) => items.push({ out: 'plaquette-D-graphite-studio/visuels/' + out, w, h, html, scale })

  /* carrousel slides 2–5 */
  const S = [['01', 'QUELS FLUX,<br>QUELLES DEVISES ?', 'Vos besoins réels — clients, fournisseurs, pays — déterminent le type d’établissement adapté.'], ['02', 'OÙ ÊTES-VOUS RÉSIDENT,<br>OÙ EST LA SOCIÉTÉ ?', 'Les établissements regardent la cohérence entre votre résidence, la société et l’activité.'], ['03', 'POUVEZ-VOUS DOCUMENTER<br>VOTRE ACTIVITÉ ?', 'Contrats, factures, origine des fonds : la conformité fait partie de l’ouverture.']]
  S.forEach(([n, t, b], j) => add(`carrousel-${j + 2}.jpg`, 1080, 1440, box(1080, 1440, '#7a7a7a', studio(30, 30) + T(`left:40px;top:20px;${bb(620, 'rgba(255,255,255,.22)')}`, n) + T(`left:70px;right:70px;top:560px;${bb(140)}`, t) + A('left:70px;top:900px;width:120px;height:8px;background:#141414') + T(`left:70px;right:200px;top:960px;${tx(38)}`, b) + tag('Le brief international', 'left:70px;bottom:80px') + T(`right:70px;bottom:84px;${i6(22, K)}`, `${j + 2} / 5`))))
  add('carrousel-5.jpg', 1080, 1440, box(1080, 1440, K, T(`left:70px;top:200px;${i6(22, '#8a8a8a')}`, 'À retenir') + T(`left:70px;right:70px;top:280px;${bb(150)}`, 'UNE SOLUTION BANCAIRE<br>SE CHOISIT<br>À PARTIR DE') + T(`left:70px;top:820px;${bb(150, '#8a8a8a')}`, 'VOTRE SITUATION.') + T(`left:70px;right:240px;top:1120px;${tx(32, '#cfcfcf')}`, 'Chaque situation est différente : à analyser avec un professionnel compétent.') + A('right:70px;bottom:70px', mono(110))))

  /* reels supplémentaires */
  add('reel-2.jpg', 1080, 1920, box(1080, 1920, '#7a7a7a', studio() + tag('Reel', 'left:70px;top:290px') + T(`left:-20px;right:-20px;top:420px;text-align:center;${bb(300, 'rgba(255,255,255,.92)')}`, 'AVANT DE<br>PARTIR') + cut('voyage-valise', 'left:150px;top:700px;width:780px') + T(`left:70px;right:70px;top:1600px;text-align:center;${bb(96, K)};background:rgba(255,255,255,.92);padding:20px 0 10px`, 'TROIS QUESTIONS À SE POSER')))
  add('reel-3.jpg', 1080, 1920, box(1080, 1920, '#7a7a7a', studio() + tag('Reel', 'left:70px;top:290px') + T(`left:-20px;right:-20px;top:420px;text-align:center;${bb(300, 'rgba(255,255,255,.92)')}`, 'LA BANQUE<br>VÉRIFIE') + cut('bibliotheque-sourire', 'left:120px;top:820px;width:860px') + T(`left:70px;right:70px;top:1600px;text-align:center;${bb(96, K)};background:rgba(255,255,255,.92);padding:20px 0 10px`, 'CE QU’ELLE REGARDE VRAIMENT')))

  /* stories */
  add('story-1.jpg', 1080, 1920, box(1080, 1920, '#7a7a7a', studio() + cut('studio-vert-reflexion', 'left:160px;top:760px;width:860px') + T(`left:70px;right:70px;top:300px;${bb(200)}`, 'UNE QUESTION<br>SUR VOTRE PROJET') + A('left:120px;right:120px;top:1260px;background:#fff;border-radius:34px;padding:40px;box-shadow:0 30px 60px -20px rgba(0,0,0,.5)', `<div style="${i6(22, '#888')}">Posez votre question</div><div style="margin-top:24px;background:#eee;border-radius:20px;padding:30px;${tx(30, '#999')}">Écrivez ici…</div>`)))
  add('story-2.jpg', 1080, 1920, box(1080, 1920, K, ph('bibliotheque-ordinateur', 'inset:0', '40% 35%') + A('inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.75))') + tag('Coulisses', 'left:70px;top:200px') + T(`left:70px;right:70px;bottom:260px;${bb(180, 'rgb(255,255,255)')}`, 'AU BUREAU,<br>CE MATIN.')))
  add('story-3.jpg', 1080, 1920, box(1080, 1920, '#7a7a7a', studio() + T(`left:70px;top:260px;${i6(24, K)}`, 'Nouveau post') + A('left:140px;top:420px;width:800px;height:1066px;box-shadow:0 40px 80px -30px rgba(0,0,0,.7);transform:rotate(-3deg);overflow:hidden', `<img src="../propositions/D-graphite-studio/post-07.jpg" style="width:100%;height:100%">`) + A('left:0;right:0;bottom:200px;text-align:center', `<span style="display:inline-block;background:#fff;border-radius:40px;padding:22px 44px;${i6(24, K)}">Voir la publication ↗</span>`)))

  /* identité */
  add('avatar.jpg', 800, 800, box(800, 800, '#7a7a7a', studio(50, 30) + cut('studio-marine', 'left:40px;top:60px;width:720px', 'drop-shadow(0 20px 30px rgba(0,0,0,.4))')))
  ;['À PROPOS', 'CABINET', 'RÉFLEXIONS'].forEach((t, k) => add(`highlight-${k + 1}.jpg`, 300, 300, box(300, 300, k === 1 ? K : '#7a7a7a', (k === 1 ? '' : studio()) + A('inset:0;display:flex;align-items:center;justify-content:center', k === 0 ? mono(150) : `<div style="${bb(k === 1 ? 70 : 64)}">${t}</div>`))))
  add('banniere-linkedin.jpg', 1584, 396, box(1584, 396, '#7a7a7a', studio(70, 40) + T(`left:60px;top:40px;${bb(300, 'rgba(255,255,255,.92)')}`, 'THE REALITY') + cut('studio-marine', 'left:1060px;top:20px;width:420px') + T(`left:64px;bottom:40px;${bb(70, K)}`, 'BEHIND BUSINESS') + T(`left:500px;bottom:52px;${i6(18, K)}`, 'Tiziana Caci · Fondatrice & directrice de Fynovates')))
  const li = [['UNE STRUCTURE<br>DOIT SERVIR<br>UN PROJET,', 'PAS L’INVERSE.', 'studio-vert-bras-croises'], ['JE PRÉFÈRE<br>COMPRENDRE<br>LE PROBLÈME', 'AVANT DE CHERCHER LA SOLUTION.', 'studio-marine-reflexion'], ['FACTURES<br>ÉLECTRONIQUES', 'CE QUI CHANGE EN 2026 ET 2027.', 'restaurant-bras-croises']]
  li.forEach(([a, b, k], j) => add(`linkedin-post-${j + 1}.jpg`, 1200, 1200, box(1200, 1200, '#7a7a7a', studio() + T(`left:70px;top:90px;width:1060px;${bb(170)}`, a) + cut(k, 'left:560px;top:420px;width:720px') + T(`left:70px;top:${j === 2 ? 470 : 640}px;width:520px;${bb(84, K)}`, b) + tag(['Point de vue', 'Réflexion', 'Actualité'][j], 'left:70px;bottom:70px'))))
  add('wordmark-1.jpg', 1200, 700, box(1200, 700, '#7a7a7a', studio() + A('inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px', `<div style="${bb(230)}">TIZIANA CACI</div><div style="${i6(22, K)}">The reality behind business</div>`)))
  add('wordmark-2.jpg', 1200, 700, box(1200, 700, K, A('inset:0;display:flex;align-items:center;justify-content:center;gap:60px', `${mono(260)}<div style="${bb(150)}">TIZIANA<br>CACI</div>`)))
  add('wordmark-3.jpg', 1200, 700, box(1200, 700, W, A('inset:0;display:flex;align-items:center;justify-content:center', mono(320, K))))
  /* planche détourages */
  ;['studio-marine', 'studio-marine-reflexion', 'studio-vert-bras-croises', 'studio-vert-reflexion', 'studio-en-pied', 'bibliotheque-sourire', 'restaurant-bras-croises', 'voyage-valise'].forEach((k, j) => add(`detourage-${j + 1}.jpg`, 600, 800, box(600, 800, '#7a7a7a', studio() + cut(k, `left:${k === 'studio-en-pied' ? 150 : 40}px;top:${k === 'studio-en-pied' ? 40 : 120}px;${k === 'studio-en-pied' ? 'height:740px' : 'width:520px'}`))))
  /* construction en 3 calques */
  add('calque-1.jpg', 600, 800, box(600, 800, '#7a7a7a', studio()))
  add('calque-2.jpg', 600, 800, box(600, 800, '#7a7a7a', studio() + T(`left:-20px;right:-20px;top:120px;text-align:center;${bb(190, 'rgba(255,255,255,.92)')}`, 'THE<br>REALITY')))
  add('calque-3.jpg', 600, 800, box(600, 800, '#7a7a7a', studio() + T(`left:-20px;right:-20px;top:120px;text-align:center;${bb(190, 'rgba(255,255,255,.92)')}`, 'THE<br>REALITY') + cut('studio-marine-reflexion', 'left:60px;top:260px;width:480px') + T(`left:0;right:0;bottom:50px;text-align:center;${bb(56)}`, 'BEHIND BUSINESS')))
  /* à éviter */
  add('eviter-1.jpg', 600, 800, box(600, 800, '#7a7a7a', studio() + cut('studio-marine', 'left:40px;top:120px;width:520px') + T(`left:30px;right:30px;top:280px;text-align:center;${bb(150, W)}`, 'TIZIANA CACI')))
  add('eviter-2.jpg', 600, 800, box(600, 800, '#7a7a7a', studio() + T(`left:30px;right:30px;top:60px;${bb(64)}`, 'POURQUOI LA STRUCTURE QUE VOUS AVEZ CHOISIE IL Y A TROIS ANS NE CORRESPOND PEUT-ÊTRE PLUS À VOTRE ACTIVITÉ ACTUELLE NI À VOS PROJETS') + cut('studio-vert-reflexion', 'left:200px;top:440px;width:420px')))
  add('eviter-3.jpg', 600, 800, box(600, 800, '#c2783a', A('inset:0;background:radial-gradient(circle,#e09a5a,#a85a22)') + T(`left:30px;right:30px;top:80px;${bb(150, '#ffe14d')}`, 'FACTURES !!!') + cut('restaurant-bras-croises', 'left:80px;top:300px;width:480px', '')))

  window.D_ITEMS = items
})()
