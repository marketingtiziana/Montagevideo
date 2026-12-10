/* Comparatif A4 paysage — DA D en bleu Fynovates, touches de beige et de blanc */
;(function () {
  const V = window.PALS
  const fr = (t) => t.replace(/ ([?:!;»])/g, ' $1').replace(/« /g, '« ')
  const slug = (v) => `${v.id}-${v.name.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z]+/g, '-')}`
  const F = (v, f) => `../plaquette-D-fynovates/${slug(v)}/${f}`
  const P = (v, i) => F(v, `post-${String(i + 1).padStart(2, '0')}.jpg`)
  const pages = [], toc = []
  const page = (inner, o = {}) => {
    const n = pages.length + 1
    if (o.toc) toc.push({ n, t: o.toc })
    const foot = o.nofoot ? '' : `<div class="foot" style="color:#9a958c"><span>Tiziana Caci · DA D — bleu Fynovates</span><span>${o.label ? o.label + ' · ' : ''}${String(n).padStart(2, '0')}</span></div>`
    pages.push(`<section class="page" style="${o.style || ''}">${fr(inner)}${foot}</section>`)
  }
  const im = (src, css = '', cls = 'r') => `<img class="${cls}" src="${src}" style="${css}">`
  const BB = (s, c = '#1A1A1A') => `font:400 ${s}pt/.9 'Bebas Neue';color:${c};letter-spacing:.01em`
  const kick = (t, c = '#8a857c') => `<div class="kick" style="color:${c}">${t}</div>`
  const h1 = (t, s = 36) => `<div style="${BB(s)};margin-top:3mm">${t}</div>`
  const strip = (v, h = 6) => `<div style="display:flex;height:${h}mm;border-radius:1mm;overflow:hidden">${[v.c3, v.c2, v.c1, v.word, v.text, v.tag].map((c) => `<span style="flex:1;background:${c}"></span>`).join('')}</div>`
  const sw = (v) => [['Fond', v.c2], ['Centre', v.c1], ['Bords', v.c3], ['Mots géants', v.word], ['Chutes', v.text], ['Étiquettes', v.tag]]
  const cell = (v, i) => `<div style="aspect-ratio:3/4;overflow:hidden"><img src="${P(v, i)}" style="width:100%;${i === 2 ? 'margin-top:-22%' : ''}"></div>`
  const grid = (v) => `<div class="grid" style="grid-template-columns:repeat(4,1fr);gap:.6mm">${Array.from({ length: 12 }, (_, i) => cell(v, i)).join('')}</div>`
  const FAM = ['Bleu + beige', 'Touches de blanc']

  page(`<div style="position:absolute;inset:0;background:#F3F1EC"></div><div style="position:relative;display:grid;grid-template-columns:96mm 1fr;gap:8mm;height:100%;align-items:center"><div>${kick('Proposition D · Graphite studio')}<div style="${BB(56)};margin-top:5mm">LE BLEU FYNOVATES,<br>VERSION DIRIGEANTE</div><p class="lead">Le bleu nuit du cabinet (#0D082E), relevé de touches de beige (#E7E4DD) ou de blanc : huit propositions sobres et professionnelles, sur la même grammaire.</p></div>
    <div class="grid" style="grid-template-columns:repeat(4,1fr);gap:2.5mm">${V.map((v) => `<div>${im(P(v, 0), 'width:100%')}<div style="font:600 6.4pt Inter;margin-top:1mm;color:#555">${v.id.toUpperCase()} · ${v.name}</div></div>`).join('')}</div></div>`, { nofoot: true })
  const tocIdx = pages.length
  page('__TOC__')
  page(`${kick('Les 8 propositions')}${h1('DEUX FAMILLES')}<div class="grid g2" style="margin-top:5mm;gap:6mm">${FAM.map((f) => `<div><div style="${BB(18)};border-bottom:.4mm solid #1A1A1A;padding-bottom:1.5mm">${f}</div>${V.filter((v) => v.family === f).map((v) => `<div style="margin-top:3mm">${strip(v, 9)}<div style="${BB(14)};margin-top:1.5mm">${v.id.toUpperCase()} · ${v.name}</div><p style="font-size:7.8pt;color:#555">${v.desc}</p></div>`).join('')}</div>`).join('')}</div>`, { toc: 'Les 8 propositions' })
  for (let s = 0; s < 8; s += 4) page(`${kick('Vue d’ensemble')}${h1(s ? 'TOUCHES DE BLANC' : 'BLEU + BEIGE')}<div class="grid g4" style="margin-top:4mm;gap:6mm">${V.slice(s, s + 4).map((v) => `<div>${grid(v)}<div style="${BB(14)};margin-top:2mm">${v.id.toUpperCase()} · ${v.name}</div></div>`).join('')}</div>`, s ? {} : { toc: 'Vue d’ensemble des feeds' })
  for (const v of V) page(`<div style="display:grid;grid-template-columns:86mm 1fr;gap:8mm"><div>${kick(`Palette ${v.id.toUpperCase()} · ${v.family}`)}${h1(v.name.toUpperCase(), 26)}<p style="margin-top:3mm">${v.desc}</p>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm;margin-top:5mm">${sw(v).map(([n, c]) => `<div><div class="r" style="height:12mm;background:${c};box-shadow:inset 0 0 0 .25mm rgba(0,0,0,.12)"></div><div style="font:600 7pt Inter;margin-top:1mm">${n}</div><div style="font:500 7pt Inter;color:#777">${c.toUpperCase()}</div></div>`).join('')}</div>
      <div style="display:grid;grid-template-columns:auto 1fr;gap:3mm;margin-top:4mm"><div>${im(F(v, 'profil-instagram.png'), 'height:72mm;width:auto', '')}</div><div style="display:grid;gap:2mm;align-content:start">${[F(v, 'banniere-linkedin.jpg'), F(v, 'carrousel-5.jpg')].map((s) => im(s, 'width:100%')).join('')}</div></div></div>
      <div class="grid g3" style="gap:4mm;align-content:start">${[0, 1, 6, 4, 8, 11].map((i) => im(P(v, i), 'width:100%', 'r sh')).join('')}</div></div>`, { toc: `${v.id.toUpperCase()} · ${v.name}`, label: v.name })
  const R = [['Nuit & lin', 'Bleu + beige', 'Institutionnel, cohérent avec le cabinet', '★★★★★', '★★★★', 'Peut sembler très « corporate »'], ['Nuit & sable doré', 'Bleu + beige', 'Premium, femme d’affaires', '★★★★★', '★★★★★', 'Doré à garder discret'], ['Lin & bleu nuit', 'Bleu + beige', 'Lumineux, élégant, corporate', '★★★★★', '★★★★', 'Moins d’impact en grille'], ['Nuit & bandeaux lin', 'Bleu + beige', 'Beige comme code de lecture', '★★★★', '★★★★', 'Moins chaleureux'], ['Nuit & blanc pur', 'Touches de blanc', 'Net, lumineux, haut de gamme', '★★★★★', '★★★★', 'Contraste fort, un peu froid'], ['Blanc éditorial & nuit', 'Touches de blanc', 'Rapport annuel, institutionnel', '★★★★★', '★★★', 'Peut manquer de chaleur'], ['Nuit, blanc & lin', 'Touches de blanc', 'Équilibré, chaleureux, trois couleurs', '★★★★★', '★★★★★', 'Trois couleurs à bien doser'], ['Gris perle & nuit', 'Touches de blanc', 'Doux, moderne, très lisible', '★★★★', '★★★', 'Proche des visuels du cabinet']]
  page(`${kick('Lecture')}${h1('COMPARAISON')}<table class="t" style="margin-top:4mm"><tr><th>Palette</th><th>Famille</th><th>Effet</th><th>Lisibilité</th><th>Différenciation</th><th>Risque</th></tr>${R.map((r, i) => `<tr><td><b>${V[i].id.toUpperCase()} · ${r[0]}</b></td>${r.slice(1).map((c) => `<td>${c}</td>`).join('')}</tr>`).join('')}</table><p class="cap" style="margin-top:2mm">Appréciations créatives pour lancer la discussion.</p>`, { toc: 'Comparaison' })
  page(`${kick('Recommandation')}${h1('NOTRE SÉLECTION')}<div class="grid g3" style="margin-top:6mm;gap:6mm">${[[1, 'La plus « femme d’affaires »', 'Nuit & sable doré : le bleu du cabinet, un beige chaud et un liseré fin. Premium sans ostentation.'], [6, 'Le meilleur équilibre', 'Nuit, blanc & lin : le blanc apporte la netteté, le beige la chaleur ; les trois couleurs du cabinet réunies.'], [2, 'La plus lumineuse', 'Lin & bleu nuit : fond clair, bleu en signature, posts « Point de vue » en bleu plein pour rythmer le feed.']].map(([i, t, x]) => `<div>${im(P(V[i], 0), 'width:100%', 'r sh')}<div style="${BB(16)};margin-top:3mm">${t}</div><p style="margin-top:1mm">${x}</p></div>`).join('')}</div>
    <div class="card" style="margin-top:5mm"><p><b>Cohérence avec Fynovates.</b> Le bleu nuit #0D082E est la couleur officielle du cabinet ; le beige #E7E4DD et le gris #F1F1F3 sont relevés sur les maquettes Fynovates (à valider). Tiziana partage le bleu du cabinet mais garde sa propre grammaire : mots géants, détourage, liseré.</p></div>`, { toc: 'Recommandation' })

  pages[tocIdx] = pages[tocIdx].replace('__TOC__', fr(`${kick('Sommaire')}${h1('CONTENU')}<div class="toc" style="margin-top:6mm;columns:2;column-gap:14mm">${toc.map((t) => `<div class="row"><span>${t.t}</span><i>${String(t.n).padStart(2, '0')}</i></div>`).join('')}</div>`))
  document.getElementById('book').innerHTML = pages.join('')
  document.fonts.ready.then(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {})))).then(() => (document.body.dataset.ready = '1'))
})()
