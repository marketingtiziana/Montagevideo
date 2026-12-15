# INVENTAIRE du projet de montage Fynovates

Relevé au 15/12/2026, à partir de la transcription complète de la conversation (22/11 au 15/12/2026) et du contenu du dépôt (branche `claude/zen-allen-dc1vca`).
À lire avec `PASSATION.md` (règles de travail, chaîne de production des shorts média) et `CLAUDE.md` (cerveau FynoBrain, identité visuelle).

Ce fichier est public : il ne contient ni lien de partage, ni adresse email, ni clé, ni nom de client ou de prospect. Les liens des rushs sont dans un fichier privé remis à part.

Légende des statuts : **livré** (envoyé à Tiziana), **en cours**, **en attente** (attend une réponse ou un feu vert), **non commencé**.
Les fichiers vidéo (*.mp4, *.wav, *.zip) sont ignorés par git : ils n'existent que sur le disque de la session d'origine. Les chemins ci-dessous indiquent où ils étaient rangés.

---

## 0. Les tournages (rushs sources)

| Code | Tournage | Contenu | Documenté dans |
|---|---|---|---|
| **260612** | Rush du 12/06/2026 : 5 fichiers caméra MXF 1080p25 (330_0420 à 330_0424, 85 Go, lus à distance) + son séparé 260612-T001 à T005 (WAV 48 kHz, voix sur le canal 1) | T001 = 5 shorts scriptés ; T002 = vidéo longue « 25 000 $ sans facture » (vente + session stratégique) ; T003 = 3 pubs ; T004 = 1 pub + notes internes ; T005 = vidéo moyenne LLC 5472 | `sequences/tournage_260612.md` |
| **260708** | Rush du 08/07/2026, 2 caméras (Cámara 1 « B006 », Cámara 2 « C016 », 4 prises chacune) + son séparé 260708-T001 à T004 | T001 (81 min) = FAQ (L4) + 11 réels (R1 à R11) + 3 vidéos de fond (L1 à L3) ; T002 = 5 pubs « Carte de rupture fiscale » ; T003 = vidéo de fin de tunnel ; T004 = VSL « Carte de rupture fiscale V2 » | `youtube/rush_260708/SUJETS.md` |
| **260806** | Rush du 06/08/2026 : un seul fichier caméra « C028L001_260806BZ - REDUCIDO » (1 h 37 min 45, 1080p25) + son ZOOM F8 260806-T001 (1 h 22 min 50) et T002 (15 min 03), plus une version « T002-mejorado » | 6 vidéos YouTube : holding, Top 10 pays, choisir son pays, Hong Kong, quitter la France, convention fiscale | `sequences/sequences.md` |
| Envois directs | Fichiers téléversés dans la conversation | 2 vidéos pour le short react (14/12), 1 selfie vertical IMG_8256 (short canapé, 14/12), 1 vidéo 4K de La Valette (short Malte, 12/12), 2 MP4 de référence pour le short média (15/12), logo et charte en pièces jointes (23/11), une photo de Tiziana (cadre photo du décor, 14/12) | |

Le son de 260806 : la vidéo démarre 2,505 s après le début de 260806-T001 ; T002 commence à 4 967,46 s de la vidéo. Piste retenue pour le décor : T001, piste Boom (preuve de corrélation dans `output/rapport-son.md`).

---

## 1. Toutes les vidéos et livrables, dans l'ordre chronologique

### 1.1 Antérieur à la conversation (juillet 2026)

| Livrable | Format | Où | Statut |
|---|---|---|---|
| Premier reel « Comment gérer la TVA » (pipeline semi-automatique : sous-titres jaunes animés, stickers, flashs) | 9:16 | `pipeline/`, `README.md` | Ancien, hors conversation. Son style (jaune, néon, stickers colorés) **n'est plus valable** |

### 1.2 Rush 260806, vidéo 5 et ses shorts (22/11 au 01/12)

| Code | Livrable | Format, durée | Rush source | Sorties dans le dépôt | Statut | Dernier retour de Tiziana |
|---|---|---|---|---|---|---|
| Découpage 260806 | Identification et nommage des 6 sujets YouTube | doc | 260806 | `sequences/sequences.md`, `sequences/transcription_*` | livré 23/11 | Demande initiale : identifier les sujets, puis monter chaque vidéo YouTube et en tirer des shorts |
| **Vidéo 5** « Comment t'expatrier pour enfin quitter la France » | 16:9, 1920x1080, 12 min 39 | 260806, 1:00:19 à 1:14:56, t-shirt blanc + son T001 | `youtube/v5/` ; final `build/media/Comment_texpatrier_pour_enfin_quitter_la_France_1080p.mp4` ; `livrables/` (chapitres, SRT, SOURCES, VERIFICATIONS) | livré 23/11 (V4 puis 1080p), retouché 24/11 | 24/11 : « modifier le fond musical, quelque chose de moins fort, ambiance professionnelle tranquille » et « pas de surlignage carré, enlever les surlignages » dans les sous-titres. Fait |
| Shorts vidéo 5 (7) | 9:16, 1080x1920, environ 35 à 60 s | même rush | `youtube/v5/shorts/output/` (shorts, sous-titres, storyboards, vignettes), zip `Shorts_Fynovates_x7.zip` | livré 24/11, zip 01/12 | Partie basse plus haute (pas coupée par la description), rien à droite sous les icônes like/commentaire, motion design « iPhone, iPad, MacBook, Safari, Google Maps », CTA « commente VIDÉO pour recevoir la vidéo en entier » en plein écran avec le logo YouTube. 01/12 : « que je puisse download tous les shorts d'un coup » (zip fait) |
| Description YouTube de la vidéo 5 | texte (CTA de réservation d'appel + timecodes) | | `youtube/descriptions/comment_texpatrier_quitter_la_france.txt` | livré 14/12 | Le lien de réservation est à remplacer par Tiziana (`[LIEN DE RÉSERVATION]`) |

### 1.3 Vidéo 6, vidéo LLC motion design, vidéo 7 et shorts 260612 (01/12 au 03/12)

| Code | Livrable | Format, durée | Rush source | Sorties | Statut | Dernier retour |
|---|---|---|---|---|---|---|
| **Vidéo 6** « Fiscalité internationale : comment lire une convention fiscale » | 16:9, 12 min 30 (V3) | 260806, 1:21:14 à 1:36:19, haut crème | `youtube/v6/` ; `build/media/Comment_lire_une_convention_fiscale_1080p_V3.mp4` | livré (V1, V2, V3) | Sur V2 : bégaiements à 0:53, 5:01 (« et » ×2), 5:21 (« lire » ×2), 5:50, 8:30 (« étape 3 » ×2), 10:06 (« elle » ×2), plan d'une seconde sans parole à 1:20, « beaucoup d'incrustations Safari, iPhone, iPad ». Corrigé en V3 |
| Shorts vidéo 6 (7) | 9:16, environ 30 à 60 s | même rush, avec le son | `youtube/v6/shorts/output/`, zip `Shorts_convention_fiscale_x7.zip` | livré 03/12 | « exactement le même montage que les précédents shorts » |
| **Vidéo LLC motion design** « LLC : le piège de la mode » | 16:9, 7 min 24, 100 % motion design, voix off de synthèse Kael | script écrit et vérifié (aucun rush filmé) | `youtube/llc/` ; `build/media/LLC_le_piege_de_la_mode_1080p.mp4` ; `livrables/SOURCES_ET_VERIFICATIONS.md` ; `IDENTITE_AUDIOVISUELLE.md` | livré 01/12 | 01/12 : « je veux que tu crées la voix masculine douce », puis compte ElevenLabs connecté, « voix Kael j'aime bien » |
| Shorts LLC motion design (5) | 9:16, environ 55 s : titre en haut, vidéo 16:9 au centre, carton CTA final | vidéo LLC | `youtube/shorts_llc/output/`, zip `Shorts_LLC_x5.zip` | livré 05 et 06/12 | 06/12 : « envoie-moi les shorts », puis « donne-moi le fichier ZIP ». Version verticale plein écran proposée, sans réponse |
| **Vidéo 7** « LLC 5472 » : « Votre LLC n'a fait aucune vente ? Vous devez peut-être déjà 25 000 $ à l'IRS » | 16:9, 6 min 19 | 260612 T005 (caméra 330_0424 + son T005), demandée comme « la vidéo de 9 minutes » | `youtube/v7/` ; `build/media/LLC_sans_vente_formulaire_5472_1080p.mp4` | livré 03/12 | « La vidéo YouTube à 4:10 y'a un gros silence » : corrigé |
| Shorts vidéo 7 (5) | 9:16, environ 50 s | 260612 T005 | `youtube/v7/shorts/output/`, zip `Shorts_LLC_5472_x5.zip` | livré 03/12 | |
| **Shorts T001** scriptés (5) : « L'amende qui existe déjà », « Personne ne va vous prévenir », « Le mensonge à 25 000 $ », « Le piège du jour 1 », « Les préparateurs fantômes » | 9:16, 1 min 49 à 2 min 16 | 260612 T001 (caméra 330_0420 + son T001) | `youtube/shorts_t001/shorts/output/`, zip `Shorts_scriptes_T001_x5.zip` | livré 03/12 | CTA « Commentez DIAGNOSTIC » |
| **Shorts T002** (11) : de « 25 000 $ sans facture » à « Est-ce légal ? » | 9:16, 33 s à 1 min 59 | 260612 T002 (caméra 330_0421 + son T002) | `youtube/shorts_t002/shorts/output/`, zip `Shorts_T002_x11.zip` | livré 03/12 | 03/12 : « c'est vraiment une vidéo YouTube la T002 ou une vidéo publicitaire ? » puis « non vas-y monte tout » |

### 1.4 T002 long, rush 260708 (L1 à L4, réels), vidéo banque (03/12 au 09/12)

| Code | Livrable | Format, durée | Rush source | Sorties | Statut | Dernier retour |
|---|---|---|---|---|---|---|
| **T002 YouTube** (version pédagogique, sans partie vente, CTA DIAGNOSTIC) | 16:9, 18 min 11, un seul fichier | 260612 T002 (330_0421 + son T002) | `youtube/t002_youtube/` ; `build/media/Fynovates_T002_YouTube_1080p_hevc.mp4` ; `livrables/` | livré 06/12 | 04/12 : « tu peux pas regrouper en une vidéo au lieu de mettre en 3 parties ? » : fait |
| **T002 VSL** (version vente, CTA « Réservez votre session stratégique / Calendrier juste en dessous de cette vidéo ») | 16:9, 24 min 45 (v8), un seul fichier | idem | `youtube/t002_vsl/` ; `build/media/Fynovates_T002_VSL_1080p_complet.mp4` | livré 06/12 (v8) | 04/12 : « super attention aux silences, aux beugues » ; « t'as tellement été trop stricte dans le cut de silences que t'as carrément coupé des mots, garde quand même une logique » ; « à 2:12 elle se répète » ; 06/12 : « v7 a encore un trou de sous-titre vers 10:37 » (corrigé en v8) |
| **L1** « Les habitudes des 1 % » | 16:9, 8 min 19 | 260708 T001, 40:40 à 53:00, 2 caméras | `youtube/r0708_l1/` ; `build/media/Fynovates_L1_Habitudes_1pct_1080p.mp4` | livré 04/12 | 03/12 : « regarde bien le mouvement des lèvres », synchro parfaite, attention aux blancs et aux répétitions ; « à la fin elle est en train de tousser » |
| **L2** « Plan 90 jours » | 16:9, 8 min 42 (final) | 260708 T001, 53:10 à 67:00 | `youtube/r0708_l2/` ; `build/media/Fynovates_L2_Plan90jours_1080p.mp4` | livré 06/12, revu après le 07/12 | 07/12 : « au début elle se répète sur un mot, revérifie et enlève toutes les erreurs comme ça ». Audit fait (« jour de 15 à 45 » gardé car dit ainsi). Pas de retour depuis |
| **L3** « Apprendre à décider » | 16:9, 8 min 58 | 260708 T001, 67:00 à 80:15 | `youtube/r0708_l3/` ; `build/media/Fynovates_L3_Decider_1080p.mp4` | livré 04/12 | |
| Shorts L1 à L3 (12 : l1_01 à l3_04) | 9:16, environ 40 à 75 s | 260708 T001 | `youtube/shorts_l1l3/shorts/output/` | livré 04 au 06/12 (l2_03 refait le 06/12) | Cas clients cités à l'écran : « à confirmer par Tiziana » |
| **Vidéo motion design banque** « Comptes bancaires à l'étranger et néobanques » | 16:9, 7 min 24, voix Kael | script vérifié (aucun rush) | `youtube/mo_banque/` ; `build/media/Fynovates_comptes_bancaires_1080p.mp4` ; `livrables/` | livré 04/12 | Demande du 04/12 : « un sujet qui préoccupe les prospects en appel », puis « plutôt un sujet bancaire » |
| Shorts banque (7 : bq_01 à bq_07) | 9:16, environ 45 s, même mise en page que les shorts LLC, CTA « Commente BANQUE » | vidéo banque | `youtube/shorts_banque/output/`, zip `Shorts_Banque_x7.zip` | livré 05/12 | « même chose pour la vidéo motion design numéro deux » |
| **L4** FAQ « Les questions qu'on nous pose avant de s'expatrier » | 16:9, 7 min 49 | 260708 T001, 00:00 à 10:00 | `youtube/r0708_l4/` ; `build/media/Fynovates_L4_FAQ_1080p.mp4` | rendu et livré le 06/12 (sous-titres manquants à 1:08 et 5:16 corrigés) | L'ancienne liste de tâches la marque encore « ouverte » : **à confirmer** avec Tiziana si elle attend autre chose |
| Shorts L4 (4 : l4_01 à l4_04) | 9:16, 45 à 60 s | idem | `youtube/shorts_l4/shorts/output/` | livré 06/12 | |
| **Réels R1 à R11** | 9:16, 1 min 31 à 2 min 29 | 260708 T001, 10:00 à 40:40 | `youtube/reels_0708/shorts/output/`, zip `Reels_0708_x11.zip`, `LISEZMOI.txt` | livré entre le 06 et le 09/12 | R7 (sugar dating) : sujet sensible, **à valider avant publication**. Anecdotes clients et gratuité du diagnostic : à confirmer |

### 1.5 Rush 260806 en version 2027 (09/12 au 13/12)

| Code | Livrable | Format, durée | Rush source | Sorties | Statut | Dernier retour |
|---|---|---|---|---|---|---|
| **Choisir pays 2027** « Comment choisir ton pays d'expatriation en 2027 ? » (tous les « 2026 » deviennent « 2027 ») | 16:9, 10 min 53 (v3) | 260806, 0:29:53 à 0:45:31 | `youtube/v8_pays/` ; `build/media/Fynovates_ChoisirPays2027_v3.mp4` | livré 09/12 (v1, puis v3) | Montage au style de la vidéo de référence YouTube `8e0ZGwDlE6g`, couleurs Fynovates. Retour sur v1 : « ça beugue, elle se répète, et dans les transitions des petits moments où on la voit juste une seconde sans qu'elle parle : fais des transitions intelligentes ». Corrigé en v3 |
| **Shorts pays s01 à s12** (style du short de référence `d2iupPWlFm0`) | 9:16, 30 à 51 s, 25 i/s | idem | `youtube/shorts_pays/output/` (shorts et sous-titres) ; zip livré le 11/12 | livré 11/12 | Dernier retour (10/12) : « je veux un fond sonore plus discret et pro ». Deux questions restées sans réponse : niveau de la musique, et la phrase du s08 (« bien supérieure à un vrai statut » ?) |
| **Top 10 pays 2027** test (intro, Monténégro, Panama) | 16:9, 2 min 10 | 260806, 0:14:39 à 0:29:52 | `youtube/v9_top10/output/top10_test.mp4` | livré 11/12 | « appliquer le même montage que les shorts avec le branding Fynovates » : validé |
| **Top 10 pays 2027** « Les 10 meilleurs pays pour s'expatrier en 2027 » | 16:9, 10 min 27 | idem | `youtube/v9_top10/` ; `output/top10_full.mp4` + `output/subtitles/` | livré 11/12 (version corrigée) | 11/12 : « transitions logiques, pas de plan de 1 seconde », « fais attention aux moments où elle beugue » ; puis « j'ai encore repéré des petites coquilles où elle se répète » : 3 répétitions coupées. Timecodes précis demandés à Tiziana, **jamais reçus** |
| **Shorts Top 10** sh01 à sh11 (Malte, Monténégro, Panama, Maurice, Géorgie, Bulgarie, Andorre, Thaïlande, Dubaï, Chypre, boîte aux lettres) | 9:16, environ 30 à 45 s ; versions « rapide » (×1,25) pour certains | idem | `youtube/short_top10/` (`short.py`, `fast.py`), `output/`, zip `Shorts_Top10_pays_x11.zip` | livré 12 et 13/12 | Série de retours sur Malte (voir 3.) ; 13/12 : « sur le short Thaïlande, quand elle parle d'euros, tu montres des dollars » : billets en euros (Thaïlande v4) |
| **Shorts pays 2027 p01 à p12** (les 12 s01 à s12 refaits au style des shorts Top 10) | 9:16, environ 20 à 45 s, versions « rapide » | idem | `youtube/short_top10/output/p*_rapide.mp4`, `pays12.py`, zip `Shorts_Pays2027_x12.zip` | livré 13/12 | 13/12 : « Juste pour les reels de juste avant, il n'y a pas censé avoir 12 reels ? » (c'est cette série), « fais un zip », « tu peux tous me les montrer ici ? » |

### 1.6 Short react, décors et studio (14/12)

| Code | Livrable | Format, durée | Source | Sorties | Statut | Dernier retour |
|---|---|---|---|---|---|---|
| **Short react** r01 « la vie continue sans vous » | 9:16, 45,6 s | 2 vidéos téléversées : en bas, une créatrice dans le métro ; en haut, Tiziana qui réagit | `youtube/react/` ; `output/r01_vie_continue_sans_vous.mp4` + .srt | livré 14/12 | Questions sans réponse : la phrase exacte vers 38 s ; accord de la créatrice avant publication ; musique ou phrase de fin |
| Test décor bureau sur un short (sh11 boîte aux lettres) | 9:16 | rush 260806 | `youtube/short_top10/output/sh11_boite_aux_lettres_bureau.mp4` | livré 14/12 | « petit filet blanc sur les cheveux » ; demande d'un décor plus pro, testé ensuite sur un extrait 16:9 |
| **Extrait bureau 10 s** (décor bureau Fynovates généré, fauteuil d'avocat, micro laiton, cadre photo de Tiziana, logo réel) | 16:9, 10,4 s (v11) | rush 260806 (vidéo 5) | `youtube/extrait_bureau/` ; `output/extrait_bureau_10s_v11.mp4` | livré 14/12 (v11) | « c'est catastrophique, les perspectives » (décor refait avec Nano Banana Pro) ; veste de tailleur beige testée avec Genjutsu (132 crédits, validés) puis abandonnée : « garde sans le tailleur, mais ça ne va pas sur les cheveux » ; v11 corrige les cheveux |
| **Short canapé / tableau** | 9:16, 720x1280, 57,8 s (v6) | selfie vertical téléversé IMG_8256 | `youtube/short_canape/` ; `output/short_tableau_v6.mp4` | livré 14/12 (v6) | Canapé abandonné : « le décor de la vidéo originale était très bien, un décor similaire avec un autre tableau suffit ». Tableau remplacé (carte du monde), objets devant retirés, étalonnage « 15 h », cadre logo Fynovates centré sur la colonne, plus gros, dans la perspective du tableau. Défaut connu : un éclat vert d'environ 0,5 s près de la main vers 36 s (correction proposée, sans réponse) |
| **Extrait mur 15 s** (rush « Comment t'expatrier », fenêtres et volets remplacés par le mur, cadre logo, meuble livres et dossiers, cadre bois clair avec carte du monde) | 16:9, 14,8 s (v8) | rush 260806 (vidéo 5) | `youtube/extrait_mur/` ; `output/extrait_mur_v8.mp4` | livré 14/12 (v8), **en attente** | Derniers retours : « gros problèmes de pixels quand son corps bouge », « au niveau du siège et des épaules », puis « encore des beugues et des parties qui s'effacent ». Pas de retour sur v8 |
| **Studio still** (décor fixe 4K du bureau de direction) | image 3840x2160, versions A et B | une image du rush 260806 | `youtube/studio/finalA_*.png/jpg`, `finalB_*`, scripts `youtube/studio/scripts/` | **version A validée** avec le **fauteuil alternatif** (14/12), 14 crédits | « Valider version A », « enlever le siège gaming », « Fauteuil alternatif » |
| **Extrait 15 s décor vidéo** (décor validé appliqué à la vidéo, sujet et son d'origine) | 16:9, 15,2 s, .mov (v4) | rush 260806, 4 148,8 à 4 164,0 s | `youtube/studio/video/extrait15_decor_fynovates.mov` + 3 images de contrôle | livré 14 et 15/12 (v4) | « Demander des retouches : contours du sujet », puis « contours encore visibles », puis « au niveau des doigts et des épaules, avec les mouvements, ça devient trouble ». v4 corrige le flou de bougé ; **pas de retour sur v4** |

### 1.7 Montage « référence N4IfJNCw0mo » et short média (15/12)

| Code | Livrable | Format, durée | Source | Sorties | Statut | Dernier retour |
|---|---|---|---|---|---|---|
| **Partie 1 : son** (rush son retrouvé par corrélation, synchro, voix traitée) | WAV 48 kHz 24 bits, extrait avant/après 20 s | 260806-T001 piste Boom | `output/rapport-son.md`, `preuve_correlation.png`, `controle_synchro_levres.jpg`, `voix_traitee_48k_24bit.wav`, `son_avant_apres_20s.mp4`, `extrait15_voix_synchro.mp4` | livré, **« Son validé »** | |
| **Partie 2 : analyse de la référence** (vidéo YouTube `N4IfJNCw0mo`) | doc + 12 images annotées, recette en 15 règles | | `output/style-reference.md`, `output/style-reference/` | livré, validé | « Parfait, mais pense bien à respecter le code couleur de Fynovates » |
| **Partie 3 : montage** de l'extrait 15 s décor | 16:9, 13,5 s, 25 i/s | extrait 15 s décor | `output/video-finale.mp4`, `output/derush.md`, `output/rapport-montage.md`, `output/montage_v1_effets/`, `output/montage_v1_preview.mp4` | livré 15/12 | « Lancer le rendu final ». Question sans réponse : retirer les tuiles d'icônes sur « France » pour rentrer dans la tolérance de rythme |
| **Extrait d'une minute** (même recette, décor étendu par détourage) | 16:9, 51,4 s | rush 260806, vidéo 5, étape 4 (« la sortie de France ») | `output/minute/video-minute.mp4`, `derush-minute.md`, `rapport-minute.md`, `images/` | livré 15/12, 1 crédit Higgsfield | Question sans réponse : prolonger à 1 min 13 ou garder 51 s |
| **Short média DAC8** « Votre plateforme crypto renseigne le fisc » | 9:16, 1080x1920, 30 i/s, 68 s, voix Kael, sans facecam | sujet choisi parmi ceux déjà traités par Fynovates, faits sourcés | `output/short_media/` : MP4 (ignoré par git), `planche_contact.jpg`, `STYLE.md`, `SOURCES.md`, `STORYBOARD.md`, `QC.md`, `PROCHAINS_SUJETS.md`, voix | livré 15/12 en beige, **refait en violet / lavande le 15/12** à la demande de Tiziana : `short_DAC8_fynovates_violet.mp4` (même voix et même mix, −13,9 LUFS, crête −1,2 dB) ; environ 14 crédits (+ 3 pour des tests de voix) | « Pourquoi c'est des voix anglaises ? » puis « reprends la même voix off que sur les dernières vidéos, pourquoi tu te compliques » : voix Kael. Points mineurs connus : capture EUR-Lex rognée en P3, fond légèrement bicolore en P10 |
| **3 shorts « cerveau FynoBrain »** : A banque (blocage de compte), B résidence fiscale (art. 4 B), C TVA des formations en ligne | 9:16, environ 55 à 65 s, format DAC8 | thèmes du cerveau (banque 414 occurrences, résidence fiscale 230, TVA 61) | `output/shorts_cerveau/SCRIPTS_ET_SOURCES.md`, voix Kael phrase par phrase dans `voix_a`, `voix_b`, `voix_c` ; scripts `tools/short_media/` | **livré et validé** le 15/12 (« Shorts validés ») : `short_A_compte_bloque.mp4` 57 s, `short_B_residence_fiscale.mp4` 55 s, `short_C_tva_formation.mp4` 58 s, branding bleu / violet | QC et planches dans `output/shorts_cerveau/`, générateurs dans `tools/short_media/cerveau/` |
| **Short « Créer avant de partir »** (ultra dynamique) | 9:16, 40,2 s, voix Kael accélérée (1,18), sous-titres mot à mot, 17 plans | cerveau : `timing_structuration`, 139 occurrences ; faits art. 4 B, 155 A, 1736 IV CGI vérifiés sur le BOFiP | `output/short_creer_avant/` : SCRIPT_ET_SOURCES.md, QC.md, planche.jpg, voix ; générateur `tools/short_media/creer_avant/` | livré 15/12 ; 30 crédits Higgsfield (5 plans MiniMax Hailuo) | Demande : « accélère la cadence… hook clair et voyant dès le début… d'autres images et photos réelles… utilise bien Higgsfield ». À vérifier à l'oreille : « par compte » vers 27 s |

**Total : 43 lignes de livrables**, dont :
- 13 vidéos longues 16:9 livrées (vidéos 5, 6, 7, LLC, banque, T002 YouTube, T002 VSL, L1, L2, L3, L4, Choisir pays 2027, Top 10 pays 2027), plus l'extrait test du Top 10 ;
- 109 shorts ou réels verticaux en 13 séries (7 + 7 + 5 + 5 + 5 + 11 + 12 + 7 + 4 + 11 + 12 + 11 + 12), plus le react, le short canapé, le test sh11, le DAC8 et les 3 shorts cerveau (validés le 15/12) ;
- 7 extraits ou images de décor, et les livrables de la mission « référence N4IfJNCw0mo » (son, analyse, partie 3, minute).

---

## 2. Branding et style par type de vidéo

Attention : la charte a évolué. Jusqu'au 13/12, les vidéos utilisaient l'accent **violet #5B4BFF** et les polices Lexend / Inter Tight. Depuis le 14/12 (décor, référence N4IfJNCw0mo, short média), la règle de `CLAUDE.md` s'applique : **#0D082E, #0F0A13, #FFFFFF, #F1F1F3, beige #E7E4DD en accent, Inter seule, pas d'or ni d'orange**. Pour une nouvelle vidéo longue, appliquer cette charte récente. **Tranché par Tiziana le 15/12** : les vidéos Fynovates en motion design et voix off gardent le branding bleu / violet (#5B4BFF, lavande #A99FFF, fonds navy). Le beige ne vaut que là où il a été demandé (décor, style N4IfJNCw0mo).

### 2.1 Vidéos longues YouTube filmées (vidéos 5, 6, 7, T002 YouTube, L1 à L4)

Référence complète : `youtube/llc/IDENTITE_AUDIOVISUELLE.md`.

| Élément | Règle |
|---|---|
| Format | 1920x1080, 25 i/s, H.264 CRF 18, débit max 12 Mb/s, AAC 320 kb/s |
| Couleurs | navy #0D082E (fonds), noir #0F0A13, blanc, accent violet #5B4BFF / lavande #A99FFF, vert #2F9E6B (validation), rouge #E5484D (alerte), ivoire #F4F3F8 (panneaux clairs) |
| Typo | Lexend (titres, chiffres), Inter Tight (texte), Lexend Exa en capitales espacées (surtitres) |
| Fonds des graphismes | dégradé radial navy + grille fine violette à 12 à 14 % |
| Mise en page | caméra plein cadre avec recadrages alternés (plans W, W2, M, C), poussée lente continue d'environ 4 %, « punch-in » de 9 % sur les mots forts ; graphismes accrochés au mot prononcé ; jamais plus de 3 ou 4 lignes de texte à la fois ; ne jamais couvrir la présentatrice |
| Motion design | beaucoup d'incrustations d'appareils : MacBook + Safari avec captures réelles de sites officiels et surlignages synchronisés, iPhone (application générique, pas de logo de marque), iPad (PDF), cartes interactives d3 (caméra qui vole d'un pays à l'autre), globe, frises, compteurs |
| Synthé (lower third) | au premier passage de Tiziana : carré blanc avec l'icône Fynovates navy + bloc navy, nom « Tiziana » (Lexend 46 px blanc) et rôle « FONDATRICE DU CABINET FYNOVATES » (Lexend Exa capitales, lavande), à gauche, environ 6 s. Demande du 23/11 : « la présenter avant tout comme la Fondatrice du cabinet Fynovates et mettre le logo » |
| Chapitres | carton plein écran navy, grand numéro violet, barre de progression à 5 segments, repère d'étape discret en haut à gauche |
| Outro | après le « tchao » : écran de fin de 9 s, fond navy, phrase de fin, deux zones vidéo + rond d'abonnement pour les éléments d'écran de fin YouTube, mot-symbole FYNOVATES blanc ; logo « qui se construit » (demande du 23/11 : « une belle outro avec le logo Fynovates ») |
| CTA | vidéo 5 : réservation d'un appel ; T002 YouTube et L1 à L4 : « DIAGNOSTIC » / abonnement |
| Sous-titres | Inter SemiBold 48 px, blanc, léger contour, **sans bandeau ni surlignage** (24/11), 2 lignes au plus |
| Son | voix traitée, −14 LUFS, crête −1 dBTP ; musique calme originale (nappe + piano feutré, sans percussions) sous la voix avec ducking (gain d'environ 0,30, plus présente sur le titre et la fin) ; souffle aux transitions, « blip » discret aux apparitions, impact grave + tic sur les chapitres |
| Montage | couper **tous** les silences, bégaiements, répétitions, reprises et toux ; synchro labiale parfaite ; ne jamais couper un mot (retour du 04/12) ; pas de plan d'une seconde sans parole |

### 2.2 VSL (T002 VSL)

Même moteur et même charte que 2.1, avec la partie offre conservée. Écran de fin : « Réservez votre session stratégique » / « Calendrier juste en dessous de cette vidéo » (pour une page de réservation). Un seul fichier (24 min 45), encodé en HEVC pour rester sous 400 Mo. Exigence la plus forte de Tiziana sur ce format : silences et répétitions, sans couper de mots.

### 2.3 Vidéos longues au style d'une référence

| | **Choisir pays 2027** (référence `8e0ZGwDlE6g`) | **Top 10 pays 2027** (style des shorts, branding Fynovates) |
|---|---|---|
| Couleurs | navy #0D082E, violet #5B4BFF, lavande #A99FFF, ivoire #F4F3F8 | navy, violet, lavande, ivoire |
| Typo | éditoriale à empattements : sous-titres Fraunces Medium 54, blancs, contour navy, apparition mot à mot ; mots-clés en capitales qui « pop » | Lexend ; mots-clés sur bout de papier déchiré, soulignés violet |
| Mise en page | 2 angles simulés par recadrage (W, W2, M, C, plus L et R quand un texte est à côté d'elle), punch-in de 5 à 10 % ; listes 01/02/03, comparaisons en 2 colonnes, document sous loupe, frise ; cartons plein écran « Critère n sur 5 » | caméra plein cadre, recadrages A / B / C alternés à chaque coupe, poussée lente ; cartes « collage » sobres (1 visuel + 1 ou 2 mots) sur papier ivoire, nuit navy ou B-roll assombri, caméra incrustée en haut à droite ; B-roll plein écran ou polaroïd d'au moins 2,5 s |
| Transitions | coupes franches, zoom rapide ou carton aux changements de partie | fondus doux, **aucun flash ni son de transition**, pas de plan d'une seconde |
| Synthé | gabarit propre au style de référence | carte blanche arrondie, icône, barre violette, « Tiziana » / « Fondatrice, Fynovates », zoom 1,3 ; accroche sur papier déchiré au début |
| Son | musique d'ambiance basse et continue, petits pops et bruits de papier discrets | fond musical discret à environ 17 dB sous la voix, −14 LUFS |
| Règle 2027 | tout « 2026 » devient « 2027 » à l'écran, le « en 2026 » oral est coupé quand c'est naturel ; nuances du fact-check appliquées | idem |

### 2.4 Vidéos 100 % motion design en voix off (LLC, banque)

Même moteur et même identité que 2.1 (fond navy animé, grille, appareils, cartes), plein écran, sans image filmée. Voix de synthèse **Kael** (ElevenLabs), réplique par réplique, animations accrochées aux mots. La voix est signalée comme voix de synthèse dans les livrables. Chaque réplique est sourcée (`SOURCES_ET_VERIFICATIONS.md`).

### 2.5 Shorts et réels tirés des vidéos filmées, première génération (shorts vidéos 5, 6, 7, T001, T002, L1 à L4, réels R1 à R11)

| Élément | Règle |
|---|---|
| Format | 1080x1920, 25 i/s, H.264 |
| Mise en page | écran partagé permanent : **en haut** la présentatrice, 1080x760 (recadrage visage) ; **en bas** le panneau de motion design, 1080x1160 (relevé vers le haut à la demande du 24/11) ; zone utile du panneau : marge gauche 40 px, haut 24 px, 840x740 px, pour ne pas passer sous la description ni sous les icônes à droite |
| Motion design | appareils : iPhone, iPad, MacBook, fenêtre Safari, appli de cartes générique, checklist, calendrier, recherche, tableau de bord, cartes comparatives, tampon ; chaque visuel illustre la phrase dite |
| Sous-titres | même style que la vidéo longue : Inter SemiBold 52, blanc, contour fin, sans surlignage, posés à la jonction des deux zones (y ≈ 736) |
| CTA | 4,2 s, **plein écran** (la présentatrice disparaît), volet navy, icône Fynovates, bulle de commentaire, pastille blanche avec le mot-clé, badge YouTube « Vidéo complète sur YouTube ». Mot-clé : « VIDÉO » (vidéo 5), « DIAGNOSTIC » (T001, T002, L), mot-clé propre à chaque réel (DIAGNOSTIC, POKER, TVA, YOUTUBE, CADEAU, ASTUCE, FIVERR, SNEAKER) |
| Son | voix coupée comme l'image, musique calme basse, un souffle par scène |
| Livraison | un zip par série avec `LISEZMOI.txt` (liste, CTA, ce qui a été coupé faute de source) |

**Shorts des vidéos motion design (LLC, banque)** : autre mise en page. Titre du short en haut (surtitre + titre), vidéo 16:9 pleine largeur au centre avec ses sous-titres d'origine, carton CTA de 4,2 s à la fin (« Commente BANQUE… »). Une version verticale plein écran a été proposée, sans réponse.

### 2.6 Shorts pays s01 à s12 (style du short de référence `d2iupPWlFm0`)

| Élément | Règle |
|---|---|
| Couleurs | palette fournie par Tiziana le 10/12, « Proposition 55, Anthracite et peau » : anthracite #1A1919, gris studio #3C404C, soie ivoire #F3EDE4, beige peau #E0A88C. Ce n'est pas la palette Fynovates : elle ne vaut que pour cette série |
| Logo | retiré à la demande (« est-ce que tu peux enlever le logo Fynovates ? », 10/12) |
| Accroche | papier déchiré au début (3,4 s), assez petit pour ne pas déborder, qui dit exactement de quoi parle le short |
| Mots-clés | en italique élégant (Playfair Italic), sur un bout de papier, avec une animation élégante, ni gras ni surligné |
| Motion design | fond blanc façon feuille de papier légèrement froissée, schémas dessinés au feutre noir, nets et fluides ; photos découpées en noir et blanc ; cartes et pays plutôt que des personnages ; B-roll plein écran ou polaroïd, qui ne dure pas qu'une seconde ; caméra en vignette pendant les cartes |
| Interdits | textes qui débordent ou se chevauchent, sous-titres noirs sur la tête, textes trop bas, flashs blancs, bips à chaque animation, sons à chaque transition, éléments qui restent une seconde, surcharge (« sobriété intelligente ») |
| Son | musique légère et dynamique, d'abord à environ 8 dB sous la voix, puis « plus discrète et pro » (niveau final **à confirmer**) |

### 2.7 Shorts Top 10 (sh01 à sh11) et shorts pays 2027 (p01 à p12)

| Élément | Règle |
|---|---|
| Format | 1080x1920 ; caméra recadrée en vertical (plans A, B, C alternés, plan d'au moins 2,6 s, poussée lente) |
| Couleurs et typo | navy, violet #5B4BFF, ivoire ; Lexend ; barre de progression violette de 9 px en haut |
| Zones | logo en haut vers y 92, mention de source vers y 150, contenu des cartes entre y 300 et y 1400, sous-titres à y 1500 sur les cartes et y 1330 sur la caméra, interface des Shorts sous y 1620 |
| Accroche | **encadré simple** blanc sur 2 lignes (hook4), en **écran partagé** : visage en haut, vidéo de la destination en bas (960 px), encadré au milieu (y 960), jointure violette de 6 px. Rien ne recouvre l'accroche |
| Interdits | « numéro 4 », « n°4 top 10 », toute mention de classement (« c'est les shorts, les gens ne comprennent pas le contexte ») ; accroches « futuristes et grasses » ; montrer des dollars quand elle parle d'euros ; montrer un autre lieu sous le nom d'un pays |
| B-roll | uniquement libre de droits (Mixkit Free, Coverr non premium, Pexels) ou vidéos fournies par Tiziana (La Valette pour Malte) ; drapeaux du pays en vidéo |
| Motion design | cartes plein écran, pops, poussées, punchs de zoom, B-roll ; « beaucoup plus de motion design » |
| Fin | pastille « Le top 10 complet est sur la chaîne » |
| Son | fond musical à environ 17 dB sous la voix, −14 LUFS |
| Version « rapide » | silences compressés + accélération ×1,25 (Rubber Band) sans dégrader le son (retour du 12/12) |

### 2.8 Short react

Écran partagé : réaction de Tiziana en haut, vidéo d'origine en bas avec son son ; à la fin de la vidéo du bas, image figée, floutée et assombrie avec un bouton pause, et Tiziana continue seule. Accroche dans l'encadré des autres shorts pendant 3 s. Sous-titres de la créatrice sur le mur au-dessus de sa tête, ceux de Tiziana sur la vidéo en pause. −14,2 LUFS.

### 2.9 Décors (extraits 16:9 et shorts)

| Décision | Détail | Date |
|---|---|---|
| Intégration avant tout | aucun signe d'incrustation : pas de liseré blanc dans les cheveux, pas de pixels qui bougent, pas de parties du corps qui disparaissent (cheveux, épaules, doigts, siège), flou de bougé naturel, même grain et même lumière | 14/12 |
| **Version A** (image fixe 4K) | bureau de direction d'un cabinet de fiscalité internationale : bibliothèque noyer foncé et laque bleu nuit à gauche (6 dos de livres juridiques lisibles), mur laqué bleu nuit au centre avec l'emplacement du logo, panneau de verre avec une carte du monde à droite. Pas de doré, pas de couleurs chaudes saturées. **Validée** | 14/12 |
| **Siège** | le fauteuil gaming doit disparaître ; **« Fauteuil alternatif »** (fauteuil de direction en cuir noir) retenu | 14/12 |
| **Décor « mur »** (format YouTube, rush « Comment t'expatrier ») | garder le premier plan, la chaise et la table derrière ; prolonger le mur gris sous la fenêtre partout derrière (fenêtres et volets supprimés) ; à droite, cadre en verre avec le logo FYNOVATES, assez petit pour que cheveux et chaise ne passent pas dessus ; à gauche, plantes retirées, livres et dossiers à la place ; au-dessus des dossiers, **cadre en bois clair** avec une carte du monde horizontale, pas trop grand. Images générées avec Nano Banana Pro. Note : la demande parlait de « bordures dorées » pour le cadre du logo, ce qui contredit la règle « pas d'or » : **à confirmer** | 14/12 |
| **Décor « tableau »** (short canapé) | garder la pièce d'origine, remplacer seulement le tableau par une carte du monde, retirer les objets devant, ambiance 15 h ; petit cadre avec le logo Fynovates sur le pan de mur derrière, centré sur la colonne, plus gros, dans la même perspective que le tableau | 14/12 |
| Accessoires (extrait bureau 10 s) | micro remplacé par un micro plus stylé (laiton), télécommande retirée, petit cadre avec une vraie photo de Tiziana (celle qu'elle a choisie), fauteuil d'avocat | 14/12 |
| Veste beige | testée (Genjutsu, 132 crédits) puis abandonnée | 14/12 |
| Coût | toujours estimer les crédits Higgsfield et attendre la validation ; méthode locale (détourage + incrustation) préférée à la régénération vidéo | 14/12 |

### 2.10 Vidéos au style de la référence `N4IfJNCw0mo` (partie 3, extrait d'une minute)

La recette en 15 règles est dans `output/style-reference.md` §11. L'essentiel :
- environ 13 coupes par minute, plan moyen de 4,3 s, coupes en fin de phrase uniquement ;
- un événement visuel au plus toutes les 4,5 s ;
- punch-in de ×1,00 à ×1,10, plongée zoom vers la caméra, sortie en zoom rapide ;
- **pas de sous-titres intégraux** : 3 phrases ou titres clés par minute, en Inter Black 900, un seul mot en beige #E7E4DD ;
- compteurs, documents réels surlignés en beige, cartes en verre dépoli sur fond marine avec grille ;
- caméra en vignette arrondie, bordure beige de 3 px ;
- étalonnage sombre et neutre (pas le tungstène orange de la référence) ;
- **aucune musique** ; effets sonores libres de droits sur les plongées et les apparitions ; −14 LUFS, crête −1 dBTP ;
- jamais de texte sur le visage, ni sur le logo mural ou la carte.

### 2.11 Shorts média (voix off, sans facecam)

Charte complète dans `PASSATION.md` §3 et `output/short_media/STYLE.md`. L'essentiel :
- 9:16, 1080x1920, 30 i/s, 55 à 75 s ;
- palette Laque (#0D082E fond, #0F0A13 bandeaux, blanc, #F1F1F3, beige #E7E4DD en accent), Inter seule, Black 900 pour les titres, vert et rouge seulement pour les petits tags +/− et les tampons ;
- bandeaux titre empilés en haut à gauche (ligne 1 blanche, ligne 2 beige), à la place des sous-titres ;
- tag « Illustration » ou « Image réelle » sur chaque plan, et crédit sur chaque image réelle ;
- zone de sécurité : rien dans les 250 px du haut ni les 350 px du bas ;
- voix **Kael** ; effets sonores 12 dB et musique 22 dB sous la voix ; master −14 LUFS ;
- carte de fin « FYNOVATES » + « Audit offert, lien en bio ».

---

## 3. Préférences et corrections de Tiziana encore valables

| Date | Préférence ou correction |
|---|---|
| 23/11 | Couper **tous** les bégaiements, reprises, répétitions et silences. Point répété sur presque chaque vidéo (01/12, 03/12, 04/12, 07/12, 09/12, 11/12) |
| 23/11 | Présenter Tiziana comme « la Fondatrice du cabinet Fynovates », avec le logo |
| 23/11 | Plus de dynamisme ; pas de coupes ni de transitions bizarres ; aucun texte ou sticker coupé par le bord |
| 23/11 | Beaucoup de motion design « cartes interactives », « fenêtre Safari de MacBook », iPhone, iPad (redit les 24/11, 01/12, 03/12) |
| 23/11 | Une belle outro avec le logo Fynovates après le « tchao » |
| 23/11 | Livrer en 1080p |
| 24/11 | Musique de fond moins forte, « ambiance professionnelle tranquille » |
| 24/11 | Sous-titres sans surlignage carré, sans surlignage du tout |
| 24/11 | Shorts : partie motion design plus haute, rien sous la description ni sous les icônes à droite |
| 24/11 | CTA des shorts tirés d'une vidéo YouTube : « commente VIDÉO pour recevoir la vidéo en entier », en plein écran, avec le logo YouTube |
| 01/12 | Pouvoir télécharger tous les shorts d'un coup : un zip par série (redit les 06/12, 11/12, 13/12), « tous en super qualité » |
| 01/12 | Voix off des vidéos motion design : **Kael** (ElevenLabs), « voix masculine douce » |
| 03/12 | Synchro du son et des lèvres parfaite ; attention aux toux |
| 04/12 | Une vidéo = un seul fichier, pas de découpe en parties |
| 04/12 | Ne pas couper si fort qu'on coupe des mots : « garde quand même une logique » |
| 04/12 | Remplacer « 2026 » par « 2027 » partout pour les vidéos pays |
| 04/12 | Tirer des shorts de toutes les vidéos longues |
| 04/12 | Répondre en français |
| 09/12 | Transitions intelligentes : pas de plan d'une seconde où on la voit sans qu'elle parle (redit le 11/12 : « pas de plan de 1 seconde et ça switche ») |
| 10/12 | Pas de bips à chaque animation, pas de sons à chaque transition, pas de flashs blancs ; transitions discrètes et élégantes |
| 10/12 | Pas de textes qui débordent, qui se chevauchent, ni trop bas ; pas de sous-titres noirs sur la tête |
| 10/12 | Mot mis en valeur : italique élégant, pas gras, pas surligné, avec une animation élégante, sur un bout de papier (série s01 à s12) |
| 10/12 | Accroche textuelle au début, sur papier déchiré, qui dit exactement le sujet, sans déborder |
| 10/12 | Plus de B-roll, qui ne dure pas qu'une seconde, plein écran possible ; des pays ou une carte plutôt que des personnages |
| 10/12 | Sobriété intelligente : pas de textes partout, rien qui reste une seconde à l'écran |
| 10/12 | Fond sonore plus discret et pro |
| 12/12 | Quand il y a des incrustations ou du motion design, **pas de petit encart avec la tête de la femme** dedans (shorts Top 10) |
| 12/12 | Accélérer la cadence possible, mais le son doit rester de bonne qualité |
| 12/12 | Accroches qui donnent envie : pas « futuristes et grasses » ; illustrer le sujet (exemple Malte : B-roll de Malte en transparence, drapeaux, animation du remboursement) ; puis « trop chargé : juste un hook dans un encadré simple » |
| 12/12 | Jamais « numéro 2 », « n°4 top 10 » ni classement dans les shorts |
| 12/12 | Accroche en écran partagé : femme en haut, vidéo de la destination en bas, accroche au milieu |
| 13/12 | La monnaie montrée doit correspondre à celle dite (euros, pas dollars) |
| 14/12 | Avant toute dépense Higgsfield : estimation des crédits et validation ; jamais deux fois la même génération ; le moins de crédits possible ; rendu local plutôt que Seedance |
| 14/12 | Décors : qualité d'intégration prioritaire, perspectives réalistes, aucun pixel ou partie du corps qui disparaît ; logo Fynovates réel uniquement ; Nano Banana Pro pour les images |
| 14/12 | Garder Tiziana sans la veste de tailleur beige |
| 14/12 | Décor version A, fauteuil alternatif |
| 15/12 | Étape par étape : ne passer à la suivante qu'après validation |
| 15/12 | Respecter le code couleur Fynovates même en copiant le style d'une référence |
| 15/12 | Short média : **pas de facecam**, pas de présentateur ; voix française (pas de voix anglaises) ; « reprends la même voix off que sur les dernières vidéos » (Kael) |
| 15/12 | Toute idée de contenu ou de short passe par le cerveau FynoBrain, retours manuels compris (voir `CLAUDE.md`) |
| permanent | Charte : pas d'or ni d'orange ; Inter seule ; coins arrondis ; pas de texte contouré ; pas de tiret long à l'écran ; images en fondu |
| permanent | Rigueur juridique : rien de non sourcé à l'écran ; un fait non vérifié est supprimé, jamais reformulé au flou ; nuancer à l'écran ce qui est trop catégorique à l'oral |
| permanent | Notifier à chaque livraison, avec le fichier joint |

---

## 4. Questions ouvertes et tâches non terminées

### 4.1 En cours

1. **Short DAC8** : refait en violet le 15/12 (« Refaire DAC8 violet »), livré : `output/short_media/short_DAC8_fynovates_violet.mp4`. Le fichier beige reste à côté.

### 4.2 Questions posées à Tiziana, sans réponse

| Sujet | Question |
|---|---|
| Extrait d'une minute | Prolonger à 1 min 13 ou garder 51 s ? |
| Partie 3 (13,5 s) | Retirer les tuiles d'icônes sur « France » pour rentrer dans la tolérance de rythme ? |
| Extrait 15 s décor v4 | Le mouvement des doigts et des épaules est-il bon maintenant ? |
| Extrait mur v8 | Les altérations au niveau du siège et des épaules sont-elles réglées ? |
| Short canapé v6 | Corriger l'éclat vert d'environ 0,5 s vers 36 s ? |
| Short react | Phrase exacte vers 38 s ; accord de la créatrice de la vidéo du bas ; musique ou phrase de fin ? |
| Shorts pays s01 à s12 | Niveau de musique ; phrase du s08 (« bien supérieure à un vrai statut » ?) |
| Top 10 pays (long) | Timecodes des dernières « coquilles » repérées |
| Shorts LLC et banque | Version verticale plein écran ? |
| Réels | R7 (sugar dating) à valider avant publication ; anecdotes clients réelles et anonymisées ? ; diagnostic gratuit ou payant ? |
| Shorts L1 à L3, T002 | Cas clients et histoires racontées à l'écran : réels (anonymisés) ou illustratifs ? |
| Charte | Les anciennes vidéos en violet #5B4BFF doivent-elles passer à la charte beige ? Le cadre « bordures dorées » de l'extrait mur est-il compatible avec « pas d'or » ? |
| L4 et T002 | Encore marquées « ouvertes » dans d'anciennes notes alors qu'elles ont été livrées le 06/12 : à confirmer |
| Reels concurrents | Deux reels signalés le 13/12 (voir `CLAUDE.md`) : il faut une capture ou une transcription |

### 4.3 Non commencé (sujets identifiés, pas montés)

| Rush | Sujet |
|---|---|
| 260806 | Vidéo 1 « La holding : l'outil que les riches utilisent » (0:00:06 à 0:14:38) |
| 260806 | Vidéo 4 « 5 raisons de s'installer à Hong Kong » (0:45:32 à 1:00:18) |
| 260806 | Montage complet d'une vidéo au style N4IfJNCw0mo avec le nouveau décor (seuls 15 s et 51 s existent) : il faudrait étendre le décor sur tout le passage (crédits à chiffrer). Pas demandé explicitement : **à confirmer** |
| 260612 | Pubs A, B, C (T003) et pub D (T004, à reconstituer) |
| 260708 | T002 (5 pubs « Carte de rupture fiscale »), T003 (vidéo de page de remerciement), T004 (VSL V2). La vidéo de ces prises n'a jamais été téléchargée |
| Short média | 3 sujets proposés dans `output/short_media/PROCHAINS_SUJETS.md` |
| Idée | Lot de 30 shorts (scripts en parallèle par sous-agents) : en discussion |

### 4.4 Contraintes techniques à connaître

- Disque presque plein (environ 230 à 300 Mo libres à la fin) : `ffmpeg -nostdin`, chemins absolus dans `rm`, supprimer les images intermédiaires après chaque rendu.
- Interdit de supprimer `youtube/v8_pays/build/gfx` et les anciens mp4 v8 (refusé par le contrôle de sécurité).
- Refusés : yt-dlp, curl avec un user-agent ou un referer usurpé. YouTube s'analyse avec les outils vidIQ (crédits vidIQ à 0 jusqu'au 23/12/2026).
- Les sources de travail (`s0806/mezz.mp4`, voix traitées, transcriptions) étaient dans le scratchpad de la session : une nouvelle session devra re-télécharger les rushs depuis Dropbox (liens dans le fichier privé) et refaire les mezzanines.
- Solde Higgsfield le 15/12 au matin : environ 812 crédits (avant le short DAC8, environ 14 crédits).
