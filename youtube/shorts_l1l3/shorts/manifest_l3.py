"""Manifeste des Shorts L3 (« Apprendre à décider : 5 outils », rush 08/07, T001, temps = mezz, même base que ../../r0708_l3).
Règles : rien d'inventé ; uniquement les faits et sources de r0708_l3/timeline.py et livrables/VERIFICATIONS.md ;
les passages coupés au montage du long (r0708_l3/edl.py, DROPS) ne sont jamais utilisés. Les instants d'apparition sont calés
sur les mots prononcés (fonction T). Fin de chaque Short : carton plein écran « Commente <MOT> » (cta = (verbe, mot, sous-titre)).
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
 # ------------------------------------------------------------------ L3-1 : la porte réversible
 dict(id="l3_01", topic="Le test de la porte réversible", src=(1692.6, 1792.2),
      cta=("Commente", "PORTE", "pour trier tes décisions avant de trancher"), scenes=[
    dict(type="stamp_phone", t0=1692.6, t1=1699.4, kicker="Avant toute décision", title="Une seule question",
         stamp="Réversible ?", stamp_t=T("revenir", 1692.6), sub="Si je me trompe, puis-je revenir en arrière ?", sub_t=T("arriere", 1692.6)),
    dict(type="compare_cards", t0=1699.4, t1=1711.5, kicker="Il existe deux types de décisions", title="Réversible ou pas ?",
         cards=[C("Porte à double sens", "Tu passes, tu n'aimes pas, tu reviens", "check", T("portes", 1699.4), "acc", "Idée popularisée par Jeff Bezos (Amazon, 2015)"),
                C("Porte à sens unique", "Une fois passée, c'est fini", "lock", T("portes", 1704.9), "warn")]),
    dict(type="checklist_phone", t0=1711.5, t1=1722.2, kicker="Porte à double sens", title="Ça se corrige",
         app_title="Réversible", app_sub="Double sens", items=[("Tester une nouvelle offre", T("testez", 1711.5, 0.2), "rocket"), ("Changer de banque", T("changez", 1711.5), "vault"),
                                                              ("Lancer une chaîne YouTube", T("lancez", 1711.5), "chart"), ("Recruter un freelance", T("recrutez", 1711.5), "people")],
         cards=[K(600, "Porte à double sens", "Tu peux revenir en arrière", T("porte", 1720), "acc")]),
    dict(type="checklist_phone", t0=1722.2, t1=1733.4, kicker="Porte à sens unique", title="Pas de retour",
         app_title="Irréversible", app_sub="Sens unique", items=[("Vendre ton entreprise", T("vente", 1722.2), "briefcase"), ("Signer un associé à 50-50", T("signe", 1722.2), "people"),
                                                                ("Quitter ta résidence fiscale", T("quittez", 1722.2), "pin")],
         cards=[K(600, "Sans préparation", "Une fois passée, c'est fini", T("porte", 1729.5), "warn")]),
    dict(type="compare_cards", t0=1733.4, t1=1749.4, kicker="La majorité inverse les vitesses", title="Trop lent quand c'est réversible",
         cards=[C("Décision réversible", "6 mois à hésiter", "chart", T("hesiter", 1733.4)),
                C("Résultat", "6 mois de résultats perdus", "warn", T("resultats", 1733.4), "warn"),
                C("Alors qu'elle se corrige", "En une semaine", "check", T("corrige", 1733.4))]),
    dict(type="compare_cards", t0=1749.4, t1=1774.9, kicker="Trop rapide quand c'est irréversible", title="Un pacte d'associés bancal",
         cards=[C("Signé en", "48 heures", "warn", T("48", 1749.4), "warn"),
                C("Qui les enferme pour", "10 ans", "lock", T("enferment", 1749.4))]),
    dict(type="compare_cards", t0=1774.9, t1=1784.0, kicker="La règle", title="Décision réversible",
         cards=[C("24 heures maximum", "Et tu tranches", "chart", T("24", 1774.9), "acc"),
                C("Avec des données réelles", "Pas avec des hypothèses", "check", T("data", 1774.9))]),
    dict(type="checklist_phone", t0=1784.0, t1=1792.2, kicker="Décision irréversible", title="Tu ralentis",
         app_title="Irréversible", app_sub="Avant de signer", items=[("Tu ralentis", T("ralentis", 1784), "lock"), ("Tu t'entoures", T("entours", 1784), "people"),
                                                                    ("Tu vérifies", T("verifies", 1784), "check")],
         cards=[K(600, "Le seul cas", "Où la lenteur est rentable", T("seul", 1788), "acc")]),
 ]),
 # ------------------------------------------------------------------ L3-2 : le coût de l'inaction
 dict(id="l3_02", topic="Le coût de l'inaction", src=(1804.3, 1894.6),
      cta=("Commente", "COUT", "pour chiffrer ce que ton attente te coûte"), scenes=[
    dict(type="search_phone", t0=1804.3, t1=1815.3, kicker="Le coût de l'inaction", query="combien coûte cette décision ?",
         type_t=1804.7, strike_t=T("calcule", 1809.5), results=[],
         lines=[("Pas le prix de la décision", T("prix", 1807.5), "warn"), ("Le prix de la non-décision", T("non", 1810.5), "acc")]),
    dict(type="compare_cards", t0=1815.3, t1=1828.0, kicker="Ton cerveau", title="Programmé pour voir un seul risque",
         cards=[C("Le risque d'agir", "Il le voit", "search", T("risque", 1815.3)),
                C("Le risque de ne rien faire", "Il y est aveugle", "warn", T("aveugle", 1815.3), "warn"),
                C("Ne pas décider", "C'est décider", "check", T("decider", 1823.6), "acc")]),
    dict(type="stamp_phone", t0=1828.0, t1=1838.3, kicker="Le statu quo", title="Il a un prix",
         stamp="Invisible", stamp_t=T("invisible", 1828), sub="Prélevé en silence, tous les mois", sub_t=T("preleve", 1828)),
    dict(type="compare_cards", t0=1838.3, t1=1856.0, kicker="Cas réel de consultation", title="Restructurer, ou attendre ?",
         cards=[C("Un entrepreneur", "Hésite à restructurer son activité internationale", "people", T("entrepreneur", 1838.3)),
                C("La structure", "Coûte 5 000 €", "briefcase", T("structure", 1847.9)),
                C("Ça, il le voit", "Et ça l'angoisse", "warn", T("angoisse", 1852))]),
    dict(type="compare_cards", t0=1856.0, t1=1877.1, kicker="Ce qu'il ne voit pas", title="Sa prudence a un prix",
         cards=[C("Chaque mois de réflexion", "4 000 € d'impôts évitables", "warn", T("chaque", 1863.5), "warn"),
                C("14 mois d'hésitation", "56 000 € partis en fumée", "chart", T("fumee", 1869), "warn"),
                C("Sa prudence lui a coûté", "11 fois le prix du risque", "cross", T("prudence", 1873), "", "14 × 4 000 € = 56 000 € · 56 000 / 5 000 = 11,2")]),
    dict(type="compare_cards", t0=1877.1, t1=1888.4, kicker="Une fuite d'eau dans la cuisine", title="Tu attends…",
         cards=[C("Le plombier", "200 €", "briefcase", T("plombier", 1877.1)),
                C("Pendant que tu attends", "La facture d'eau tourne", "chart", T("facture", 1882), "warn"),
                C("Et le mur", "Commence à pourrir", "house", T("mur", 1886), "warn")]),
    dict(type="stamp_phone", t0=1888.4, t1=1894.6, kicker="Le statu quo", title="Il n'est pas gratuit",
         stamp="Avec intérêts", stamp_t=T("interet", 1888.4), sub="Il est juste facturé plus tard", sub_t=T("facture", 1888.4)),
 ]),
 # ------------------------------------------------------------------ L3-3 : la règle 10-10-10
 dict(id="l3_03", topic="La règle 10-10-10", src=(1922.8, 1999.0),
      cta=("Commente", "RECUL", "pour trancher tes décisions à froid"), scenes=[
    dict(type="stamp_phone", t0=1922.8, t1=1932.5, kicker="Quand l'émotion entre en jeu", title="Une règle simple",
         stamp="10-10-10", stamp_t=T("10", 1925.5), sub="Popularisée par Suzy Welch (livre « 10-10-10 », 2009)", sub_t=T("10", 1925.5, 0.6)),
    dict(type="checklist_phone", t0=1932.5, t1=1939.5, kicker="Trois questions", title="Que vais-je penser de cette décision…",
         app_title="10-10-10", app_sub="Trois horizons", items=[("Dans 10 minutes ?", T("minutes", 1932.5), "search"), ("Dans 10 mois ?", T("mois", 1932.5), "chart"),
                                                               ("Dans 10 ans ?", T("ans", 1932.5), "rocket")]),
    dict(type="compare_cards", t0=1939.5, t1=1962.8, kicker="Pourquoi ça marche ?", title="La peur du court terme",
         cards=[C("La peur de l'inconfort", "Dans 10 minutes…", "warn", T("peur", 1946.5), "warn"),
                C("Écrase le bénéfice", "… dans 10 ans", "chart", T("ecrase", 1946.5)),
                C("La règle", "Force la caméra à dézoomer", "search", T("dezoomer", 1946.5), "acc")]),
    dict(type="compare_cards", t0=1962.8, t1=1979.4, kicker="Exemple que je vois constamment", title="Annoncer à sa famille qu'on part à l'étranger",
         cards=[C("Dans 10 minutes", "Une conversation inconfortable", "people", T("dans", 1972), "warn"),
                C("Ta mère pleure", "C'est dur", "family", T("mere", 1977))]),
    dict(type="compare_cards", t0=1979.4, t1=1992.6, kicker="Le même exemple", title="Et après ?",
         cards=[C("Dans 10 mois", "Tout le monde s'est adapté", "check", T("dans", 1979.4)),
                C("Dans 10 ans", "Un patrimoine impossible à construire là où tu étais", "vault", T("dans", 1984), "acc"),
                C("Et tes proches", "En profitent aussi", "family", T("proches", 1990))]),
    dict(type="stamp_phone", t0=1992.6, t1=1999.0, kicker="Avec le recul", title="La décision était…",
         stamp="Évidente", stamp_t=T("evidente", 1992.6), sub="Les 10 premières minutes faisaient écran", sub_t=T("premieres", 1992.6)),
 ]),
 # ------------------------------------------------------------------ L3-4 : la hiérarchie écrite
 dict(id="l3_04", topic="Décide avec tes valeurs : la hiérarchie écrite", src=(2073.1, 2170.3),
      cta=("Commente", "PRIORITES", "pour poser ta hiérarchie écrite"), scenes=[
    dict(type="search_phone", t0=2073.1, t1=2088.0, kicker="Pourquoi tes décisions sont difficiles", query="décision trop complexe",
         type_t=2073.5, strike_t=T("complexes", 2073.1), results=[],
         lines=[("Pas parce qu'elles sont complexes", T("complexes", 2073.1), "warn"), ("Tu ne sais pas ce que tu veux vraiment", T("sais", 2084), "acc")]),
    dict(type="checklist_phone", t0=2088.0, t1=2115.5, kicker="Des priorités floues", title="Chaque décision rouvre le débat",
         app_title="Le débat", app_sub="Sans fin", items=[("L'argent contre le confort", T("argent", 2096), "vault"), ("La famille contre l'ambition", T("famille", 2096), "family"),
                                                         ("La sécurité contre la liberté", T("securite", 2096), "shield")],
         cards=[K(600, "Tu redécides tout, à chaque fois", "C'est épuisant", T("redecides", 2101), "warn")]),
    dict(type="checklist_phone", t0=2115.5, t1=2126.0, kicker="La solution tient sur un post-it", title="La hiérarchie écrite",
         app_title="Post-it", app_sub="Mes priorités", items=[("3 priorités de vie", T("trois", 2115.5), "check"), ("Dans l'ordre", T("ordre", 2115.5), "chart"),
                                                             ("Pas 10 : 3, classées", T("classe", 2115.5), "check")]),
    dict(type="chat_phone", t0=2126.0, t1=2134.2, kicker="Exemple concret", title="Dubaï ou rester en Europe ?",
         sender="Un client", bubbles=[("Je ne sais pas si je dois m'installer à Dubaï…", T("sais", 2128)), ("… ou rester en Europe", T("rester", 2128))]),
    dict(type="checklist_phone", t0=2134.2, t1=2148.0, kicker="On pose ses 3 priorités", title="Dans l'ordre",
         app_title="Ses priorités", app_sub="Classées", items=[("1. Sa fille, en garde alternée", T("fille", 2134.2), "family"), ("2. La croissance de son business", T("croissance", 2134.2), "chart"),
                                                              ("3. L'optimisation fiscale", T("optimisation", 2134.2), "vault")],
         cards=[K(600, "Décision réglée", "En 30 secondes", T("reglee", 2144), "acc")]),
    dict(type="compare_cards", t0=2148.0, t1=2163.5, kicker="Résultat", title="Dubaï éliminé",
         cards=[C("Dubaï", "Éliminé", "cross", T("dubai", 2148), "warn"),
                C("Pas un mauvais choix", "Mais ça viole sa priorité numéro un", "family", T("viole", 2148)),
                C("Une option européenne", "Qui sert les trois priorités", "check", T("europeenne", 2159), "acc")]),
    dict(type="stamp_phone", t0=2163.5, t1=2170.3, kicker="Le vrai problème", title="Il hésitait depuis un an",
         stamp="Sans classement", stamp_t=T("absence", 2163.5), sub="Le problème n'a jamais été la destination", sub_t=T("destination", 2163.5)),
 ]),
]
