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
    (r"encore pleines de modernisation", "encore en pleine modernisation"), (r"juridiction table\. Et prouver pourquoi seulement 9ème place alors, la distance\.", "juridiction stable, éprouvée. Pourquoi seulement neuvième place, alors ? La distance."),
    (r"et les géographies", "et elle est géographique"), (r"aller-retour fréquents", "allers-retours fréquents"), (r"statut small business", "statut Small Business"),
    (r"Ce qui manque,", "Ce qui lui manque :"), (r"Andorrane", "andorrane"), (r"final, 5%\. En Union européenne avec libre circulation, alors", "final : 5 %, en Union européenne, avec libre circulation. Alors"),
    (r"le revenu de source", "les revenus de source"), (r"de prêt\.", "de près."), (r"soyons juste\.", "soyons justes."), (r"(?<=\. )2, le climat", "Deux : le climat"),
    (r"Le régime Nondom qui", "Le régime non-dom, qui"), (r"tu s'installes", "tu t'installes"), (r"le tout le plus bas", "le taux le plus bas"),
    (r"aucun point faible\. Ré-di-bi-toire\.", "aucun point faible rédhibitoire."), (r"l'air de la boîte aux lettres est mort ", "l'ère de la boîte aux lettres est morte "),
    (r"sans supriels, sans bureaux", "sans substance réelle, sans bureau"), (r"fouille", "fuite"), (r"Lamborghini en arrière, plantes ou cools\.", "Lamborghini en arrière-plan ou presque."),
    (r"3 fois", "trois fois"), (r"(\d)%", r"\1 %"), (r"numéro un de", "numéro 1 de"), (r"Thaïlande\. La reine", "Thaïlande, la reine"),
]
SKIP_FULL = [
    (84.05, 86.52),     # « le numéro un ne sera probl… » (reprise)
    (150.88, 151.25),   # « euh »
    (154.20, 154.80),   # « hein »
    (152.60, 152.94),   # « encore à, en pleine » -> « encore en pleine »
    (288.20, 288.72),   # « euh »
    (289.70, 290.04),   # « à devenir, à venir » -> « à devenir »
    (323.42, 324.70),   # « franchement, elle est bluffante » (redite)
    (336.15, 340.52),   # « pourquoi plus haut, alors pourquoi, » (reprise)
    (345.84, 346.40),   # « euh »
    (427.95, 429.70),   # « à deux heures de Toulouse » (≈ 3 h de route : on retire)
    (437.10, 446.10),   # « la discrétion et la stabilité… » ×2 (CRS depuis 2018 : « discrétion » faux)
    (465.20, 466.90),   # « une caution financière » (versement non remboursable depuis la loi 2/2026, voir carte)
    (479.50, 484.30),   # « c'est ce que, c'est ce qui te protège ensuite faite, » (reprise)
    (494.90, 499.60),   # « le taux le plus bas d'Europe… attention » (faux : l'un des plus bas)
    (511.36, 511.84),   # « les les »
    (565.50, 568.70),   # « numéro 3, » ×2
    (573.90, 576.10),   # « le principe fiscal est territorial » (trompeur depuis 2024)
    (651.62, 653.36),   # « 0 % sur les… » avant « 9 % sur les bénéfices »
    (668.95, 670.75),   # « à 6 heures de vol de Paris » (≈ 7 h)
    (708.75, 710.65),   # « et… » (hésitation)
    (714.55, 715.80),   # « en 2026 » (titre 2027)
    (718.10, 725.75),   # « IS à 12,5 % » (faux : 15 % depuis 2026) + 1re prise « le régime non-dom »
    (738.60, 740.30),   # « ce qui en fait l'un, » (reprise)
    (749.95, 753.70),   # « tu t'installes comme… tu t'installes à Lisbonne » (reprises)
    (786.25, 789.40),   # « parce que, parce que la personne, » (reprise)
    (852.45, 854.40),   # « ce n'est pas un ton itin… » (reprise)
    (885.80, 888.70),   # « le lien est dans la description » ×2
    (900.00, 902.20),   # « le pays adapté en ton cas, » (reprise)
]
CARDS_FULL = [
    # N°8 Île Maurice
    sk((237.1, 245.8), bg='mu_tropical', els=[('num', 'N°8', 700, 290, 220, 237.2), ('text', 'Île Maurice', 700, 610, 120, 237.5, M), ('text', 'un cadre francophone', 700, 730, 56, 238.6, VI)]),
    sk((249.8, 260.6), [('text', 'Fiscalité', 780, 200, 64, 249.9), ('text', 'IS 15 %', 470, 440, 120, 252.6, M), ('icon', 'globe', 1110, 430, 190, 255.5),
        ('text', 'revenus étrangers', 1110, 620, 46, 256.0), ('text', 'imposés seulement si rapatriés', 1110, 690, 38, 257.5, VI)],
       note=('Source', "PwC / EY 2026-27 : IS 15 % ; impôt sur le revenu 0 à 20 % (tranche à 35 % au-delà de 12 M de roupies) ; revenus étrangers imposés seulement s'ils sont rapatriés.", 252.8)),
    sk((267.7, 278.4), [('text', 'la *langue*', 780, 230, 80, 267.8, M), ('icon', 'doc', 400, 500, 180, 269.7), ('text', 'démarches', 400, 690, 46, 269.9),
        ('icon', 'family', 780, 500, 180, 272.4), ('text', 'école', 780, 690, 46, 272.6), ('icon', 'house', 1160, 500, 180, 274.4), ('text', 'quotidien', 1160, 690, 46, 274.6)]),
    sk((278.6, 283.0), dark=True, els=[('text', 'la contrainte', 780, 280, 60, 278.6), ('icon', 'plane', 780, 500, 200, 279.6), ('text', '≈ 11 h de vol', 780, 720, 80, 280.4, M)]),
    sk((291.9, 296.9), [('text', 'choix de vie *assumé*', 780, 380, 80, 292.4, M), ('check', 1270, 380, 90, 293.4),
        ('text', 'base de transit', 780, 620, 64, 294.6), ('cross', 1150, 620, 80, 295.4)]),
    # N°7 Géorgie
    sk((297.1, 305.6), bg='ge_mountain', els=[('num', 'N°7', 700, 290, 220, 297.2), ('text', 'Géorgie', 700, 610, 120, 297.5, M), ('text', 'simplicité administrative', 700, 730, 56, 299.0, VI)]),
    sk((305.8, 319.4), [('text', 'statut Small Business', 780, 200, 58, 305.9), ('text', '1 %', 520, 450, 200, 308.4, MV), ('text', 'du chiffre d\'affaires', 520, 650, 44, 309.2),
        ('arrow', 760, 450, 930, 450, 311.0), ('text', '≈ 170 000 €', 1180, 450, 90, 313.4, M), ('text', '(500 000 lari)', 1180, 560, 40, 314.0, VI)],
       note=('À savoir', "Réservé aux entrepreneurs individuels (pas aux sociétés) ; conseil et activités sous licence exclus ; au-delà du seuil : 3 %. Sources : Andersen, EY 2026.", 309.0)),
    sk((341.9, 354.0), dark=True, els=[('text', 'un mot :', 780, 230, 56, 342.0), ('text', '*géopolitique*', 780, 340, 96, 342.6, M), ('icon', 'warn', 780, 570, 180, 344.2),
        ('text', 'frontière russe', 780, 760, 52, 344.4, VI)]),
    # N°6 Bulgarie
    sk((363.9, 374.0), bg='bg_coins', els=[('num', 'N°6', 700, 290, 220, 364.0), ('text', 'Bulgarie', 700, 610, 120, 364.6, M), ('text', 'la flat tax', 700, 730, 56, 366.0, VI)]),
    sk((374.0, 381.2), [('text', 'IS', 520, 330, 64, 374.0), ('text', '10 %', 520, 480, 160, 374.1, M), ('text', 'IR', 1060, 330, 64, 375.6), ('text', '10 %', 1060, 480, 160, 375.8, MV),
        ('text', 'flat tax', 780, 700, 64, 377.7, VI)]),
    sk((381.3, 392.2), [('icon', 'flag', 520, 420, 210, 381.4), ('text', 'Union européenne', 520, 650, 56, 381.6, M), ('text', 'pas de visa', 1120, 360, 56, 384.6),
        ('text', 'libre installation', 1120, 460, 56, 385.8), ('text', 'zone euro depuis 2026', 1120, 580, 44, 386.4, VI)]),
    # N°5 Andorre
    sk((419.8, 429.85), bg='ad_alps', els=[('num', 'N°5', 700, 290, 220, 419.9), ('text', 'Andorre', 700, 610, 120, 421.6, M), ('text', 'la sécurité', 700, 730, 56, 422.6, VI)]),
    sk((429.9, 436.9), [('text', 'plafond fiscal', 780, 220, 60, 430.0), ('text', '10 %', 780, 450, 200, 431.6, MV), ('text', 'sociétés · revenus', 780, 650, 52, 433.3)],
       note=('Source', "Govern d'Andorra : IS 10 % ; IRPF 0 % jusqu'à 24 000 €, 5 % jusqu'à 40 000 €, puis 10 %.", 432.0)),
    sk((455.9, 468.5), dark=True, els=[('text', 'pas de *touristes fiscaux*', 780, 220, 76, 456.2, M),
        ('check', 470, 420, 70, 460.4), ('text', 'résidence active', 560, 420, 50, 460.5, {'align': 'left'}),
        ('check', 470, 520, 70, 462.8), ('text', 'installation effective', 560, 520, 50, 462.9, {'align': 'left'}),
        ('check', 470, 620, 70, 464.4), ('text', 'versement de 50 000 € non remboursable', 560, 620, 46, 464.5, {'align': 'left', 'color': 'v'})],
       note=('Loi 2/2026', "Versement de 50 000 € à l'AFA (non remboursable) et quotas de permis limités. Source : BDO Andorre.", 464.6)),
    # N°4 Malte
    sk((491.9, 502.0), bg='mt_office', els=[('num', 'N°4', 700, 290, 220, 492.0), ('text', 'Malte', 700, 610, 120, 493.6, M), ('text', 'sur le papier…', 700, 730, 56, 499.7, VI)]),
    sk((502.0, 521.6), [('text', 'Impôt sur les sociétés', 780, 210, 58, 502.1), ('text', '35 %', 460, 450, 150, 502.6, M), ('strike', 340, 580, 455, 506.4),
        ('arrow', 640, 450, 880, 450, 507.0), ('text', '≈ 5 %', 1100, 450, 160, 516.0, MV), ('text', 'jusqu\'à 6/7 remboursés', 780, 670, 50, 512.2), ('text', 'taux effectif', 1100, 580, 44, 516.6, VI)],
       note=('Source', "Deloitte Malta 2026 : remboursement jusqu'aux 6/7 sur les bénéfices d'exploitation, ouvert à tout actionnaire (5/7 pour les revenus passifs).", 508.0)),
    sk((529.8, 543.2), dark=True, els=[('text', 'une vraie *architecture*', 780, 220, 76, 529.9, M), ('icon', 'brief', 300, 500, 160, 530.0), ('text', 'exploitation', 300, 670, 40, 530.2),
        ('icon', 'bank', 580, 500, 160, 531.6), ('text', 'holding', 580, 670, 40, 531.8), ('icon', 'doc', 860, 500, 160, 533.0), ('text', 'audits', 860, 670, 40, 533.2),
        ('icon', 'scale', 1180, 500, 160, 535.0), ('text', 'secrétariat', 1180, 670, 40, 535.4), ('text', 'substance', 1180, 722, 40, 535.6), ('text', 'coûts réels et permanents', 780, 790, 44, 540.0, VI)]),
    # N°3 Thaïlande
    sk((568.7, 573.8), bg='th_palm', els=[('num', 'N°3', 700, 290, 220, 568.8), ('text', 'Thaïlande', 700, 610, 120, 569.8, M), ('text', 'la reine du pouvoir d\'achat', 700, 730, 52, 571.9, VI)]),
    sk((576.1, 581.9), [('icon', 'globe', 450, 430, 220, 576.2), ('text', 'revenus étrangers', 450, 660, 48, 576.4), ('arrow', 650, 430, 880, 430, 578.3),
        ('text', 'non rapatriés : 0', 1150, 380, 60, 579.0, M), ('text', 'rapatriés : imposables', 1150, 520, 50, 580.0, VI)],
       note=('Depuis 2024', "Instruction Por. 161/2566 : tout revenu étranger rapatrié par un résident (plus de 180 jours) est imposable de 0 à 35 %. Source : Forvis Mazars.", 578.5)),
    sk((600.7, 607.4), [('icon', 'passport', 520, 440, 230, 600.8), ('text', 'visa DTV', 1080, 380, 90, 601.6, M), ('text', 'lancé en 2024', 1080, 520, 50, 603.4),
        ('text', 'conditions durcies en 2026', 1080, 610, 44, 604.4, VI)],
       note=('Source', "Depuis le 31/08/2026 : justificatif de résidence et casier judiciaire, demande depuis le pays de résidence (ambassades de Thaïlande).", 603.0)),
    # N°2 Dubaï
    sk((638.3, 645.7), bg='ae_dunes', els=[('num', 'N°2', 700, 290, 220, 638.4), ('text', 'Dubaï', 700, 610, 120, 640.3, M), ('text', 'seulement deuxième ?', 700, 730, 56, 643.0, VI)]),
    sk((645.9, 661.4), [('text', 'Impôt sur le revenu', 470, 300, 50, 648.2), ('text', '0 %', 470, 470, 170, 648.6, MV),
        ('text', 'Impôt sur les sociétés', 1110, 300, 50, 654.6), ('text', '9 %', 1110, 470, 170, 655.0, M), ('text', 'au-delà de 375 000 AED (≈ 90 000 €)', 1110, 640, 38, 657.0, VI)],
       note=('Source', "PwC Tax Summaries, EAU : 0 % jusqu'à 375 000 AED de bénéfice, 9 % au-delà ; 0 % possible en zone franche sur les revenus qualifiants.", 655.5)),
    sk((673.3, 685.0), dark=True, els=[('text', '2 réalités', 780, 220, 80, 673.4, M), ('text', '①', 380, 440, 90, 677.0, VI), ('icon', 'coins', 640, 450, 170, 677.2),
        ('text', 'coûts d\'entrée', 1050, 400, 60, 677.3, {'align': 'left'}), ('text', 'licences · visas · structure', 1050, 500, 40, 678.6, {'align': 'left', 'color': 'v'})]),
    sk((685.0, 696.9), bg='ae_desert', els=[('text', '②  le climat', 780, 260, 80, 685.2, M), ('icon', 'sun', 780, 500, 200, 687.6), ('text', '≈ 4 mois de chaleur extrême', 780, 720, 56, 688.0, VI)]),
    # N°1 Chypre
    sk((705.0, 714.5), bg='cy_sea', els=[('num', 'N°1', 700, 290, 220, 705.1), ('text', 'Chypre', 700, 610, 120, 706.0, M), ('text', 'le meilleur équilibre global', 700, 730, 56, 711.4, VI)]),
    sk((716.0, 734.9), [('text', 'le tableau complet', 780, 190, 64, 716.1, M),
        ('text', 'IS : 15 %', 500, 420, 80, 716.9, M), ('text', 'depuis 2026', 500, 520, 40, 717.2, VI),
        ('text', 'non-dom', 1060, 420, 80, 725.9, M), ('text', 'dividendes exonérés 17 ans', 1060, 520, 40, 727.0, VI)],
       note=('Sources', "EY / KPMG : réforme publiée au JO chypriote le 31/12/2025, IS 15 % dès 2026 ; non-dom exonéré de contribution défense pendant 17 ans.", 717.0)),
    sk((734.9, 748.9), [('icon', 'cal', 470, 420, 200, 735.0), ('text', 'résidence dès 60 jours', 470, 640, 46, 735.4, M), ('text', 'sous conditions', 470, 710, 38, 736.4, VI),
        ('icon', 'flag', 1100, 420, 200, 745.3), ('text', 'Union européenne', 1100, 640, 46, 745.4, M), ('text', 'aucun visa', 1100, 710, 38, 746.9, VI)],
       note=('Conditions', "Activité et logement à Chypre, pas plus de 183 jours dans un autre État, et avoir réellement quitté la France (art. 4 B CGI). Source : PwC.", 736.5)),
    sk((763.2, 777.1), dark=True, els=[('text', 'aucun point faible', 780, 200, 70, 763.3, M),
        ('check', 560, 360, 64, 763.4), ('text', 'fiscalité', 640, 360, 50, 763.5, {'align': 'left'}), ('check', 560, 460, 64, 765.4), ('text', 'logistique', 640, 460, 50, 765.5, {'align': 'left'}),
        ('check', 560, 560, 64, 767.0), ('text', 'flexibilité de présence', 640, 560, 50, 767.1, {'align': 'left'}), ('check', 560, 660, 64, 769.6), ('text', 'écosystème digital', 640, 660, 50, 769.7, {'align': 'left'})]),
    sk((777.5, 786.0), [('text', 'le meilleur pays', 780, 340, 70, 777.6), ('text', 'ne perd *nulle part*', 780, 540, 96, 781.4, M)]),
    # La partie que personne ne dit
    sk((789.4, 802.4), dark=True, els=[('text', 'la partie que *personne* ne te dit', 780, 300, 70, 789.5, M), ('text', 'boîte aux lettres', 780, 560, 90, 798.4, M), ('strike', 420, 1140, 565, 799.6),
        ('text', 'morte', 780, 700, 70, 800.0, VI)]),
    sk((802.5, 816.7), [('text', 'une structure…', 780, 200, 64, 802.6), ('cross', 560, 360, 64, 806.8), ('text', 'sans substance réelle', 640, 360, 50, 806.9, {'align': 'left'}),
        ('cross', 560, 460, 64, 808.9), ('text', 'sans bureau', 640, 460, 50, 809.0, {'align': 'left'}), ('cross', 560, 560, 64, 810.4), ('text', 'sans direction effective', 640, 560, 50, 810.5, {'align': 'left'}),
        ('cross', 560, 660, 64, 813.8), ('text', 'sans vie réelle documentée', 640, 660, 50, 813.9, {'align': 'left'})],
       note=('Base légale', "Siège de direction effective, art. 209 B CGI, abus de droit (art. L64 LPF).", 808.0)),
    sk((821.1, 830.0), dark=True, els=[('text', '*requalification*', 780, 220, 84, 821.2, M), ('icon', 'receipt', 400, 500, 160, 824.4), ('text', 'rattrapage fiscal', 400, 670, 42, 824.6),
        ('icon', 'warn', 780, 500, 160, 826.0), ('text', 'pénalités', 780, 670, 42, 826.2), ('icon', 'clock', 1160, 500, 160, 827.6), ('text', 'années de procédure', 1160, 670, 42, 827.8)],
       note=('Art. 1729 CGI', "Majoration de 40 % (manquement délibéré) à 80 % (abus de droit), plus intérêts de retard.", 826.5)),
    sk((839.5, 849.6), [('text', 'chaque détail compte', 780, 200, 64, 839.6, M), ('icon', 'house', 300, 470, 150, 839.7), ('text', 'résidence fiscale', 300, 620, 36, 839.8),
        ('icon', 'plane', 600, 470, 150, 840.8), ('text', 'exit tax', 600, 620, 36, 840.9), ('icon', 'cal', 900, 470, 150, 842.3), ('text', 'timing', 900, 620, 36, 842.4),
        ('icon', 'bank', 1200, 470, 150, 843.4), ('text', 'immobilier', 1200, 620, 36, 843.5), ('icon', 'family', 1500, 470, 150, 844.7), ('text', 'famille', 1500, 620, 36, 844.8)]),
    sk((849.8, 856.6), dark=True, els=[('text', 'une *carte*', 780, 360, 110, 850.0, M), ('text', 'pas ton itinéraire', 780, 580, 64, 854.6, VI)]),
    # Appel
    sk((879.5, 885.8), [('icon', 'cal', 520, 440, 230, 879.6), ('text', 'réserve un appel', 1080, 400, 72, 883.6, M), ('text', 'avec l\'équipe Fynovates', 1080, 510, 44, 884.2, VI)]),
    sk((888.7, 914.3), dark=True, els=[('text', 'lien en *description*', 780, 200, 70, 888.8, M), ('text', 'à la fin de l\'appel :', 780, 330, 48, 894.0),
        ('check', 520, 450, 64, 902.3), ('text', 'le pays adapté à ton cas', 600, 450, 50, 902.4, {'align': 'left'}),
        ('check', 520, 550, 64, 904.0), ('text', 'la structure qui va avec', 600, 550, 50, 904.1, {'align': 'left'}),
        ('check', 520, 650, 64, 906.3), ('text', 'les étapes dans le bon ordre', 600, 650, 50, 906.4, {'align': 'left'}),
        ('text', 'proprement · légalement · sans mauvaise surprise', 780, 790, 40, 908.6, VI)]),
]
BROLL_FULL = [
    (261.0, 265.3, 'mu_beach', 'full'), (324.7, 330.0, 'ge_whatsapp', 'full'), (330.3, 335.1, 'ge_laptop', 'pip'),
    (396.9, 402.9, 'plane_window', 'pip'), (408.8, 415.2, 'bg_office', 'full'),
    (449.4, 455.0, 'ad_forest', 'full'), (468.6, 474.3, 'stairs', 'pipl'),
    (544.9, 552.7, 'mt_sign', 'full'), (557.5, 564.5, 'income_meet', 'pip'),
    (582.1, 588.2, 'th_padthai', 'full'), (590.5, 597.5, 'th_money', 'pipl'), (616.6, 620.7, 'th_bangkok', 'full'), (630.2, 637.6, 'laptop_close', 'pip'),
    (662.1, 668.9, 'globe', 'pipl'), (696.9, 704.4, 'ae_bills', 'pip'),
    (753.7, 762.9, 'cy_waves', 'full'),
    (830.3, 838.4, 'passport_stamps', 'full'), (858.6, 866.5, 'map_finger', 'full'), (866.8, 878.4, 'meeting', 'pip'), (914.8, 919.9, 'airport_walk', 'full'),
]
TOP10 = dict(_T, id='top10_full', src=(34.9, 923.9), fix=FIX_FULL,
    kw=_T['kw'] + ['choix de vie assumé', 'simplicité administrative', 'géopolitique', 'Union européenne', 'touristes fiscaux',
                   'vraie architecture', 'machine redoutable', 'pouvoir d\'achat', 'outil', 'meilleur équilibre', 'nulle part',
                   'boîte aux lettres', 'requalifier', 'une carte', 'construction'],
    subwords='words_full_out.json',
    skip=_T['skip'] + SKIP_FULL, cards=_T['cards'] + CARDS_FULL, broll=_T['broll'] + BROLL_FULL)
EPISODES.append(TOP10)
