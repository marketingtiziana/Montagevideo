# STORYBOARD.md : short média Fynovates n° 1, DAC8

**Format**
- 1080x1920, 30 fps, environ 72 s (voix environ 69 s, puis carte de fin 3 s).
- Les temps ci-dessous sont estimés à 2,5 mots/s, débit mesuré sur les essais de voix.
- Ils seront recalés au 1/30 s sur les horodatages mot à mot de la voix finale.

**Habillage commun à tous les plans**
- Tag en haut à gauche à y = 280.
- Bandeaux sous le tag.
- Crédit en bas à droite à y ≤ 1550.
- Rien dans les 250 px du haut ni dans les 350 px du bas.

## Script voix off (167 mots)

| # | Phrase | Rôle |
|---|---|---|
| s1 | Votre plateforme crypto renseigne désormais le fisc sur vous. | hook |
| s2 | Depuis le 1er janvier 2026, c'est la règle dans toute l'Union : la directive DAC8. | contexte |
| s3 | Elle collecte votre nom, votre adresse, votre numéro fiscal, vos date et lieu de naissance. | mécanisme |
| s4 | Puis, crypto par crypto, le total de vos achats, ventes, échanges et transferts. | mécanisme |
| s5 | En France, elle déclare tout au plus tard le 15 juin 2027. | mécanisme |
| s6 | Puis les pays de l'Union se les échangent. | mécanisme |
| s7 | Et ça dépasse l'Europe : 79 juridictions se sont engagées à l'OCDE, dont les Émirats arabes unis, pour 2028. | mécanisme (carte) |
| s8 | Il y a une condition. Sans vos informations fiscales après deux rappels, la plateforme doit bloquer vos transactions, au plus tôt après 60 jours. | la condition |
| s9 | Un entrepreneur du digital payé en crypto verra donc ces montants remonter à l'administration. | conséquence |
| s10 | Pour un particulier, une plus-value crypto, c'est 31,4 % au prélèvement forfaitaire. | conséquence |
| s11 | Et un compte crypto à l'étranger non déclaré, 750 euros d'amende par compte. | conséquence |
| s12 | Vos chiffres et ceux de votre plateforme raconteront-ils la même histoire ? | question ouverte |

Chaque fait renvoie à une ligne de `SOURCES.md` : s2 → F1, F2 ; s3 → F3 ; s4 → F4 ; s5 → F5, F6 ; s6 → F7 ; s7 → F8 ; s8 → F9 ; s9 → F4 ; s10 → F10 ; s11 → F11.

## Plans

Types : **ILL** = illustration (motion design ou plan généré), **RÉEL** = capture ou photo réelle, **CARTE** = séquence satellite (style référence B, tag « IMAGE RÉELLE »).

| Plan | t_in → t_out | Phrase | Type et tag | Bandeaux (ligne 1 blanc / ligne 2 beige) | Schéma ou animation | Asset exact | Crédit |
|---|---|---|---|---|---|---|---|
| P1 | 0,0 → 3,6 | s1 | ILL, « Illustration » | VOTRE PLATEFORME CRYPTO / RENSEIGNE LE FISC | Plan généré : mains qui tiennent un smartphone dans une pièce sombre, écran avec une courbe abstraite sans logo ni chiffre, léger travelling avant. Bandeau 1 à 0,1 s, bandeau 2 sur « fisc ». | Higgsfield : image gpt_image_2_6 (9:16), animée par minimax_hailuo 6 s | aucun (plan généré) |
| P2 | 3,6 → 10,0 | s2 | CARTE, « IMAGE RÉELLE » | étiquette de chapitre : DAC8 · DIRECTIVE (UE) 2023/2226 | Europe satellite, zoom continu de 1,00 à 1,12. Les 27 pays de l'UE s'allument en contour beige, de l'ouest vers l'est, en 1,5 s. Gros chiffre : sur-titre « DEPUIS LE », chiffre « 1ER JANVIER 2026 » sur « 2026 ». Légende : 27 ÉTATS MEMBRES. | NASA GIBS BlueMarble_NextGeneration, emprise −12°/34° à 36°/62°, et contours Natural Earth 50m | Imagerie : NASA Blue Marble |
| P3 | 10,0 → 14,0 | s3, première moitié | RÉEL, « IMAGE RÉELLE » | LE PRINCIPE / LA PLATEFORME COLLECTE | Bande centrale avec le même visuel flouté en fond : capture réelle EUR-Lex de la directive 2023/2226, défilement lent jusqu'à l'annexe VI, surlignage beige translucide sur « nom, adresse, … NIF … date et lieu de naissance ». | Capture Playwright de eur-lex.europa.eu (CELEX 32023L2226, FR) | Images : EUR-Lex |
| P4 | 14,0 → 17,2 | s3, fin | ILL, « Illustration » | LE PRINCIPE / LA PLATEFORME COLLECTE (conservés) | Fiche d'identité : silhouette plate à gauche, liste de 3 lignes qui se remplit sur la voix (NOM · ADRESSE / NUMÉRO FISCAL / DATE ET LIEU DE NAISSANCE). | Motion design Higgsedit | aucun |
| P5 | 17,2 → 22,6 | s4 | ILL, « Illustration » | CRYPTO PAR CRYPTO / LE TOTAL DE VOS OPÉRATIONS | 3 jetons plats génériques (sans logo). Quatre barres se remplissent sur chaque mot (ACHATS, VENTES, ÉCHANGES, TRANSFERTS). Légende : MONTANTS · UNITÉS · NOMBRE DE TRANSACTIONS. | Motion design Higgsedit | aucun |
| P6 | 22,6 → 27,6 | s5 | RÉEL, « IMAGE RÉELLE » | EN FRANCE / DÉCLARATION AU 15 JUIN 2027 | Bande centrale : page réelle du cahier des charges DGFiP (calendrier), zoom lent sur la ligne « 15 juin 2027 : Date limite de dépôt des premières déclarations DAC 8/CARF », surlignage beige. Légende : ART. 1649 AC BIS CGI. | PDF officiel cdc-carf-dac8_v.1.1.pdf, page rendue en image (pdftoppm, 300 dpi) | Images : DGFiP, impots.gouv.fr |
| P7a | 27,6 → 30,8 | s6 | ILL, « Illustration » | PUIS ENTRE PAYS DE L'UNION / ÉCHANGE AVANT LE 30/09/2027 | Drapeau France au centre ; des points voyagent vers 6 drapeaux UE (DE, IT, ES, BE, NL, PT) ; petite horloge. Légende : ÉCHANGE AUTOMATIQUE · 27 ÉTATS MEMBRES. | Motion design Higgsedit, drapeaux plats dessinés (formes simples) | aucun |
| P7 | 30,8 → 38,8 | s7 | CARTE, « IMAGE RÉELLE » | étiquette de chapitre : CARF · OCDE | Dézoom de l'Europe vers le monde ; 79 points beiges apparaissent (46 + 28 + 5 juridictions). Gros chiffre : sur-titre « JURIDICTIONS ENGAGÉES », chiffre « 79 ». Puis zoom vers la péninsule Arabique, épingle sur les Émirats, étiquette « ÉMIRATS ARABES UNIS · 2028 ». En tiers bas : vignette illustrée animée (icône réseau), puis transition en bandes verticales vers la capture réelle de la liste OCDE. | NASA GIBS (monde et Golfe), centroïdes Natural Earth, capture du PDF OCDE (liste du 14/12/2026) | Imagerie : NASA Blue Marble · Liste : OCDE, 14.12.2026 |
| P8 | 38,8 → 44,2 | s8, première moitié | ILL, « Illustration » | IL Y A / UNE CONDITION | Smartphone plat ; deux enveloppes « RAPPEL 1 » et « RAPPEL 2 » arrivent en pop. Légende : AUTO-CERTIFICATION · NIF. | Motion design Higgsedit | aucun |
| P8b | 44,2 → 48,9 | s8, fin | ILL, « Illustration » | IL Y A / UNE CONDITION (conservés) | Horloge dont l'aiguille fait le tour : « 60 JOURS ». Puis tampon incliné rouge « TRANSACTIONS BLOQUÉES » qui tape, avec un petit coup sourd. | Motion design Higgsedit | aucun |
| P9 | 48,9 → 54,8 | s9 | ILL, « Illustration » | ENTREPRENEUR DU DIGITAL / VOS MONTANTS REMONTENT | Plan généré : entrepreneur de dos devant un ordinateur portable, appartement le soir, écran flou et illisible, léger mouvement. | Higgsfield : image gpt_image_2_6, animée par minimax_hailuo 6 s | aucun (plan généré) |
| P10 | 54,8 → 59,8 | s10 | RÉEL, « IMAGE RÉELLE » | PLUS-VALUE D'UN PARTICULIER / 31,4 % AU PFU | Bande centrale : capture réelle de la page impots.gouv « plus ou moins-values sur cessions d'actifs numériques », zoom sur « 31,4 % », surlignage beige. Légende : 12,8 % IMPÔT · 18,6 % PRÉLÈVEMENTS SOCIAUX. | Capture Playwright de impots.gouv.fr | Images : impots.gouv.fr |
| P11 | 59,8 → 65,2 | s11 | ILL, « Illustration » | COMPTE À L'ÉTRANGER NON DÉCLARÉ / 750 € PAR COMPTE | Silhouette de carte bancaire plate avec étiquette rouge « −750 € » ; tampon incliné « NON DÉCLARÉ ». Légende : 1 500 € AU-DELÀ DE 50 000 € · FORMULAIRE 3916-BIS. | Motion design Higgsedit | aucun |
| P12 | 65,2 → 70,4 | s12 | RÉEL, « IMAGE RÉELLE » | VOS CHIFFRES, LES SIENS / LA MÊME HISTOIRE ? | Bande centrale : photo réelle du Berlaymont (Commission européenne) avec un Ken Burns lent, fond flouté. | Wikimedia Commons, « Berlaymont building Brussels.jpg » | Images : KenSwe72, CC BY 4.0, Wikimedia Commons |
| P13 | 70,4 → 73,4 | (silence, musique) | Carte de fin | FYNOVATES / AUDIT OFFERT, LIEN EN BIO | Logo officiel Fynovates (wordmark blanc), apparition en fondu et léger zoom, ligne beige qui se trace dessous. | youtube/v7/assets/brand/wordmark_white.png | aucun |

## Contrôle de la grammaire des références

**Changements de plan**
- 14 plans en 73 s, soit un toutes les 5,2 s en moyenne.
- Plan le plus long : P7, 8 s (séquence carte continue, comme dans la référence B).
- Plan le plus court : P7a, 3,2 s.

**Alternance en durée**

| Type | Plans | Durée | Part |
|---|---|---|---|
| Illustration | P1, P4, P5, P7a, P8, P8b, P9, P11 | 36,8 s | 52 % |
| Réel (captures et photo) | P3, P6, P10, P12 | 19,2 s | 27 % |
| Carte satellite | P2, P7 | 14,4 s | 21 % |
| Total réel | | 33,6 s | 48 % |

- La carte satellite est une imagerie réelle, d'où le tag « IMAGE RÉELLE ».
- La cible était 60/40. On est à 52/48 parce que les preuves officielles sont toutes des images réelles. Si tu préfères coller à 60/40, je raccourcis P3 (capture EUR-Lex) au profit de P4.

**Points de structure repris**
- Une séquence carte dès qu'un territoire entre en jeu : l'UE en P2, les juridictions CARF et les Émirats en P7.
- Fin sur une question ouverte (P12), puis carte de fin.

## Son (une piste par événement, jamais deux en même temps)

| Événement | Son |
|---|---|
| Bandeau qui apparaît | tic doux |
| Gros chiffre | pop grave |
| Tampon | coup sourd plus froissé |
| Points qui voyagent | petit glissé |
| Transitions carte et bandes verticales | whoosh court |
| Barres et liste | tic léger par ligne |

- **Niveaux :** 12 dB sous la voix.
- **Musique :** nappe douce de la bibliothèque Epidemic (« Synth Sequence, Soft, Mellow », 68 s), 22 dB sous la voix, avec ducking.
- **Master :** −14 LUFS, crête −1 dBTP.
