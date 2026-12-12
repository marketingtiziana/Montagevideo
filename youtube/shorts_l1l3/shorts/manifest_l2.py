"""Manifeste des Shorts L2 « 5 choses pour développer ton entreprise en 90 jours » (rush 08/07, T001, temps mezz = base de ../words_flat.json).
Règles : rien d'inventé ; passages non sourcés coupés (voir r0708_l2/edl.py) ; faits affichés repris de r0708_l2/timeline.py
et r0708_l2/livrables/VERIFICATIONS.md. Les instants d'apparition sont calés sur les mots prononcés (fonction T).
Fin de chaque Short : carton plein écran « Commente <MOT> » (cta = (verbe, mot, sous-titre)).
"""
import json, os, re, unicodedata
_W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'words_flat.json')))
def _n(x):
    x = unicodedata.normalize('NFD', x.lower()); return re.sub(r"[^a-z0-9]", "", "".join(c for c in x if unicodedata.category(c) != 'Mn'))
def T(word, after, off=0.0):
    """Début du premier mot commençant par `word` prononcé après `after` (s)."""
    k = _n(word)
    for w in _W:
        if w['s'] >= after - 0.05 and _n(w['w']).startswith(k):
            if w['s'] - after > 45: break
            return round(w['s'] + off, 2)
    raise ValueError(f"mot introuvable : {word} après {after}")
X = {"mark": "cross"}
def C(h, v, icon, t, tone="", s=None):
    d = dict(h=h, v=v, icon=icon, t=t, tone=tone)
    if s: d['s'] = s
    return d
def K(y, h, v, t, tone="", s=None):
    d = dict(y=y, h=h, v=v, t=t, tone=tone)
    if s: d['s'] = s
    return d

SHORTS = [
 # ------------------------------------------------------------------ L2-1 : simplifier
 dict(id="l2_01", topic="Coupe tout, sauf l'offre qui rapporte", src=(906.0, 995.3),
      cta=("Commente", "FOCUS", "pour trouver ton produit gagnant"), scenes=[
    dict(type="search_phone", t0=906.0, t1=919.3, kicker="Le problème n° 1 des entreprises qui stagnent", query="trouver plus d'opportunités",
         type_t=906.4, strike_t=T("exces", 916), results=[],
         lines=[("Pas le manque d'opportunités", T("manque", 910), ""), ("L'excès d'opportunités", T("exces", 916), "warn")]),
    dict(type="checklist_phone", t0=919.3, t1=934.7, kicker="Le business qui stagne", title="Tout avance à moitié",
         app_title="Projets", app_sub="En cours", items=[("3 offres", T("offres", 919.5), "briefcase"), ("2 audiences", T("audiences", 920.5), "people"),
                                                       ("4 canaux d'acquisition", T("canaux", 921.5), "chart"), ("Un projet podcast", T("projet", 923.6), "rocket")]),
    dict(type="checklist_phone", t0=934.7, t1=943.3, kicker="L'exercice, maintenant", title="Ouvre tes chiffres des 6 derniers mois",
         app_title="Tes chiffres", app_sub="6 derniers mois", items=[("Ouvre tes chiffres", T("ouvre", 937.5), "chart"), ("Une seule question", T("seule", 941.7), "search")]),
    dict(type="compare_cards", t0=943.3, t1=955.9, kicker="Une seule question", title="Le critère : la marge",
         cards=[C("Quelle offre, à quel client ?", "A généré le plus de marge", "search", T("quelle", 943.3)),
                C("Pas le plus de chiffre d'affaires", "Le plus de marge", "chart", T("chiffre", 949.5), "warn"),
                C("C'est ton produit gagnant", "Celui-là, et pas un autre", "check", T("produit", 952.8), "acc")]),
    dict(type="compare_cards", t0=955.9, t1=969.5, kicker="Pendant 90 jours", title="Tu ne vends que ça",
         cards=[C("Ton produit gagnant", "Tu ne vends que ça", "check", T("vends", 959.8), "acc"),
                C("Tout le reste", "Au congélateur, pas à la poubelle", "lock", T("reste", 961.8))]),
    dict(type="stamp_phone", t0=969.5, t1=977.7, kicker="Le reste attend", title="Au congélateur",
         stamp="En pause", stamp_t=T("ressortiras", 971.8), sub="Tu le ressors quand le gagnant tourne seul", sub_t=T("gagnant", 973.5)),
    dict(type="compare_cards", t0=977.7, t1=986.5, kicker="Ton business est une loupe", title="Le soleil, c'est ton énergie",
         cards=[C("Le soleil", "C'est ton énergie", "rocket", T("soleil", 980.8)),
                C("Une loupe qui bouge dans tous les sens", "Ne brûle rien", "cross", T("bouge", 983.5), "warn")]),
    dict(type="compare_cards", t0=986.5, t1=995.3, kicker="Une loupe fixe met le feu", title="La concentration, c'est de la puissance",
         cards=[C("Une loupe fixe sur un point précis", "Met le feu", "rocket", T("fixe", 987.9), "acc"),
                C("La concentration", "C'est littéralement de la puissance", "chart", T("concentration", 991.9), "acc")]),
 ]),
 # ------------------------------------------------------------------ L2-2 : augmenter ses prix
 dict(id="l2_02", topic="Augmente tes prix", src=(1035.3, 1123.5),
      cta=("Commente", "PRIX", "pour revoir tes prix"), scenes=[
    dict(type="search_phone", t0=1035.3, t1=1044.85, kicker="Presque tous les entrepreneurs", query="fixer mes prix",
         type_t=1035.7, strike_t=T("sous", 1040.4), results=[],
         lines=[("Que je rencontre…", T("rencontre", 1038.4), ""), ("… sont sous-pricés", T("sous", 1040.4), "warn")]),
    dict(type="checklist_phone", t0=1044.85, t1=1057.5, kicker="Pourquoi ?", title="Comment ils fixent leurs prix",
         app_title="Notes", app_sub="Prix fixé selon…", items=[("Eux-mêmes", T("regardant", 1047.5), "people", X), ("Leurs peurs", T("peurs", 1048.9), "warn", X),
                                                             ("Le syndrome de l'imposteur", T("syndromes", 1049.8), "warn", X),
                                                             ("La valeur livrée au client", T("valeur", 1053), "check")]),
    dict(type="compare_cards", t0=1057.5, t1=1068.9, kicker="Exemple", title="Le calcul que personne ne fait",
         cards=[C("Tu vends à 1 000 €", "Avec 30 % de marge", "briefcase", T("vends", 1063)),
                C("Ton profit par vente", "300 €", "chart", T("300", 1066.6))]),
    dict(type="compare_cards", t0=1068.9, t1=1077.0, kicker="Exemple", title="Tu passes à 1 300 €",
         cards=[C("Le client paie", "30 % de plus", "people", T("client", 1070.3)),
                C("Ton profit par vente", "600 € au lieu de 300 € : le double", "chart", T("doubler", 1073.3), "acc")]),
    dict(type="compare_cards", t0=1077.0, t1=1088.7, kicker="Exemple · même avec des clients en moins", title="Tu gagnes plus d'argent",
         cards=[C("20 % de clients perdus", "Au passage", "people", T("perds", 1077.6), "warn"),
                C("Tu gagnes plus", "En travaillant moins", "check", T("gagnes", 1082.8), "acc", "80 % × 600 € = 480 €, plus que 300 €")]),
    dict(type="compare_cards", t0=1088.7, t1=1098.7, kicker="L'effet secondaire", title="Que personne n'anticipe",
         cards=[C("Un effet secondaire", "Que personne n'anticipe", "search", T("effet", 1091.9)),
                C("Les clients qui paient plus", "Sont de meilleurs clients", "people", T("payent", 1095.5), "acc")]),
    dict(type="checklist_phone", t0=1098.7, t1=1113.5, kicker="Les clients qui paient plus", title="De meilleurs clients",
         app_title="Clients", app_sub="Ceux qui paient plus", items=[("S'impliquent plus", T("impliquent", 1099.3), "check"), ("Se plaignent moins", T("plaignent", 1101.2), "check"),
                                                                    ("Obtiennent de meilleurs résultats", T("obtiennent", 1102.6), "chart")],
         cards=[K(600, "Le client à bas prix", "Le plus exigeant du marché", T("bas", 1106.2), "warn")]),
    dict(type="compare_cards", t0=1113.5, t1=1123.5, kicker="L'action cette semaine", title="Augmente ton prix",
         cards=[C("Augmente ton prix", "De 20 à 30 %", "chart", T("augmente", 1117.2), "acc"),
                C("Pour tes nouveaux clients", "Pas les anciens", "people", T("anciens", 1122.1))]),
 ]),
 # ------------------------------------------------------------------ L2-3 : un seul canal, à saturation
 dict(id="l2_03", topic="Un seul canal d'acquisition, poussé à saturation", src=(1152.4, 1233.4),
      cta=("Commente", "CANAL", "pour choisir ton canal d'acquisition"), scenes=[
    dict(type="search_phone", t0=1152.4, t1=1159.9, kicker="L'erreur", query="être sur tous les réseaux",
         type_t=1152.8, strike_t=T("partout", 1153.7), results=["LinkedIn", "Instagram", "TikTok", "YouTube", "Newsletter, pub"],
         lines=[("Être partout", T("partout", 1153.7), "warn")]),
    dict(type="compare_cards", t0=1159.9, t1=1172.0, kicker="Chaque canal a sa courbe d'apprentissage", title="Médiocre sur 10, ou excellent sur 1",
         cards=[C("Chaque canal", "A sa courbe d'apprentissage", "chart", T("courbe", 1162)),
                C("Médiocre sur dix canaux", "Rapporte moins…", "cross", T("mediocre", 1164.4), "warn"),
                C("… qu'excellent sur un seul", "Un seul canal, poussé à fond", "check", T("excellent", 1167.3), "acc")]),
    dict(type="compare_cards", t0=1172.0, t1=1181.25, kicker="Le choix du canal", title="Une question de mathématiques",
         cards=[C("Pas une question de goût", "Ni de préférence", "cross", T("gout", 1177.8), "warn"),
                C("Une question de mathématiques", "Deux questions à te poser", "chart", T("question", 1179.2), "acc")]),
    dict(type="checklist_phone", t0=1181.25, t1=1190.0, kicker="Le bon canal", title="Deux questions",
         app_title="Ton canal", app_sub="À te demander", items=[("Où est ton client gagnant ?", T("ou", 1181.3), "pin"),
                                                               ("Quel canal l'atteint au coût le plus bas ?", T("quel", 1185.3), "search")],
         cards=[K(600, "Ton client gagnant", "Celui qui t'a laissé le plus de marge", T("celui", 1183.1))]),
    dict(type="compare_cards", t0=1190.0, t1=1207.0, kicker="Exemples", title="Le canal selon ton client",
         cards=[C("B2B, dirigeants", "LinkedIn et prospection directe", "briefcase", T("b2b", 1190.4)),
                C("Particuliers, e-commerce", "Publicité Meta", "people", T("particuliers", 1195.7)),
                C("Expertise", "Contenu long, comme cette vidéo", "search", T("expertise", 1199.7), "acc")]),
    dict(type="stamp_phone", t0=1207.0, t1=1215.1, kicker="Le mot important", title="Saturation",
         stamp="Pas ça", stamp_t=T("pas", 1211), sub="« Je poste 2 fois par semaine et je verrai bien »", sub_t=T("pose", 1211.9)),
    dict(type="checklist_phone", t0=1215.1, t1=1227.2, kicker="Saturation, ça veut dire", title="30 jours d'efforts déraisonnables",
         app_title="30 jours", app_sub="Un seul canal", items=[("Sur un seul canal", T("canal", 1220.3), "pin"),
                                                              ("50 messages de prospection par jour", T("prospections", 1222.6), "people"),
                                                              ("Un contenu par jour", T("contenu", 1224.9), "rocket")]),
    dict(type="compare_cards", t0=1227.2, t1=1233.4, kicker="La mécanique", title="Le volume crée la donnée",
         cards=[C("Le volume", "Crée la donnée", "chart", T("volume", 1227.5)),
                C("La donnée", "Crée l'optimisation", "search", T("donnee", 1229.4)),
                C("L'optimisation", "Crée le résultat", "rocket", T("optimisation", 1230.9), "acc")]),
 ]),
 # ------------------------------------------------------------------ L2-4 : la structure
 dict(id="l2_04", topic="Ta structure : le costume trop petit", src=(1489.76, 1544.2),
      cta=("Commente", "STRUCTURE", "pour faire le point sur ta structure"), scenes=[
    dict(type="compare_cards", t0=1489.76, t1=1500.0, kicker="Ta structure", title="Un costume trop petit",
         cards=[C("Un business qui grandit", "Dans une mauvaise structure", "chart", T("business", 1490.3)),
                C("Un muscle qui grossit", "Dans un costume trop petit : ça craque", "warn", T("grossit", 1493.9), "warn")]),
    dict(type="checklist_phone", t0=1500.0, t1=1510.3, kicker="Ce qui craque", title="Une structure inadaptée",
         app_title="Dossier", app_sub="Points de rupture", items=[("Forme juridique inadaptée", T("forme", 1503.9), "briefcase", X),
                                                                 ("Fiscalité non anticipée", T("fiscalite", 1505.7), "warn", X),
                                                                 ("Revenus en hausse, imposition qui explose", T("revenus", 1507.8), "chart", X)]),
    dict(type="stamp_phone", t0=1510.3, t1=1525.0, kicker="Ce que personne ne leur avait dit", title="Les règles changent",
         stamp="Seuils", stamp_t=T("seuil", 1519.5), sub="Au-delà de certains seuils, les règles changent", sub_t=T("regles", 1520.5)),
    dict(type="compare_cards", t0=1525.0, t1=1532.95, kicker="La croissance sans structure", title="Une baignoire, bonde ouverte",
         cards=[C("La croissance", "Sans structure", "chart", T("croissance", 1526.3)),
                C("Remplir une baignoire", "Avec la bonde ouverte", "warn", T("bonde", 1531.9), "warn")]),
    dict(type="checklist_phone", t0=1532.95, t1=1544.2, kicker="Avant la fin des 90 jours", title="Fais un point complet",
         app_title="Point complet", app_sub="Ta structure", items=[("Juridique", T("juridique", 1538.8), "briefcase"), ("Fiscal", T("fiscal", 1540.2), "vault"),
                                                                  ("Structurel", T("structurel", 1540.7), "shield")],
         cards=[K(600, "Une fois par an", "Minimum", T("fois", 1542.7), "acc")]),
 ]),
]
