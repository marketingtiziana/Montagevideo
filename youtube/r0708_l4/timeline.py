"""Timeline de montage — L1 « Les 6 comportements des 1 % » (rush 08/07, T001).

Temps « source » en secondes = temps mezz (son 260708-T001 − 2430 s ; caméras 1 et 2 calées dessus).
Structure : [cold open] -> [carton titre] -> [corps : edl.py] -> [écran de fin]
Règles à l'écran : aucune statistique non sourcée ; les exemples chiffrés sont présentés comme des cas clients ou des illustrations.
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
COLD_OPEN = (676.78, 682.32)   # « Si la réponse est toujours : payer les factures, tu as un job déguisé en business. »
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Comportement"
CHAP_TOTAL = 6
HUD_LABELS = {1: "Acheter du temps", 2: "Jouer avec les règles", 3: "Décider vite", 4: "Choisir son entourage",
              5: "Payer des raccourcis", 6: "Penser en actifs"}

CLOSE = [(57.7, 61.2), (226.0, 229.4), (676.7, 682.4), (707.4, 719.1)]
PUNCH = [59.5, 128.5, 168.0, 227.5, 252.0, 323.0, 348.0, 450.0, 521.0, 575.0, 613.0, 681.0, 717.0]

G = [
 dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="Argent · comportements", title="Les 6 comportements des 1 %"),

 # ---------------------------------------------------------------- accroche
 dict(id="lt_name", kind="LT", tpl="lowerthird", src=(35.7, 42.0), name="Tiziana", role="Fondatrice du cabinet Fynovates"),
 dict(id="k_diff", kind="CARD", tpl="phonelist", src=(46.0, 55.1), title="La différence entre eux et toi", app="Notes", kicker="Ce n'est pas…",
      items=[("Le QI", T("qi", 49), "warn"), ("La chance", T("chance", 51), "warn"), ("Le réseau familial", T("reseau", 53), "warn")]),
 dict(id="k_liste", kind="CARD", tpl="lines", src=(57.7, 61.2), kicker="C'est…",
      lines=[("Une liste de comportements", T("liste", 57.7), "small"), ("précis", T("precis", 59.5), "accent")]),
 dict(id="k_six", kind="CARD", tpl="lines", src=(81.8, 94.4), kicker="Ce que j'observe chez mes clients",
      lines=[("6 comportements", T("6", 83), "accent"), ("Pas de la motivation", T("motivation", 90), "small strike", T("mecaniques", 92)),
             ("Des mécaniques", T("mecaniques", 92), "small")]),

 # ---------------------------------------------------------------- 1
 dict(id="ch1", kind="FULL", tpl="chapter", src=(96.5, 99.6), n=1, title="Acheter du temps, pas des objets"),
 dict(id="k_heures", kind="CARD", tpl="lines", src=(102.9, 107.9), kicker="Les 1 %",
      lines=[("Ne calculent pas en euros", T("euros", 103), "small strike", T("heures", 106)), ("mais en heures", T("heures", 106), "accent")]),
 dict(id="calc", kind="SPLIT", tpl="steps", src=(109.1, 131.9), title="Exemple concret · un client", numbered=False,
      items=[("Il facture 300 € de l'heure", T("facture", 110)), ("Sa compta lui prendrait 10 h par mois", T("compta", 113.9)),
             ("Un comptable lui coûte 400 €", T("coute", 118)), ("3 000 € de son temps, rachetés pour 400 €", T("3", 122.7))],
      foot=("× 7 sur son argent", T("fois", 128))),
 dict(id="k_inverse", kind="CARD", tpl="lines", src=(133.4, 147.2), kicker="La classe moyenne fait l'inverse",
      lines=[("10 heures dépensées", T("depense", 135.7), "small"), ("pour économiser 400 €", T("economiser", 137), "accent")]),
 dict(id="k_action1", kind="CARD", tpl="phonelist", src=(152.8, 170.7), title="Dès aujourd'hui", app="Notes", kicker="Ton taux horaire réel",
      items=[("Chiffre d'affaires ÷ heures travaillées", T("chiffre", 155), "info"), ("Moins cher que ce taux ?", T("moins", 160), "info"),
             ("Délègue-le", T("del", 162), "ok")]),

 # ---------------------------------------------------------------- 2
 dict(id="ch2", kind="FULL", tpl="chapter", src=(174.4, 179.2), n=2, title="Jouer avec les règles, pas contre elles"),
 dict(id="k_regles", kind="CARD", tpl="lines", src=(179.8, 184.2), kicker="Les 1 %",
      lines=[("Lisent les règles du jeu", T("lisent", 180), "small"), ("avant de jouer", T("avant", 182), "accent")]),
 dict(id="decouvre", kind="SPLIT", tpl="compare", src=(187.8, 199.3), title="La fiscalité : quand la découvre-t-on ?",
      left=dict(h="Le salarié moyen", tone="ok", at=T("salarie", 188), rows=[("En recevant son avis d'imposition", T("recevant", 190))]),
      right=dict(h="Les 1 %", tone="gold", at=T("connait", 194), rows=[("Avant de gagner leur premier euro", T("gagner", 196))])),
 dict(id="k_monopoly", kind="CARD", tpl="lines", src=(215.4, 229.4), kicker="Imagine une partie de Monopoly",
      lines=[("Les mêmes règles pour tous", T("memes", 217), "small"), ("Une seule personne les a lues", T("personne", 220), "small"),
             ("Ce n'est pas de la triche : c'est de la lecture", T("triche", 226), "accent")]),
 dict(id="k_structurer", kind="CARD", tpl="lines", src=(233.5, 252.8), kicker="Concrètement",
      lines=[("Structurer intelligemment", T("structurer", 240), "small"), ("légalement", T("legalement", 244), "small accent"),
             ("Il ne savait pas que c'était possible", T("savait", 250), "small")]),
 dict(id="k_action2", kind="CARD", tpl="phonelist", src=(257.0, 269.7), title="Cette semaine", app="Calendrier", kicker="Dès aujourd'hui",
      items=[("Bloque 2 heures", T("bloque", 257), "info"), ("Comprends comment tu es imposé", T("comprendre", 261), "info"),
             ("Ton cas précis", T("cas", 268.5), "ok")]),

 # ---------------------------------------------------------------- 3
 dict(id="ch3", kind="FULL", tpl="chapter", src=(280.4, 285.2), n=3, title="Décider vite, corriger vite"),
 dict(id="k_risques", kind="CARD", tpl="lines", src=(285.5, 296.1), kicker="On croit qu'ils prennent moins de risques",
      lines=[("Faux", T("faux", 288), "small strike", T("faux", 288, 0.4)), ("Ils décident plus vite", T("decisions", 290.5), "accent"), ("et corrigent plus vite", T("corrigent", 293.5), "small")]),
 dict(id="bezos", kind="SPLIT", tpl="steps", src=(299.9, 316.6), title="Les décisions réversibles", numbered=False,
      items=[("Un concept popularisé par Jeff Bezos", T("bezos", 299.9)), ("Changer de banque, tester une offre, lancer un produit", T("banque", 310)),
             ("Les 1 % les prennent en 24 heures", T("24", 314))],
      note="Source : lettre aux actionnaires d'Amazon, 2015 (décisions « à double sens »)"),
 dict(id="k_6mois", kind="CARD", tpl="lines", src=(316.7, 324.5), kicker="La classe moyenne",
      lines=[("6 mois de réflexion", T("six", 320.8), "small"), ("= 6 mois de résultats perdus", T("resultats", 323), "accent")]),
 dict(id="k_consult", kind="CARD", tpl="phonelist", src=(329.1, 349.0), title="Vu en consultation", app="Dossier", kicker="Un cas réel",
      items=[("Il hésite 8 mois à créer sa structure à l'étranger", T("hesite", 333), "info"),
             ("Plus d'impôts perdus que le coût de la structure sur 3 ans", T("impots", 339), "warn"),
             ("L'indécision a coûté plus cher qu'une erreur", T("indecision", 344.7), "warn")]),
 dict(id="k_action3", kind="CARD", tpl="lines", src=(352.4, 364.3), kicker="Pour chaque décision",
      lines=[("Est-ce réversible ?", T("reversible", 355), "small"), ("Oui : décide en 24 h", T("oui", 359), "accent"),
             ("Non : une semaine, pas un an", T("sinon", 361), "small")]),
 dict(id="k_abo", kind="CARD", tpl="lines", src=(370.7, 393.7), kicker="Une vidéo par semaine",
      lines=[("Abonne-toi", T("abonner", 372), "accent"), ("L'argent, la fiscalité, la liberté", T("argent", 377), "small"),
             ("Ce que personne ne t'enseigne à l'école", T("personne", 381), "small")]),

 # ---------------------------------------------------------------- 4
 dict(id="ch4", kind="FULL", tpl="chapter", src=(401.0, 404.7), n=4, title="S'entourer par intérêt, pas par habitude"),
 dict(id="k_moyenne", kind="CARD", tpl="lines", src=(405.0, 415.3), kicker="Une phrase célèbre (attribuée à Jim Rohn)",
      lines=[("« Tu es la moyenne des 5 personnes que tu fréquentes »", T("moyenne", 406), "small"), ("Personne ne l'applique", T("personne", 411), "small"),
             ("Les 1 %, si", T("1", 412), "accent")]),
 dict(id="plafond", kind="SPLIT", tpl="compare", src=(437.8, 450.8), title="Ton cerveau calibre ton plafond",
      left=dict(h="Si ton entourage pense…", tone="ok", at=T("tout", 438), rows=[("« 3 000 € par mois, c'est bien payé »", T("3", 439))]),
      right=dict(h="Si ton entourage pense…", tone="gold", at=T("si", 444.3), rows=[("« 30 000 € par mois, c'est un mois moyen »", T("30", 445))]),
      foot=[("Ton plafond explose", T("explose", 449))]),
 dict(id="k_commu", kind="CARD", tpl="lines", src=(454.8, 467.1), kicker="Les communautés d'entrepreneurs",
      lines=[("Pas pour la carte de visite", T("carte", 463), "small strike", T("recalibrer", 465)), ("Pour recalibrer ta normalité", T("recalibrer", 465), "accent")]),
 dict(id="k_action4", kind="CARD", tpl="phonelist", src=(469.4, 487.1), title="Tes 10 dernières conversations", app="Messages", kicker="Dès aujourd'hui",
      items=[("Problèmes, plaintes, séries ?", T("problemes", 475), "warn"), ("Projets, chiffres, opportunités ?", T("projets", 480), "ok"),
             ("Le ratio te dit où tu seras dans 5 ans", T("ratio", 484), "info")]),

 # ---------------------------------------------------------------- 5
 dict(id="ch5", kind="FULL", tpl="chapter", src=(491.7, 499.8), n=5, title="Payer pour des raccourcis"),
 dict(id="achat", kind="SPLIT", tpl="compare", src=(502.1, 521.9), title="Ce que les riches achètent vraiment",
      left=dict(h="L'information", tone="ok", at=T("information", 502.2), rows=[("Gratuite : tout est sur YouTube, sur Google", T("gratuite", 503))]),
      right=dict(h="La compression du temps", tone="gold", at=T("compression", 519), rows=[("Conseil, coaching, expertise", T("conseils", 510))])),
 dict(id="k_foret", kind="CARD", tpl="lines", src=(527.1, 546.6), kicker="Traverser une forêt inconnue",
      lines=[("Seul, avec une carte gratuite : 3 semaines", T("seul", 529), "small"), ("Avec un guide : 3 jours", T("guide", 535.5), "small"),
             ("197 erreurs que tu ne feras pas", T("197", 543), "accent")]),
 dict(id="k_client", kind="CARD", tpl="phonechat", src=(551.0, 576.0), avatar="C", title="Un client", sub="Témoignage en consultation",
      msgs=[("Client", "l", "J'ai passé 2 ans à essayer de structurer seul mon business à l'international", T("passe", 553)),
            ("Client", "l", "3 erreurs : 40 000 €", T("erreurs", 560)), ("Client", "l", "La consultation qui m'aurait évité ça : 500 €", T("consultation", 563.5)),
            ("", "sys", "Le vrai prix de la gratuité", T("vrai", 574))]),
 dict(id="k_action5", kind="CARD", tpl="lines", src=(576.2, 592.2), kicker="Dès aujourd'hui",
      lines=[("Où stagnes-tu depuis 6 mois ?", T("identifie", 577), "small"), ("Au lieu d'une 50e vidéo…", T("lieu", 582), "small"),
             ("paie quelqu'un qui a déjà le résultat", T("paye", 586), "accent")]),

 # ---------------------------------------------------------------- 6
 dict(id="ch6", kind="FULL", tpl="chapter", src=(595.94, 599.9), n=6, title="Penser en actifs, pas en revenus"),
 dict(id="actif", kind="SPLIT", tpl="compare", src=(606.8, 631.0), title="Revenu ou actif ?",
      left=dict(h="Un revenu", tone="ok", at=T("revenu", 608.4), rows=[("S'arrête quand tu t'arrêtes", T("arrete", 609.3)),
                                                                   ("Le chirurgien qui arrête d'opérer gagne zéro", T("chirurgien", 618))]),
      right=dict(h="Un actif", tone="gold", at=T("actif", 611.5), rows=[("Travaille pendant que tu dors", T("travaille", 612)),
                                                                   ("Le business tourne sans toi", T("tourne", 625))])),
 dict(id="k_pieces", kind="CARD", tpl="phonelist", src=(638.2, 659.2), title="Tes pièces sur l'échiquier mondial", app="Patrimoine", kicker="Un actif se structure",
      items=[("Ton entreprise", T("entreprise", 648.5), "ok"), ("Ta marque", T("marque", 649.8), "ok"), ("Ton audience", T("audience", 650.5), "ok"),
             ("Ta propriété intellectuelle", T("propriete", 651.5), "ok")]),
 dict(id="k_question", kind="CARD", tpl="lines", src=(663.0, 682.4), kicker="Chaque mois, pose-toi la question",
      lines=[("Payé tes factures ?", T("factures", 668), "small"), ("Ou construit quelque chose ?", T("construit", 671), "accent"),
             ("Sinon : un job déguisé en business", T("job", 680), "small")]),

 # ---------------------------------------------------------------- fin
 dict(id="bilan", kind="SPLIT", tpl="steps", src=(688.1, 703.5), title="Les 6 comportements", numbered=True,
      items=[("Acheter du temps", T("achetent", 689)), ("Lire les règles du jeu", T("lisent", 690)), ("Décider en 24 heures", T("decident", 692)),
             ("Recalibrer son entourage", T("recalibrent", 694)), ("Payer des raccourcis", T("payent", 696)), ("Construire des actifs", T("construisent", 697))]),
 dict(id="k_riche", kind="CARD", tpl="lines", src=(707.4, 719.1), kicker="Aucun ne demande d'être riche pour commencer",
      lines=[("C'est l'inverse", T("inverse", 712), "small"), ("C'est en les appliquant qu'on le devient", T("appliquent", 716), "accent")]),
 dict(id="k_suite", kind="CARD", tpl="lines", src=(728.1, 739.8), kicker="La suite, chaque semaine",
      lines=[("Où ils s'installent", T("installent", 732.5), "small"), ("Combien d'impôts ils paient vraiment", T("combien", 733.4), "small"),
             ("Abonne-toi", T("abonne", 735), "accent")]),
 dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Abonne-toi", tag="Chaque semaine : argent, fiscalité, liberté"),
]

def load_edl():
    return [tuple(x) for x in json.load(open(os.path.join(HERE, 'build', 'edl.json')))]
