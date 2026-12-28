# Rapport son : extrait 15 s (décor Fynovates)

Vidéo traitée : `youtube/studio/video/extrait15_decor_fynovates.mov` (version v4 avec le nouveau décor).
Elle est tirée du rush caméra `C028L001_260806BZ - REDUCIDO.mp4`, de 4148,8 s à 4164,0 s.
Format : 1920x1080, 25 i/s, 380 images, 15,200 s.

## 1. Rush son retrouvé

### Contenu complet du dossier Dropbox « Audio »

Le dossier a été lu en flux, sans être téléchargé sur le disque. Son archive fait 2,71 Go.

| Fichier | Format | Durée | Métadonnées BWF |
|---|---|---|---|
| 260806-T001.WAV | 48 kHz, 24 bits, 3 pistes (TrL, TrR, Boom) | 4 969,97 s (1 h 22 min 50 s) | ZOOM F8, début 10:12:42 |
| 260806-T002.WAV | 48 kHz, 24 bits, 3 pistes (TrL, TrR, Boom) | 902,90 s (15 min 03 s) | ZOOM F8, début 11:35:26 |
| 260806-T002-mejorado.wav | 48 kHz, 16 bits, stéréo | 902,90 s | aucune (version retravaillée de T002) |

Les trois pistes de T001 sont identiques : leur corrélation entre elles vaut 1,000. C'est la piste Boom qui est utilisée.

### Preuve par corrélation des formes d'onde

On a cherché l'enveloppe du son caméra de l'extrait sur toute la longueur de chaque fichier. La corrélation est normalisée et calculée à 4 kHz.

| Candidat | Meilleur score | Position | 2e meilleur pic | Rapport pic / bruit |
|---|---|---|---|---|
| **260806-T001.WAV** | **0,297** | **4 151,29 s** | 0,058 | **5,1** |
| 260806-T002.WAV | 0,056 | (aucun pic net) | du même ordre | 1,1 |
| 260806-T002-mejorado.wav | 0,055 | (aucun pic net) | du même ordre | 1,0 |

Graphique : `preuve_correlation.png`. T001 montre un pic isolé, cinq fois plus haut que le reste du fichier. T002 et sa version « mejorado » ne montrent que du bruit de corrélation. En plus, T002 commence à 11:35:26, juste à la fin de T001, alors que l'extrait se situe à 1 h 09 dans le rush caméra.

**Fichier retenu : 260806-T001.WAV, piste Boom.**

## 2. Synchronisation

### Décalage mesuré

Le recalage fin a été fait en deux temps :
- à 48 kHz, sur un extrait de 80 s de T001, par corrélation croisée filtrée (150 à 4 000 Hz) ;
- puis par GCC-PHAT (100 à 6 000 Hz), une méthode insensible aux différences de timbre entre les deux micros.

| Fenêtre de l'extrait | Corrélation croisée | GCC-PHAT |
|---|---|---|
| 0 à 5 s (début) | 4 151,30860 s | 4 151,31014 s |
| 5 à 10 s (milieu) | 4 151,30855 s | 4 151,31017 s |
| 10 à 15,2 s (fin) | 4 151,30368 s | 4 151,31015 s |

La corrélation croisée classique hésite entre deux pics proches, liés à la hauteur de la voix : elle s'écarte de 1,5 ms au début et de 6,5 ms à la fin. GCC-PHAT n'a pas ce défaut et donne la même valeur sur les trois fenêtres, à 0,03 ms près. C'est elle qui est retenue.

**Calage sur le son caméra : image 0 de l'extrait = 4 151,31015 s dans T001.**

### Dérive

- **Sur l'extrait** : entre le début et la fin (GCC-PHAT), la dérive est de 0,03 ms, soit 0,001 image. Aucun rééchantillonnage n'est nécessaire.
- **Sur la durée du tournage** : l'ancien projet calé sur ce même rush avait mesuré un décalage rush/son de +2,505 s à 870 s. On mesure ici +2,510 s à 4 149 s. Cela fait 5 ms de dérive en 55 minutes, soit 0,12 image. Pour un montage du rush complet, un seul calage suffit donc, sans étirement.
- **Sur le timecode** : le F8 indique 23,976 i/s alors que la caméra tourne à 25 i/s. Le timecode n'a donc pas été utilisé. Tout repose sur la forme d'onde.

### Contrôle visuel des lèvres et correction d'une image

Le contrôle image par image des « p » a révélé que **le son caméra lui-même arrive environ une image (40 ms) après les lèvres**. Ce retard est fréquent sur les fichiers proxy « REDUCIDO » : c'est le délai d'encodage audio du fichier compressé.

Deux mesures indépendantes le confirment :
1. **Les consonnes « p »** (explosion du son comparée à l'ouverture des lèvres, mesurée au pixel sur la zone de la bouche) :

| Mot | Écart avec le calage caméra | Écart après correction |
|---|---|---|
| plus (1,40 s) | +46,6 ms (+1,17 image) | **+6,6 ms (+0,17 image)** |
| importante (2,15 s) | +24,8 ms (+0,62 image) | **-15,2 ms (-0,38 image)** |
| presque (6,07 s) | +38,9 ms (+0,97 image) | **-1,1 ms (-0,03 image)** |
| comprends (15,01 s) | +17,9 ms (+0,45 image) | **-22,1 ms (-0,55 image)** |

2. **La corrélation globale ouverture de bouche / énergie de la voix** sur les 380 images : son pic se situe à +45 à +50 ms avec le calage caméra, et à +5 à +10 ms après correction. Il reste un léger écart positif, et c'est normal : la bouche s'ouvre toujours un peu avant que le son ne sorte.

La voix a donc été **avancée de 40 ms, soit exactement 1 image**. Le calage final est : image 0 = **4 151,35015 s** dans T001. Après correction, tous les écarts mesurés sont **inférieurs à 0,6 image**, sous la tolérance d'une image.

Image de contrôle : `controle_synchro_levres.jpg`. On y voit les lèvres fermées puis l'ouverture, avec l'image où tombe l'explosion encadrée en jaune.

L'extrait de 15 s ne contient que **quatre consonnes bilabiales nettes** (p). Les « t » de « tout », « transforme » et « sortie » ne se voient pas sur les lèvres, car la langue fait le geste derrière les dents. Le « p » d'« expatriations » est articulé sans fermeture visible. Le cinquième contrôle est donc la corrélation globale sur toute la durée.

Le son caméra est entièrement remplacé : il ne reste aucune trace de la piste caméra dans le fichier livré.

## 3. Traitement de la voix

Le traitement est fait en 48 kHz sur la piste Boom de T001, avec 1 s de marge de chaque côté pour que les filtres soient stables à la coupe.

| Étape | Réglage | Rôle |
|---|---|---|
| Passe-haut | 80 Hz, 12 dB/octave | coupe les grondements et les vibrations du bureau |
| Débruitage | léger : réduction de 6 dB, plancher -48 dB | atténue le souffle sans effet métallique (6 et 10 dB comparés, résultats identiques, la valeur la plus douce est gardée) |
| Égalisation | -2 dB à 250 Hz, +2 dB à 3 kHz, +1 dB au-dessus de 10 kHz | moins d'effet de boîte, plus d'intelligibilité, un peu d'air |
| De-esser | doux (intensité 0,3) | adoucit les « s » et les « ch » |
| Compression | seuil -20 dB, taux 2,5:1, attaque 10 ms, relâchement 150 ms, genou doux | égalise le débit sans écraser la voix |
| Niveau | gain puis limiteur suréchantillonné à 192 kHz | vise -14 LUFS sans dépasser -1 dBTP |
| Fondus | 8 ms en entrée et en sortie | aucun clic aux points de coupe |

### Mesures (EBU R128)

| | Son brut F8 | Voix livrée |
|---|---|---|
| Loudness intégrée | -24,4 LUFS | **-14,0 LUFS** |
| Crête vraie | -6,2 dBTP | **-1,5 dBTP** (plafond demandé : -1) |
| Plage de loudness (LRA) | 2,0 LU | 2,5 LU |
| Bruit de fond (entre les mots) | -52,4 dB | -56,5 dB |
| Saturation | aucune (crête du brut à 0,77) | aucune |

## 4. Fichiers livrés (`output/`)

| Fichier | Contenu |
|---|---|
| `son_avant_apres_20s.mp4` | 10 s avec le son caméra, puis les mêmes 10 s avec la voix F8 synchronisée et traitée |
| `extrait15_voix_synchro.mp4` | l'extrait complet de 15,2 s avec la nouvelle voix (H.264 d'origine, AAC 320 kb/s) |
| `voix_traitee_48k_24bit.wav` | la voix seule, 48 kHz / 24 bits, -14,0 LUFS |
| `preuve_correlation.png` | les courbes de corrélation des trois fichiers du dossier |
| `controle_synchro_levres.jpg` | le contrôle image par image des quatre « p » |

Deux remarques sur le comparatif avant/après :
- **Il dure 20 s au lieu d'un seul passage de 20 s.** L'extrait de travail ne fait que 15,2 s, donc le comparatif montre 10 s « avant » puis 10 s « après ».
- **Les deux moitiés sont à la même loudness** (-17,2 et -17,6 LUFS). Sinon, la plus forte paraîtrait meilleure à tort. Le son caméra ne peut pas monter à -14 LUFS sans être écrasé par le limiteur. La voix livrée, elle, est bien à -14,0 LUFS.

## 5. Hypothèses à confirmer

1. Les chemins du brief étaient restés vides (`[CHEMIN_VIDEO]`, `[CHEMIN_DOSSIER_DROPBOX]`, `[CHEMIN_LOGO]`). J'ai retenu :
   - l'extrait de 15 s avec le nouveau décor ;
   - le dossier Dropbox « Audio » du tournage du 06/08 ;
   - les livrables dans `output/` du projet, car un dossier `/output` à la racine ne serait pas visible depuis l'application.
2. Pour la partie montage : faut-il monter uniquement cet extrait de 15 s, ou une séquence plus longue du rush ? Le décor n'existe pour l'instant que sur ces 15 s.
3. La transcription a été faite avec le modèle faster-whisper « medium ». Le modèle « large » ne tient pas dans l'espace disque disponible.
