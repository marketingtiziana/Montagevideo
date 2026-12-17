# Short actu « Comptes oubliés : l'État veut se servir » (format news, style Brut, branding violet)

Trace FynoBrain : thème `banque_et_paiements` (414 occurrences, 1er thème). Hook construit selon la structure validée dans manual_feedback : identification + vérité tranchée + promesse précise.

## Script (une phrase par carte violette, voix Kael rapide en option)

| # | Visuel réel | Texte à l'écran |
|---|---|---|
| 1 HOOK | Façade du Sénat | EXPAT, TON VIEUX COMPTE EN FRANCE ? / LE SÉNAT VEUT EN PRENDRE 35 % |
| 2 | Façade Caisse des dépôts | Compte sans opération depuis 10 ans = transféré à la Caisse des dépôts |
| 3 | Capture du rapport du Sénat | Le gouvernement propose d'y prélever 17 % en 2027 |
| 4 | Hémicycle / Sénat | Le Sénat a voté 35 % |
| 5 | Palais Bourbon | Rien n'est définitif : le budget 2027 est encore en discussion |
| 6 | Chiffre animé | 8 à 8,5 milliards d'euros dorment à la Caisse des dépôts |
| 7 | Chiffre animé | Seulement 12 % ont été réclamés depuis 2016 |
| 8 | Tag vert | Si tu réclames, la somme prélevée t'est rendue, avec intérêts |
| 9 | Capture du site Ciclade | Vérifie gratuitement sur Ciclade, le site de la Caisse des dépôts |
| 10 | Tampon rouge | Attention aux arnaques : la Caisse des dépôts ne contacte jamais les particuliers |
| 11 | Endcard Fynovates | Avant de partir, fais le tri dans tes comptes français |

## Sources (vérifiées le 16/12/2026)

- Rapport général du Sénat sur le PLF 2027, article 23 (senat.fr/rap/l26-156-21) : taux 17 %, assiette au 31/12/2026, exigible au 1/1/2027 ; délai 10 ans (3 ans si décès connu) ; stock estimé entre 8 et 8,5 Md€ ; 12 % restitués sur 2016-2025 ; mécanisme de restitution des sommes prélevées et des intérêts en cas de réclamation ; amendement I-33 de la commission des finances portant le taux à 35 %.
- Site du Sénat, page PLF 2027 : PLF adopté par le Sénat le 9 décembre, CMP sans accord le même soir. Vote du 35 % rapporté par MoneyVox, Prudencia, TradersUnion.
- ciclade.caissedesdepots.fr : « Ce site, gratuit, est le seul service… » ; « La Caisse des Dépôts ne contacte pas les particuliers… ».

## Écarté (non vérifié ou faux)

- « Ampute définitivement » : faux, la somme est remboursable en cas de réclamation.
- « Les députés ont supprimé l'article » : l'Assemblée a rejeté l'ensemble du texte en 1re lecture, pas l'article seul.
- Rendement 2,9 Md€ : chiffre de la commission, gardé hors écran pour rester simple.

## Production (16/12/2026)

- Voix Kael (ElevenLabs, vitesse 1,18), silences resserrés à 0,15 s : 33 s de voix, vidéo de 36,4 s avec la fin.
- Visuels : Palais du Luxembourg (domaine public), Caisse des dépôts (Dinkum CC0 ; GFreihalter CC BY-SA 4.0), Assemblée nationale (PanierAvide CC BY-SA 4.0), tour Eiffel (Benh LIEU SONG, domaine public), captures senat.fr et ciclade.caissedesdepots.fr, 2 plans IA Higgsfield (12 crédits).
- Mix : −14,5 LUFS, crête −1,5 dBFS. Code : `tools/short_media/actu_desherence/`.

## V2 puis V3 (16/12/2026, retours de Tiziana)

- V2 : étalonnage violet/navy sur toutes les photos et les plans IA, plus de grosses pastilles vertes, flashes et impacts sonores sur les chiffres.
- V3 « minimaliste façon Brut » : un seul bloc violet par plan, en casse normale. Plus de tag « image réelle », plus de ligne de source, plus de pastilles ni de tampons à l'écran. Logo Fynovates en haut à droite.
- Accroche clarifiée : « Expat, ton vieux compte oublié en France ? » puis « Le Sénat veut prélever 35 % de l'argent des comptes oubliés ». La voix dit toujours « le Sénat veut en prendre 35 % » : le texte à l'écran précise l'assiette.

### Crédits à mettre dans la description du post (obligatoires pour les licences CC BY-SA)

Photos Wikimedia Commons : Palais du Luxembourg (domaine public) ; Caisse des dépôts (Dinkum, CC0 ; GFreihalter, CC BY-SA 4.0) ; Assemblée nationale (PanierAvide, CC BY-SA 4.0) ; tour Eiffel (Benh LIEU SONG, domaine public). Captures : senat.fr, ciclade.caissedesdepots.fr. Deux plans illustratifs générés par IA. Source : rapport général du Sénat sur le PLF 2027, article 23.

## V4 « cartes et schémas » (16/12/2026)

Inspirée de deux TikToks de référence envoyés par Tiziana (data animation sur fond navy, carte qui se dessine). Même voix et même mix que la V3. Sept plans sur treize deviennent des schémas animés, en alternance avec les photos réelles :

- carte Europe (contours Natural Earth, domaine public) : l'expat en Espagne, tracé vers la France, compte qui dort ;
- frise « dernière opération → 10 ans → Caisse des dépôts » ;
- jauge de l'argent des comptes oubliés : 17 % (gouvernement) puis 35 % (Sénat) ;
- 30 billets qui s'empilent (8 à 8,5 Md€) ;
- 100 personnes, 12 s'allument (12 % rendus) ;
- flux « Caisse des dépôts → toi » avec l'étiquette « + intérêts » ;
- carte retour France → Espagne pour la conclusion.

Icônes : jeu lucide intégré au moteur de montage (licence ISC). Aucun crédit de génération dépensé. Code : `gen_des4.py`, fond de carte : `make_map.py`.

## V5 (16/12/2026, retours de Tiziana)

- Plus le mot « expat » : retiré des textes à l'écran et de la voix (les 0,6 premières secondes sont coupées, et le mot est rendu muet dans la conclusion). Durée : 35,8 s.
- Hook unique, affiché en entier dès la première image et centré à l'écran : « 🔴🇫🇷 | Ton compte oublié en France : le Sénat veut en prélever 35 % ». Le point rouge et le drapeau sont dessinés en vectoriel.
- Ambiance angoissante : drone sombre et pulsé, plus une pulsation cinématique en boucle (banque Epidemic Sound via Higgsfield), à la place de la musique calme.
- Conclusion : « Avant de partir, fais le tri dans tes comptes ».
- Code : `gen_des5.py`, `mix_des5.py`.

**V5 validée par Tiziana le 16/12/2026.** Elle sert de modèle pour les prochains shorts « actu » :
- hook complet et centré dès la première image, avec le préfixe 🔴🇫🇷 | ;
- alternance de cartes et schémas animés avec des photos réelles ;
- un seul bloc de texte par plan, sans tags ni sources à l'écran (les crédits vont en description) ;
- ambiance sonore tendue ;
- pas le mot « expat ».

## V6 (17/12/2026, retours de Tiziana)

- Sons de transition remplacés : un souffle grave et doux (« Swooshes, Whoosh, Low, Short 04 ») à la place des whooshes aigus, et un impact grave (« Designed, Boom, Low Hit ») sur les moments forts. Musique angoissante (drone + pulsation) conservée.
- Photos en couleurs naturelles : plus aucun filtre mauve sur les images réelles (consigne de Tiziana du 17/12/2026). Simple voile sombre en haut et en bas pour la lisibilité du texte.
- Budget : photo du Palais Bourbon, puis schéma animé de l'hémicycle (577 sièges qui s'allument) avec « BUDGET 2027 EN DISCUSSION ».
- « 8 à 8,5 milliards » illustré par une photo de billets ; « La Caisse des dépôts ne contacte jamais » illustré par une photo d'une personne inquiète devant son téléphone.

### Crédits photo Pexels (licence Pexels : usage libre, attribution non obligatoire mais appréciée)

- Palais Bourbon : Reece t (Pexels, photo 38006599)
- Billets en euros : Willfried Wende (Pexels, photo 15965061)
- Personne inquiète au téléphone : Mikhail Nilov (Pexels, photo 7534378)

V6 validée par Tiziana le 17/12/2026. Règles ajoutées au modèle « actu » : photos réelles en couleurs naturelles (aucun filtre mauve), sons de transition graves et doux, photos Pexels autorisées (crédits dans la description).
