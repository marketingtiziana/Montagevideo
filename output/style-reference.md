# Analyse de la vidéo de référence

## Source analysée

- **Fichier** : l'enregistrement d'écran que tu m'as envoyé, de 59,58 s, en 2880x1540 à cadence variable (54 i/s en moyenne).
- **Méthode** : tout a été recalé à 60 i/s, puis mesuré à 1/60 s près.
- **Usage** : la vidéo sert uniquement à l'analyse. Aucune image, musique, police, logo ou élément graphique n'en sera repris dans le montage.

**Limites de la source**
- L'enregistrement coupe environ 5 % du bas de l'image (53 px sur 1080). Le compteur « 95 % » et son libellé sont tronqués. Toutes les positions sont données dans un repère 1920x1080, en partant du haut.
- Le son est celui de l'enregistrement d'écran (volume système). Sa loudness absolue (-26,8 LUFS) n'est donc pas exploitable. En revanche, les écarts relatifs (voix, blancs, effets) le sont.
- L'extrait correspond au **tout début de la vidéo**. La transcription commence par l'accroche : « Si vous utilisez encore Claude comme il y a 6 mois… ». La structure des 30 premières secondes est donc mesurée sur le vrai début.

Les 12 images annotées sont dans `style-reference/`.

## 1. Rythme

### Découpage plan par plan

| # | Début | Fin | Durée | Contenu | Entrée |
|---|---|---|---|---|---|
| 1 | 0,00 | 2,62 | 2,62 s | B-roll : interface du produit en carte 3D sur fond coloré | (début) |
| 2 | 2,62 | 7,02 | 4,40 s | Caméra + compteur « 95 % » | plongée zoom |
| 3 | 7,02 | 12,25 | 5,23 s | Page source en perspective + courbe animée | coupe franche |
| 4 | 12,25 | 14,40 | 2,15 s | Construction de logo sur fond uni | coupe franche |
| 5 | 14,40 | 16,75 | 2,35 s | Explosion d'icônes | coupe franche |
| 6 | 16,75 | 30,10 | 13,35 s | Caméra + titre clé + phrase-clé + punch-in | plongée zoom |
| 7 | 30,10 | 36,38 | 6,28 s | Caméra + 2 logos qui apparaissent | flash lumineux |
| 8 | 36,38 | 40,82 | 4,44 s | B-roll : page web, poussée lente | sortie zoom rapide |
| 9 | 40,82 | 42,15 | 1,33 s | Caméra | coupe franche |
| 10 | 42,15 | 44,15 | 2,00 s | Photo, mouvement lent | sortie zoom rapide |
| 11 | 44,15 | 45,90 | 1,75 s | Photo, mouvement lent | coupe franche |
| 12 | 45,90 | 50,03 | 4,13 s | Article source + surligneur | coupe franche |
| 13 | 50,03 | 53,55 | 3,52 s | Caméra | plongée zoom |
| 14 | 53,55 | 59,58 | 6,03 s et plus | Schéma + caméra en vignette | réduction en vignette |

### Chiffres clés

| Mesure | Valeur |
|---|---|
| Coupes (changements de plan) | **13 en 59,6 s, soit 13,1 par minute** |
| Durée moyenne d'un plan | **4,26 s** |
| Durée médiane d'un plan | **3,83 s** |
| Plan le plus court / le plus long | 1,33 s / 13,35 s (mais ce plan de 13 s porte 3 événements graphiques) |
| Événements visuels, coupes et habillages compris | **19 par minute**, soit **un toutes les 3,1 s** en moyenne |
| Plus long passage sans aucun nouvel événement | **4,4 s** (la page web de 36,4 à 40,8 s) |
| Part du temps à la caméra plein cadre | **48 %**. Le reste se partage entre B-roll, motion design et vignette. |
| Toutes les coupes tombent… | **en fin de phrase**, sur les silences entre phrases (écart de 0 à 0,12 s avec la fin du mot) |

### Évolution sur la minute

| Tranche | Plans | Durée moyenne | Caméra plein cadre |
|---|---|---|---|
| 0 à 17 s (accroche) | 5 | 3,35 s | 26 % |
| 17 à 30 s (promesse) | 1 | 13,35 s, avec 3 habillages | 100 % |
| 30 à 60 s (contexte) | 8 | 3,7 s | 38 % |

Le rythme est très dense pendant l'accroche, puis on reste sur le visage pendant la promesse : la vidéo crée le lien avec le présentateur à ce moment-là. Elle accélère de nouveau dès qu'il y a une preuve à montrer.

## 2. Structure des 30 premières secondes

| Temps | Phrase | Ce qu'on voit |
|---|---|---|
| 0 à 2,6 s | Accroche : « Si vous utilisez encore Claude comme il y a 6 mois » | Le produit lui-même, pas le visage |
| 2,6 à 7,0 s | Le chiffre choc : « vous ratez 95 % » | Visage + compteur qui monte jusqu'au chiffre |
| 7,0 à 12,3 s | La preuve : « la plus grosse mise à jour » | La page source, avec une courbe qui monte |
| 12,3 à 16,8 s | La promesse forte : « remplacer toutes vos applications » | Logo, puis explosion d'icônes : illustration littérale |
| 16,8 à 26 s | Le contenu de la vidéo : « 11 nouveautés », « comment en profiter » | Visage + titre clé + phrase-clé écrite |
| 26,2 à 30,1 s | Le teaser : « la 11e risque de changer à jamais… » | Punch-in x1,10 sur le visage, puis flash lumineux |

En résumé : une phrase égale une idée, et chaque idée reçoit son visuel. La première image de la vidéo n'est pas le visage.

## 3. Cadrage et zooms

Mesures faites en suivant les points fixes du décor, image par image.

- **Une seule valeur de plan** : plan taille serré centré, le visage occupe environ 30 % de la hauteur. Le sujet est centré horizontalement (0,52). Pas de deuxième caméra.
- **Plan de base** : échelle 1,00, sans mouvement. Aucun zoom lent permanent.
- **Punch-in d'emphase** : un seul dans l'extrait, à 26,15 s. Zoom de **x1,00 à x1,10 en 0,65 s**, avec une courbe ease-out (90 % du trajet en 0,35 s). Il est **calé sur le début de la phrase teaser** et maintenu jusqu'à la coupe.
- **Entrée en plongée zoom** : à 2,62, 16,75 et 50,03 s. L'image démarre à environ x2 à x3, floue, puis redescend à x1,00 en ease-out exponentiel :

| Temps après la coupe | Échelle |
|---|---|
| +0,30 s | x1,39 |
| +0,50 s | x1,10 |
| +0,70 s | x1,03 |

  Le retour au repos complet prend 0,7 à 1,1 s.
- **Sortie en zoom rapide** : à 36,2 et 41,93 s. L'échelle passe de x1,00 à x1,08 en 0,07 s, puis l'accélération et le flou radial durent jusqu'à la coupe, soit **0,2 s au total**.
- **Réduction en vignette** : à 53,3 s. L'échelle passe de x1,00 à x0,75 en 0,4 s (ease-in), puis l'image se loge dans un cadre à droite.

## 4. Textes et « sous-titres »

**Il n'y a pas de sous-titres intégraux.** Seuls les mots-clés et la promesse sont écrits, soit **3 textes en 60 s**.

| Élément | Taille (repère 1080p) | Position | Style | Animation | Durée |
|---|---|---|---|---|---|
| Compteur « 95 % » | chiffres d'environ 240 px | bas centre, sur le torse | blanc, dégradé vers transparent en bas | compte de 50 à 95 en 1,6 s (ease-out) | 4,1 s |
| Libellé « Réels / Capacités » | environ 40 px | sous le chiffre | 2 mots : 1er en blanc, 2e mot-clé en couleur | apparaît avec le compteur | 4,1 s |
| Titre « 11 Nouveautés » | environ 130 px (texte de 875 x 107 px) | centre, à 48 % de la hauteur, sous le visage | sans empattement géométrique, demi-gras, dégradé blanc vers couleur | apparition + 11 carrés arrondis flottants | 2,8 s |
| Phrase-clé « Comment en profiter au maximum » | environ 52 px (texte de 883 x 56 px) | bas centre, ligne de base à environ 92 % | blanc, halo sombre doux, aucun contour | **mot par mot** à l'entrée, **mot par mot à l'envers** à la sortie | 5,0 s |

- **Mots par ligne** : 1 à 5, sur une seule ligne. Jamais 2 lignes.
- **Mise en valeur** : un seul mot-clé par texte prend la couleur d'accent, en couleur unie ou en dégradé.
- **Le visage n'est jamais couvert** : tous les textes sont sous le menton.

## 5. Motion design

| Type | Occurrences | Durée | Entrée / sortie | Position |
|---|---|---|---|---|
| Compteur chiffré | 1 | 4,1 s | montée chiffrée / coupe | bas centre |
| Capture de page en perspective + courbe + pastilles | 1 | 5,2 s | coupe / coupe, pastilles en cascade (8,3 / 9,0 / 9,4 s) | plein écran |
| Construction de logo (symbole puis nom lettre à lettre) | 1 | 2,15 s | pop 0,15 s, puis écriture en 0,2 s | centre |
| Explosion d'icônes (environ 25) | 1 | 2,35 s | éclatement depuis le centre / zoom flou | plein écran |
| Titre clé + particules | 1 | 2,8 s | fondu et montée / dissolution | centre |
| Phrase-clé | 1 | 5,0 s | mot par mot / mot par mot à l'envers | bas |
| Icônes qui apparaissent dans le décor | 2 | 5,6 s et 4,1 s | pop d'échelle sur le mot dit / coupe | à gauche du sujet, dans l'espace vide |
| Surligneur sur document | 1 | 4,1 s | balayage gauche à droite (environ 0,6 s) | plein écran |
| Schéma en cartes + vignette caméra | 1 (en cours à la fin) | 6 s et plus | les cartes se placent une par une, environ toutes les 0,5 s | panneau à gauche, vignette à droite |

- **Fréquence** : 10 éléments de motion design par minute, sans compter les transitions.
- **Durée typique** : de 2 à 5 s. Chaque élément vit le temps de sa phrase.
- **Formes** : coins arrondis partout (rayon de 18 à 28 px), verre dépoli sur fond sombre, aucun contour sur les textes.

## 6. Incrustations

- **Derrière le sujet** : aucune incrustation entre la personne et le décor dans cet extrait. Les icônes du plan 7 sont posées **devant** le décor, dans la zone vide à gauche, sans passer derrière la personne.
- **Vignette caméra** : 390 x 595 px, coins arrondis d'environ 28 px, bordure 3 px dans la couleur d'accent, à 75 px du bord droit.
- **Fond des schémas** : uni #1A1A1A avec une grille fine. Panneau #3F3F3F semi-transparent, cartes #585858.

## 7. Transitions

| Type | Nombre | Durée | Usage |
|---|---|---|---|
| Coupe franche | 7 | 0 | entre deux B-roll, ou du B-roll vers la caméra quand le sujet change |
| Plongée zoom (entrée caméra) | 3 | 0,7 à 1,1 s | retour au visage après un B-roll |
| Sortie en zoom rapide | 2 | 0,2 s | du visage vers un B-roll |
| Flash lumineux | 1 | 0,4 s | changement de partie (fin de l'introduction) |
| Réduction en vignette | 1 | 0,5 s | passage à un schéma explicatif |
| Sortie en zoom flou des icônes | 1 | 0,25 s | fin de l'explosion d'icônes |

## 8. Son

- **Musique** : **aucune nappe musicale mesurable**. Les silences entre phrases descendent à **-54, -59 et -62 dB** (à 36,4, 45,8 et 12,1 s), alors que la voix tourne en moyenne à -30 dB. Une musique, même discrète, remplirait ces blancs.
- **Effets sonores** : oui, mais seulement sur certaines transitions :
  - pic à **-17 dB** sur le flash lumineux de 30,1 s ;
  - -23 dB à la plongée zoom de 16,75 s ;
  - -24 dB sur l'apparition d'une icône à 31,3 s.
- **Transitions muettes** : les coupes franches de 12,25, 36,38 et 45,9 s n'ont aucun effet sonore.
- **Voix** : continue, coupée serrée. Les silences entre phrases durent **0,08 à 0,22 s** (médiane de 0,12 s).

## 9. Étalonnage

| Mesure (image caméra) | Référence | Notre rush |
|---|---|---|
| Luminance médiane (0 à 255) | **34** (image très sombre) | 84 |
| Noirs (2 %) / hautes lumières (98 %) | 3 / 190 à 224 | 14 / 238 |
| Dominante rouge/bleu (R/B) | **2,9** (très chaude, tungstène) | 1,08 (neutre) |
| Saturation moyenne | 170 | 90 |

La référence est **sombre et très chaude** : lampes orange, noirs profonds, sujet détaché par la lumière. Les B-roll sont au contraire **clairs**, sur fond papier ou blanc. Ce contraste fait ressortir chaque insert.

## 10. Fin et CTA

L'extrait s'arrête à 59,6 s, au milieu de la présentation du schéma. **La fin et l'appel à l'action ne sont pas dans le fichier**, donc je ne peux pas les mesurer. Si tu veux que je reproduise la fin, envoie-moi aussi les 30 dernières secondes de la vidéo.

## 11. La recette en 15 règles, adaptée à Fynovates

Ce qui est copié de la référence : les mesures. Ce qui est remplacé par l'identité Fynovates : les couleurs, la police et l'étalonnage. L'orange et le jaune de la référence sont des couleurs chaudes saturées, interdites par ta charte. Ils deviennent **#E7E4DD (sable)** et **#FFFFFF** sur **#0D082E (marine)**.

1. **Coupes en fin de phrase uniquement**, à 2 images après la fin du dernier mot. Cible : 13 coupes par minute (entre 11,1 et 15,1 pour rester à 15 % près), plan moyen de 4,3 s et médiane de 3,8 s.
2. **Un nouvel événement visuel au plus toutes les 4,5 s** (coupe, texte, icône ou punch-in). Cible : 19 par minute (entre 16 et 22).
3. **La première image n'est pas le visage** : on ouvre sur un visuel du sujet traité, pendant 2,6 s.
4. **Une phrase forte, un visuel littéral** : chaque affirmation chiffrée ou sourcée reçoit son insert (compteur, document, schéma).
5. **Promesse de la vidéo à la caméra** : environ 13 s de visage, porté par 2 ou 3 habillages.
6. **Teaser = punch-in** : x1,00 vers x1,10 en 0,65 s (ease-out), maintenu jusqu'à la coupe. Un seul par minute.
7. **Retour au visage en plongée zoom** : départ x2,5 flou, retour à x1,00 en 0,9 s (ease-out exponentiel).
8. **Départ vers un insert en zoom rapide** : x1,00 vers x1,4 en 0,2 s avec flou radial.
9. **Changement de partie = flash lumineux** de 0,4 s, en sable et blanc (pas orange), avec un effet sonore.
10. **Pas de sous-titres intégraux** : seulement des mots-clés, 3 par minute.
    - Phrase-clé en Inter Bold d'environ 52 px, blanche, bas centre à 92 % de la hauteur, sans contour, halo sombre doux.
    - Apparition et disparition mot par mot.
11. **Titres clés en Inter Black 900**, environ 130 px, centrés sous le visage (à environ 48 % de la hauteur). Un seul mot mis en valeur en sable #E7E4DD. Durée de 2,5 à 3 s.
12. **Chiffres choc en compteur** : Inter Black d'environ 240 px, montée en 1,6 s jusqu'au chiffre exact dit à l'oral (vérifié dans la source). Libellé de 2 mots en dessous.
13. **Documents en preuve** : page réelle en légère perspective, avec un surlignage sable (#E7E4DD) qui balaie la phrase exacte en 0,6 s.
14. **Schémas sur fond marine #0D082E** avec grille fine.
    - Cartes en verre dépoli à coins arrondis (18 à 28 px), qui se placent une par une toutes les 0,5 s.
    - Caméra en vignette arrondie à droite, bordure 3 px #E7E4DD, arrivée en 0,5 s.
15. **Son** :
    - aucune musique sous la voix (comme la référence), ou une nappe très basse si tu la préfères ;
    - effets sonores libres de droits uniquement sur les plongées zoom, le flash et les apparitions d'icônes ;
    - coupes franches muettes ;
    - silences entre phrases ramenés à environ 0,12 s (de 0,08 à 0,22 s).

**Étalonnage adapté** : on reprend la **structure** de la référence, mais pas sa **teinte**.
- Structure gardée : un fond plus sombre (luminance médiane visée de 50 à 60 au lieu de 84), des noirs plus profonds, un sujet détaché et un léger vignettage.
- Teinte écartée : le tungstène orange saturé. On reste neutre ou légèrement froid, cohérent avec le décor marine.
- Les inserts restent clairs (#F1F1F3, #FFFFFF) pour garder le contraste caméra sombre / B-roll clair.

## 12. Points à valider avant le montage

1. **Le remplacement de l'orange et du jaune par le sable #E7E4DD** sur marine : la charte interdit l'orange et le jaune.
2. **La musique.** La référence n'en a pas. Je propose de faire pareil : voix seule, plus des effets sonores. Sinon, une nappe très basse.
3. **La matière à monter.** Le décor Fynovates n'existe que sur l'extrait de 15,2 s. Une minute de montage selon cette recette demande au moins 60 à 90 s de rush avec le nouveau décor. Il faut choisir le passage du rush et je dois étendre le décor dessus, ce qui coûte des crédits Higgsfield (devis avant toute dépense).
4. **Les inserts.** La référence utilise des captures de pages, des photos et des logos de marques. Pour Fynovates, je propose :
   - des pages de sources officielles (impots.gouv, Légifrance) en capture ;
   - des schémas maison.
   Aucun logo tiers, sauf si tu me le demandes.
