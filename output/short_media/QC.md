# QC.md : short DAC8, rendu final

Fichier : `short_DAC8_fynovates.mp4` (H.264 1080x1920 30 fps, AAC 256 kb/s 48 kHz, 68,0 s).

| Contrôle | Méthode | Résultat |
|---|---|---|
| Durée 55 à 75 s | ffprobe | ✅ 68,0 s |
| Loudness −14 LUFS | ebur128 sur le fichier final | ✅ −13,9 LUFS, crête −1,2 dBFS |
| Planche contact toutes les 2 s | `planche_contact.jpg`, 34 vignettes horodatées | ✅ comparée aux planches REF A et REF B : bandeaux en haut, chiffre géant, carte satellite, tracés et points qui apparaissent, crédit en bas à droite |
| Chiffres à l'écran = script = SOURCES.md | relecture plan par plan (voir STORYBOARD.md, colonne « Fait ») | ✅ 1er janvier 2026, 27, 15 juin 2027, 30/09/2027, 79 (46 + 28 + 5), 2028, 60 jours, 31,4 % (12,8 + 18,6), 750 €, 1 500 €, 50 000 € |
| Fait non sourcé | — | ✅ 3916-bis retiré de la légende P11 |
| Tag sur chaque plan | planche contact | ✅ 14 plans sur 14 (carte de fin exclue) |
| Crédit sur chaque image réelle | planche contact | ✅ P2, P3, P6, P7, P10, P12 |
| Zone de sécurité (rien à y < 250 ni à y > 1570) | coordonnées du générateur + planche | ✅ tag à 280, crédit le plus bas à 1512 + 22 px |
| Texte coupé | planche contact | ✅ aucun bandeau coupé ; auto-réduction de la taille sous 880 px |
| Police | rendu | ✅ Inter 600 à 900, enregistrée dans le projet |
| Couleurs | rendu | ✅ marine #0D082E / #0F0A13, blanc, beige #E7E4DD ; rouge seulement pour les tampons et le tag −750 € |
| Synchro bandeau / voix ≤ 0,1 s | apparition mesurée image par image sur les plans fixes (P1, P5, P6, P7a, P8b, P10, P11, P12) contre les horodatages mot à mot | ✅ écart de 0 à +0,033 s (1 image) |

## Points connus, mineurs
- P3 : la capture EUR-Lex est recadrée, donc la fin des lignes de droite est coupée. C'est un cadrage documentaire de la page officielle.
- P10 : le fond flou derrière la capture est légèrement bicolore.
- F10 (31,4 %) est à reconfirmer si le short est republié après le vote de la loi de finances 2027 (voir SOURCES.md).

## Ratio images réelles / illustrations
6 plans réels ou cartes (30,6 s) et 8 plans illustrés (34,4 s). Tous les plans illustrés portent le tag « Illustration ».
