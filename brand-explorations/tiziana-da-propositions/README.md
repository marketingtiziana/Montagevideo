# Tiziana — 10 propositions de DA (noir, blanc, gris, corporate, design)

Logique du feed de référence (formats récurrents, texte sur photo, alternance) déclinée en 10 grammaires : A Éditorial N&B · B Swiss corporate · C Noir premium · D Graphite studio · E Architecture gris · F Statement · G Bleu nuit corporate · H Split duotone · I Documentaire argentique · J Greige signature.

- `final-pdf/` : plaquette A4 paysage (28 pages) + aperçus
- `propositions/<id>-<slug>/` : 12 posts, avatar, stories à la une, mockup profil Instagram
- `document-source/` : `da.js` (les 10 DA), `visuals.js`, `book.js`

Régénérer : `cd document-source && node render-visuals.cjs all 1 && node render-visuals.cjs all 2 && node make-pdf.cjs`
