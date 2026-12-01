# Identité audiovisuelle de référence (vidéos 5 et 6 + shorts)

Relevé fait sur le code et les rendus des vidéos déjà montées (`youtube/v5`, `youtube/v6`, `youtube/v5/shorts`). La vidéo LLC réutilise **le même moteur** (`gfx.py`, `assets/`, `mix.py`, `subs.py`), sans nouvelle direction artistique.

| Élément | Règle commune |
|---|---|
| Format | 1920 × 1080, 25 i/s, H.264 (crf 18, débit max 12 Mb/s), AAC 320 kb/s |
| Couleurs | navy `#0D082E` (fonds), noir `#0F0A13`, blanc, accent violet `#5B4BFF` / `#A99FFF`, vert validation `#2F9E6B`, rouge alerte `#E5484D` ; ivoire `#F4F3F8` pour les panneaux clairs |
| Typographie | Lexend (titres, chiffres), Inter Tight (texte), Lexend Exa en capitales espacées (surtitres) |
| Logo | icône Fynovates en carré blanc / défonce, mot-symbole blanc ; outro « logo qui se construit » |
| Fonds | dégradé radial navy + grille fine violette à 12–14 % d'opacité, vignettage léger |
| Entrées | glissés rebondis (`spring` : cubic-bezier(.34,1.56,.64,1)), « pop » 0,5–0,6 s, volets (wipe) 0,35–0,45 s ; sorties en fondu 0,35–0,4 s |
| Rythme | un élément apparaît **sur le mot prononcé** (horodatage mot à mot) ; scènes de 5 à 40 s ; jamais plus de 3–4 lignes de texte simultanées |
| Densité | un graphisme quasi permanent ; mots-clés empilés en étiquettes navy ; fiches blanches à liseré coloré |
| Appareils | MacBook + Safari avec captures réelles de sites officiels, surlignages violets synchronisés ; iPhone (application générique) ; iPad (lecteur PDF) |
| Données | cartes d3 (caméra qui vole d'un pays à l'autre, épingles pulsées), globe orthographique, barres et compteurs animés |
| Chapitres | carton plein écran navy, grand numéro violet, barre de progression à 5 segments, volet de sortie ; repère d'étape discret en haut à gauche |
| Caméra virtuelle | poussée lente continue (≈ 4 %) en sens alterné, « punch-in » de 9 % sur les mots forts |
| Sous-titres | Inter SemiBold 48 px, blanc contour léger, **sans bandeau ni surlignage**, 2 lignes max, texte ivoire → encre sur panneaux clairs |
| Musique | nappe calme et piano feutré originaux (sans percussions), sous la voix à −30 % avec ducking, plus présente sur titre / fin |
| Bruitages | souffle (whoosh) aux transitions, « blip » discret à chaque apparition, impact grave + tic sur les chapitres |
| Mixage | −14 LUFS intégrés, crête −1 dBTP |
| Écran de fin | 9 s, deux zones vidéo + abonnement, logo Fynovates |

## Ce qui change pour la vidéo LLC
- Aucune image filmée : le « plateau » est le fond navy animé de la charte ; toutes les scènes sont plein écran.
- Narration : voix de synthèse masculine (ElevenLabs, voix « Kael »), générée réplique par réplique. **Ce n'est pas une voix humaine enregistrée** ; c'est indiqué dans les livrables.
- Les animations sont accrochées aux mots de la narration (alignement automatique), comme pour les vidéos 5 et 6.
