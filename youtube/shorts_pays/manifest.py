"""Shorts tirés de « Comment choisir ton pays d'expatriation en 2027 » (rush 260806, mêmes coupes que la vidéo longue v3).
Temps en secondes SOURCE (base de la vidéo longue : build/edl.json, words_flat.json). Les cartes B-roll reprennent
les formulations vérifiées et les nuances de la vidéo longue (aucune donnée nouvelle).
kw : mots / expressions affichés en CAPITALES grasses dans les sous-titres."""
def sk(src, els, **kw):
    """Scène collage (voir sketch.py)."""
    return dict(tpl='sketch', src=src, els=els, **kw)

TITLE = "Comment choisir ton pays d'expatriation en *2027*"

M = {'font': 'marker'}; L = {'align': 'left'}; ML = {'font': 'marker', 'align': 'left'}
RED = {'font': 'marker', 'color': '#E5484D'}

# Sobriété : une idée par carte, 1 visuel ou schéma + 1 ou 2 mots ; tout apparaît dans la première moitié de la carte et reste.
SHORTS = [
 dict(id='s01_meilleur_pays', src=(957.4, 992.1),
      title="« C'est quoi le meilleur pays pour s'expatrier ? »",
      kw=['mauvaise question', 'pire cauchemar'],
      cards=[
        sk((965.6, 970.4), [('icon', 'doc', 290, 1060, 230, 965.7), ('arrow', 430, 1060, 650, 1060, 966.6),
            ('icon', 'storm', 790, 1060, 230, 967.0), ('text', 'Ton *pire cauchemar*', 540, 1360, 96, 967.6, M)]),
        sk((972.6, 978.1), dark=True, els=[('text', "0 % d'impôt", 540, 960, 118, 972.8, M),
            ('icon', 'bag', 540, 1230, 230, 974.4), ('text', '2 ans plus tard : retour', 540, 1450, 60, 975.0)]),
        sk((980.2, 986.2), [('icon', 'bank', 290, 1070, 230, 980.4), ('icon', 'doc', 790, 1070, 230, 982.4),
            ('text', 'du jour au *lendemain*', 540, 1360, 92, 983.2, M)]),
      ]),
 dict(id='s02_stabilite_politique', src=(1033.3, 1100.2),
      kw=['stabilité', 'non alignée'],
      cards=[
        sk((1036.4, 1041.0), [('icon', 'scale', 540, 1080, 280, 1036.6), ('text', 'La *stabilité*', 540, 1340, 110, 1037.0, M)]),
        sk((1046.6, 1052.4), [('icon', 'coins', 290, 1080, 230, 1047.0), ('arrow', 420, 1080, 660, 1080, 1048.7),
            ('icon', 'cage', 790, 1080, 230, 1049.0), ('text', 'un *piège*', 540, 1360, 100, 1049.8, M)]),
        sk((1070.6, 1079.0), [('icon', 'warn', 540, 1060, 240, 1071.0), ('text', 'conflit · sanctions', 540, 1290, 70, 1072.6),
            ('text', 'départ *précipité*', 540, 1420, 90, 1075.9, M)]),
        sk((1087.2, 1100.2), [('icon', 'globe', 540, 1060, 260, 1087.3), ('text', 'Malaisie', 540, 1290, 100, 1087.6, M),
            ('text', 'non alignée', 540, 1410, 72, 1091.8)],
           note=('Nuance', 'Pas sans tension pour autant : différends territoriaux en mer de Chine méridionale.', 1093.0)),
      ]),
 dict(id='s03_stabilite_juridique', src=(1105.95, 1155.3),
      kw=['thaïlande', 'méfiance'],
      cards=[
        sk((1108.8, 1121.3), [('text', 'Thaïlande', 540, 900, 104, 1109.2, M), ('graph', 540, 1130, 460, 260, 1112.4, 'zig'),
            ('text', 'les règles ont bougé', 540, 1390, 70, 1118.0)],
           note=('Sources', 'thailawonline.com · nationthailand.com · thailand.prd.go.th (2024-2026)', 1110.0)),
        sk((1127.4, 1131.6), [('icon', 'cal', 540, 1080, 220, 1127.5), ('text', 'un coût *réel*', 540, 1330, 104, 1128.6, M)]),
        sk((1136.2, 1151.0), [('icon', 'doc', 540, 1040, 230, 1136.4), ('text', "5 ans d'historique", 540, 1260, 80, 1139.3),
            ('text', 'Méfiance', 540, 1430, 110, 1148.0, RED)]),
      ]),
 dict(id='s04_perennite_fiscale', src=(1165.25, 1211.2),
      kw=['pérennité', 'sable'],
      cards=[
        sk((1171.7, 1178.0), [("text", "le taux", 540, 1000, 86, 1171.9), ('strike', 390, 690, 1005, 1173.4),
            ('text', 'sa *pérennité*', 540, 1200, 110, 1175.2, M)]),
        sk((1179.0, 1194.1), [('text', '0 %', 290, 1000, 140, 1180.1, M), ('icon', 'warn', 290, 1230, 130, 1182.5),
            ('text', '10 %', 790, 1000, 140, 1187.1, M), ('check', 790, 1230, 110, 1189.0)],
           note=('Illustration', "Exemple de stabilité : la Bulgarie, 10 % d'IS depuis 2007 et 10 % d'IR depuis 2008 (Deloitte, 2026).", 1188.0)),
        sk((1205.3, 1211.2), [('icon', 'house', 540, 1080, 260, 1205.5), ('text', 'sur du *sable*', 540, 1350, 110, 1208.0, M)]),
      ]),
 dict(id='s05_trois_questions', src=(1234.4, 1287.6),
      kw=['trois questions', 'stable'],
      cards=[
        sk((1238.7, 1249.9), [('text', 'Le taux *réel*', 540, 1060, 110, 1239.9, M),
            ('text', 'dividendes · plus-values · crypto', 540, 1230, 58, 1243.6)]),
        sk((1250.0, 1260.2), [('icon', 'flag', 270, 1060, 180, 1252.4), ('icon', 'doc', 540, 1060, 200, 1252.6), ('icon', 'flag', 810, 1060, 180, 1252.8),
            ('text', 'la *convention* fiscale', 540, 1320, 90, 1253.0, M)]),
        sk((1260.2, 1272.5), [('icon', 'scale', 540, 1070, 240, 1262.0), ('text', 'Un régime *stable*', 540, 1320, 104, 1264.4, M)]),
        sk((1277.7, 1287.6), [('icon', 'house', 290, 1060, 220, 1279.0), ('text', 'solide', 290, 1280, 80, 1280.2, M),
            ('icon', 'sand', 790, 1060, 220, 1281.8), ('text', 'fragile', 790, 1280, 80, 1282.6, RED)]),
      ]),
 dict(id='s06_prison_doree', src=(1302.0, 1364.4),
      kw=['contrôle des capitaux', 'prison dorée'],
      cards=[
        sk((1306.6, 1318.7), [('icon', 'bank', 230, 1080, 170, 1306.9), ('icon', 'lock', 540, 1080, 170, 1309.8), ('icon', 'euro', 850, 1080, 170, 1314.4),
            ('text', "tout peut *s'effondrer*", 540, 1330, 90, 1315.4, M)]),
        sk((1323.4, 1330.9), [('icon', 'bank', 540, 1060, 260, 1323.6), ('text', 'Des banques *saines*', 540, 1320, 96, 1324.6, M)]),
        sk((1342.3, 1352.0), [('text', 'Contrôle des capitaux', 540, 900, 86, 1342.5, M), ('icon', 'bag', 300, 1150, 220, 1346.3),
            ('arrow', 430, 1150, 690, 1150, 1347.0), ('icon', 'globe', 820, 1150, 200, 1347.4), ('cross', 560, 1140, 100, 1348.0)],
           note=('Exemples historiques', 'Chypre (2013), Grèce (2015), Argentine, Liban.', 1347.0)),
        sk((1358.3, 1364.4), [('icon', 'cage', 540, 1060, 300, 1358.5), ('text', 'La prison *dorée*', 540, 1340, 110, 1359.8, M)]),
      ]),
 dict(id='s07_taxe_cachee', src=(1372.1, 1411.2),
      kw=['taxe cachée', 'transparence'],
      cards=[
        sk((1374.4, 1383.9), [('text', 'une taxe *cachée*', 540, 900, 104, 1375.4, M), ('graph', 540, 1150, 460, 260, 1377.7, 'down'),
            ('text', '−20 %', 540, 1400, 100, 1379.3, RED)]),
        sk((1384.0, 1395.3), [('text', 'La règle simple', 540, 940, 84, 1384.2, M), ('text', '€  $', 540, 1150, 150, 1388.0, M),
            ('text', 'en devises fortes', 540, 1330, 66, 1388.4)]),
        sk((1398.9, 1411.2), [('text', 'La *transparence*', 540, 900, 100, 1399.1, M), ('icon', 'bank', 290, 1140, 200, 1400.6),
            ('arrow', 410, 1140, 680, 1140, 1401.0), ('icon', 'globe', 800, 1140, 200, 1402.5),
            ('text', 'une résidence réelle', 540, 1390, 70, 1405.8)],
           note=('Norme', "Norme commune de déclaration (CRS) de l'OCDE : plus de 110 juridictions.", 1401.0)),
      ]),
 dict(id='s08_statut_resident', src=(1427.3, 1489.7),
      kw=['physiquement', 'vrai business'],
      cards=[
        sk((1431.1, 1437.9), [('icon', 'bag', 290, 1080, 230, 1431.3), ('text', 'physiquement', 290, 1310, 66, 1431.8),
            ('icon', 'house', 790, 1080, 240, 1433.0), ('text', 'légalement', 790, 1310, 66, 1433.9)]),
        sk((1440.7, 1448.2), [('icon', 'brief', 540, 1060, 220, 1440.9), ('text', 'Visa *nomade*', 540, 1300, 100, 1441.2, M),
            ('text', 'simple, agile', 540, 1420, 66, 1442.6)]),
        sk((1452.8, 1459.7), [('icon', 'passport', 540, 1060, 230, 1452.9), ('text', 'toléré, *pas installé*', 540, 1330, 90, 1455.5, M)],
           note=('Nuance', 'Dans beaucoup de pays seulement : en Espagne, le visa nomade compte pour la résidence longue durée (loi 28/2022).', 1454.0)),
        sk((1460.2, 1471.3), [('icon', 'bag', 540, 1060, 220, 1460.6), ('text', 'Visa *investisseur*', 540, 1300, 100, 1460.9, M),
            ('text', 'capital engagé → stabilité', 540, 1420, 62, 1465.0)],
           note=('À jour', "Quand il existe encore : l'Espagne a supprimé son « golden visa » (avril 2025), le Portugal en a retiré l'immobilier (2023), Andorre a relevé ses seuils (2026).", 1462.0)),
        sk((1476.6, 1489.7), [('icon', 'brief', 540, 1060, 230, 1477.0), ('text', 'le *vrai business*', 540, 1300, 100, 1477.2, M),
            ('text', 'le meilleur ancrage', 540, 1420, 66, 1484.8)]),
      ]),
 dict(id='s09_passeport', src=(1490.6, 1543.4),
      kw=['le tien', 'ultime'],
      cards=[
        sk((1503.8, 1521.9), [('text', 'Asie', 290, 980, 90, 1505.3, M), ('text', 'invité permanent', 290, 1110, 60, 1506.8),
            ('text', 'Amérique latine', 790, 980, 72, 1515.5, M), ('text', 'vers le passeport', 790, 1110, 60, 1516.8)],
           note=('À jour', "Conditions qui évoluent : l'Argentine a durci l'accès à la nationalité (DNU 366/2025).", 1516.0)),
        sk((1522.7, 1527.9), [('icon', 'passport', 430, 1080, 200, 1522.9), ('icon', 'passport', 650, 1080, 200, 1523.2),
            ('text', "L'assurance *ultime*", 540, 1330, 96, 1524.6, M)]),
        sk((1529.9, 1543.4), [('icon', 'doc', 540, 1040, 220, 1530.0), ('text', 'Titre de séjour', 540, 1260, 84, 1531.4, M),
            ('text', 'renouvelable de plein droit ?', 540, 1380, 62, 1532.6)]),
      ]),
 dict(id='s10_ratio_cout', src=(1560.3, 1606.1),
      kw=['ratio', 'excédent'],
      cards=[
        sk((1567.5, 1576.0), [("text", "« c'est cher ? »", 540, 920, 84, 1567.5), ('strike', 320, 760, 925, 1568.0),
            ('icon', 'scale', 540, 1150, 220, 1569.5), ('text', 'le *ratio*', 540, 1400, 120, 1572.1, M)]),
        sk((1580.3, 1598.3), [('text', 'Dubaï', 290, 980, 100, 1580.4, M), ('text', 'vie chère', 290, 1110, 64, 1583.6),
            ('text', 'Kuala Lumpur', 790, 980, 76, 1592.9, M), ('text', 'fraction du coût', 790, 1110, 64, 1593.8)],
           note=('Sources', "Pas d'impôt sur le revenu des personnes physiques aux Émirats (PwC Tax Summaries). Coût de la vie : ordre de grandeur.", 1581.0)),
        sk((1598.3, 1606.1), [('icon', 'coins', 290, 1080, 200, 1598.6), ('arrow', 410, 1080, 660, 1080, 1599.6),
            ('icon', 'plant', 790, 1080, 220, 1600.0), ('text', 'réinvesti, pas brûlé', 540, 1340, 84, 1601.5, M)]),
      ]),
 dict(id='s11_techniques_terrain', src=(1614.4, 1674.8),
      kw=['ticket de caisse', 'sans filtre'],
      cards=[
        sk((1617.0, 1629.9), [('icon', 'receipt', 540, 1040, 240, 1617.2), ('text', 'Un panier *type*', 540, 1290, 100, 1617.6, M),
            ('text', 'loyer · courses · santé · école', 540, 1410, 58, 1622.0)]),
        sk((1637.4, 1643.5), [("text", "moyennes d'Internet", 540, 960, 70, 1637.6), ('strike', 270, 810, 965, 1638.6),
            ('text', 'les *vrais prix*', 540, 1180, 110, 1639.7, M)]),
        sk((1648.2, 1657.2), [('box', 350, 960, 380, 250, 1648.4), ('text', '▶', 540, 1085, 90, 1648.6),
            ('text', 'la balade *vidéo*', 540, 1340, 96, 1649.0, M), ('text', 'dans ton futur quartier', 540, 1460, 62, 1652.2)]),
        sk((1657.2, 1666.0), [('text', 'Sans *filtre*', 540, 980, 110, 1657.4, M), ('text', 'rues · propreté', 540, 1150, 66, 1660.9),
            ('text', 'ambiance · sécurité', 540, 1250, 66, 1663.5)]),
        sk((1667.4, 1674.8), [('text', '30 min', 290, 1100, 110, 1668.5, M), ('text', '>', 540, 1100, 110, 1670.0, M),
            ('text', '10 comptes', 790, 1060, 66, 1670.8), ('text', 'Instagram', 790, 1145, 66, 1671.0)]),
      ]),
 dict(id='s12_le_meilleur_pays_toi', src=(1728.5, 1772.1),
      kw=['toi', "n'existe pas"],
      cards=[
        sk((1729.8, 1738.4), [('text', 'le classement dépend de…', 540, 960, 70, 1730.0),
            ('text', 'TOI', 540, 1200, 160, 1734.6, M), ('circle', 540, 1200, 190, 120, 1735.0)]),
        sk((1738.4, 1755.6), [('text', 'Costa Rica', 540, 900, 96, 1738.5, M), ('icon', 'family', 290, 1120, 210, 1739.0),
            ('check', 290, 1330, 90, 1740.3), ('icon', 'brief', 790, 1120, 200, 1743.1), ('cross', 790, 1330, 90, 1753.0)],
           note=('À surveiller', "Projet de loi 25.796 (2026) sur l'imposition des revenus passifs de source étrangère.", 1746.0)),
        sk((1758.7, 1764.6), [('icon', 'globe', 540, 1060, 250, 1758.9), ('text', 'Le meilleur pays', 540, 1300, 92, 1758.9, M),
            ("text", "*n'existe pas*", 540, 1420, 96, 1759.5)]),
        sk((1764.6, 1772.1), [('text', 'Un meilleur pays pour…', 540, 980, 80, 1764.7, M),
            ('text', 'ton activité · ta famille', 540, 1130, 66, 1766.3), ('text', 'ton horizon · ton risque', 540, 1230, 66, 1768.1)]),
      ]),
]

# scènes sur fond noir (#121212), en alternance avec le papier gris, comme la référence
for _sid, _k in [('s02_stabilite_politique', 2), ('s03_stabilite_juridique', 0), ('s04_perennite_fiscale', 2), ('s05_trois_questions', 2),
                 ('s06_prison_doree', 0), ('s06_prison_doree', 3), ('s07_taxe_cachee', 1), ('s08_statut_resident', 2), ('s08_statut_resident', 4),
                 ('s09_passeport', 1), ('s10_ratio_cout', 2), ('s11_techniques_terrain', 0), ('s11_techniques_terrain', 3),
                 ('s12_le_meilleur_pays_toi', 0), ('s12_le_meilleur_pays_toi', 3)]:
    next(s for s in SHORTS if s['id'] == _sid)['cards'][_k]['dark'] = True


# ---- motion design : traits dessinés qui s'animent (soulignés, cercles, flèches, coches) — aucun texte ajouté
ACCENTS = {
 's01_meilleur_pays': {1: [('circle', 540, 960, 300, 95, 973.4)], 2: [('underline', 330, 750, 1410, 984.0)]},
 's02_stabilite_politique': {0: [('underline', 360, 720, 1400, 1038.0)], 2: [('underline', 330, 750, 1480, 1076.3)],
                             3: [('circle', 540, 1410, 230, 60, 1092.3)]},
 's03_stabilite_juridique': {1: [('underline', 330, 750, 1390, 1129.0)], 2: [('circle', 540, 1430, 240, 85, 1148.4)]},
 's04_perennite_fiscale': {0: [('underline', 330, 750, 1265, 1175.8)], 1: [('arrow', 420, 1000, 660, 1000, 1186.0)],
                           2: [('underline', 360, 720, 1410, 1208.6)]},
 's05_trois_questions': {0: [('underline', 300, 780, 1125, 1240.6)], 1: [('arrow', 350, 1060, 440, 1060, 1253.2), ('arrow', 730, 1060, 640, 1060, 1253.4)],
                         2: [('underline', 300, 780, 1385, 1265.0)], 3: [('check', 290, 1390, 80, 1280.8), ('cross', 790, 1390, 80, 1283.2)]},
 's06_prison_doree': {0: [('underline', 330, 750, 1395, 1316.0)], 1: [('underline', 300, 780, 1385, 1325.4)], 3: [('underline', 330, 750, 1405, 1360.6)]},
 's07_taxe_cachee': {1: [('circle', 540, 1150, 200, 110, 1388.8)], 2: [('underline', 360, 720, 1440, 1406.4)]},
 's08_statut_resident': {0: [('arrow', 420, 1080, 660, 1080, 1434.5)], 1: [('underline', 360, 720, 1365, 1442.0)], 2: [('underline', 300, 780, 1395, 1456.3)],
                         3: [('underline', 360, 720, 1365, 1461.6)], 4: [('underline', 330, 750, 1365, 1478.0)]},
 's09_passeport': {0: [('circle', 790, 1110, 230, 55, 1517.6)], 1: [('underline', 330, 750, 1395, 1525.4)], 2: [('check', 540, 1500, 90, 1534.0)]},
 's10_ratio_cout': {0: [('circle', 540, 1400, 200, 90, 1573.0)], 1: [('check', 790, 1230, 80, 1595.0)], 2: [('underline', 300, 780, 1400, 1602.2)]},
 's11_techniques_terrain': {0: [('underline', 330, 750, 1355, 1618.4)], 1: [('circle', 540, 1180, 300, 95, 1640.6)], 2: [('underline', 330, 750, 1405, 1649.8)],
                            3: [('underline', 330, 750, 1045, 1658.2)], 4: [('circle', 290, 1100, 170, 85, 1669.2)]},
 's12_le_meilleur_pays_toi': {2: [('cross', 540, 1060, 280, 1760.0)], 3: [('underline', 310, 770, 1045, 1765.4)]},
}
for _s in SHORTS:
    for _k, _els in ACCENTS.get(_s['id'], {}).items(): _s['cards'][_k]['els'] = list(_s['cards'][_k]['els']) + _els

# accroches textuelles d'ouverture (reprennent les propos de la vidéo, sans chiffre nouveau)
HOOKS = {
 's01_meilleur_pays': ("Le meilleur pays pour s'expatrier ?", "c'est la *mauvaise question*"),
 's02_stabilite_politique': ("Choisir son pays d'expatriation :", "le critère n°1, la *stabilité*"),
 's03_stabilite_juridique': ("Avant de t'expatrier, vérifie", "si les *lois changent* souvent"),
 's04_perennite_fiscale': ("Un impôt bas ne suffit pas :", "il doit être *durable*"),
 's05_trois_questions': ("Fiscalité à l'étranger :", "les *3 questions* à te poser"),
 's06_prison_doree': ("Banques et capitaux :", "le piège de la *prison dorée*"),
 's07_taxe_cachee': ("S'expatrier avec une monnaie instable :", "la *taxe cachée*"),
 's08_statut_resident': ("Visas d'expatriation :", "toléré ou vraiment *installé* ?"),
 's09_passeport': ("S'expatrier pour longtemps :", "ce pays peut-il devenir *le tien* ?"),
 's10_ratio_cout': ("Coût de la vie à l'étranger :", "regarde le *ratio*, pas le prix"),
 's11_techniques_terrain': ("Comparer le coût de la vie :", "2 techniques *de terrain*"),
 's12_le_meilleur_pays_toi': ("Le meilleur pays d'expatriation", "dépend de *toi*"),
}
for _s in SHORTS: _s['hook'] = HOOKS[_s['id']]

# ---- B-roll (Pexels, licence libre ; crédits dans assets/broll/CREDITS.txt) : (début, fin, fichier, 'full' | 'pip'), temps SOURCE,
# uniquement sur des passages caméra (jamais sur une carte).
BROLL = {
 's01_meilleur_pays': [(960.2, 962.9, 'beach_turquoise', 'full')],
 's02_stabilite_politique': [(1079.4, 1082.6, 'airport_luggage', 'full')],
 's03_stabilite_juridique': [(1121.6, 1126.9, 'laptop_office', 'full'), (1131.8, 1136.1, 'writing_paper', 'full')],
 's04_perennite_fiscale': [(1196.0, 1201.0, 'beach_coast', 'full')],
 's05_trois_questions': [(1272.6, 1277.6, 'dubai_highway', 'full')],
 's06_prison_doree': [(1331.0, 1338.4, 'sign_woman', 'full'), (1351.2, 1358.2, 'cash_count', 'full')],
 's07_taxe_cachee': [(1395.5, 1398.8, 'laptop_woman', 'full')],
 's08_statut_resident': [(1447.3, 1452.7, 'walk_sidewalk', 'full'), (1471.4, 1476.5, 'sign_docs', 'full')],
 's09_passeport': [(1490.7, 1495.6, 'airport_wait', 'full'), (1499.3, 1503.7, 'kl_bridge', 'full')],
 's10_ratio_cout': [(1560.4, 1567.4, 'grocery_timelapse', 'full'), (1576.1, 1580.3, 'dubai_sunset', 'full')],
 's11_techniques_terrain': [(1630.6, 1637.4, 'grocery_mask', 'full'), (1644.3, 1648.2, 'walk_scooter', 'full')],
 's12_le_meilleur_pays_toi': [],
}
for _s in SHORTS: _s['broll'] = BROLL.get(_s['id'], [])
