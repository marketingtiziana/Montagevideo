"""Timeline de montage — L2 « 5 choses pour développer n'importe quelle entreprise en 90 jours » (rush 08/07, T001).

Temps « source » = temps mezz (son 260708-T001 − 2430 s ; caméras 1 et 2 calées dessus).
Règles à l'écran : aucune statistique non sourcée (coupées au montage) ; le calcul de prix est présenté comme un exemple ;
le cas e-commerce est présenté sans ses pourcentages.
"""
import json, os, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))

_W = json.load(open(os.path.join(HERE, 'words_flat.json')))
def _n(x):
    x = unicodedata.normalize('NFD', x.lower()); return re.sub(r"[^a-z0-9]", "", "".join(c for c in x if unicodedata.category(c) != 'Mn'))
def T(word, after, off=0.0):
    """Début du premier mot commençant par `word` prononcé après `after` (s)."""
    k = _n(word)
    for back in (0.05, 8.0):
        for w in _W:
            if w['s'] >= after - back and _n(w['w']).startswith(k):
                if w['s'] - after > 45: break
                return round(w['s'] + off, 2)
    raise ValueError(f"mot introuvable : {word} après {after}")

FPS = 25
COLD_OPEN = (1525.82, 1532.82)   # « La croissance sans structure, c'est remplir une baignoire avec la bonde ouverte. »
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Étape"
CHAP_TOTAL = 5
HUD_LABELS = {1: "Simplifier", 2: "Augmenter tes prix", 3: "Saturer un canal", 4: "Tes clients existants", 5: "Chiffres et structure"}

CLOSE = [(986.8, 991.6), (1525.8, 1532.9), (1586.0, 1596.0)]
PUNCH = [850.9, 916.6, 952.5, 990.5, 1075.0, 1148.5, 1228.0, 1317.5, 1362.6, 1427.0, 1495.5, 1531.0, 1594.5]

G = [
 dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="Business · plan d'action", title="5 choses pour développer ton entreprise en 90 jours"),

 # ---------------------------------------------------------------- accroche
 dict(id="lt_name", kind="LT", tpl="lowerthird", src=(835.4, 841.7), name="Tiziana", role="Fondatrice du cabinet Fynovates"),
 dict(id="k_90", kind="CARD", tpl="lines", src=(845.2, 851.8), kicker="90 jours",
      lines=[("Un business qui stagne…", T("stagne", 849.5), "small"), ("… devient un business qui décolle", T("decolle", 850.8), "accent")]),
 dict(id="k_pas5", kind="CARD", tpl="lines", src=(863.3, 869.8), kicker="Pas dans…",
      lines=[("5 ans", T("cinq", 864), "small strike", T("90", 868)), ("« quand les conditions seront réunies »", T("conditions", 866.5), "small strike", T("90", 868)),
             ("90 jours", T("90", 868), "accent")]),
 dict(id="k_leviers", kind="CARD", tpl="lines", src=(874.5, 886.4), kicker="Quand un business décolle",
      lines=[("5 leviers", T("leviers", 879), "accent"), ("Pas 50", T("50", 880), "small strike", T("5", 881)), ("Dans l'ordre exact", T("ordre", 883.4), "small")]),
 dict(id="programme", kind="SPLIT", tpl="steps", src=(886.5, 896.3), title="Ton plan des 90 prochains jours", numbered=True,
      items=[("Jours 1 à 7 · simplifier", T("prends", 886.5)), ("Jours 8 à 14 · augmenter tes prix", T("prends", 886.5, 0.5)),
             ("Jours 15 à 45 · saturer un canal", T("prends", 886.5, 1.0)), ("Jours 45 à 60 · vendre à tes clients", T("prends", 886.5, 1.5)),
             ("Jours 60 à 90 · chiffres et structure", T("prends", 886.5, 2.0))]),

 # ---------------------------------------------------------------- 1
 dict(id="ch1", kind="FULL", tpl="chapter", src=(896.3, 901.0), n=1, title="Coupe tout, sauf l'offre qui rapporte"),
 dict(id="k_brutale", kind="CARD", tpl="lines", src=(901.0, 905.7), kicker="Jours 1 à 7",
      lines=[("La simplification", T("simplification", 903), "small"), ("brutale", T("brutale", 904.5), "accent")]),
 dict(id="k_exces", kind="CARD", tpl="lines", src=(906.0, 918.7), kicker="Le problème n° 1 des entreprises qui stagnent",
      lines=[("Le manque d'opportunités", T("manque", 909), "small strike", T("exces", 916.5)), ("L'excès d'opportunités", T("exces", 916.5), "accent")]),
 dict(id="k_disperse", kind="CARD", tpl="phonelist", src=(919.5, 931.0), title="Tes projets en cours", app="Projets", kicker="Tout avance à moitié",
      items=[("3 offres", T("offres", 919.5), "warn"), ("2 audiences", T("audiences", 920.5), "warn"), ("4 canaux d'acquisition", T("canaux", 921.5), "warn"),
             ("Un projet podcast", T("podcast", 923.5), "warn")]),
 dict(id="exo", kind="SPLIT", tpl="steps", src=(934.9, 953.9), title="L'exercice, maintenant", numbered=True,
      items=[("Ouvre tes chiffres des 6 derniers mois", T("ouvre", 937.5)), ("Quelle offre, à quel client, a dégagé le plus de marge ?", T("offre", 943.4)),
             ("Pas le plus de chiffre d'affaires : le plus de marge", T("chiffre", 949.5))], foot=("C'est ton produit gagnant", T("produit", 952))),
 dict(id="congel", kind="SPLIT", tpl="compare", src=(958.3, 976.9), title="Pendant 90 jours",
      left=dict(h="Ton produit gagnant", tone="ok", at=T("vends", 959), rows=[("Tu ne vends que ça", T("vends", 959))]),
      right=dict(h="Tout le reste", tone="gold", at=T("reste", 962), rows=[("Au congélateur, pas à la poubelle", T("congelateur", 963))]),
      foot=[("Tu le ressors quand le gagnant tourne seul", T("ressortiras", 972))]),
 dict(id="k_loupe", kind="CARD", tpl="lines", src=(977.9, 995.3), kicker="Ton business est une loupe",
      lines=[("Une loupe qui bouge ne brûle rien", T("bouge", 983), "small"), ("Une loupe fixe met le feu", T("fixe", 987.5), "small"),
             ("La concentration, c'est de la puissance", T("concentration", 991.6), "accent")]),
 dict(id="k_ecom", kind="CARD", tpl="phonelist", src=(1000.4, 1021.3), title="Cas client · e-commerce", app="Dossier", kicker="Il n'a rien ajouté",
      items=[("200 références", T("200", 1001), "info"), ("On garde ce qui fait la marge", T("analyse", 1003), "ok"), ("Il coupe le reste", T("coupe", 1008), "warn"),
             ("Moins de stock, de SAV, de pub", T("stocks", 1013), "ok"), ("Il a enlevé", T("enleve", 1020), "ok")]),

 # ---------------------------------------------------------------- 2
 dict(id="ch2", kind="FULL", tpl="chapter", src=(1022.9, 1028.9), n=2, title="Augmente tes prix"),
 dict(id="k_transpire", kind="CARD", tpl="lines", src=(1029.0, 1041.7), kicker="Jours 8 à 14 · le repricing",
      lines=[("Ça va te faire transpirer", T("transpirer", 1030.5), "small"), ("Presque tous les entrepreneurs que je rencontre", T("quasi", 1035.5), "small"),
             ("sont sous-pricés", T("sous", 1040), "accent")]),
 dict(id="k_pourquoi", kind="CARD", tpl="phonelist", src=(1044.8, 1054.7), title="Comment ils fixent leurs prix", app="Notes", kicker="Pourquoi ?",
      items=[("En se regardant eux", T("regardant", 1048), "warn"), ("Leurs peurs", T("peurs", 1050), "warn"), ("Le syndrome de l'imposteur", T("syndrome", 1051), "warn"),
             ("Au lieu de la valeur livrée au client", T("valeur", 1053), "ok")]),
 dict(id="calc", kind="SPLIT", tpl="compare", src=(1060.4, 1086.0), title="Exemple : le calcul que personne ne fait",
      left=dict(h="1 000 € · 30 % de marge", tone="ok", at=T("vends", 1062), rows=[("300 € de profit par vente", T("profit", 1066))]),
      right=dict(h="1 300 € · prix +30 %", tone="gold", at=T("passes", 1069), rows=[("600 € de profit par vente : le double", T("doubler", 1073))]),
      foot=[("Même avec 20 % de clients en moins, tu gagnes plus", T("perds", 1077.5))]),
 dict(id="k_meilleurs", kind="CARD", tpl="phonelist", src=(1091.4, 1113.4), title="Les clients qui paient plus", app="Clients", kicker="L'effet secondaire",
      items=[("S'impliquent plus", T("impliquent", 1099), "ok"), ("Se plaignent moins", T("plaignent", 1101), "ok"),
             ("Obtiennent de meilleurs résultats", T("obtiennent", 1102.5), "ok"), ("Le client à bas prix : le plus exigeant", T("bas", 1105), "warn")]),
 dict(id="k_action2", kind="CARD", tpl="lines", src=(1115.6, 1123.3), kicker="L'action cette semaine",
      lines=[("+20 à 30 %", T("20", 1118), "accent"), ("pour tes nouveaux clients", T("nouveau", 1119.5), "small"), ("pas les anciens", T("anciens", 1121.8), "small")]),

 # ---------------------------------------------------------------- 3
 dict(id="ch3", kind="FULL", tpl="chapter", src=(1136.2, 1142.0), n=3, title="Installe une machine à acquisition"),
 dict(id="k_saturation", kind="CARD", tpl="lines", src=(1142.3, 1150.0), kicker="Jours 15 à 45",
      lines=[("Un seul canal d'acquisition", T("seul", 1145), "small"), ("poussé à saturation", T("saturation", 1148), "accent")]),
 dict(id="k_partout", kind="CARD", tpl="phonelist", src=(1152.6, 1169.3), title="L'erreur : être partout", app="Réseaux", kicker="Médiocre sur 10 canaux",
      items=[("LinkedIn", T("linkedin", 1155), "warn"), ("Instagram", T("instagram", 1155.5), "warn"), ("TikTok", T("tiktok", 1156), "warn"),
             ("YouTube", T("youtube", 1156.5), "warn"), ("Newsletter, pub…", T("newsletter", 1157), "warn")]),
 dict(id="canal", kind="SPLIT", tpl="steps", src=(1174.5, 1210.0), title="Le bon canal : une question de mathématiques", numbered=False,
      items=[("Où est ton client gagnant ?", T("ou", 1181.3)), ("Quel canal l'atteint au coût le plus bas ?", T("quel", 1185)),
             ("B2B, dirigeants : LinkedIn, prospection directe", T("linkedin", 1192)), ("E-commerce : publicité Meta", T("pub", 1198)),
             ("Expertise : contenu long, comme cette vidéo", T("contenu", 1200.8))]),
 dict(id="k_sat2", kind="CARD", tpl="lines", src=(1210.4, 1233.3), kicker="Saturation",
      lines=[("30 jours d'efforts déraisonnables", T("30", 1215.3), "small"), ("50 messages de prospection par jour", T("50", 1220), "small"),
             ("Le volume crée la donnée", T("volume", 1227.3), "accent")]),
 dict(id="k_abo", kind="CARD", tpl="lines", src=(1266.9, 1284.4), kicker="Chaque semaine",
      lines=[("Abonne-toi", T("abonne", 1267), "accent"), ("Les mécaniques business et fiscales", T("mecaniques", 1270), "small"),
             ("La suite est la plus rentable", T("suite", 1282.9), "small")]),

 # ---------------------------------------------------------------- 4
 dict(id="ch4", kind="FULL", tpl="chapter", src=(1284.3, 1287.0), n=4, title="Vends aux clients que tu as déjà"),
 dict(id="k_mine", kind="CARD", tpl="lines", src=(1288.5, 1296.1), kicker="Jours 45 à 60",
      lines=[("La mine d'or que tu ignores", T("mine", 1291), "small"), ("Tes clients existants", T("clients", 1294), "accent")]),
 dict(id="k_desert", kind="CARD", tpl="lines", src=(1303.0, 1323.5), kicker="Tous obsédés par l'acquisition",
      lines=[("De l'eau dans le désert…", T("desert", 1316), "small"), ("… avec une bouteille pleine dans le sac", T("bouteille", 1317.5), "accent")]),
 dict(id="relance", kind="SPLIT", tpl="steps", src=(1324.6, 1344.4), title="Mécanique 1 · la relance", numbered=False,
      items=[("Liste tes anciens clients des 24 derniers mois", T("listez", 1329)), ("Un message personnel à chacun", T("personnel", 1333)),
             ("Pas du marketing : un message humain", T("humain", 1343))]),
 dict(id="k_gamme", kind="CARD", tpl="lines", src=(1351.6, 1363.2), kicker="Mécanique 2 · la montée en gamme",
      lines=[("Ton client a acheté ton offre principale", T("client", 1358), "small"), ("Quelle est l'étape logique suivante ?", T("etape", 1360.4), "small"),
             ("Crée-la", T("creer", 1362.4), "accent")]),
 dict(id="k_parrain", kind="CARD", tpl="phonechat", src=(1375.5, 1390.4), avatar="T", title="Mécanique 3 · le parrainage", sub="Une demande directe",
      msgs=[("Toi", "l", "Tu connais quelqu'un qui a le même problème que toi il y a 6 mois ?", T("connais", 1382.5)),
            ("Toi", "l", "Présente-le-nous !", T("presente", 1389))]),
 dict(id="k_bouche", kind="CARD", tpl="lines", src=(1396.8, 1417.4), kicker="Mes meilleurs clients viennent du bouche-à-oreille",
      lines=[("Il se déclenche", T("declenche", 1400.5), "small"), ("il ne s'attend pas", T("attend", 1402), "small strike", T("zero", 1408)),
             ("Zéro coût d'acquisition", T("zero", 1408), "accent")]),

 # ---------------------------------------------------------------- 5
 dict(id="ch5", kind="FULL", tpl="chapter", src=(1417.4, 1421.8), n=5, title="Vérifie tes chiffres et ta structure"),
 dict(id="k_instru", kind="CARD", tpl="lines", src=(1421.8, 1428.4), kicker="Jours 60 à 90",
      lines=[("Le pilotage à l'aveugle", T("aveugle", 1425), "small strike", T("instruments", 1427)), ("Le pilotage aux instruments", T("instruments", 1427), "accent")]),
 dict(id="k_sais", kind="CARD", tpl="phonelist", src=(1432.9, 1448.7), title="Sans réfléchir, tu connais…", app="Tableau de bord", kicker="Si tu hésites : brouillard",
      items=[("Ton coût d'acquisition client", T("cout", 1435.5), "info"), ("Ta marge nette réelle", T("marche", 1437), "info"),
             ("Ta trésorerie disponible", T("tresorerie", 1438.5), "info")]),
 dict(id="dash", kind="SPLIT", tpl="steps", src=(1453.7, 1479.5), title="Le tableau de bord minimum : 5 chiffres", numbered=True,
      items=[("Leads entrants", T("lise", 1459)), ("Taux de conversion", T("taux", 1459)), ("Panier moyen", T("panier", 1460)),
             ("Marge nette", T("marge", 1462)), ("Trésorerie", T("tresorerie", 1462))], foot=("30 minutes par semaine", T("trente", 1464))),
 dict(id="k_costume", kind="CARD", tpl="lines", src=(1486.9, 1497.0), kicker="Le deuxième étage : la structure",
      lines=[("Un muscle qui grossit", T("grossit", 1494), "small"), ("dans un costume trop petit", T("costume", 1495), "accent")]),
 dict(id="k_craque", kind="CARD", tpl="phonelist", src=(1503.9, 1521.8), title="Ce qui craque", app="Dossier", kicker="Une structure inadaptée",
      items=[("Forme juridique inadaptée", T("forme", 1504), "warn"), ("Fiscalité non anticipée", T("fiscalite", 1506), "warn"),
             ("Revenus en hausse, imposition qui explose", T("revenus", 1507.5), "warn"), ("Au-delà de certains seuils, les règles changent", T("seuil", 1519), "info")]),
 dict(id="k_bonde", kind="CARD", tpl="lines", src=(1525.8, 1532.9), kicker="La croissance sans structure",
      lines=[("Une baignoire…", T("baignoire", 1529), "small"), ("bonde ouverte", T("bonde", 1531), "accent")]),
 dict(id="k_point", kind="CARD", tpl="lines", src=(1533.0, 1544.2), kicker="Avant la fin des 90 jours",
      lines=[("Un point complet", T("point", 1536), "small"), ("Juridique, fiscal, structurel", T("juridique", 1538), "accent"),
             ("Une fois par an minimum", T("fois", 1542.4), "small")]),

 # ---------------------------------------------------------------- fin
 dict(id="plan", kind="SPLIT", tpl="steps", src=(1556.4, 1580.0), title="Ton plan des 90 prochains jours", numbered=True,
      items=[("Semaine 1 : coupe tout sauf l'offre gagnante", T("semaine", 1559.6)), ("Semaine 2 : +20 à 30 % sur tes prix", T("semaine", 1562.6)),
             ("Jours 15 à 45 : sature un canal", T("jour", 1566.4)), ("Jours 45 à 60 : réactive ta base clients", T("jour", 1571.2)),
             ("Jours 60 à 90 : tableau de bord et structure", T("jour", 1574.8))]),
 dict(id="k_exec", kind="CARD", tpl="lines", src=(1581.3, 1596.0), kicker="Rien de tout ça ne demande un budget",
      lines=[("De l'exécution", T("execution", 1586.5), "small"), ("et de la discipline", T("discipline", 1587.5), "accent"),
             ("C'est pour ça que ça marche", T("marche", 1594), "small")]),
 dict(id="k_suite", kind="CARD", tpl="lines", src=(1600.6, 1611.2), kicker="Chaque semaine",
      lines=[("Abonne-toi", T("abonne", 1600.6), "accent"), ("Une vidéo pour gagner ou garder de l'argent", T("gagner", 1604), "small")]),
 dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Abonne-toi", tag="Chaque semaine : gagner ou garder de l'argent"),
]

def load_edl():
    return [tuple(x) for x in json.load(open(os.path.join(HERE, 'build', 'edl.json')))]
