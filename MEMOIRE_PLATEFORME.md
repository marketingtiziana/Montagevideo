# Mémoire du projet : plateforme FYNOVATES × Tiziana

À coller ou à lire au début d'une nouvelle conversation. État au 17 décembre 2026.

## 1. La plateforme

- Guide de stratégie et de création pour Fynovates (le cabinet) et Tiziana Caci (Madame Caci).
- Code : dossier `workspace/` du dépôt GitHub `marketingtiziana/Montagevideo`. Vite + React + TypeScript + Tailwind, routage par `#` (HashRouter), `base: './'`.
- Branche de travail : `claude/inspiring-bardeen-g4y2dh`. Pull request en brouillon : https://github.com/marketingtiziana/Montagevideo/pull/31
- Lien en ligne (Vercel, projet `fynovates-mindmap-llc`) : https://fynovates-mindmap-llc-git-claud-72619a-marketing-8919s-projects.vercel.app
- Le dossier `pipeline/` du même dépôt est un autre outil : le montage automatique de reels verticaux.

## 2. Principe de la plateforme

- C'est un guide de référence à consulter, pas un outil de suivi : pas de Kanban, pas de statuts de production.
- Exceptions où l'on peut écrire, avec données partagées dans Supabase : les votes de branding, l'Espace Simon (setter), À tourner, À réagir, Posts planifiés.
- Séparation des plateformes : chaque espace ne montre que ce qui appartient à sa plateforme. Jamais un visuel Instagram dans l'espace YouTube, par exemple.
- L'identité de marque vient de deux PDF retranscrits mot pour mot : `/brand-book/tz` (personnage Tiziana) et `/brand-book/fn` (ADN Fynovates V1).

## 3. Le menu (`workspace/src/lib/nav.ts`)

| Groupe | Pages |
| --- | --- |
| Espace Tiziana | À tourner · Questions pour vidéos académiques · À réagir : Les vidéos, Extraits, Commentaires |
| Setter | Espace Simon (`/setter`) |
| Espace Lupo | Parcours & CTA · Liens des funnels |
| Calendrier | Posts planifiés (lit Metricool) |
| Fynovates | ADN · Branding (vote) |
| Tiziana Caci | ADN · Branding (vote) · Formats à tourner |
| Plateformes | YouTube, Instagram, TikTok, LinkedIn Fynovates · Instagram Tiziana · Instagram Tiziana Business · LinkedIn Tiziana (tous avec vote) |
| Indisponible | Rythme de publication (page verrouillée) |

Le groupe accepte les drapeaux `highlight`, `whiteLabel`, `bg`, `whiteBox`, `cinema`, `minimal`. Une page accepte `locked`, `vote`, `symbol`, `section`. Le composant `Locked` a un mode `always`.

## 4. Les votes

- Composant `src/components/TextureVote.tsx`, galerie `VoteGallery` dans `src/views/plaquette/BrandingMiniatures.tsx`.
- Table Supabase `public.brand_texture_votes`. Chaque personne choisit 3 propositions par ordre de préférence (3, 2, 1 points).
- Tableaux de vote : `fn`, `tz`, `yt`, `ytb`, `igtz`, `igfn`, `ttfn`, `litz`, `lifn`, `igtzb`.
- Ajouter un tableau : l'ajouter au type `Board`, puis mettre à jour les deux contraintes `brand_texture_votes_board_check` et `brand_texture_votes_choices_range` par une migration Supabase.
- Instagram Tiziana Business (`igtzb`) : 10 directions de feed dans `workspace/public/feed-instagram-tiziana-business/01.webp` à `10.webp`, listées dans `FEEDS_IG_TZB` (`src/lib/seed/miniaturesYoutube.ts`).
- Instagram Tiziana (`igtz`) : une seule personne a voté, pour la direction 12.

## 5. Les deux bases Supabase

| Projet | Identifiant | Usage |
| --- | --- | --- |
| Plateforme | `rscnqkmeczicigxvgtxf` | Votes, setter, à tourner, etc. Clé publique `sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2` |
| FynoBrain | `hcphadatnekfumutaygv` | Le cerveau : appels, statistiques, apprentissage |

## 6. Méthode de travail pour chaque modification

1. Dans `workspace/` : `npx tsc -b && npm run build`.
2. Vérifier avec Playwright sur `npx vite preview --port 4179`, en iPhone 13 et en bureau 1440 × 900. Bloquer les écritures Supabase pendant le test (`page.route`, réponse 204 aux requêtes autres que GET).
3. Arrêter l'aperçu : `pkill -f "vite preview --port 4179"`.
4. Depuis la racine : `git add -A workspace/src` (plus les dossiers d'images ajoutés), commit, puis `git push origin claude/inspiring-bardeen-g4y2dh`.
5. Attendre que Vercel passe en « Ready ».

Règles : ne pas modifier le `.gitignore` racine, ne mettre aucun nom de modèle d'IA dans les commits.

## 7. Règles de contenu

- N'inventer aucun titre, diplôme, expérience, chiffre ni fait. Tout contenu fiscal est validé par Tiziana.
- Ne jamais supprimer les vraies lignes de `shoot_todo`. Pas de shorts YouTube dans l'Espace Simon.
- Ne jamais enregistrer l'email ni le nom d'un relecteur dans `metricool_posts`.
- Stories Madame Caci : changer les images d'arrière-plan d'une séquence à l'autre.
- Les images de la femme générées sur Higgsfield sont des sosies IA, pas des photos de Tiziana. Elle doit valider leur usage, et la mention IA d'Instagram s'applique.
- Écrans dans les visuels : génériques. Aucun logo ni interface d'OpenAI, Google, administration, média, banque ou plateforme vidéo. Seules marques visibles : Madame Caci et Fynovates.
- Chiffres affichés sur les planches Claude Design, à faire confirmer par Tiziana : « 800+ entrepreneurs accompagnés », « 8 ans de terrain » (le cerveau FynoBrain dit « 9 ans »).

## 8. Ressources Higgsfield

- Base des liens : `https://d8j0ntlcm91z4.cloudfront.net/user_3MxTC7FOScSwbWp7uRAV9aAXwFn/`
- Femme (même visage, agrandissements 4K) : fichiers `hf_20261215_0916…` (19 images, liste complète dans le prompt carrousels).
- Appareils, écrans blancs (`hf_20261216_1750xx_<id>.png`) : iPhone `bb8ce972`, flat lay `bfba9c1d`, iMac `0952a42d`, iPad `bc3ec12d`, MacBook `6984e183`, Watch + iPhone `6330dedc`, trio `d5c1f59d`, iPhone en main `36df4108`, Safari `c1f48f28`, article `cd1cb751`, calendrier `1ecec5d2` (affiche « Juin 2025 », à refaire), notes `13de350a`.

## 9. Carrousels Instagram Madame Caci

- Style retenu : clair et élégant (pêche `#e1a88b`, nude `#e9c8b3`, crème `#f2ede3`), textes aérés, femme détourée, appareils avec écrans incrustés en perspective.
- Couverture : seulement le hook en « Pourquoi… ? ». Page 2 : la mise en contexte.
- 10 sujets tirés de FynoBrain sur le thème « ChatGPT ne suffit pas pour sa structuration, sa fiscalité et son expatriation ».
- Prompt complet pour Claude Code (rendu HTML puis PNG 1080 × 1350, détourage rembg, écrans placés avec OpenCV) : à reprendre de l'ancienne conversation si besoin.

## 10. L'écosystème (description de l'utilisateur)

| Compte | Rôle |
| --- | --- |
| YouTube Fynovates | Toutes les vidéos longues : motion design en voix off, Tiziana face caméra, vlogs, interventions de l'équipe, podcasts |
| Instagram et TikTok Fynovates | 2 shorts par jour en voix off et motion design : actualité, concepts |
| LinkedIn Fynovates | La page du cabinet |
| Instagram Madame Caci | Le personnage de Tiziana experte en fiscalité, dirigeante de Fynovates : extraits YouTube, réactions |
| LinkedIn Tiziana | Son profil |
| Instagram Tiziana Business | À créer : l'entrepreneuse et la femme d'affaires |
| Threads Tiziana | À décider |

Recommandation pour les appels à l'action : les shorts Fynovates mènent vers YouTube ; YouTube, LinkedIn et Madame Caci mènent vers l'appel avec un conseiller ; Tiziana Business ne vend jamais.

À éclaircir : le compte @mentor_expatriation (suivi par FynoBrain) n'est pas dans cette description. Dans Metricool, YouTube et TikTok Fynovates sont rangés avec Madame Caci.

## 11. Le centre de contrôle

- Plan complet : https://claude.ai/artifact/8tNj8r97CnWWGG9BhcqkQL
- FynoBrain fait déjà chaque matin : analyse des appels Fireflies, statistiques Metricool, exemples gagnants et perdants.
- Manque encore : analyse des concurrents, veille actualité, scripts voix off, montage motion design, publication automatique par paliers.
- Le code de l'application FynoBrain n'est pas encore attaché : il faut le nom de son dépôt GitHub.
- Un dossier Drive vide « Claude - Centre de contrôle » a été créé : https://drive.google.com/drive/folders/1cCabPRE-sj4d43mLHcaunxSFLKnixPbH. L'utilisateur ne veut finalement pas des dossiers Drive ni des skills pour l'instant.

## 12. Préférences de travail

- Français familier, tutoiement. Réponses courtes et directes.
- Aller chercher l'information avec les outils plutôt que poser la question.
