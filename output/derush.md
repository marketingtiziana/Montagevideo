# Dérush de l'extrait de 15 s

## Source

- **Vidéo** : extrait de 15,2 s avec le nouveau décor (380 images à 25 i/s).
- **Son** : la voix F8 synchronisée et traitée, validée en partie 1.

## Transcription

La transcription a été faite avec faster-whisper au niveau du mot, en français. J'ai utilisé le modèle « medium », car « large » ne tient pas dans l'espace disque disponible. J'ai fait deux passes, une normale et une « verbatim » réglée pour faire ressortir les hésitations, puis j'ai vérifié tous les mots et tous les blancs sur l'enveloppe d'énergie de la voix, à 10 ms près.

**Texte corrigé à la main :**

> Quatrième étape, la plus importante de cette vidéo, c'est celle que presque tout le monde néglige et qui transforme des expatriations de rêve en cauchemars fiscaux. La sortie de France. Compr…

**Corrections :**
- **« de rêves » devient « de rêve »** : « de rêve » reste invariable, et l'oral ne permet pas de distinguer les deux.
- **« c' / 'est »** : Whisper avait coupé le mot en deux et lui donnait 1,16 s. L'enveloppe montre qu'il dure en réalité 0,57 s (de 3,88 à 4,45 s), suivi d'un blanc.

Aucun « euh », aucun faux départ, aucune répétition n'a été détecté par les deux passes ni sur l'enveloppe.

## Blancs mesurés

Un blanc est compté quand le niveau reste sous -40 dB pendant au moins 80 ms.

| Position (source) | Durée | Nature | Décision |
|---|---|---|---|
| 0,00 à 0,09 s | 0,09 s | avant le premier mot | gardé (départ propre) |
| 3,57 à 3,87 s (« vidéo, » puis « c'est ») | 0,30 s | pause de virgule, fin de « vidéo » qui retombe doucement | **gardée** : la retirer créerait une coupe sur le visage pour 4 images seulement |
| 4,45 à 5,43 s (« c'est » puis « celle ») | **0,98 s** | **hésitation** : blanc de 0,82 s plus un petit bruit de bouche à 5,27 s | **coupée** : il reste 0,16 s |
| 11,92 à 12,62 s (« fiscaux. » puis « La ») | **0,70 s** | fin de phrase, silence puis inspiration audible | **coupée** : il reste 0,22 s, inspiration comprise |
| 13,95 à 14,12 s (« de » puis « France ») | 0,17 s | pause expressive juste avant le mot-clé | **gardée** : c'est un effet oratoire, pas une hésitation |
| 14,50 à 14,84 s | 0,34 s | souffle après « France. », puis « Compr… » coupé par la fin de l'extrait | souffle **gardé** jusqu'à 14,76 s (le titre reste lisible avant le fondu de fin), « Compr… » **retiré** car le mot est incomplet |

## Points de coupe

Les coupes tombent sur la grille des images (multiples de 0,04 s). Chaque point de coupe laisse au moins 2 images de marge après la fin du mot, sauf la sortie de « c'est », qui en laisse 1,75. La voix reçoit un fondu de 8 ms à chaque raccord.

| Morceau | Source | Sortie | Durée | Texte |
|---|---|---|---|---|
| A | 0,00 à 4,52 s (images 0 à 112) | 0,00 à 4,52 s | 4,52 s | « Quatrième étape, … de cette vidéo, c'est » |
| C | 5,32 à 12,00 s (images 133 à 299) | 4,52 à 11,20 s | 6,68 s | « celle que presque tout le monde néglige … cauchemars fiscaux. » |
| D | 12,52 à 14,76 s (images 313 à 369) | 11,20 à 13,48 s | 2,28 s | « La sortie de France. » |

- **Marges par rapport aux mots :**
  - fin de « c'est » à 4,45 s, coupe à 4,52 s : marge de 0,07 s (1,75 image) ;
  - « celle » commence à 5,43 s, reprise à 5,32 s : marge de 0,11 s ;
  - fin de « fiscaux » à 11,92 s, coupe à 12,00 s : marge de 0,08 s ;
  - « La » commence à 12,62 s, reprise à 12,52 s : marge de 0,10 s ;
  - fin de « France » à 14,50 s, sortie à 14,76 s, soit 0,08 s (2 images) avant « Compr… ».
- **Durée finale** : 13,48 s (337 images), au lieu de 15,20 s. Au total, 1,72 s ont été retirées, dont 0,44 s de mot incomplet en fin d'extrait.
- **Synchro** : l'image et le son sont coupés aux mêmes images. Le calage validé en partie 1 reste donc exact après chaque coupe.

## Ce qui masque les coupes

- **Coupe A vers C** (« c'est | celle ») : c'est un saut sur le visage. Il est masqué par un **punch-in** : le cadrage passe d'un coup de x1,00 à x1,10. Il souligne aussi « presque tout le monde néglige ».
- **Coupe C vers D** (« fiscaux. | La ») : elle tombe pendant l'insert motion design. Le retour à la caméra se fait en **plongée zoom**, ce qui rend la coupe invisible.
