# STYLE.md : grammaire visuelle et sonore retenue des 2 références

Analyse faite image par image (1 frame toutes les 0,5 s : 170 images pour la référence A, 121 pour la référence B), avec transcription mot à mot des voix off (faster-whisper) et détection de coupes ffmpeg.
On reprend la **grammaire**, jamais les couleurs ni les sujets.

| | Référence A (infographie d'actu) | Référence B (carte satellite) |
|---|---|---|
| Durée | 84,9 s, 576x1024, 25 fps | 60,7 s, 576x1024, 30 fps |
| Voix | 314 mots, 3,7 mots/s | 235 mots, 3,9 mots/s |
| Pauses | 17 pauses > 0,3 s, la plus longue 0,62 s | aucune pause > 0,3 s (lecture enchaînée) |
| Changements de plan | 24 en 85 s, soit un toutes les 3,5 s en moyenne (de 0,8 à 9 s) | peu de coupes franches : la carte zoome en continu et le panneau du bas change toutes les 4 à 6 s |

## 1. Voix off

- **Ton.** Journaliste qui raconte, pas vendeur. Phrases de 8 à 17 mots, une idée par phrase.
- **Hook factuel et contre-intuitif.** A : « Acheter un Rafale plutôt qu'un F-35 coûte maintenant encore moins cher… ». B : « Regardez bien l'Australie. Quelque chose d'incroyable se cache sur cette carte. »
- **Enchaînements oraux qui relancent.** « En fait », « Le truc, c'est qu'il y a une condition », « Et ça marche déjà », « Mais c'est même pas le plus dingue », « Autrement dit », « Sauf que », « Cependant ». Ce sont les pivots du récit : chacun ouvre un nouveau plan.
- **Structure A.** Fait surprenant, puis contexte (qui a créé quoi), mécanisme (comment ça marche), « la condition », preuve (exemples chiffrés), retournement, conclusion ouverte (« pourrait devenir l'option la plus logique »).
- **Débit pour Fynovates.** Les références sont rapides (3,7 à 3,9 mots/s). La mission demande un ton posé avec 160 à 200 mots sur 55 à 75 s, soit environ **3,0 mots/s**. On garde leurs relances orales, pas leur vitesse.

## 2. Référence A : à reprendre pour tout le short

**Fond**
- Bleu nuit uni, dégradé vertical très léger (plus clair en bas).
- Grille quasi invisible.
- Aucun décor.

**Tag permanent**
- En haut à gauche, minuscule : « Illustration » ou « IMAGE RÉELLE ».
- Petite barre verticale d'accent à gauche du texte.
- Le tag change avec la nature du plan, jamais au hasard.

**Bandeaux titre**
- Sous le tag, 1 ou 2 lignes empilées, capitales grasses, alignées à gauche, chacune dans sa propre boîte sombre semi-opaque.
- Barre verticale à gauche de chaque ligne.
- Ligne 1 en blanc. Ligne 2 en couleur d'accent : vert, jaune, ou rouge quand c'est négatif.
- Ils apparaissent **ligne par ligne, calés sur la voix** : la ligne 1 au début de la phrase, la ligne 2 sur le mot clé.
- Ils résument la phrase en 3 à 6 mots (« LE TRUC / IL Y A UNE CONDITION »).
- **Pas de sous-titres mot à mot** : les bandeaux portent le texte.

**Schéma central** (un seul par idée, éléments plats, peu nombreux)
- Silhouettes plates gris clair contre gris foncé (A contre B).
- Étiquettes « -€ / +€ » vertes et rouges en forme de ticket.
- Drapeaux plats.
- Points qui voyagent d'un drapeau source vers plusieurs drapeaux.
- Barre de progression qui se remplit, avec son pourcentage au-dessus ou en dessous.
- Grille d'icônes qui se remplit (57 canons).
- Balance qui penche.
- Liste de 3 lignes à barres de couleur qui se remplit ligne par ligne.
- Horloge dont l'aiguille tourne.
- Tampon incliné à bord fin qui « tape » (zoom de 1,15 à 1, léger flou d'entrée).

**Légende**
- Petite ligne en capitales sous le schéma, séparée par des points médians : « PRÊTS · TAUX AVANTAGEUX · 45 ANS ».
- Elle apparaît 0,5 à 1 s après le schéma.

**Plans en image réelle**
- Vidéo ou photo dans une **bande centrale** (environ 55 % de la hauteur).
- La même image, agrandie et très floutée, occupe tout le fond.
- Les bandeaux titre restent par-dessus, en haut.
- Petit crédit « Images : source » en bas à droite.
- Une légende en capitales peut s'ajouter sous la bande (« DASSAULT · SAFRAN · THALES »).

**Rythme**
- Changement de plan toutes les 3,5 s en moyenne, entre 4 et 7 s sur les plans de schéma.
- Alternance mesurée sur A : 28 plans illustration pour environ 9 plans réels, soit environ **65/35 en durée**.

**Fin**
- Sur une hypothèse ou une question (« l'option la plus logique ? »), en image réelle.

**Transitions**
- Coupe franche entre plans.
- À l'intérieur d'un plan : apparition des éléments en fondu et glissement court de 6 à 10 images, avec un léger rebond pour les étiquettes.

## 3. Référence B : 1 à 2 séquences carte quand un pays ou une juridiction entre en jeu

**Carte**
- Satellite plein écran, jamais figée : zoom continu lent (Ken Burns) et zooms rapides entre deux échelles (continent, monde, région).
- Tracé qui **se dessine** progressivement (ligne fine claire avec un point lumineux en tête).
- Noms de régions et de villes en petit, blanc cassé, sans boîte.
- Repère (épingle) qui tombe sur un point.

**Habillage**
- **Étiquette de chapitre** en haut à gauche : texte gras sur boîte sombre à fond légèrement transparent, avec un trait fin au-dessus. Elle change à chaque idée (« La clôture à dingos », « Élevage ovin », « Tronçons existants »).
- **Gros chiffre clé** avec un petit sur-titre en capitales au-dessus (« PLUS DE » / « 5 500 km »).

**Panneau en tiers bas**
- Il alterne une vignette illustrée animée et une vraie photo.
- Il change par une **transition en bandes verticales** : 5 à 7 lamelles décalées dans le temps, de 0,3 à 0,5 s.

**Crédit d'imagerie** : en bas à droite, en permanence (« Imagery © … »).

## 4. Traduction Fynovates (mission, point 4)

| Élément des références | Version Fynovates |
|---|---|
| Fond bleu moyen | #0D082E bleu nuit, dégradé vers #15103A en bas, grille à 3 % d'opacité |
| Boîtes des bandeaux | #0F0A13 à 88 %, coins arrondis 10 px, barre gauche 6 px |
| Ligne 1 blanche | #FFFFFF, Inter Black 900 |
| Ligne 2 jaune ou verte | **#E7E4DD beige** (aucun jaune, aucun vert) |
| Ligne 2 rouge (négatif) | beige aussi : le rouge n'est autorisé que dans les étiquettes et les tampons |
| Étiquettes +/- et tampons | seuls endroits où le vert (#3DDC97) et le rouge (#FF5A5F) sont admis |
| Barres de progression | piste #F1F1F3 à 12 %, remplissage #E7E4DD |
| Bord des images réelles | fondu progressif, jamais net |
| Police | Inter uniquement |
| Tiret cadratin | interdit, remplacé par « · » ou une virgule |

**Zone de sécurité (1080x1920)**
- Rien dans les 250 px du haut, donc le tag commence à y = 280.
- Rien dans les 350 px du bas, donc crédits et légendes au-dessus de y = 1570.
- Marges latérales de 64 px.

## 5. Son

- **Référence A :** voix seule, puis un son discret par événement (pop d'étiquette, tic de bandeau, coup sourd du tampon). Pas de musique audible.
- **Référence B :** nappe musicale légère sous la voix, et whoosh sur les zooms de carte et les transitions en bandes.
- **Fynovates :**
  - un son par événement, jamais deux en même temps, 12 dB sous la voix ;
  - musique discrète 22 dB sous la voix, avec ducking ;
  - master à −14 LUFS.
