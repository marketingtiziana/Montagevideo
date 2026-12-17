"""Manifeste des Shorts tirés de L1 « Les 6 comportements des 1 % » (rush 08/07, T001, même base de temps que r0708_l1).
Règles : rien d'inventé ; seuls les faits et sources de r0708_l1/timeline.py et livrables/VERIFICATIONS.md sont affichés ;
passages coupés du long (DROPS de r0708_l1/edl.py) jamais utilisés à l'écran. Instants d'apparition calés sur les mots prononcés (T).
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
 # ------------------------------------------------------------------ L1-01 : comportement 1
 dict(id="l1_01", topic="Les 1 % achètent du temps, pas des objets", src=(102.7, 170.9),
      cta=("Commente", "TEMPS", "pour savoir quoi déléguer en premier"), scenes=[
    dict(type="search_phone", t0=102.7, t1=109.0, kicker="Les 1 %", query="combien ça coûte ?",
         type_t=103.1, strike_t=T("heures", 105), results=[],
         lines=[("Ne calculent pas en euros", T("euros", 104), "warn"), ("Ils calculent en heures", T("heures", 105), "acc")]),
    dict(type="checklist_phone", t0=109.0, t1=120.05, kicker="Exemple concret · un client", title="Faire sa compta lui-même ?",
         app_title="Son mois", app_sub="Un client", items=[("Il facture 300 € de l'heure", T("facture", 110), "chart"),
                                                         ("Sa compta : 10 h par mois", T("compta", 113.9), "briefcase"),
                                                         ("Un comptable : 400 €", T("coute", 118), "people")]),
    dict(type="compare_cards", t0=120.05, t1=133.2, kicker="Les mêmes 400 €", title="Une dépense, ou du temps racheté ?",
         cards=[C("Pour toi", "400 € : une dépense", "cross", T("toi", 120), "warn"),
                C("Pour lui", "3 000 € de son temps, rachetés pour 400 €", "vault", T("lui", 122.7), "acc"),
                C("Le résultat", "× 7 sur son argent", "chart", T("fois", 128), "acc")]),
    dict(type="compare_cards", t0=133.2, t1=150.0, kicker="La classe moyenne fait l'inverse", title="10 heures pour économiser 400 €",
         cards=[C("Elle dépense", "10 heures de son temps", "warn", T("depense", 135.7), "warn"),
                C("Pour économiser", "400 €", "chart", T("economiser", 137)),
                C("Fière de monter son meuble", "Et de comparer les supermarchés", "house", T("meuble", 139))]),
    dict(type="checklist_phone", t0=150.0, t1=170.9, kicker="Dès aujourd'hui", title="Ton taux horaire réel",
         app_title="Notes", app_sub="Ton taux horaire", items=[("Chiffre d'affaires ÷ heures travaillées", T("chiffre", 155), "chart"),
                                                              ("Moins cher que ce taux ?", T("moins", 160), "search"),
                                                              ("Délègue-le", T("del", 162), "check")],
         cards=[K(600, "C'est mathématique", "Pas philosophique", T("mathematique", 167))]),
 ]),
 # ------------------------------------------------------------------ L1-02 : comportement 2
 dict(id="l1_02", topic="Lire les règles du jeu avant de jouer", src=(179.6, 269.8),
      cta=("Commente", "REGLES", "pour comprendre comment tu es imposé"), scenes=[
    dict(type="stamp_phone", t0=179.6, t1=187.6, kicker="Les 1 %", title="Lisent les règles du jeu",
         stamp="Avant de jouer", stamp_t=T("avant", 182), sub="Jouer avec les règles, pas contre elles", sub_t=T("jouer", 182.5)),
    dict(type="compare_cards", t0=187.6, t1=215.2, kicker="La fiscalité", title="Quand la découvre-t-on ?",
         cards=[C("Le salarié moyen", "En recevant son avis d'imposition", "warn", T("salarie", 188), "warn"),
                C("Les 1 %", "Avant de gagner leur premier euro", "shield", T("connait", 194), "acc"),
                C("Pourquoi ?", "Pas parce qu'ils aiment ça", "search", T("aime", 200))]),
    dict(type="compare_cards", t0=215.2, t1=229.6, kicker="Imagine une partie de Monopoly", title="Les mêmes règles pour tous",
         cards=[C("Tout le monde", "Reçoit les mêmes règles", "people", T("memes", 217)),
                C("Une seule personne", "Les a lues", "search", T("personne", 220), "acc"),
                C("Ce n'est pas de la triche", "C'est de la lecture", "shield", T("triche", 226), "acc")]),
    dict(type="compare_cards", t0=229.6, t1=246.3, kicker="Concrètement", title="Un entrepreneur en France",
         cards=[C("Il peut structurer intelligemment", "Et légalement", "shield", T("structurer", 240), "acc")]),
    dict(type="stamp_phone", t0=246.3, t1=253.0, kicker="La différence", title="Personne ne lui a interdit",
         stamp="Pas interdit", stamp_t=T("interdit", 247), sub="Il ne savait juste pas que c'était possible", sub_t=T("savait", 249.5)),
    dict(type="checklist_phone", t0=253.0, t1=269.8, kicker="Dès aujourd'hui", title="Cette semaine",
         app_title="Calendrier", app_sub="Cette semaine", items=[("Bloque 2 heures", T("bloque", 257), "lock"),
                                                                ("Comprends comment tu es imposé", T("comprendre", 261), "search"),
                                                                ("Ton cas précis", T("cas", 268.5), "check")]),
 ]),
 # ------------------------------------------------------------------ L1-03 : comportement 3
 dict(id="l1_03", topic="Décider vite, corriger vite", src=(285.4, 364.5),
      cta=("Commente", "DECISION", "pour y voir clair sur ta prochaine décision"), scenes=[
    dict(type="stamp_phone", t0=285.4, t1=299.7, kicker="On croit qu'ils prennent moins de risques", title="Les riches ?",
         stamp="Faux", stamp_t=T("faux", 288), sub="Ils décident plus vite, et corrigent plus vite", sub_t=T("corrigent", 293)),
    dict(type="compare_cards", t0=299.7, t1=316.6, kicker="Un concept popularisé par Jeff Bezos", title="Les décisions réversibles",
         cards=[C("Une décision réversible", "Tu peux revenir en arrière", "check", T("revenir", 308.8), "", "Lettre aux actionnaires d'Amazon, 2015"),
                C("Exemples", "Changer de banque, tester une offre, lancer un produit", "briefcase", T("banque", 310)),
                C("Les 1 %", "Les prennent en 24 heures", "rocket", T("24", 314), "acc")]),
    dict(type="stamp_phone", t0=316.6, t1=328.9, kicker="La classe moyenne", title="Y réfléchit pendant 6 mois",
         stamp="6 mois", stamp_t=T("six", 320.8), sub="= 6 mois de résultats perdus", sub_t=T("resultats", 322.4)),
    dict(type="checklist_phone", t0=328.9, t1=344.6, kicker="Vu en consultation", title="Un cas réel",
         app_title="Dossier", app_sub="Un client", items=[("Il hésite 8 mois", T("hesite", 333), "search"),
                                                        ("Sa structure à l'étranger", T("structure", 336), "briefcase")],
         cards=[K(560, "Plus d'impôts perdus", "Que le coût de la structure sur 3 ans", T("impots", 339), "warn")]),
    dict(type="stamp_phone", t0=344.6, t1=352.3, kicker="Son indécision", title="Lui a coûté plus cher",
         stamp="Indécision", stamp_t=T("indecision", 344.7), sub="Plus chère que n'importe quelle erreur", sub_t=T("cher", 346)),
    dict(type="checklist_phone", t0=352.3, t1=364.5, kicker="Dès aujourd'hui", title="Pour chaque décision",
         app_title="Décision", app_sub="Avant de trancher", items=[("Est-ce réversible ?", T("reversible", 355), "search"),
                                                                  ("Oui : décide en 24 h", T("oui", 359), "check"),
                                                                  ("Non : une semaine, pas un an", T("sinon", 361), "lock")]),
 ]),
 # ------------------------------------------------------------------ L1-04 : comportement 6
 dict(id="l1_04", topic="Penser en actifs, pas en revenus", src=(600.98, 682.5),
      cta=("Commente", "ACTIFS", "pour savoir comment structurer les tiens"), scenes=[
    dict(type="search_phone", t0=600.98, t1=606.9, kicker="Les 1 %", query="gros revenu",
         type_t=601.3, strike_t=T("revenu", 602.5), results=[],
         lines=[("Ne cherchent pas un gros revenu", T("cherchent", 601.5), "warn"), ("Ils construisent des actifs", T("construisent", 603), "acc")]),
    dict(type="compare_cards", t0=606.9, t1=616.0, kicker="La différence", title="Revenu ou actif ?",
         cards=[C("Un revenu", "S'arrête quand tu t'arrêtes", "cross", T("revenu", 607.5), "warn"),
                C("Un actif", "Travaille pendant que tu dors", "rocket", T("actif", 610.5), "acc")]),
    dict(type="compare_cards", t0=616.0, t1=635.5, kicker="Exemple", title="Qui encaisse quand il s'arrête ?",
         cards=[C("Le chirurgien qui arrête d'opérer", "Gagne zéro", "cross", T("chirurgien", 618), "warn"),
                C("Le business qui tourne sans toi", "Continue d'encaisser depuis Dubaï ou Lisbonne", "vault", T("tourne", 625), "acc")]),
    dict(type="compare_cards", t0=635.5, t1=646.7, kicker="Et c'est là que tout se connecte", title="Un actif",
         cards=[C("Ça se structure", "Ça s'optimise", "chart", T("structure", 639.5), "acc"),
                C("Ça se domicilie", "Intelligemment", "pin", T("domicilie", 642))]),
    dict(type="checklist_phone", t0=646.7, t1=661.0, kicker="Un actif se structure", title="Tes pièces sur l'échiquier mondial",
         app_title="Patrimoine", app_sub="Tes actifs", items=[("Ton entreprise", T("entreprise", 648.5), "briefcase"),
                                                             ("Ta marque · ton audience", T("marque", 649.5), "people"),
                                                             ("Ta propriété intellectuelle", T("propriete", 651), "shield")]),
    dict(type="checklist_phone", t0=661.0, t1=676.5, kicker="Chaque mois, pose-toi la question", title="Ce mois-ci, j'ai…",
         app_title="Ce mois-ci", app_sub="Bilan", items=[("Juste payé mes factures ?", T("factures", 668), "cross"),
                                                        ("Construit quelque chose ?", T("construit", 671), "rocket")]),
    dict(type="stamp_phone", t0=676.5, t1=682.5, kicker="Si la réponse est toujours « payer les factures »", title="Tu as",
         stamp="Un job déguisé", stamp_t=T("job", 680), sub="en business", sub_t=T("business", 681.5)),
 ]),
]
