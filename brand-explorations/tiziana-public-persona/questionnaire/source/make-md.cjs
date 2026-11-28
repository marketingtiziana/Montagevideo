/* Builds an editable Markdown answer sheet from data.js (same content as the PDF). */
const fs = require('fs'), path = require('path')
global.window = {}
eval(fs.readFileSync(path.join(__dirname, 'data.js'), 'utf8'))
const Q = window.Q
const three = '\n   - **Moi aujourd’hui :** \n   - **Moi en public :** \n   - **Moi en devenir :** \n'
let md = '# Tiziana — Questionnaire d’exploration de la personnalité publique\n\nPour chaque question : **Moi aujourd’hui** (ce que je suis et fais naturellement), **Moi en public** (ce que je suis prête à montrer), **Moi en devenir** (ce que je souhaite développer). Donner des exemples et des situations vécues ; si une réponse est difficile, l’indiquer.\n'
for (const s of Q) {
  md += `\n---\n\n## ${s.n} — ${s.t}\n\n${s.intro ? `_${s.intro}_\n\n` : ''}`
  if (s.env) md += `### A. Environnements (1 à 5)\n\n| Environnement | Intérêt | Confort | Ambition |\n|---|---|---|---|\n${s.env.map((e) => `| ${e} | | | |`).join('\n')}\n\n### ${s.sub2}\n\n`
  if (s.sub) md += `### ${s.sub}\n\n`
  let n = 0
  for (const it of s.items || []) {
    if (Array.isArray(it)) { md += `\n### ${it[0]}\n\n`; continue }
    n++
    const lab = s.letters ? String.fromCharCode(64 + n) + '.' : s.complete ? '-' : n + '.'
    md += `${lab} ${it}${s.single ? '\n   \n' : three}`
  }
  if (s.scale) md += `\n### ${s.scale.title}\n\n| Dimension | 1 | 5 | Note |\n|---|---|---|---|\n${s.scale.rows.map(([a, b, c]) => `| ${a} | ${b} | ${c} | |`).join('\n')}\n\n`
  if (s.after) s.after.items.forEach((x, i) => (md += `${s.after.start + i}. ${x}${three}`))
  if (s.freq) md += `\n### C. Fréquence souhaitée\n\n${s.freq.map(([a, o]) => `- **${a}** : ${o.join(' / ')} → `).join('\n')}\n\nQuelles fréquences seraient stimulantes ? Lesquelles deviendraient une contrainte ?\n\n`
  if (s.stance) md += `\n### Intensité des prises de position (0 à 5)\n\n${s.stance.legend.map(([a, b]) => `- **${a}** : ${b}`).join('\n')}\n\n| Sujet | Note | Commentaire |\n|---|---|---|\n${s.stance.topics.map((t) => `| ${t} | | |`).join('\n')}\n\n`
  if (s.exercise) md += `\n**Exercice :** ${s.exercise}\n\n`
  if (s.last) md += `\n**Dernière question :** ${s.last}\n\n`
}
fs.writeFileSync(path.join(__dirname, '..', 'Tiziana-Questionnaire-reponses.md'), md)
console.log('ok', md.length)
