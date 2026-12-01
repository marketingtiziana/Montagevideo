"""Timeline de montage — « Fiscalité internationale : comment lire une convention fiscale ? »

Tous les temps « source » sont en secondes locales : t=0 <=> 1:21:10 de la vidéo brute
C028L001_260806BZ - REDUCIDO.mp4 (son : 260806-T001.WAV puis 260806-T002.WAV raccordés, décalage +2,505 s).

Structure de sortie :
  [cold open]  -> [carton titre] -> [corps : segments de edl.py] -> [écran de fin]
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

FPS = 25
COLD_OPEN = (558.55, 563.95)   # « Voilà pourquoi le choix du pays de résidence est une décision d'architecture, pas de météo. »
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Partie"
HUD_LABELS = {1: "La convention", 2: "La résidence", 3: "La nature du revenu", 4: "L'élimination", 5: "Le piège final"}

CLOSE = [(146.9, 149.1), (558.5, 563.9), (788.9, 791.0)]
PUNCH = [148.6, 215.3, 344.2, 460.4, 519.9, 561.8, 607.8, 668.6, 790.0]

DOC = "Convention fiscale · modèle OCDE"
G = [
 dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="Fiscalité internationale", title="Comment lire une convention fiscale"),

 dict(id="comments", kind="FULL", tpl="comments", src=(30.15, 47.4), kicker="Groupes d'expatriés · commentaires",
      quote="« T'inquiète, il y a une convention fiscale entre les deux pays. »",
      post="Je m'installe à l'étranger mais je garde mon appart en France. Je vais payer deux fois ?",
      comments=[("Marc", "T'inquiète, il y a une convention fiscale entre les deux pays.", 31.4), ("Sophie", "Aucun souci, il y a une convention !", 36.1),
                ("Karim", "La convention, c'est fait pour ça.", 37.2), ("Julie", "T'inquiète, tu ne paieras pas deux fois.", 38.9)],
      count="Lue mille fois", t_count=35.0, warn="Neuf fois sur dix, la personne qui l'écrit n'a jamais ouvert une convention de sa vie.", t_warn=41.3),
 dict(id="lt_name", kind="LT", tpl="lowerthird", src=(47.5, 54.6), name="Tiziana", role="Fondatrice du cabinet Fynovates"),
 dict(id="k_docs", kind="CARD", tpl="lines", src=(48.9, 58.8), kicker="Ces documents existent",
      lines=[("Publics", 50.9), ("Gratuits", 52.0), ("Ils décident où et combien tu paies", 53.2, "accent small")]),
 dict(id="k_lire", kind="CARD", tpl="lines", src=(59.1, 65.2), kicker="Mais personne ne t'a appris", lines=[("à les lire", 61.9, "accent")], size=90),
 dict(id="roadmap", kind="SPLIT", tpl="roadmap", src=(65.5, 86.6), title="Au programme", sub="En dix minutes",
      steps=["Comment fonctionne une convention", "Dans quel ordre la lire", "Les 3 questions pour savoir où un revenu est imposé"],
      at=[67.6, 71.1, 72.9], hot=2, hot_label="La compétence la plus rentable"),
 dict(id="profile", kind="SPLIT", tpl="profile", src=(86.9, 107.2), kicker="Le fil rouge", title="Le cas de Julien", name="Julien",
      role="Entrepreneur français installé à l'étranger",
      rows=[("home", "Appartement loué en France", "Des loyers de source française", 96.6), ("chart", "Dividendes de sa société", "Versés par sa société", 99.2)],
      end="À la fin, son cas n'aura plus aucun secret", t_end=101.7,
      cards=[dict(h="Question 1", v="Qui impose ses loyers ?", t=97.6), dict(h="Question 2", v="Et ses dividendes ?", t=100.1, tone="ok")]),

 dict(id="ch1", kind="FULL", tpl="chapter", src=(109.0, 114.3), n=1, title="C'est quoi une convention fiscale ?"),
 dict(id="k_traite", kind="CARD", tpl="lines", src=(114.5, 124.5), kicker="Commençons par la base",
      lines=[("Un traité", 117.9), ("signé entre deux pays", 118.7, "accent small")]),
 dict(id="double", kind="SPLIT", tpl="double", src=(124.8, 158.2), kicker="Sans convention", title="Le même euro taxé deux fois",
      left=dict(k="État 1", n="La France", s="L'appartement est en France", t=137.4),
      right=dict(k="État 2", n="Son pays de résidence", s="Il y déclare ses revenus mondiaux", t=142.3),
      t_coin=125.6, stamp="Double imposition", t_stamp=151.3, shield="Ce que les conventions viennent empêcher", t_shield=155.6),
 dict(id="deux", kind="SPLIT", tpl="steps", src=(158.2, 191.6), title="Ce que fait une convention",
      items=[("Elle répartit le pouvoir d'imposer, catégorie par catégorie de revenus", 162.1),
             ("Loyers, dividendes, salaires : à chacun sa règle", 173.6),
             ("Quand les deux pays gardent un droit, elle neutralise la double imposition", 182.0)]),
 dict(id="k_ocde", kind="CARD", tpl="lines", src=(191.7, 211.0), kicker="Un modèle commun",
      lines=[("Le modèle OCDE", 199.7), ("La logique de presque toutes les conventions", 206.2, "small")]),
 dict(id="carte1", kind="FULL", tpl="mapterrain", src=(211.1, 227.6), t1=213.6, t2=216.2,
      k1="Le modèle", v1="c'est la carte", k2="La convention signée", v2="c'est le terrain"),

 dict(id="ch2", kind="FULL", tpl="chapter", src=(228.0, 232.5), n=2, title="Étape 1 : où est ta résidence ?"),
 dict(id="methode", kind="SPLIT", tpl="roadmap", src=(232.7, 245.9), title="La méthode de lecture", sub="3 étapes, toujours dans le même ordre",
      steps=["Où est ta résidence fiscale ?", "Quelle est la nature du revenu ?", "Comment la double imposition est éliminée ?"],
      at=[236.4, 237.4, 238.6], hot=0, hot_label="La question avant toutes les autres"),
 dict(id="roles", kind="SPLIT", tpl="compare", src=(245.9, 267.5), title="Deux rôles",
      left=dict(h="État de résidence", tone="ok", at=253.0, rows=[("Celui où tu vis fiscalement", 253.8)]),
      right=dict(h="État de source", tone="gold", at=257.3, rows=[("Celui d'où provient le revenu", 259.0)]),
      foot=[("Tant que les rôles ne sont pas fixés, rien d'autre ne se lit", 261.8)]),
 dict(id="k_conflit", kind="CARD", tpl="lines", src=(267.7, 292.5), kicker="Chaque pays a ses critères",
      lines=[("France : « Il est résident chez nous »", 285.4, "small"), ("L'autre pays : « Non, chez nous »", 288.2, "small"), ("Conflit", 291.5, "warn")]),
 dict(id="broll_art4", kind="FULL", tpl="macbook", src=(292.5, 305.1),
      pages=[dict(img="conv_art4.png", crop=(300, 300, 2620, 2400), url="impots.gouv.fr", t=292.5, tab="Convention France – Émirats arabes unis · Article 4 · PDF",
                  marks=[((343, 1240, 2539, 1351), 299.6), ((474, 1409, 2539, 1643), 302.8)],
                  source="Source : impots.gouv.fr · convention fiscale France – Émirats arabes unis, article 4 « Résident » (exemple)")],
      verify="capture d'une convention publiée sur impots.gouv.fr (exemple illustratif) : usage éditorial à valider"),
 dict(id="cascade", kind="SPLIT", tpl="cascade", src=(305.1, 352.3), kicker="Les règles de départage", title="Les tie-breaker rules",
      steps=[("Foyer d'habitation permanent", "", 309.6), ("Centre des intérêts vitaux", "Liens personnels et économiques : famille, activité, patrimoine", 322.6),
             ("Séjour habituel", "", 333.0), ("Nationalité", "", 337.0)],
      t_fin=339.3, fin_k="À la fin de la cascade", fin="Une seule résidence fiscale", fin_s="Jamais résident des deux pays à la fois, aux yeux de la convention"),
 dict(id="julien1", kind="SPLIT", tpl="steps", src=(353.3, 371.5), title="Pour Julien", numbered=False,
      items=[("Son foyer permanent et sa vie : dans son pays d'accueil", 358.4), ("Pays d'accueil = État de résidence", 361.9),
             ("France = État de source pour ses revenus français", 363.9)], foot=("Étape 1 réglée", 370.2)),

 dict(id="ch3", kind="FULL", tpl="chapter", src=(375.5, 381.9), n=3, title="Étape 2 : quelle est la nature de ton revenu ?"),
 dict(id="ipad", kind="FULL", tpl="ipad", src=(387.0, 415.0), doc=DOC, hold=1.3,
      arts=[("6", "Revenus immobiliers", 398.8), ("7", "Bénéfices des entreprises", 400.6), ("10", "Dividendes", 402.6),
            ("11", "Intérêts", 403.7), ("15", "Revenus d'emploi", 404.7), ("18", "Pensions", 405.3)],
      t_rule=409.0, rule="1 type de revenu = <b>1 article</b>",
      verify="numéros d'articles du modèle OCDE (6, 7, 10, 11, 15, 18) : la numérotation peut différer dans une convention signée"),
 dict(id="familles1", kind="SPLIT", tpl="families", src=(415.0, 483.0), kicker="Étape 2 · La nature du revenu", title="Trois grandes familles",
      cols=[dict(h="Imposition exclusive", s="dans l'État de résidence", tone="ok", t=418.4,
                 items=[("Bénéfices d'entreprise, sans installation dans l'autre pays", 432.2), ("Redevances de propriété intellectuelle", 442.4),
                        ("Plus-values sur titres, en général", 445.8), ("Salaires des missions courtes (souvent < 183 jours)", 448.5)]),
            dict(h="Imposition exclusive", s="dans l'État de source", t=461.6,
                 items=[("Rémunérations et pensions publiques", 469.5), ("Jetons de présence d'administrateurs", 480.0)])]),
 dict(id="k_pensions", kind="CARD", tpl="lines", src=(483.0, 495.8), kicker="Retiens surtout ceci",
      lines=[("Pensions privées", 484.9), ("≠ pensions publiques", 485.9, "accent"), ("Un grand classique des mauvaises surprises", 489.5, "small")]),
 dict(id="familles2", kind="SPLIT", tpl="families", src=(495.9, 523.6), kicker="Étape 2 · La nature du revenu", title="Trois grandes familles",
      cols=[dict(h="Imposition exclusive", s="dans l'État de résidence", tone="ok", t=495.9,
                 items=[("Bénéfices d'entreprise, sans installation dans l'autre pays", 495.9), ("Redevances de propriété intellectuelle", 495.9),
                        ("Plus-values sur titres, en général", 495.9), ("Salaires des missions courtes (souvent < 183 jours)", 495.9)]),
            dict(h="Imposition exclusive", s="dans l'État de source", t=495.9,
                 items=[("Rémunérations et pensions publiques", 495.9), ("Jetons de présence d'administrateurs", 495.9)]),
            dict(h="Imposition partagée", s="les deux pays gardent un droit", tone="warn", t=496.1,
                 items=[("Les loyers de Julien : d'abord imposés en France, où se situe le bien", 505.2), ("Dividendes et intérêts", 523.8)])]),
 dict(id="rates", kind="SPLIT", tpl="rates", src=(523.6, 558.4), kicker="Dividendes et intérêts", title="Une retenue à la source plafonnée",
      base=25, t_base=542.6, conv=[(10, 547.6), (5, 548.3), (0, 549.0)], lab0="Droit interne", lab1="Avec la convention",
      line="Même revenu, même montage : un résultat qui change du tout au tout", t_line=550.8,
      note="Taux cités à titre d'exemple : chaque convention fixe ses propres plafonds.",
      verify="25 % / 10 / 5 / 0 % : ordres de grandeur cités à titre d'exemple, non rattachés à une convention précise"),
 dict(id="k_archi", kind="CARD", tpl="lines", src=(558.5, 565.4), kicker="Le choix du pays de résidence",
      lines=[("Une décision d'architecture", 561.2, "accent"), ("pas de météo", 563.1, "small")]),
 dict(id="es", kind="SPLIT", tpl="steps", src=(565.5, 574.6), title="Le piège des entrepreneurs", numbered=False,
      items=[("Ton entreprise est imposée dans ton État de résidence…", 570.9), ("… sauf installation fixe d'affaires dans l'autre pays", 574.4)]),
 dict(id="broll_es", kind="FULL", tpl="macbook", src=(574.6, 590.4),
      pages=[dict(img="conv_art4.png", crop=(300, 2650, 2620, 3600), url="impots.gouv.fr", t=574.6, tab="Convention France – Émirats arabes unis · Article 4 A · PDF",
                  marks=[((1194, 2852, 1686, 2902), 575.8), ((343, 3048, 2539, 3220), 576.1), ((474, 3390, 1067, 3549), 579.6)],
                  source="Source : impots.gouv.fr · convention fiscale France – Émirats arabes unis, article 4 A « Établissement stable » (exemple)")]),
 dict(id="k_nomades", kind="CARD", tpl="lines", src=(590.4, 608.5), kicker="Le point que les nomades sous-estiment",
      lines=[("Vivre à l'étranger…", 593.8), ("… et recréer un établissement stable en France", 597.1, "warn small"),
             ("en continuant d'y piloter ton activité", 601.4, "small")]),

 dict(id="ch4", kind="FULL", tpl="chapter", src=(608.6, 614.0), n=4, title="Étape 3 : comment la double imposition est éliminée"),
 dict(id="exo", kind="SPLIT", tpl="steps", src=(621.4, 643.1), title="Éliminer la double imposition", numbered=False,
      items=[("La convention prévoit l'une de deux méthodes, parfois les deux", 626.6), ("Méthode 1 : l'exonération", 632.5),
             ("Ton État de résidence renonce à imposer le revenu déjà taxé à la source", 638.8)]),
 dict(id="k_taux", kind="CARD", tpl="lines", src=(643.2, 670.0), kicker="La subtilité française",
      lines=[("Exonération avec taux effectif", 646.5, "accent"), ("Le revenu étranger n'est pas taxé…", 659.8, "small"),
             ("… mais il peut faire monter le taux du reste", 663.1, "small warn")]),
 dict(id="credit", kind="SPLIT", tpl="steps", src=(670.6, 706.4), title="Méthode 2 : le crédit d'impôt", numbered=False,
      items=[("Les deux pays imposent", 673.5), ("Ton État de résidence t'accorde un crédit égal à l'impôt payé à l'étranger", 675.1),
             ("Généralement plafonné à l'impôt qu'il aurait prélevé", 683.0), ("Dividendes de Julien : la retenue française devient un crédit", 698.1)],
      note="La méthode des conventions récentes de la France."),
 dict(id="broll_depart", kind="FULL", tpl="macbook", src=(706.5, 729.5),
      pages=[dict(img="dep2_full.png", crop=(600, 3060, 2280, 3745), url="service-public.gouv.fr", t=706.5,
                  tab="Impôt sur le revenu d'un Français qui part vivre à l'étranger | Service Public",
                  marks=[((700, 3180, 2170, 3360), 719.2), ((750, 3570, 2170, 3650), 724.1), ((750, 3668, 2110, 3742), 726.7)],
                  source="Source : service-public.gouv.fr · « Impôt sur le revenu d'un Français qui part vivre à l'étranger »")],
      verify="déclaration de l'année du départ (deux périodes) : formulaires à préciser selon la situation"),
 dict(id="k_charniere", kind="CARD", tpl="lines", src=(729.5, 742.3), kicker="L'année du départ",
      lines=[("Un moment charnière", 729.8, "accent"), ("Bien remplie : elle acte ta sortie", 732.8, "small"),
             ("Bâclée : des ambiguïtés pendant des années", 737.7, "small warn")]),

 dict(id="ch5", kind="FULL", tpl="chapter", src=(743.0, 747.3), n=5, title="Le piège final : le modèle n'est pas la convention"),
 dict(id="k_bilat", kind="CARD", tpl="lines", src=(749.5, 767.9), kicker="Le plus important",
      lines=[("La logique du modèle OCDE…", 755.6), ("≠ une négociation bilatérale", 759.8, "accent small")]),
 dict(id="pays", kind="SPLIT", tpl="mapfly", src=(767.9, 786.0), kicker="Des particularités négociées", title="France · Émirats · Indonésie · Estonie",
      cam=[(None, 40.0, 30.0, 650), (771.2, 54.4, 24.4, 2600), (772.6, 113.9, -2.5, 2000), (773.7, 25.0, 58.6, 3000), (776.6, 55.0, 30.0, 700)],
      hl=["784", "360", "233"], pins=[("France", 2.35, 48.86, 768.6, True), ("Émirats", 54.4, 24.4, 771.2, True),
                                      ("Indonésie", 113.9, -2.5, 772.6, True), ("Estonie", 25.0, 58.6, 773.7, True)],
      cards=[dict(h="Chaque convention", v="Une négociation entre deux pays", t=769.0),
             dict(h="Le risque", v="Un raisonnement standard qui ne tient plus", s="Des écarts au modèle sur des points stratégiques", t=775.6, tone="warn")],
      verify="particularités des conventions France – EAU / Indonésie / Estonie citées sans détail : ne rien préciser à l'écran"),
 dict(id="broll_liste", kind="FULL", tpl="macbook", src=(786.0, 803.0),
      pages=[dict(img="conv_uae.png", crop=(160, 1260, 2720, 2440), url="impots.gouv.fr", t=786.0, tab="Les conventions internationales | impots.gouv.fr",
                  marks=[((240, 1493, 2640, 1589), 792.0), ((240, 1621, 1010, 1770), 794.2), ((240, 1905, 1485, 1953), 796.5)],
                  source="Source : impots.gouv.fr · « Les conventions internationales » (gratuit, par pays)")]),
 dict(id="recap", kind="FULL", tpl="recap", src=(803.0, 810.6), title="Trois étapes, toujours les mêmes",
      steps=["Ta résidence", "La nature du revenu", "La méthode d'élimination"], at=[805.2, 806.7, 808.4], hot=-1, hot_label=""),
 dict(id="carte2", kind="FULL", tpl="mapterrain", src=(810.6, 818.3), t1=810.7, t2=813.0,
      k1="Le modèle", v1="c'est la carte", k2="La convention", v2="c'est le terrain", terrain_tag="Ta convention"),
 dict(id="k_ordre", kind="CARD", tpl="lines", src=(821.0, 840.0), kicker="Retiens l'ordre",
      lines=[("Résidence d'abord", 830.0), ("Nature du revenu ensuite", 831.5), ("Méthode d'élimination enfin", 833.7, "accent")]),
 dict(id="k_lucide", kind="CARD", tpl="lines", src=(840.3, 864.6), kicker="Soyons lucides",
      lines=[("Lire une convention = les règles du jeu", 842.5, "small"), ("Construire ta stratégie : une autre affaire", 847.5, "small accent"),
             ("Là où se jouent les erreurs à 5 ou 6 chiffres", 860.7, "small warn")]),
 dict(id="cta", kind="CARD", tpl="cta", src=(864.9, 899.0), kicker="Réserve un appel avec mon équipe", title="Lien dans la description",
      items=[("Où sera ta résidence fiscale", 890.4), ("Comment chacun de tes revenus sera traité", 892.3), ("Les étapes concrètes pour tout structurer", 894.5)]),
 dict(id="k_facture", kind="CARD", tpl="lines", src=(902.8, 908.2), kicker="Les conventions fiscales",
      lines=[("décident de ta facture", 903.8), ("Autant qu'elles jouent pour toi", 905.9, "accent small")]),

 dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Les conventions fiscales décident de ta facture."),
]

def load_edl():
    return [tuple(x) for x in json.load(open(os.path.join(HERE, 'build', 'edl.json')))]
CHAP_WORD = "Partie"
HUD_LABELS = {1: "La convention", 2: "La résidence", 3: "La nature du revenu", 4: "L'élimination", 5: "Le piège final"}
