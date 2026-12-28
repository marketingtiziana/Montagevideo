# Production quotidienne : 10 shorts actu Fynovates (tâche programmée, 10 h Europe/Madrid)

Ce fichier décrit, pas à pas, ce que fait chaque exécution automatique. Les consignes de `CLAUDE.md` priment.

## 0. Règles qui ne se négocient pas

- Réponses et textes en français. Jamais le mot « expat » dans un script, à l'écran ou en légende.
- **Fait non vérifié = supprimé.** Chaque chiffre ou règle doit venir d'une source officielle lue pendant l'exécution : Légifrance, impots.gouv, service-public, BOFiP, Banque de France, OCDE, Journal officiel, ou un site gouvernemental du pays concerné. Une source qui n'est pas officielle sert d'alerte, jamais de preuve.
- **10 est un plafond, pas un objectif.** S'il n'y a que 6 sujets vérifiables, on fait 6 shorts. On ne remplit jamais avec un sujet faible.
- Aucune donnée de prospect : pas de nom, pas d'email, pas d'identifiant. Les citations des appels sont reformulées.
- Visuels libres de droits uniquement :
  - Pexels, si la clé est disponible dans l'environnement ; les crédits vont dans la description.
  - Wikimedia sous licence libre.
  - Natural Earth.
  - Motion design maison.
- Jamais de personnalité générée par IA. Jamais d'extrait Instagram, TV ou YouTube.
- Photos en couleurs naturelles, sans filtre mauve.
- Supabase `fynobrain` est en **lecture seule**.

## 1. Choisir les sujets avec le cerveau FynoBrain (Supabase `hcphadatnekfumutaygv`)

1. Lire `manual_feedback` en entier (source prioritaire), puis `call_patterns` (occurrences desc, last_seen desc, limit 40).
2. Lire les `brain_sections` d'audience et de ton, `call_insights`, et `brain_figures` avec un statut validé.
3. Lire `metricool_posts` pour repérer ce qui a marché.
4. Lire `daily_ideas` pour éviter les doublons.
5. **Contrôler les doublons dans Metricool** avec `getScheduledPosts` sur les marques 8375886 et 5046173, sur les 30 derniers jours et les 7 prochains. Aucun sujet ou angle déjà programmé ou publié ne doit revenir.
6. Chercher l'actualité fiscale et patrimoniale des Français vivant hors de France :
   - lois de finances ;
   - BOFiP ;
   - conventions fiscales ;
   - échanges automatiques (CRS, CARF, DAC) ;
   - banques ;
   - retraite et sécurité sociale ;
   - règles des pays d'accueil.
7. Pour chaque sujet, noter le thème et le pattern FynoBrain d'origine, avec ses occurrences.

## 2. Script

- **Hook :** identification + vérité tranchée + promesse précise. Il s'affiche en entier dès la première image, au centre, avec le préfixe 🔴🇫🇷 |.
- **Longueur :** 8 à 9 lignes de voix, 30 à 40 s au total.
- **Fin :** une action concrète.
- Écrire `SCRIPT_ET_SOURCES.md` pour chaque short, avec :
  - les sources (URL officielles et date de lecture) ;
  - la trace FynoBrain ;
  - les crédits photo.

## 3. Voix (local, dans ce dépôt)

- `tools/short_media/actu3/tts3.py` : ElevenLabs. La clé est injectée par le proxy.
  - Voix `yG4Uc56cLYQyZFnWaYv2`, modèle `eleven_multilingual_v2`.
  - Réglages : stability 0.5, similarity 0.75, style 0.15, speed 1.12.
  - Ajouter le nouveau script au dictionnaire, avec une clé courte par short.
- `asm3.py` : coupe les silences à −42 dB et assemble avec 0,15 s entre les lignes. Il produit `voix_{k}.wav` et `lines_{k}.json`, qui donne les débuts de ligne T.

## 4. Montage (sandbox Higgsfield, `~/a3`, persistant)

1. Envoyer la voix en mp3 et les photos dans `~/a3/media`.
   - Envoi : `media_upload`, puis `curl PUT` avec l'en-tête `If-None-Match: *`, puis `media_confirm`.
   - Les photos Pexels se téléchargent directement par leur URL CDN.
   - Recadrer en 1080x1920 et nommer `px{id}_n.jpg`.
2. Dans `~/a3/gen3.py`, ajouter une branche `elif K=='<clé>':` sur le modèle de `bq`, `carf` et `cpt` :
   - le hook ;
   - les temps T ;
   - les plans ;
   - les cartes (helpers dans `extra3.py`) ;
   - les photos ;
   - les captions `C(...)`.

   Règles de montage :
   - Alterner cartes ou schémas et photos réelles.
   - Une seule caption par plan, sans tags ni sources à l'écran.
   - Ne jamais écrire le caractère `<` dans un texte JSX : utiliser ≤ ou « moins de ».
3. Créer `p_<clé>/` en copiant `~/a3/p_bq/{fonts,fable.d.ts,jsconfig.json,project.json}`. `project.json` est obligatoire pour Inter.
4. Lancer `bash ~/a3/regen.sh <clé>`, puis vérifier des images : `cd p_<clé> && FRAMES="1,9,17,28" timeout 110 higgsedit build edit_<clé>.jsx`. Regarder chaque planche. Si on voit un texte coupé, une police de secours, un débordement ou quoi que ce soit dans les zones de sécurité (250 px en haut, 350 px en bas), on corrige.
5. Lancer `python3 ~/a3/mix3.py <clé>` : booms, whooshes graves, drone et pulse, pour environ −14 LUFS.
6. Faire le rendu en tâche de fond, sandbox de taille xl : `higgsedit render . --out renders/<clé>.mp4 --quality final --bitrate 8M`.
7. Assembler la vidéo et le mix : libx264 crf 16, yuv420p, aac 256k → `~/a3/final_<clé>.mp4`.

## 5. URL publique de la vidéo

- Envoyer `final_<clé>.mp4` avec `media_upload` / PUT / `media_confirm`.
- Utiliser l'URL CloudFront renvoyée comme média Metricool.

## 6. Programmation Metricool (fuseau Europe/Madrid)

**Rythme de publication (consigne de Tiziana du 17/12/2026) :** on crée 10 shorts par jour, mais on n'en publie que **2 par jour**, un à **08:00** et un à **18:00** (Europe/Madrid). Les shorts du jour vont dans une file d'attente :
1. Lister avec `getScheduledPosts` les posts déjà programmés sur les marques 8375886 et 5046173, du lendemain jusqu'à 60 jours.
2. Compter, jour par jour, **tous** les posts vidéo déjà programmés sur les deux marques, y compris ceux qui ne viennent pas de cette routine : reels, TikTok, YouTube, vidéos LinkedIn. Les carrousels, stories et posts texte ne comptent pas. **Jamais plus de 2 shorts vidéo par jour au total** : un jour qui en a déjà 2 est plein, même s'ils sont à d'autres heures.
3. Repérer les créneaux libres (08:00 et 18:00) à partir du lendemain, sur les jours qui ne sont pas pleins.
4. Remplir les premiers créneaux libres dans l'ordre, en commençant par les meilleurs shorts. Les shorts du jour s'ajoutent en file d'attente après ceux des jours précédents.

Chaque short donne **deux** appels de programmation, un par marque (voir plus bas).

**Marque 8375886, « FYNOVATES & Partners »**
- Instagram @fynovates en **Trial Reel**, plus la page LinkedIn Fynovates.
- `providers` : `[{"network":"instagram"},{"network":"linkedin"}]`
- `instagramData` : `{"type":"TRIAL_REEL","showReelOnFeed":false}`
- `linkedinData` : `{"type":"post"}`

**Marque 5046173**
- TikTok @fynovates, plus la chaîne YouTube Fynovates en Short.
- `providers` : `[{"network":"tiktok"},{"network":"youtube"}]`
- `tiktokData` : `{"privacyOption":"PUBLIC_TO_EVERYONE","title":"<hook court>","isAigc":true}`. La voix off est générée par IA.
- `youtubeData` : `{"type":"short","title":"<hook ≤ 100 caractères>","privacy":"public","madeForKids":false,"category":"EDUCATION"}`

**YouTube : 1 seul short par jour (consigne de Tiziana du 17/12/2026).**
- YouTube ne prend qu'un short par jour de publication : celui de **08:00**, et aucun si un post YouTube est déjà programmé ce jour-là.
- Pour ce short : `providers` = `[{"network":"tiktok"},{"network":"youtube"}]`.
- Pour le short de 18:00 : `providers` = `[{"network":"tiktok"}]`, sans `youtubeData`.
- Avant de programmer, vérifier dans Metricool qu'aucun post YouTube n'est déjà programmé ce jour-là. S'il y en a un, on ne met YouTube sur aucun autre post de la journée.

**Texte de chaque post**
- Le hook, puis 3 à 5 lignes utiles.
- La source officielle en clair.
- « Photos : Pexels (auteurs) », si des photos sont utilisées.
- 3 à 5 hashtags.
- Pas de lien de prise de rendez-vous inventé.

**Mode validation obligatoire (consigne de Tiziana du 17/12/2026).** Rien ne part sans son accord.
- Utiliser `createScheduledPostForReview`, jamais `createScheduledPost`.
  - `reviewers` : l'e-mail de Tiziana, indiqué dans le prompt de la tâche programmée. Il ne s'écrit jamais dans ce dépôt public.
  - `approvalSystem` : `"any"`.
  - `notify` : true.
- Si l'offre Metricool refuse la validation (erreur de plan), utiliser `createScheduledPost` avec `"draft": true`. Le post reste en brouillon, que Tiziana valide à la main. Le signaler dans le compte rendu.
- Ne jamais publier en `autoPublish` direct sans validation.

## 7. Traçabilité et compte rendu

- Ajouter les scripts et sources dans `output/short_quotidien/<AAAA-MM-JJ>/`. Les mp4 sont ignorés par git.
- Commiter le code de montage. Ne jamais commiter de clé ou de lien privé.
- Finir par un compte rendu :
  - les sujets et leur trace FynoBrain ;
  - les heures programmées et les `plannerUrl` ;
  - les sujets écartés faute de source officielle.
