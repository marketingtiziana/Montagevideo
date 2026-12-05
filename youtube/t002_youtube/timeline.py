"""Timeline de montage — T002 version YouTube éducative « 25 000 $ sans facture : le piège du formulaire 5472 ».

Temps « source » en secondes = temps caméra du rush 330_0421 (son 260612-T002 calé : vidéo = audio - 3,396 s).
Structure : [cold open] -> [carton titre] -> [corps : plages de edl.py, sans section commerciale] -> [écran de fin DIAGNOSTIC]
Règles juridiques à l'écran : voir livrables/VERIFICATIONS.md (aucune statistique non sourcée, « par mois » corrigé,
cause raisonnable jamais présentée comme garantie, convention fiscale présentée « en principe »).
Les instants d'apparition sont calés sur les mots prononcés (T, lu dans words_flat.json).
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
COLD_OPEN = (343.00, 346.60)   # « Croire avoir déclaré n'est pas avoir spécialement déclaré. »
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Partie"
CHAP_TOTAL = 6
HUD_LABELS = {1: "La nature de l'amende", 2: "L'histoire de Marc", 3: "Le malentendu fondamental", 4: "Croire avoir déclaré",
              5: "Redresser la situation", 6: "Vos questions"}

CLOSE = [(57.9, 65.1), (339.6, 346.7), (1435.0, 1446.8), (2392.9, 2401.0)]
PUNCH = [48.0, 63.0, 296.0, 345.0, 430.5, 486.5, 729.5, 1016.5, 1158.0, 1364.5, 1445.5, 1477.8, 2252.0, 2321.5]

I5472 = "Instructions for Form 5472 (12/2024) | Internal Revenue Service"
SRC5472 = "Source : irs.gov · Instructions for Form 5472 (rév. 12/2024)"
SRC3916 = "Source : service-public.gouv.fr · comptes à l'étranger (formulaire 3916) · majoration de 80 % : art. 1728 du CGI"
PEN = dict(img="irs_5472_pen.png", crop=(1040, 260, 2620, 900))
FILE = dict(img="irs_5472_file.png", crop=(1040, 0, 2620, 900))
SP = dict(img="sp_comptes.png", crop=(600, 0, 2260, 1400))
OGDEN = (-111.97, 41.22)

G = [
 dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="LLC américaine · non-résident", title="25 000 $ sans facture : le piège du formulaire 5472"),

 # ---------------------------------------------------------------- accroche
 dict(id="k_hook", kind="CARD", tpl="lines", src=(44.8, 50.4), kicker="Sans facture, sans procès",
      lines=[("L'IRS peut vous réclamer", 45.0, "small"), ("25 000 $", T("25", 44.8), "accent")]),
 dict(id="k_pas", kind="CARD", tpl="phonelist", src=(50.5, 57.8), title="Avant l'amende", app="Courrier", kicker="Ce que vous ne recevrez pas",
      items=[("Pas de procès", T("proces", 50.5), "warn"), ("Pas de lettre d'avertissement", T("lettre", 50.5), "warn"),
             ("Pas de relance polie", T("relance", 50.5), "warn")]),
 dict(id="k_auto", kind="CARD", tpl="lines", src=(57.9, 65.2), kicker="L'amende tombe automatiquement",
      lines=[("Même sans un seul euro", T("euro", 60, -0.6), "small"), ("encaissé cette année", T("annee", 62), "small accent")]),
 dict(id="comments", kind="FULL", tpl="comments", src=(70.3, 91.9), kicker="Ce qu'on se dit · illustration",
      quote="« Ça ne me concerne pas, je n'ai pas fait de chiffre d'affaires. »",
      post="J'ai une LLC américaine mais zéro chiffre d'affaires. Je suis tranquille ?",
      comments=[("Un ami entrepreneur", "Pas de revenus, rien à déclarer.", T("concerne", 70.3)),
                ("Forum", "Tant que tu ne factures rien, aucun souci.", T("affaires", 72)),
                ("Groupe d'expatriés", "On m'a dit la même chose !", T("restez", 74))],
      count="Une idée reçue", t_count=T("precisement", 76), warn="C'est précisément cette phrase qui coûte cher.", t_warn=T("phrase", 76)),
 dict(id="k_paspour", kind="CARD", tpl="phonelist", src=(92.1, 102.5), title="Cette vidéo n'est pas pour…", app="Notes", kicker="Soyons clairs",
      items=[("Chercher une astuce", T("astuce", 92), "warn"), ("Un raccourci", T("raccourci", 92), "warn"),
             ("Passer entre les gouttes", T("passer", 92), "warn")]),
 dict(id="lt_name", kind="LT", tpl="lowerthird", src=(103.0, 109.7), name="Tiziana", role="Fondatrice du cabinet Fynovates"),
 dict(id="map_llc", kind="SPLIT", tpl="mapfly", src=(115.1, 125.4), kicker="Elle est pour vous si…", title="Vous avez créé une LLC américaine",
      cam=[(None, -96.0, 39.0, 900)], hl=["840"],
      pins=[("Delaware", -75.5, 39.0, T("delaware", 115), False), ("Wyoming", -107.5, 43.0, T("wyoming", 115), False),
            ("Nouveau-Mexique", -106.0, 34.5, T("nouveau", 115), False)],
      cards=[dict(h="Depuis la France, la Belgique, la Suisse…", v="ou depuis n'importe où", t=T("france", 118))]),
 dict(id="k_outils", kind="CARD", tpl="phonelist", src=(125.5, 136.6), title="Vos comptes", app="Paiements", kicker="Peu importe l'outil",
      items=[("Stripe", T("stripe", 125), "info"), ("Mercury", T("mercury", 125), "info"), ("Wise", T("wise", 125), "info"),
             ("Revolut Business", T("reveux", 125), "info"), ("Relay", T("relay", 125), "info")]),
 dict(id="k_proba", kind="CARD", tpl="lines", src=(136.7, 158.4), kicker="Si c'est votre cas",
      lines=[("Une probabilité sérieuse", T("probabilite", 140), "small"), ("qu'une obligation déclarative", T("obligation", 143), "small"),
             ("ait déjà démarré", T("demarre", 146), "accent")]),
 dict(id="roadmap", kind="SPLIT", tpl="roadmap", src=(167.8, 231.1), title="Au programme", sub="Trois choses, dans les prochaines minutes",
      steps=["La transaction qui a déclenché l'obligation", "Pourquoi ce silence est le pire des signaux", "Comment redresser, même une situation ancienne"],
      at=[T("abord", 177), T("ensuite", 200), T("enfin", 216)], hot=0, hot_label="Sans vous en rendre compte"),

 # ---------------------------------------------------------------- 1. la nature de l'amende
 dict(id="ch1", kind="FULL", tpl="chapter", src=(251.1, 256.7), n=1, title="La nature de cette amende"),
 dict(id="etapes", kind="SPLIT", tpl="steps", src=(261.5, 281.3), title="La plupart des sanctions fiscales", numbered=True,
      items=[("Un courrier", T("courrier", 268)), ("Un rappel", T("rappel", 268)), ("Un délai pour s'expliquer", T("delai", 268)),
             ("Parfois, une négociation", T("negociation", 268))], foot=("Vous avez le temps de voir venir", T("temps", 274))),
 dict(id="broll_pen", kind="FULL", tpl="macbook", src=(283.8, 299.9),
      pages=[dict(**PEN, url="irs.gov/instructions/i5472", t=283.8, tab=I5472, marks=[((1070, 392, 2580, 448), T("formulaire", 283.8))],
                  source=SRC5472 + " · 25 000 $ par formulaire manquant ou incomplet")]),
 dict(id="k_robot", kind="CARD", tpl="lines", src=(300.0, 312.3), kicker="Une pénalité quasi robotique",
      lines=[("Dépôt absent", T("absent", 305), "small"), ("en retard", T("retard", 306), "small"), ("ou jugé incomplet", T("incomplet", 307), "accent")]),
 dict(id="k_incomplet", kind="CARD", tpl="phonelist", src=(317.3, 331.2), title="Le mot « incomplet »", app="Notes", kicker="Un piège à lui seul",
      items=[("Un dépôt que son auteur croit envoyé…", T("envoyer", 326), "info"), ("… que l'IRS considère comme jamais reçu", T("jamais", 328), "warn")]),
 dict(id="k_croire", kind="CARD", tpl="lines", src=(339.6, 346.7), kicker="Retenez simplement ceci",
      lines=[("Croire avoir déclaré", T("croire", 342), "small"), ("n'est pas avoir déclaré", T("avoir", 345), "accent")]),
 dict(id="broll_pen2", kind="FULL", tpl="macbook", src=(353.6, 372.7),
      pages=[dict(**PEN, url="irs.gov/instructions/i5472", t=353.6, tab=I5472, marks=[((1070, 720, 2600, 850), T("supplementaire", 360))],
                  source=SRC5472 + " · 25 000 $, puis 25 000 $ par période de 30 jours après 90 jours")]),
 dict(id="k_visible", kind="CARD", tpl="lines", src=(397.2, 413.6), kicker="La partie visible",
      lines=[("Votre activité tourne", T("activite", 407), "small"), ("et laisse des traces", T("traces", 410), "accent")]),
 dict(id="k_gel", kind="CARD", tpl="phonelist", src=(423.8, 445.4), title="Compte professionnel", app="Banque", kicker="Le risque : le gel",
      items=[("Compte Stripe suspendu", T("constraite", 430), "warn"), ("Mercury bloqué", T("mercurie", 432), "warn"),
             ("Revenus coupés, sans préavis", T("revenus", 434), "warn")]),
 dict(id="fronts", kind="SPLIT", tpl="compare", src=(445.4, 466.9), title="Le deuxième front",
      left=dict(h="Vous regardez", tone="ok", at=T("amerique", 450), rows=[("Vers l'IRS, aux États-Unis", T("amerique", 450))]),
      right=dict(h="On vous regarde", tone="gold", at=T("regarde", 454), rows=[("Votre propre administration fiscale", T("regarde", 454))])),
 dict(id="broll_3916", kind="FULL", tpl="macbook", src=(466.9, 492.4),
      pages=[dict(**SP, url="service-public.gouv.fr", t=466.9, tab="Compte bancaire à l'étranger | Service Public",
                  marks=[((640, 530, 2200, 670), T("compte", 466.9)), ((640, 980, 2230, 1170), T("majoration", 484))], source=SRC3916)]),
 dict(id="deuxcotes", kind="SPLIT", tpl="steps", src=(492.4, 515.4), title="Exposé des deux côtés de l'Atlantique", numbered=False,
      items=[("Côté américain : le formulaire 5472", T("seul", 496)), ("Côté local : vos comptes à l'étranger (3916 en France)", T("atlantique", 506))],
      foot=("En même temps", T("meme", 508))),
 dict(id="k_issue", kind="CARD", tpl="lines", src=(522.4, 533.0), kicker="Je ne vous dis pas ça pour vous faire peur",
      lines=[("Vous avez le droit de savoir", T("droit", 524), "small"), ("Ce n'est pas sans issue", T("sans", 528), "accent")]),
 dict(id="redresser", kind="SPLIT", tpl="steps", src=(540.0, 567.7), title="Une manière de redresser", numbered=False,
      items=[("Propre", T("propre", 542)), ("Documentée", T("documentee", 543)), ("Reconnue", T("reconnue", 544))],
      foot=("Même quand le retard remonte à plusieurs années", T("retard", 550))),
 dict(id="k_notion", kind="CARD", tpl="phonelist", src=(567.7, 592.0), title="Une notion juridique précise", app="Dossier", kicker="Dans les bons cas",
      items=[("Un motif reconnu par l'administration américaine", T("motif", 570), "info"),
             ("Solliciter l'annulation des pénalités passées", T("annulation", 575), "ok"), ("Jamais automatique", T("expliquerai", 581), "warn")]),

 # ---------------------------------------------------------------- 2. l'histoire de Marc
 dict(id="ch2", kind="FULL", tpl="chapter", src=(593.4, 597.4), n=2, title="L'histoire de Marc"),
 dict(id="k_marc", kind="CARD", tpl="phonelist", src=(609.4, 628.4), title="Marc, 34 ans", app="Profil", kicker="Un entrepreneur prudent",
      items=[("Un peu d'e-commerce", T("commerce", 612), "info"), ("Quelques prestations à l'étranger", T("prestations", 614), "info"),
             ("Rien d'aggravant", T("aggravant", 620), "ok"), ("Sérieux, prudent", T("prudent", 623), "ok")]),
 dict(id="k_5min", kind="CARD", tpl="lines", src=(628.4, 656.6), kicker="Il y a deux ans",
      lines=[("Une LLC en quelques clics", T("clics", 640), "small"), ("pour quelques centaines de dollars", T("centaines", 642), "small"),
             ("« En cinq minutes »", T("cinq", 647), "accent")]),
 dict(id="k_setup", kind="CARD", tpl="phonelist", src=(662.2, 688.8), title="Ma LLC", app="Marc", kicker="Tout fonctionnait",
      items=[("Stripe branché", T("stripe", 662), "ok"), ("Mercury ouvert", T("mercury", 662), "ok"), ("Volet administratif « réglé »", T("vol", 668), "ok")]),
 dict(id="k_demarche", kind="CARD", tpl="lines", src=(688.9, 716.5), kicker="Une « preuve de sérieux »…",
      lines=[("… qui a aggravé", T("aggrave", 708), "small"), ("sa situation", T("situation", 710), "accent")]),
 dict(id="k_silence", kind="CARD", tpl="lines", src=(723.9, 737.9), kicker="Sur le moment",
      lines=[("Aucune alarme", T("alarme", 727), "small"), ("Le silence parfait", T("silence", 729), "accent")]),
 dict(id="k_forum", kind="CARD", tpl="phonechat", src=(737.9, 775.8), avatar="F", title="Forum d'entrepreneurs", sub="Fil de discussion · illustration",
      msgs=[("Un membre", "l", "J'ai reçu un courrier de l'IRS…", T("courrier", 748)), ("Un membre", "l", "Une amende : 25 000 $", T("amende", 750)),
            ("Un membre", "l", "Pour un formulaire dont je n'avais jamais entendu parler", T("formulaire", 752)),
            ("", "sys", "Marc tape le numéro du formulaire", T("tape", 770))]),
 dict(id="k_sol", kind="CARD", tpl="lines", src=(781.9, 805.4), kicker="« J'ai senti le sol se dérober »",
      lines=[("L'obligation existait", T("existait", 794), "small"), ("Elle s'appliquait à lui", T("appliquait", 795), "small"),
             ("L'horloge tournait depuis 2 ans", T("horloge", 797), "small accent")]),
 dict(id="mondes", kind="SPLIT", tpl="compare", src=(814.8, 866.3), title="Deux mondes qui ne se parlent pas",
      left=dict(h="Cabinets américains", tone="ok", at=T("cote", 828), rows=[("Compétents, mais inaccessibles", T("competents", 830)),
                                                                       ("Hors de prix", T("prix", 833)), ("Loin de vos obligations locales", T("declaration", 843))]),
      right=dict(h="Comptables européens", tone="gold", at=T("autre", 846), rows=[("Sérieux sur le fisc local", T("serieux", 848)),
                                                                            ("Démunis face à l'IRS", T("epaules", 851))]),
      foot=[("Entre les deux : un fossé", T("fosse", 858))]),
 dict(id="k_meca", kind="CARD", tpl="lines", src=(866.4, 912.3), kicker="Ce que révèlent ces dossiers",
      lines=[("Presque jamais la mauvaise foi", T("mauvaise", 878), "small"), ("Un mécanisme", T("mecanisme", 881), "accent"),
             ("contre-intuitif", T("intutif", 885), "small")]),

 # ---------------------------------------------------------------- 3. le malentendu fondamental
 dict(id="ch3", kind="FULL", tpl="chapter", src=(919.5, 924.7), n=3, title="Le malentendu fondamental"),
 dict(id="mesure", kind="SPLIT", tpl="compare", src=(929.0, 990.3), title="Deux instruments de mesure",
      left=dict(h="Ce que vous mesurez", tone="ok", at=T("instrument", 931), rows=[("Le chiffre d'affaires", T("chiffre", 932)),
                                                                              ("Ai-je vendu ? Ai-je gagné ?", T("vendu", 938))]),
      right=dict(h="Ce que l'IRS mesure", tone="gold", at=T("transaction", 962), rows=[("Les transactions déclarables", T("transaction", 962))]),
      foot=[("C'est dans ce fossé que tombent les 25 000 $", T("fosse", 975))]),
 dict(id="k_naissance", kind="CARD", tpl="lines", src=(1005.0, 1029.4), kicker="Imaginez un nouveau-né",
      lines=[("Rien fait, rien gagné", T("gagne", 1010), "small"), ("Il existe déjà", T("existe", 1013), "small"), ("Un acte de naissance", T("acte", 1016), "accent")]),
 dict(id="naissance", kind="SPLIT", tpl="steps", src=(1034.9, 1056.5), title="L'effet « acte de naissance »", numbered=False,
      items=[("Votre LLC naît déjà déclarée", T("federale", 1038)), ("Des obligations attachées dès sa création", T("obligations", 1044)),
             ("Qu'elle ait gagné un million… ou pas un centime", T("million", 1049))]),
 dict(id="k_bac", kind="CARD", tpl="lines", src=(1063.3, 1083.9), kicker="Voilà pourquoi c'est vicieux",
      lines=[("« Un bac à sable »", T("bac", 1068), "small strike", T("faux", 1079)), ("Les règles dès la 1re seconde", T("regles", 1081), "small accent")]),
 dict(id="k_inactive", kind="CARD", tpl="lines", src=(1085.0, 1097.4), kicker="Le piège n'attend pas votre succès",
      lines=[("Il se referme", T("referme", 1088.7), "small"), ("quand vous vous sentez en sécurité", T("securite", 1092), "small"),
             ("Société inactive", T("inactive", 1095), "accent")]),
 dict(id="k_voici", kind="CARD", tpl="lines", src=(1106.6, 1117.3), kicker="Promis au début de cette vidéo",
      lines=[("La transaction précise", T("transaction", 1110), "small"), ("La voici", T("voici", 1116.5), "accent")]),
 dict(id="k_banque", kind="CARD", tpl="phonebank", src=(1124.8, 1157.4), title="Compte personnel", app="Banque",
      card_k="Payé depuis votre compte perso", card_v="Les frais de votre LLC",
      rows=[("Frais de création", "Création de la LLC", "− frais", T("frais", 1127), "warn"),
            ("Registered Agent", "Abonnement annuel", "− frais", T("registre", 1129), "warn"),
            ("Outil, nom de domaine", "Dépenses de la LLC", "− frais", T("abonnement", 1131), "warn")],
      note="Presque certainement depuis votre compte personnel.", verify="i5472 Part V : sommes payées pour la LLC par son propriétaire étranger"),
 dict(id="apport", kind="SPLIT", tpl="steps", src=(1157.4, 1174.3), title="Aux yeux de l'IRS", numbered=False,
      items=[("Un apport en capital", T("apport", 1157.4)), ("Une transaction entre vous, propriétaire étranger, et votre LLC", T("transaction", 1161)),
             ("Donc une transaction déclarable", T("declarable", 1167))]),
 dict(id="broll_5472", kind="FULL", tpl="macbook", src=(1174.3, 1194.0),
      pages=[dict(**FILE, url="irs.gov/instructions/i5472", t=1174.3, tab=I5472,
                  marks=[((1070, 392, 1432, 432), T("simple", 1175)), ((1070, 432, 2560, 520), T("premiere", 1180))],
                  source=SRC5472 + " · « When and Where To File »")]),
 dict(id="k_phrase", kind="CARD", tpl="lines", src=(1210.9, 1228.5), kicker="La phrase la plus dangereuse",
      lines=[("« Pas de chiffre d'affaires,", T("phrase", 1211), "small"), ("rien à déclarer »", T("declarer", 1215), "small strike", T("mauvais", 1219)),
             ("Le mauvais instrument", T("mauvais", 1219), "accent")]),
 dict(id="f1120", kind="SPLIT", tpl="steps", src=(1237.9, 1262.5), title="Concrètement", numbered=True,
      items=[("Le formulaire 5472", T("formulaire", 1240)), ("Rattaché à un 1120 « pro forma »", T("rattache", 1244)), ("À déposer chaque année", T("chaque", 1260))]),

 # ---------------------------------------------------------------- 4. croire avoir déclaré
 dict(id="ch4", kind="FULL", tpl="chapter", src=(1267.6, 1271.4), n=4, title="Croire avoir déclaré"),
 dict(id="k_jamaisrecu", kind="CARD", tpl="lines", src=(1271.4, 1289.9), kicker="Des dépôts envoyés…",
      lines=[("… que l'IRS considère", T("considere", 1280), "small"), ("comme jamais reçus", T("jamais", 1281), "accent")]),
 dict(id="route", kind="SPLIT", tpl="steps", src=(1307.7, 1313.8), title="L'adresse", numbered=False,
      items=[("Pas le centre de traitement habituel des sociétés", T("centre", 1310))]),
 dict(id="ogden", kind="SPLIT", tpl="mapfly", src=(1313.8, 1323.7), kicker="L'adresse", title="Ogden, Utah",
      cam=[(None, -96.0, 39.0, 900), (T("destination", 1314), *OGDEN, 1700)], hl=["840"],
      pins=[("Ogden (Utah)", *OGDEN, T("dediee", 1315), True)],
      cards=[dict(h="Une destination spécifique", v="Envoyée ailleurs, elle se perd", t=T("ailleurs", 1320))]),
 dict(id="k_complet", kind="CARD", tpl="phonelist", src=(1324.9, 1341.5), title="Avant d'envoyer", app="Rappels", kicker="La complétude",
      items=[("Votre numéro fiscal étranger (FTIN)", T("manque", 1326), "warn"), ("Aucune case vide sans explication", T("case", 1334), "warn"),
             ("Sinon : « substantiellement incomplet »", T("substantiellement", 1338), "warn")]),
 dict(id="broll_incomplet", kind="FULL", tpl="macbook", src=(1341.6, 1352.2),
      pages=[dict(**PEN, url="irs.gov/instructions/i5472", t=1341.6, tab=I5472, marks=[((1070, 535, 2260, 582), T("substantiellement", 1341.6))],
                  source=SRC5472 + " · « substantially incomplete » = défaut de dépôt")]),
 dict(id="k_fausse", kind="CARD", tpl="lines", src=(1354.1, 1378.7), kicker="Vous voyez le problème ?",
      lines=[("Des heures de travail…", T("heures", 1356), "small"), ("… et l'amende pleine", T("pleine", 1360), "small"), ("Une fausse sécurité", T("fausse", 1364), "accent")]),
 dict(id="k_marc2", kind="CARD", tpl="phonelist", src=(1397.2, 1426.2), title="Le formulaire de Marc", app="Dossier", kicker="La « preuve de sérieux »",
      items=[("Téléchargé", T("telecharge", 1405), "ok"), ("Rempli soigneusement", T("rempli", 1406), "ok"), ("Envoyé", T("envoye", 1414), "ok"),
             ("« J'ai fait ma déclaration »", T("declaration", 1419), "info")]),
 dict(id="k_jamais", kind="CARD", tpl="lines", src=(1426.2, 1450.1), kicker="Sauf que…",
      lines=[("L'enveloppe n'est pas partie au bon endroit", T("enveloppe", 1430), "small"), ("Une LLC qu'il croyait déclarée", T("croyait", 1442), "small"),
             ("Jamais déclarée pour l'IRS", T("jamais", 1445), "accent")]),

 # ---------------------------------------------------------------- 5. redresser la situation
 dict(id="ch5", kind="FULL", tpl="chapter", src=(1460.1, 1464.2), n=5, title="Redresser la situation"),
 dict(id="k_cause", kind="CARD", tpl="lines", src=(1464.2, 1484.2), kicker="Un retard d'un, deux ou trois ans ?",
      lines=[("Il porte un nom", T("porte", 1475.5), "small"), ("La cause raisonnable", T("cause", 1477.3), "accent")]),
 dict(id="principe", kind="SPLIT", tpl="steps", src=(1484.2, 1530.6), title="Le principe", numbered=False,
      items=[("L'erreur commise de bonne foi, pas la mauvaise foi", T("bonne", 1490)),
             ("Dans les bons cas : demander que les pénalités soient levées", T("levees", 1514)),
             ("Jamais automatique : l'IRS reste seul décisionnaire", T("automatique", 1519))],
      note="Réf. : Treas. Reg. §1.6038A-4(b) · Internal Revenue Manual 20.1.9"),
 dict(id="solution", kind="SPLIT", tpl="steps", src=(1530.6, 1569.4), title="La solution", numbered=True,
      items=[("Reconstruire toute l'histoire de conformité de l'entité", T("reconstruire", 1537)),
             ("L'adosser à un dossier de cause raisonnable solide", T("redressement", 1545)),
             ("Signature, adresse, complétude : irréprochables", T("signature", 1556))],
      foot=("Sinon, le redressement reproduit l'erreur", T("reproduit", 1564))),

 # ---------------------------------------------------------------- 6. vos questions
 dict(id="ch6", kind="FULL", tpl="chapter", src=(2158.6, 2162.9), n=6, title="Vos trois questions"),
 dict(id="q1", kind="CARD", tpl="lines", src=(2170.5, 2182.9), kicker="Question 1",
      lines=[("« J'ai vu beaucoup moins cher »", T("prestataires", 2172), "small"), ("Sachez ce que vous achetez", T("sachez", 2180), "accent")]),
 dict(id="broll_ghost", kind="FULL", tpl="macbook", src=(2182.9, 2210.6),
      pages=[dict(img="irs_ghost.png", crop=(280, 160, 2620, 1400), url="irs.gov/newsroom", t=2182.9,
                  tab="Be informed, not fooled by ghost preparers | Internal Revenue Service",
                  marks=[((885, 756, 1230, 804), T("beaucoup", 2182.9)), ((885, 880, 2560, 970), T("refusent", 2190))],
                  source="Source : irs.gov · IRS Tax Tip 2026-27 « Ghost preparers »"),
             dict(img="irs_ptin.png", crop=(280, 180, 2620, 1050), url="irs.gov/tax-professionals/ptin-requirements-for-tax-return-preparers",
                  t=T("yeux", 2197), tab="PTIN requirements for tax return preparers | Internal Revenue Service",
                  marks=[((300, 280, 1820, 370), T("yeux", 2197, 0.5)), ((880, 620, 2000, 740), T("rejete", 2203))],
                  source="Source : irs.gov · PTIN requirements for tax return preparers")]),
 dict(id="k_seul", kind="CARD", tpl="phonelist", src=(2210.6, 2234.0), title="Le résultat", app="Dossier", kicker="Le prix bas de départ",
      items=[("Seul face aux 25 000 $", T("seul", 2210.6), "warn"), ("Aucune économie réelle", T("economiser", 2218), "warn"),
             ("Une liasse signée par un CPA : un nom derrière", T("signe", 2225), "ok")]),
 dict(id="q2", kind="CARD", tpl="lines", src=(2237.1, 2259.3), kicker="Question 2 · la plus dangereuse",
      lines=[("« Pas de CRS aux États-Unis…", T("signe", 2242), "small"), ("… mon pays ne saura rien »", T("pays", 2244), "small strike", T("croyance", 2251)),
             ("Une croyance qui coûte cher", T("croyance", 2251), "accent")]),
 dict(id="crs", kind="SPLIT", tpl="compare", src=(2259.3, 2285.0), title="L'absence de CRS",
      left=dict(h="L'illusion", tone="ok", at=T("invisible", 2260), rows=[("Être invisible", T("invisible", 2260))]),
      right=dict(h="La réalité", tone="gold", at=T("controles", 2270), rows=[("Les contrôles croisés de votre propre administration", T("controles", 2270))])),
 dict(id="broll_3916b", kind="FULL", tpl="macbook", src=(2285.0, 2303.7),
      pages=[dict(**SP, url="service-public.gouv.fr", t=2285.0, tab="Compte bancaire à l'étranger | Service Public",
                  marks=[((640, 530, 2200, 670), T("activite", 2288)), ((640, 980, 2230, 1170), T("majeuration", 2294))], source=SRC3916)]),
 dict(id="k_fronts", kind="CARD", tpl="lines", src=(2303.7, 2310.0), kicker="La vraie sécurité",
      lines=[("Fermer les deux fronts", T("fronts", 2305), "accent")]),
 dict(id="q3", kind="CARD", tpl="lines", src=(2316.4, 2328.2), kicker="Question 3",
      lines=[("« Est-ce seulement légal ? »", T("legal", 2318), "small"), ("Oui, totalement", T("totalement", 2321), "accent")]),
 dict(id="convention", kind="SPLIT", tpl="steps", src=(2328.2, 2353.9), title="Convention fiscale France–États-Unis", numbered=False,
      items=[("Ni bureaux ni salariés aux États-Unis : bénéfices en principe non imposables là-bas", T("bureaux", 2329)),
             ("Mais ce n'est pas une dispense de déclaration", T("dispense", 2337)),
             ("La seule condition : déclarer correctement des deux côtés", T("declarer", 2347))],
      note="En principe, sans établissement stable aux États-Unis (convention France–États-Unis, art. 5 et 7)"),

 # ---------------------------------------------------------------- fin
 dict(id="k_reconnu", kind="CARD", tpl="lines", src=(2354.3, 2370.7), kicker="Si vous vous êtes reconnu dans l'histoire de Marc",
      lines=[("Ne refermez pas cette vidéo", T("refermez", 2366), "small"), ("« Je verrai ça plus tard »", T("verrai", 2369), "small strike", T("plus", 2370))]),
 dict(id="k_signal", kind="CARD", tpl="lines", src=(2392.9, 2401.0), kicker="La seule mauvaise décision",
      lines=[("Attendre un signal", T("attendre", 2396), "small"), ("que l'IRS ne vous enverra jamais", T("jamais", 2399), "small accent")]),
 dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Commentez « DIAGNOSTIC »", tag="Votre diagnostic de conformité · gratuit"),
]

def load_edl():
    return [tuple(x) for x in json.load(open(os.path.join(HERE, 'build', 'edl.json')))]
