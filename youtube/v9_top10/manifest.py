"""« Les 10 meilleurs pays pour s'expatrier en 2027 » (rush 260806, vidéo A : 0:14:39 → 0:29:52).
Tous les temps sont en secondes SOURCE (t=0 <=> 0:14:30 du rush). Floats = temps ; entiers = coordonnées / tailles (page 1920x1080).
Formulations et nuances : voir factcheck.md (aucune donnée nouvelle non sourcée)."""
def sk(src, els, **kw): return dict(tpl='sketch', src=src, els=els, **kw)
M = {'font': 'marker'}; VI = {'color': 'v'}; MV = {'font': 'marker', 'color': 'v'}

FIX = [
    (r"s'expatrier Et", "s'expatrier. Et"), (r"francophone Pas", "francophone. Pas"), (r"sur la côte à deux", "sur la côte adriatique, à deux"),
    (r"démodernisation", "modernisation"), (r"honnête à dire, les", "honnête de dire que les"), (r"éprouvée pourquoi", "éprouvée. Pourquoi"),
    (r"9e place", "neuvième place"), (r"La distance \?", "La distance."), (r"humide qui", "humide, qui"), (r"Et, je", "Et je"), (r"tout le numéro", "tout de suite, le numéro"), (r"gamme\. numéro 9 le Panama", "gamme. Numéro 9, le Panama"),
    (r"neuf fois sur dix", "9 fois sur 10"),
    (r"en arrière, plantes ou cools\.?", "en arrière-plan ou presque."),
    (r"Adriatique", "adriatique"), (r"Union Européenne", "Union européenne"), (r"15%", "15 %"), (r"9 et", "9 et"),
    (r"pionnés, ce qui accepte", "pionniers, ceux qui acceptent"), (r"de charge minimale", "de charges minimales"),
    (r"sa monte en gamme", "ça monte en gamme"), (r"au Panama Zéro", "au Panama : zéro"), (r"monde, C'est", "monde, c'est"),
    (r"connectés", "connectées"), (r"Outsider", "outsider"), (r"il est honnête à dire", "il est honnête de dire"),
]

EPISODES = [
 dict(id='top10_test', src=(34.9, 236.3), hook_dur=3.4,
      hook=("Les 10 meilleurs pays", "pour s'expatrier en *2027*"),
      lower=(38.6, 4.0),
      kw=['outsider', 'profils pionniers', 'fiscalité territoriale', 'la distance'],
      skip=[(40.8, 43.3),      # « en… 9 fois sur 10 » (reprise)
            (56.9, 58.4),      # « en 2026 » (titre 2027)
            (91.4, 96.85),       # « on démarre par le numéro 10. Le Monténégro » (lecture de titre, remplacée par la carte chapitre)
            (122.9, 147.55),    # « ton pouvoir d'achat y est démultiplié » (non vérifiable) + 1re prise « le revers de la médaille »
            (173.8, 176.7),    # « Numéro 9, le Panama » ×2
            (203.7, 217.8)],   # « réseau d'expatriés parmi les plus denses au monde » (non vérifiable) + « Pourquoi seulement neuvième place ? » ×2
      fix=FIX,
      cards=[
        sk((49.6, 56.9), [('num', 'Top 10', 700, 330, 220, 49.8), ('text', 'entrepreneur *francophone*', 700, 640, 76, 54.5)]),
        sk((58.7, 65.0), dark=True, els=[('text', 'rêve Instagram', 520, 330, 74, 58.8), ('strike', 280, 760, 335, 59.9),
            ('arrow', 640, 440, 760, 560, 61.3), ('text', '3 critères *concrets*', 820, 660, 88, 63.2, M)]),
        sk((65.5, 80.6), [('icon', 'coins', 330, 420, 200, 65.7), ('text', 'fiscalité réelle', 330, 650, 54, 65.9),
            ('icon', 'plane', 780, 420, 200, 68.9), ('text', 'logistique', 780, 650, 54, 69.1), ('text', 'visas · vols · banque', 780, 730, 36, 71.4, VI),
            ('icon', 'house', 1230, 420, 200, 74.3), ('text', 'vie sur place', 1230, 650, 54, 74.5)]),
        sk((96.85, 104.1), bg='me_oldtown', els=[('num', 'N°10', 700, 290, 220, 96.9), ('text', 'Monténégro', 700, 610, 120, 97.1, M),
            ("text", "l'outsider", 700, 730, 56, 98.1, VI)]),
        sk((112.2, 119.6), [('text', 'Impôt sur les sociétés', 780, 230, 58, 112.4), ('text', '9 %', 470, 470, 150, 115.2, M),
            ('arrow', 640, 470, 900, 470, 115.7), ('text', '15 %', 1100, 470, 150, 116.0, MV), ('text', 'selon le bénéfice', 780, 680, 50, 116.6)],
           note=('Source', "PwC Tax Summaries, Monténégro : 9 % jusqu'à 100 000 €, 12 % jusqu'à 1,5 M€, 15 % au-delà (barème inchangé en 2026).", 115.0)),
        sk((119.7, 122.95), [('icon', 'coins', 560, 430, 220, 119.8), ('graph', 1000, 430, 340, 220, 120.6, 'down'),
            ('text', 'coût de la vie', 780, 700, 72, 120.8, M)]),
        sk((151.2, 159.8), dark=True, els=[('text', 'en *modernisation*', 780, 250, 80, 151.4, M),
            ('icon', 'doc', 420, 520, 170, 155.0), ('icon', 'bank', 780, 520, 170, 155.9), ('icon', 'plant', 1140, 520, 170, 156.4),
            ('text', 'administration · banque · santé', 780, 730, 48, 156.5, VI)]),
        sk((176.7, 181.8), bg='plane_tropical', els=[('num', 'N°9', 700, 290, 220, 176.7), ('text', 'Panama', 700, 610, 120, 177.0, M), ('text', 'fiscalité territoriale', 700, 730, 56, 178.7, VI)]),
        sk((182.4, 189.3), [('icon', 'globe', 430, 400, 230, 182.6), ('text', 'revenus hors du Panama', 430, 650, 50, 184.0),
            ('arrow', 640, 400, 900, 400, 186.6), ('text', '0 %', 1110, 400, 200, 187.6, MV)],
           note=('Source', "PwC Tax Summaries : imposition territoriale. Depuis la loi de 2026 sur la substance, une société sans substance peut perdre ce régime.", 183.5)),
        sk((197.2, 203.7), dark=True, els=[('text', 'Liste noire UE', 560, 300, 70, 197.4, M), ('check', 1010, 300, 90, 199.0),
            ('text', 'retiré le 9 oct. 2026 (liste grise)', 560, 400, 40, 199.2, VI),
            ('text', 'Liste française ETNC', 560, 560, 70, 200.4, M), ('cross', 1010, 560, 90, 201.4),
            ('text', 'encore inscrit (arrêté du 15/04/2026)', 560, 660, 40, 201.6, VI)],
           note=('À vérifier', "Tant que le Panama reste sur la liste française, les flux depuis la France subissent retenues et majorations.", 200.5)),
        sk((219.76, 230.6), bg='palm_rain', els=[('text', '*La distance*', 780, 220, 84, 219.9, M),
            ('icon', 'plane', 480, 480, 190, 220.4), ('text', '≈ 11 h de vol', 480, 680, 54, 221.0),
            ('icon', 'clock', 1080, 480, 190, 222.4), ('text', '6-7 h de décalage', 1080, 680, 54, 222.8)]),
      ],
      broll=[(45.3, 49.1, 'sportscar', 'full'), (84.3, 90.8, 'globe', 'pipl'), (106.8, 111.9, 'me_rocky', 'full'),
             (164.0, 169.6, 'coast_clear', 'full'), (189.4, 196.2, 'map_finger', 'full'), (230.9, 236.2, 'airport_walk', 'pip')]),
]

# ------------------------------------------------------------------ vidéo complète : intro + Monténégro + Panama repris de l'extrait test, puis N°8 → N°1, conclusion, appel
_T = EPISODES[0]
FIX_FULL = FIX + [
    (r"faire des seins", "faire un dessin"), (r"exantés|exemptés", "exemptés"), (r"Georgie", "Géorgie"), (r"status small business", "statut Small Business"),
    (r"Sophia", "Sofia"), (r"Ce qui le prestige", "Ce qui lui manque : le prestige"), (r"Landor", "l'Andorre"), (r"en Dorane", "andorrane"),
    (r"et la proximité avec la France", "Et la proximité avec la France"), (r"résidences actives", "résidence active"),
    (r"existe une vraie", "exige une vraie"), (r"situé à la carrure", "si t'as la carrure"), (r"coût d'avis", "coût de la vie"),
    (r"sources étrangères", "source étrangère"), (r"travail trois fois", "travaille trois fois"), (r"textes de prêts", "textes de près"),
    (r"Le dossier impressionnant", "Le dossier est impressionnant"), (r"0 impôts", "0 impôt"), (r"Union Européenne", "Union européenne"),
    (r"rédibitoire", "rédhibitoire"), (r"fouite", "fuite"), (r"l'ère de la boîte", "l'ère de la boîte"), (r"dans le bon pour", "dans le bon ordre pour"),
    (r"Ce n'est pas un ton itinéraire", "Ce n'est pas ton itinéraire"), (r"actuelles structure", "actuelles, une structure"),
]
TOP10 = dict(_T, id='top10_full', src=(34.9, 923.9), fix=FIX_FULL,
    kw=_T['kw'] + ['choix de vie assumé', 'simplicité administrative', 'géopolitique', 'Union européenne', 'touristes fiscaux',
                   'vraie architecture', 'machine redoutable', 'pouvoir d\'achat', 'outil', 'meilleur équilibre', 'nulle part',
                   'boîte aux lettres', 'requalifier', 'une carte', 'construction'],
    skip=_T['skip'] + [],      # complété après la passe fine (voir SKIP_FULL)
    cards=_T['cards'] + [],
    broll=_T['broll'] + [])
EPISODES.append(TOP10)
