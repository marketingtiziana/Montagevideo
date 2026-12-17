# Extrait d'une minute : rapport de montage et contrôle

Fichier : `output/minute/video-minute.mp4`

- **Image :** 51,40 s, 1920x1080, 25 i/s, H.264 CRF 16, 1 285 images.
- **Son :** AAC 320 kb/s, -13,9 LUFS, plage de variation 3,5 LU, crête -1,5 dBTP.
- **Crédits Higgsfield dépensés :** **1 crédit** (Video Background Remover sur 56 s). Il n'y a ni plan généré par IA ni musique.

## Déroulé

| Temps | Plan | Ce qui se passe | Déclenché par |
|---|---|---|---|
| 0,00 | Caméra plein cadre | Étalonnage sombre et neutre, vignettage léger | « Quatrième étape » |
| 4,52 | Recadrage serré x1,10 | Masque la coupe de l'hésitation | « presque tout le monde néglige » |
| 6,52 | Sortie en zoom rapide | Schéma « Expatriations de rêve » vers « Cauchemars fiscaux » | « transforme » |
| 11,20 | Plongée zoom vers la caméra | Titre « La sortie de France », mot à mot, « sortie » surligné en sable | « La sortie de France » |
| 14,68 | Insert | Carte « Départ de France » : « Physiquement » coché, puis « Fiscalement » en alerte sable | « quitter la France physiquement… fiscalement » |
| 19,88 | Plongée zoom vers la caméra | Titre « Résidence fiscale française », « fiscale » surligné | « La résidence fiscale française » |
| 24,56 | Insert | Trois cartes : Ton foyer, Ton activité, Le centre de tes intérêts économiques. Mention « Article 4 B du CGI » | l'énumération |
| 29,08 | Schéma et caméra en vignette | Les cartes passent en colonne. Chaque « si… » allume la carte correspondante | « Si ta famille… si ton activité… si l'essentiel de ton patrimoine… » |
| 38,32 | La vignette s'agrandit en plein cadre | Compteur de 0 à « 10 000 km », puis « toujours imposable » | « tu peux vivre à 10 000 km » |
| 44,44 | Sortie en zoom rapide | « Avec à la clé », puis « Des années de redressement », « redressement » surligné | « Avec à la clé des années de redressement » |
| 48,24 | Caméra plein cadre | Elle termine sa phrase, puis fondu vers le marine | « quand l'administration s'en aperçoit » |

**Effets sonores :** whoosh sur les plongées zoom, pops sur les cartes, petits pops sur les cartes qui s'allument. Ils sont synthétisés par moi, donc libres de droits. Les coupes franches sont muettes.

## Contrôles

| Contrôle | Résultat |
|---|---|
| Synchro des lèvres, sur chacun des 9 segments | Décalage de +3 ms partout (encodeur AAC), soit 0,08 image. **Conforme** |
| Mots coupés, clics | Toutes les coupes tombent dans un silence (-43 à -46 dBFS au raccord, sauf sous les whoosh). Fondus de 8 ms. **Conforme** |
| Niveau de voix | -13,9 LUFS, plage de variation de 3,5 LU. **Conforme** |
| Orthographe des textes à l'écran | Relue mot à mot. **0 faute** |
| Visage, logo mural, carte | Aucun texte sur le visage. Les titres sont sous le menton. Le logo et la carte restent visibles, y compris dans la vignette. **Conforme** |
| Charte | Marine, noir, blanc, gris clair et sable uniquement. Police Inter, Black pour les titres. Coins arrondis, aucun contour de texte. **Conforme** |
| Transitions | Revue image par image : plongées zoom, sorties en zoom rapide, arrivée et agrandissement de la vignette, fondu final. **Conforme** |
| Juridique | Les trois critères correspondent à l'article 4 B du CGI. La mention « un seul critère suffit, sous réserve des conventions fiscales » est exacte. Aucun chiffre ou délai ajouté. **Conforme** |

## Comparaison avec la référence

| Mesure | Référence | Minute | Écart | Tolérance ±15 % |
|---|---|---|---|---|
| Coupes par minute | 13,1 | 11,7 (10 en 51,4 s) | -11 % | Conforme |
| Durée moyenne d'un plan | 4,26 s | 4,67 s | +10 % | Conforme |
| Durée médiane d'un plan | 3,83 s | 4,52 s | **+18 %** | **Hors tolérance** |
| Événements visuels par minute (chaque schéma compte pour 1) | 19 | 18,7 | -2 % | Conforme |
| Plus long passage sans événement | 4,4 s | 4,5 s si l'on compte les apparitions dans les graphismes, 5,4 s sinon | | À la limite |
| Part du temps en caméra plein cadre | 48 % | 46 % (plus 18 % en vignette) | | Conforme |
| Textes clés par minute | 3 | 3,5 | | Conforme |

**Écart restant :** la médiane des plans est à +18 %. Pour la ramener sous 15 %, il faudrait couper la vignette (9,2 s) en deux. La seule coupe possible tomberait entre deux « si… », au milieu de la phrase, ce que la règle 1 de la référence interdit (coupes en fin de phrase uniquement).

## Fichiers

- `video-minute.mp4` : la vidéo.
- `derush-minute.md` : transcription, coupes, vérification juridique.
- `rapport-minute.md` : ce rapport.
- `images/` : une image par nouvel effet.
