"""Timeline de montage — vidéo 7 « LLC sans vente : vous devez peut-être déjà 25 000 $ à l'IRS ».

Temps « source » en secondes de la vidéo 330_0424 (son : 260612-T005.WAV, décalé de +1,723 s).
Structure : [cold open] -> [carton titre] -> [corps : segments de edl.py] -> [écran de fin]
Règles juridiques à l'écran : voir livrables/VERIFICATIONS.md (aucune statistique non sourcée à l'écran,
« par mois » corrigé en « par période de 30 jours », référence exacte §1.6038A-1).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

FPS = 25
COLD_OPEN = (300.70, 305.75)   # « C'est le moment précis où l'horloge des 25 000 a démarré. »
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Partie"
CHAP_TOTAL = 3
HUD_LABELS = {1: "Le statut réel", 2: "La transaction déclarable", 3: "Les deux pièges"}

CLOSE = [(36.0, 37.9), (456.7, 462.0)]
PUNCH = [57.1, 79.0, 101.6, 210.3, 273.1, 316.2, 382.0, 461.2, 476.2]

I5472 = "Instructions for Form 5472 (12/2024) | Internal Revenue Service"
SRC5472 = "Source : irs.gov · Instructions for Form 5472 (rév. 12/2024)"
G = [
 dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="LLC américaine · non-résident", title="LLC sans vente : le piège du formulaire 5472"),

 dict(id="k_hook", kind="CARD", tpl="lines", src=(50.3, 59.4), kicker="Aucune vente cette année ?",
      lines=[("Vous devez peut-être déjà", 54.5, "small"), ("25 000 $ à l'IRS", 57.1, "accent")]),
 dict(id="k_now", kind="CARD", tpl="lines", src=(59.4, 66.9), kicker="Pas l'an prochain", lines=[("Aujourd'hui", 60.6, "accent")]),
 dict(id="k_silence", kind="CARD", tpl="phonelist", src=(67.0, 80.5), title="Boîte de réception", app="Courrier", kicker="Personne ne vous prévient",
      items=[("Aucune lettre amiable", 70.7, "warn"), ("Aucun rappel", 72.4, "warn"), ("L'amende tombe en silence", 77.0, "warn")]),
 dict(id="comments", kind="FULL", tpl="comments", src=(83.7, 103.0), kicker="Ce qu'on vous dit · illustration",
      quote="« Pas de revenus, rien à déclarer. »",
      post="J'ai une LLC américaine mais aucun chiffre d'affaires. Je dois déclarer quelque chose ?",
      comments=[("Comptable en France", "Une société américaine ? Je ne m'en occupe pas.", 84.4), ("Plateforme de création", "Votre LLC est prête en 5 minutes !", 87.4),
                ("Forum", "Tant qu'il n'y a pas de revenus, tout va bien.", 94.2)],
      count="Une idée reçue", t_count=97.0, warn="Elle se trompe lourdement.", t_warn=100.3),
 dict(id="mesure", kind="SPLIT", tpl="compare", src=(105.8, 121.0), title="Deux mesures différentes",
      left=dict(h="Ce que vous mesurez", tone="ok", at=108.3, rows=[("Votre chiffre d'affaires", 110.4)]),
      right=dict(h="Ce que l'IRS mesure", tone="gold", at=112.4, rows=[("Les transactions déclarables", 114.7)]),
      foot=[("Ce ne sont pas du tout les mêmes", 117.7)]),
 dict(id="lt_name", kind="LT", tpl="lowerthird", src=(122.8, 129.0), name="Tiziana", role="Fondatrice du cabinet Fynovates"),
 dict(id="roadmap", kind="SPLIT", tpl="roadmap", src=(131.6, 160.9), title="Au programme", sub="En cinq minutes, sans panique",
      steps=["Un mécanisme administratif méconnu", "Les deux erreurs qui coûtent cher", "Quand une formalité devient une sanction"],
      at=[133.7, 145.2, 148.8], hot=1, hot_label="Là où se jouent les 25 000 $"),

 dict(id="ch1", kind="FULL", tpl="chapter", src=(160.9, 163.9), n=1, title="Le statut réel de votre LLC"),
 dict(id="k_smllc", kind="CARD", tpl="safaricard", src=(163.9, 172.6), img="irs_smllc.png", crop=(280, 380, 2620, 1500), w=760, top=140,
      url="irs.gov · Single member limited liability companies", source="irs.gov · Single member limited liability companies",
      marks=[((300, 490, 1790, 580), 164.4), ((880, 950, 2000, 1060), 168.6)]),
 dict(id="foreignde", kind="SPLIT", tpl="steps", src=(172.6, 195.7), title="Aux yeux de l'IRS", numbered=False,
      items=[("« Foreign-owned U.S. DE » : une entité transparente détenue par un étranger", 174.0),
             ("Règlement du Trésor américain, §1.6038A-1(c)", 181.3),
             ("Traitée comme une corporation pour ses obligations déclaratives", 187.9)],
      verify="§1.6038A-1(c)(1) : la SMLLC détenue par un étranger est traitée comme une société « domestic » pour la 5472"),
 dict(id="broll_5472", kind="FULL", tpl="macbook", src=(195.7, 211.4),
      pages=[dict(img="irs_5472_file.png", crop=(1040, 0, 2620, 900), url="irs.gov/instructions/i5472", t=195.7, tab=I5472,
                  marks=[((1070, 392, 1432, 432), 197.1), ((1070, 432, 2560, 520), 205.4)],
                  source=SRC5472 + " · « When and Where To File »")]),

 dict(id="ch2", kind="FULL", tpl="chapter", src=(213.3, 217.7), n=2, title="Ce qui déclenche vraiment l'obligation"),
 dict(id="k_oblig", kind="CARD", tpl="lines", src=(218.7, 231.2), kicker="L'obligation ne dépend pas de votre activité",
      lines=[("Elle naît d'une transaction déclarable", 223.4, "small accent"), ("entre la LLC et vous", 226.5, "small")]),
 dict(id="k_apport", kind="CARD", tpl="phonebank", src=(234.2, 257.5), title="Compte personnel", app="Banque",
      card_k="Payé depuis votre compte perso", card_v="Des frais de votre LLC",
      rows=[("Frais de création", "Payés pour la LLC", "− frais", 242.6, "warn"), ("Registered Agent", "Renouvellement annuel", "− frais", 244.8, "warn")],
      note="Aux yeux de l'IRS : un apport du propriétaire, donc une transaction déclarable.",
      verify="i5472 Part V / §1.6038A-2(b)(3) : sommes liées à la création et apports du propriétaire"),
 dict(id="k_jour1", kind="CARD", tpl="lines", src=(259.4, 275.0), kicker="Même une LLC totalement inactive",
      lines=[("Une transaction déclarable", 264.6, "small"), ("dès le jour 1", 272.7, "accent")]),
 dict(id="naissance", kind="SPLIT", tpl="steps", src=(277.3, 292.1), title="L'effet « acte de naissance »", numbered=False,
      items=[("Votre LLC naît déclarante", 280.9), ("Un dossier fiscal déjà ouvert…", 287.3), ("… avant d'avoir gagné un seul centime", 289.4)]),
 dict(id="k_horloge", kind="CARD", tpl="lines", src=(292.8, 306.0), kicker="« Je ne fais pas encore de chiffre »",
      lines=[("L'horloge des 25 000 $", 302.7, "accent"), ("a déjà démarré", 304.2, "small")]),
 dict(id="k_croyance", kind="CARD", tpl="phonelist", src=(309.8, 316.9), title="Idée reçue", app="Notes",
      items=[("Pas de revenu…", 311.6, "info"), ("… donc rien à déclarer", 312.2, "info"), ("Faux", 314.9, "warn")]),
 dict(id="broll_pen", kind="FULL", tpl="macbook", src=(316.9, 325.0),
      pages=[dict(img="irs_5472_pen.png", crop=(1040, 260, 2620, 900), url="irs.gov/instructions/i5472", t=316.9, tab=I5472,
                  marks=[((1070, 392, 2580, 448), 318.0), ((1070, 720, 2600, 850), 321.0)],
                  source=SRC5472 + " · 25 000 $, puis 25 000 $ par période de 30 jours après 90 jours")]),
 dict(id="k_plateforme", kind="CARD", tpl="phonelist", src=(325.2, 336.3), title="Ma commande", app="Plateforme",
      items=[("5472 + 1120 « remplis »", 333.0, "ok"), ("Prix cassé", 335.3, "info")]),

 dict(id="ch3", kind="FULL", tpl="chapter", src=(339.0, 346.8), n=3, title="Deux pièges qui invalident votre dépôt"),
 dict(id="broll_ghost", kind="FULL", tpl="macbook", src=(351.2, 373.0),
      pages=[dict(img="irs_ghost.png", crop=(280, 160, 2620, 1400), url="irs.gov/newsroom", t=351.2,
                  tab="Be informed, not fooled by ghost preparers | Internal Revenue Service",
                  marks=[((885, 756, 1230, 804), 352.7), ((885, 880, 2560, 970), 360.3)],
                  source="Source : irs.gov · IRS Tax Tip 2026-27 « Ghost preparers »"),
             dict(img="irs_ptin.png", crop=(280, 180, 2620, 1050), url="irs.gov/tax-professionals/ptin-requirements-for-tax-return-preparers", t=366.1,
                  tab="PTIN requirements for tax return preparers | Internal Revenue Service",
                  marks=[((300, 280, 1820, 370), 366.6), ((880, 620, 2000, 740), 369.4)],
                  source="Source : irs.gov · PTIN requirements for tax return preparers")]),
 dict(id="k_seul", kind="CARD", tpl="phonelist", src=(373.1, 383.0), title="Le résultat", app="Dossier", kicker="Aux yeux de l'IRS",
      items=[("Aucun préparateur responsable", 375.5, "warn"), ("Dossier rejeté ou égaré", 378.0, "warn"), ("Vous êtes seul face à l'amende", 380.3, "warn")]),
 dict(id="route", kind="SPLIT", tpl="steps", src=(401.9, 410.8), title="Piège 2 : l'acheminement", numbered=False,
      items=[("Pas le centre de traitement standard des sociétés", 407.1)]),
 dict(id="ogden", kind="SPLIT", tpl="mapfly", src=(410.8, 418.3), kicker="Piège 2 · l'acheminement", title="Ogden, Utah",
      cam=[(None, -96.0, 39.0, 900), (411.6, -111.97, 41.22, 1700)], hl=["840"],
      pins=[("Ogden (Utah)", -111.97, 41.22, 414.5, True)],
      cards=[dict(h="Une adresse dédiée", v="Pour les foreign-owned U.S. DE", t=412.4)]),
 dict(id="k_adresse", kind="CARD", tpl="tabcard", src=(418.3, 431.6), kicker="Adresse dédiée · i5472", title="Internal Revenue Service",
      rows=[("Rue", "1973 Rulon White Blvd.", 419.4), ("Service", "M/S 6112 · Attn: PIN Unit", 422.8), ("Ville", "Ogden, UT 84201", 427.6),
            ("Fax", "855-887-7737", 429.0)],
      verify="adresse et fax recopiés des instructions i5472 (rév. 12/2024) · pas de dépôt électronique"),
 dict(id="k_check", kind="CARD", tpl="phonelist", src=(431.7, 446.8), title="Avant d'envoyer", app="Rappels", kicker="À vérifier",
      items=[("La bonne adresse (Ogden)", 432.6, "warn"), ("Le numéro fiscal étranger (FTIN)", 434.3, "warn"),
             ("Sinon : un dépôt « substantiellement incomplet »", 439.9, "warn")]),
 dict(id="broll_incomplet", kind="FULL", tpl="macbook", src=(446.8, 456.6),
      pages=[dict(img="irs_5472_pen.png", crop=(1040, 260, 2620, 900), url="irs.gov/instructions/i5472", t=446.8, tab=I5472,
                  marks=[((1070, 535, 2260, 582), 448.4)],
                  source=SRC5472 + " · « substantially incomplete » = défaut de dépôt")]),
 dict(id="k_faille", kind="CARD", tpl="lines", src=(456.7, 477.0), kicker="Une fausse sécurité",
      lines=[("Un effort de bonne foi…", 467.4, "small"), ("… transformé en faux dépôt", 469.8, "small accent")]),

 dict(id="recap", kind="FULL", tpl="recap", src=(480.6, 492.8), title="Ce que personne ne vous avait dit",
      steps=["Transaction déclarable dès le jour 1", "Préparateur : signature + PTIN", "Adresse dédiée + FTIN"], at=[482.0, 485.6, 487.6], hot=-1, hot_label=""),
 dict(id="k_question", kind="CARD", tpl="lines", src=(493.1, 507.5), kicker="La vraie question",
      lines=[("Votre structure est-elle déjà exposée ?", 495.0, "small accent"), ("Et comment la rendre carrée des deux côtés de l'Atlantique", 499.6, "small")]),
 dict(id="cta", kind="CARD", tpl="phonelist", src=(508.0, 546.0), title="La présentation complète", app="Fynovates", kicker="Étape par étape",
      items=[("Reconstruire l'empreinte de conformité de votre LLC", 516.1, "ok"), ("Déposer une liasse qui résiste au rejet", 524.5, "ok"),
             ("Signature, routage, FTIN, validation", 529.6, "info"), ("La synchroniser avec votre déclaration en France, Belgique, Suisse…", 536.4, "ok")],
      foot=("Lien en description", 541.5)),
 dict(id="k_test", kind="CARD", tpl="phonelist", src=(549.8, 571.6), title="Test de conformité", app="Gratuit", kicker="Commencez par le plus simple",
      items=[("Lien juste en dessous", 549.9, "info"), ("Votre 5472 a-t-il été déposé selon les normes ?", 559.8, "ok"),
             ("Ou l'horloge des 25 000 $ tourne-t-elle déjà ?", 565.6, "warn")]),

 dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Pas de vente ne veut pas dire rien à déclarer."),
]

def load_edl():
    return [tuple(x) for x in json.load(open(os.path.join(HERE, 'build', 'edl.json')))]
