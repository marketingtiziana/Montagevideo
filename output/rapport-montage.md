# Rapport de montage et contrôle qualité

Fichier livré : `output/video-finale.mp4`. C'est la version v1 que tu as validée, réencodée à l'identique pour la livraison.

## Fiche technique

| Élément | Valeur |
|---|---|
| Image | 1920x1080, 25 i/s, H.264 High, CRF 16, 337 images (13,48 s) |
| Son | AAC 48 kHz, 320 kb/s demandés (l'encodeur en utilise environ 256 en moyenne, car la voix est mono dupliquée sur deux canaux) |
| Niveau | **-13,9 LUFS**, plage de variation 1,9 LU, crête -4,4 dBTP |
| Musique | **aucune**, comme dans la référence |
| Effets sonores | synthétisés par moi (pops, whoosh), donc libres de droits |
| Crédits Higgsfield dépensés | **0** |

## Contrôles

| Contrôle | Méthode | Résultat |
|---|---|---|
| Synchro des lèvres après chaque coupe | Corrélation de la voix livrée avec la voix source, segment par segment | Décalage de +3 ms sur les trois segments (corrélation 0,998 à 0,999), soit 0,08 image. Ce décalage constant vient de l'encodeur AAC. **Conforme** |
| Aucun mot coupé | Niveau mesuré à chaque point de coupe | -45 dBFS à 4,52 s (silence). À 11,20 s, la voix est silencieuse et seul le whoosh joue. La fin coupe 2 images avant « Compr… ». **Conforme** |
| Aucun clic | Fondus de 8 ms et recherche de sauts d'échantillon aux coupes | Aucun saut anormal aux raccords. **Conforme** |
| Niveau de voix constant | EBU R128 | Plage de variation de 1,9 LU. **Conforme** |
| Sous-titres | Relecture | Pas de sous-titres intégraux (règle de la référence). Textes à l'écran : « Expatriations de rêve », « Cauchemars fiscaux », « La sortie de France ». Orthographe et accents vérifiés. **0 faute** |
| Texte jamais sur le visage | Contrôle image par image de 6,72 s à la fin | Le titre est sous le menton, sur les mains et le micro. Les tuiles sont sur la bibliothèque et la table. Ni le logo mural ni la carte ne sont couverts. **Conforme** |
| Aucun élément de la référence | Inventaire | Graphismes, icônes et sons sont tous faits maison. Le seul logo est le logo officiel du décor. **Conforme** |
| Charte Fynovates | Inventaire | #0D082E, #0F0A13, #FFFFFF, #F1F1F3, #E7E4DD. Police Inter uniquement, Black pour le titre. Coins arrondis, aucun contour de texte, aucun tiret long. **Conforme** |
| Passages à effet | Revue image par image : punch, sortie zoom, insert, plongée zoom, titre, fondu final | Aucun artefact, aucun bord visible, aucune image noire. **Conforme** |

## Comparaison avec la référence

| Mesure | Référence | Montage | Écart | Tolérance ±15 % |
|---|---|---|---|---|
| Coupes par minute | 13,1 | 13,4 (3 coupes en 13,48 s) | +2 % | Conforme |
| Durée médiane d'un plan | 3,83 s | 3,38 s | -12 % | Conforme |
| Durée moyenne d'un plan | 4,26 s | 3,37 s | **-21 %** | **Hors tolérance** |
| Événements visuels par minute (le schéma compte pour 1) | 19 | 22,3 (5 événements) | **+17 %** | **Hors tolérance** |
| Événements visuels par minute (chaque carte compte pour 1) | 19 | 31,2 (7 événements) | **+64 %** | **Hors tolérance** |
| Plus long passage sans événement | 4,4 s | 2,0 s | | Conforme à la règle (au plus 4,5 s) |
| Part du temps en caméra plein cadre | 48 % | 67 % | | Non soumis à la tolérance |

**Pourquoi deux mesures sont hors tolérance :**

- **Durée moyenne d'un plan.** Sur 13,5 s, une coupe de plus ou de moins fait bouger la moyenne d'environ 1 s. Avec 2 coupes au lieu de 3, la moyenne passerait à 4,5 s (conforme), mais les coupes par minute tomberaient à 8,9, soit -32 %. Il n'existe pas de nombre entier de coupes qui satisfasse les deux mesures en même temps sur cette durée.
- **Événements par minute.** Chaque événement vaut 4,5 par minute sur 13,5 s. Pour rester entre 16 et 22 par minute, il faut exactement 4 événements, en comptant le schéma comme un seul. Le montage en a 5, car les tuiles d'icônes sur « France » s'ajoutent au titre. Les retirer ramènerait la mesure à 17,8 par minute (-6 %).

## Fichiers

- `video-finale.mp4` : la vidéo livrée.
- `derush.md` : transcription corrigée et liste des coupes.
- `rapport-son.md` : partie 1, le son.
- `style-reference.md` : partie 2, l'analyse de la référence.
- `rapport-montage.md` : ce rapport.
- `montage_v1_effets/` : une image par type d'effet.
