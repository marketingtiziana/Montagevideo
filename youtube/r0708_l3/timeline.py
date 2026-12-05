"""Timeline de montage — L3 « Donne-moi 10 minutes : apprendre à décider » (rush 08/07, T001).

Temps « source » = temps mezz (son 260708-T001 − 2430 s ; caméras 1 et 2 calées dessus).
Règles à l'écran : aucune statistique non sourcée (80 %, 95 % coupés) ; la règle 10-10-10 est attribuée à Suzy Welch ;
le passage sur les regrets est sourcé et nuancé (Gilovich & Medvec, 1995) ; les décisions « à double sens » renvoient à Jeff Bezos (Amazon, 2015).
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
COLD_OPEN = (1888.70, 1894.20)   # « Le statu quo n'est pas gratuit, il est juste facturé plus tard, avec intérêt. »
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Outil"
CHAP_TOTAL = 5
HUD_LABELS = {1: "Réversible ou pas", 2: "Le coût de l'inaction", 3: "La règle 10-10-10", 4: "La hiérarchie écrite", 5: "Le conseil imaginaire"}

CLOSE = [(1888.8, 1894.2), (1923.0, 1928.0), (2184.4, 2187.2), (2351.1, 2367.4)]
PUNCH = [1633.0, 1694.6, 1750.5, 1790.0, 1825.0, 1875.0, 1917.0, 1957.5, 2087.0, 2124.0, 2186.6, 2276.5, 2310.0, 2365.0]

G = [
 dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="Décisions · méthode", title="Apprendre à décider : 5 outils"),

 # ---------------------------------------------------------------- accroche
 dict(id="lt_name", kind="LT", tpl="lowerthird", src=(1619.1, 1625.6), name="Tiziana", role="Fondatrice du cabinet Fynovates"),
 dict(id="k_somme", kind="CARD", tpl="lines", src=(1629.2, 1641.4), kicker="Ta vie actuelle",
      lines=[("La somme exacte de tes décisions passées", T("somme", 1631), "accent"), ("Ton revenu, ton pays, tes impôts, ton business", T("revenu", 1635), "small")]),
 dict(id="k_ecole", kind="CARD", tpl="phonelist", src=(1645.7, 1658.0), title="Ce qu'on t'a appris", app="École", kicker="Personne ne t'a appris à décider",
      items=[("Les maths", T("maths", 1650), "ok"), ("L'histoire", T("histoire", 1651), "ok"), ("La conjugaison", T("conjugaison", 1652), "ok"),
             ("Décider", T("seule", 1654), "warn")]),
 dict(id="k_outils", kind="CARD", tpl="lines", src=(1658.0, 1676.5), kicker="Dans les 10 prochaines minutes",
      lines=[("5 outils", T("cinq", 1662), "accent"), ("pour trancher des décisions à 6 chiffres", T("trancher", 1664.5), "small"),
             ("Changer de pays, restructurer, tout vendre", T("changer", 1668.3), "small")]),

 # ---------------------------------------------------------------- 1
 dict(id="ch1", kind="FULL", tpl="chapter", src=(1682.7, 1686.0), n=1, title="Le test de la porte réversible"),
 dict(id="k_question", kind="CARD", tpl="lines", src=(1686.0, 1699.3), kicker="Avant toute décision, une seule question",
      lines=[("Si je me trompe,", T("trompe", 1693), "small"), ("puis-je revenir en arrière ?", T("revenir", 1694.5), "accent")]),
 dict(id="portes", kind="SPLIT", tpl="compare", src=(1699.5, 1731.7), title="Deux types de décisions",
      left=dict(h="Porte à double sens", tone="ok", at=T("portes", 1699.5), rows=[("Tester une offre, changer de banque", T("test", 1711.5)),
                                                                             ("Lancer une chaîne YouTube, recruter un freelance", T("lanc", 1714))]),
      right=dict(h="Porte à sens unique", tone="gold", at=T("sens", 1704.5), rows=[("Vendre ton entreprise", T("vente", 1722.2)),
                                                                              ("Signer un associé à 50-50", T("signe", 1723)), ("Quitter ta résidence fiscale sans préparation", T("quitt", 1725.5))])),
 dict(id="k_vitesses", kind="CARD", tpl="lines", src=(1733.4, 1756.0), kicker="La majorité inverse les vitesses",
      lines=[("6 mois d'hésitation sur une décision réversible", T("passent", 1737), "small"), ("48 heures pour un pacte d'associés bancal", T("48", 1750), "accent"),
             ("… qui les enferme pour 10 ans", T("enferment", 1753), "small")]),
 dict(id="regle", kind="SPLIT", tpl="steps", src=(1775.0, 1792.0), title="La règle", numbered=False,
      items=[("Réversible : 24 heures maximum", T("reversible", 1776)), ("Tranche avec des données réelles, pas des hypothèses", T("trancheras", 1779.4)),
             ("Irréversible : ralentis, entoure-toi, vérifie", T("irreversibles", 1784))], foot=("Le seul cas où la lenteur est rentable", T("seul", 1789))),

 # ---------------------------------------------------------------- 2
 dict(id="ch2", kind="FULL", tpl="chapter", src=(1803.2, 1806.2), n=2, title="Le coût de l'inaction"),
 dict(id="k_prix", kind="CARD", tpl="lines", src=(1806.2, 1812.5), kicker="Arrête de calculer…",
      lines=[("le prix de la décision", T("prix", 1807.5), "small strike", T("non", 1810.5)), ("Calcule le prix de la non-décision", T("non", 1810.5), "accent")]),
 dict(id="k_cerveau", kind="CARD", tpl="lines", src=(1815.4, 1827.5), kicker="Ton cerveau",
      lines=[("Voit le risque d'agir", T("risque", 1818.5), "small"), ("Est aveugle au risque de ne rien faire", T("aveugle", 1821), "small"),
             ("Ne pas décider, c'est décider", T("decider", 1824.5), "accent")]),
 dict(id="k_statu", kind="CARD", tpl="lines", src=(1828.1, 1840.1), kicker="Le statu quo a un prix",
      lines=[("Invisible", T("invisible", 1833), "small"), ("prélevé en silence, tous les mois", T("preleve", 1835), "accent")]),
 dict(id="cas", kind="SPLIT", tpl="compare", src=(1840.6, 1876.7), title="Cas réel de consultation",
      left=dict(h="Ce qu'il voit", tone="ok", at=T("structure", 1848), rows=[("La structure : 5 000 €", T("5000", 1850)), ("Ça l'angoisse", T("angoisse", 1853.6))]),
      right=dict(h="Ce qu'il ne voit pas", tone="gold", at=T("voit", 1856.4), rows=[("4 000 € d'impôts évitables par mois", T("chaque", 1863.5)),
                                                                                ("14 mois de réflexion : 56 000 € partis en fumée", T("fumee", 1871))]),
      foot=[("Sa prudence lui a coûté 11 fois le prix du risque", T("prudence", 1873.5))]),
 dict(id="k_plombier", kind="CARD", tpl="lines", src=(1877.2, 1888.6), kicker="Une fuite d'eau dans la cuisine",
      lines=[("Le plombier : 200 €", T("plombier", 1879.7), "small"), ("Tu attends… la facture tourne", T("attends", 1882), "small"),
             ("Le mur commence à pourrir", T("mur", 1887), "accent")]),
 dict(id="k_interet", kind="CARD", tpl="lines", src=(1888.8, 1894.3), kicker="Le statu quo n'est pas gratuit",
      lines=[("Il est facturé plus tard", T("facture", 1891.5), "small"), ("avec intérêts", T("interet", 1893.3), "accent")]),
 dict(id="k_action2", kind="CARD", tpl="phonelist", src=(1897.6, 1913.6), title="Une décision repoussée depuis 1 mois", app="Notes", kicker="L'action",
      items=[("Écris ce que chaque mois d'attente te coûte", T("ecri", 1908), "info"), ("En argent", T("argent", 1910), "warn"),
             ("En énergie", T("energie", 1911), "warn"), ("En opportunités", T("opportunite", 1912), "warn")]),
 dict(id="k_visible", kind="CARD", tpl="lines", src=(1913.7, 1918.3), kicker="Quand le coût de l'inaction devient visible",
      lines=[("la décision se prend toute seule", T("seule", 1916.5), "accent")]),

 # ---------------------------------------------------------------- 3
 dict(id="ch3", kind="FULL", tpl="chapter", src=(1919.5, 1922.6), n=3, title="La règle 10-10-10"),
 dict(id="k_emotion", kind="CARD", tpl="lines", src=(1923.0, 1928.0), kicker="Une règle popularisée par Suzy Welch",
      lines=[("Quand l'émotion entre en jeu", T("emotion", 1924.5), "small"), ("10 · 10 · 10", T("10", 1926), "accent")]),
 dict(id="dix", kind="SPLIT", tpl="steps", src=(1930.8, 1939.7), title="Que penserai-je de cette décision…", numbered=False,
      items=[("dans 10 minutes ?", T("minutes", 1935.5)), ("dans 10 mois ?", T("mois", 1937)), ("dans 10 ans ?", T("ans", 1938.4))]),
 dict(id="k_dezoom", kind="CARD", tpl="lines", src=(1939.6, 1958.9), kicker="Pourquoi ça marche ?",
      lines=[("L'inconfort des 10 premières minutes…", T("peur", 1947), "small"), ("… écrase le bénéfice dans 10 ans", T("ecrase", 1949.5), "small"),
             ("La règle force la caméra à dézoomer", T("dezoomer", 1957), "accent")]),
 dict(id="famille", kind="SPLIT", tpl="steps", src=(1963.0, 1998.8), title="Annoncer à sa famille qu'on part s'installer à l'étranger", numbered=False,
      items=[("10 minutes : une conversation inconfortable", T("conversation", 1974)), ("10 mois : tout le monde s'est adapté", T("adapte", 1980.5)),
             ("10 ans : un patrimoine construit, et tes proches en profitent", T("patrimoine", 1986))], foot=("Les 10 premières minutes faisaient écran", T("premieres", 1995))),
 dict(id="k_plaisir", kind="CARD", tpl="phonelist", src=(2005.5, 2027.4), title="Une dépense plaisir à 3 000 €", app="Achat", kicker="Ça marche dans l'autre sens",
      items=[("10 minutes : génial", T("genial", 2009), "ok"), ("10 mois : oublié", T("mois", 2011), "info"),
             ("10 ans : zéro trace, sauf sur ton patrimoine", T("zero", 2013.5), "warn"), ("Bloque les mauvaises décisions agréables", T("bloquent", 2022), "info")]),
 dict(id="k_reste", kind="CARD", tpl="lines", src=(2031.8, 2039.0), kicker="Trois outils",
      lines=[("Il en reste deux", T("reste", 2033.5), "small"), ("dont celui que les 1 % utilisent sans s'en rendre compte", T("utilisent", 2036.5), "accent")]),
 dict(id="k_abo", kind="CARD", tpl="lines", src=(2051.2, 2062.2), kicker="Chaque semaine",
      lines=[("Abonne-toi", T("abonne", 2051.3), "accent"), ("L'argent, les décisions, la liberté", T("argent", 2053), "small"),
             ("Une compétence qui vaut plus qu'un diplôme", T("competence", 2056), "small")]),

 # ---------------------------------------------------------------- 4
 dict(id="ch4", kind="FULL", tpl="chapter", src=(2062.6, 2069.7), n=4, title="Décide avec tes valeurs, pas avec ton humeur"),
 dict(id="k_flou", kind="CARD", tpl="lines", src=(2073.3, 2096.1), kicker="Pourquoi tes décisions sont difficiles",
      lines=[("Elles ne sont pas complexes", T("complexes", 2077), "small strike", T("sais", 2085)), ("Tu ne sais pas ce que tu veux vraiment", T("sais", 2085), "accent"),
             ("Chaque décision rouvre le débat", T("rouvre", 2090), "small")]),
 dict(id="k_contre", kind="CARD", tpl="phonelist", src=(2096.6, 2111.5), title="Le débat sans fin", app="Notes", kicker="Des priorités floues",
      items=[("L'argent contre le confort", T("argent", 2096.6), "info"), ("La famille contre l'ambition", T("famille", 2098), "info"),
             ("La sécurité contre la liberté", T("securite", 2099.5), "info"), ("Tu redécides tout, à chaque fois", T("redecides", 2104), "warn")]),
 dict(id="k_postit", kind="CARD", tpl="lines", src=(2115.6, 2125.5), kicker="La solution tient sur un post-it",
      lines=[("3 priorités de vie", T("trois", 2118), "small"), ("dans l'ordre", T("ordre", 2121.3), "small"), ("Pas 10 : 3, classées", T("classe", 2124), "accent")]),
 dict(id="dubai", kind="SPLIT", tpl="steps", src=(2126.1, 2170.0), title="Exemple : Dubaï ou rester en Europe ?", numbered=True,
      items=[("Sa fille, en garde alternée", T("fille", 2139)), ("La croissance de son business", T("croissance", 2142)), ("L'optimisation fiscale", T("optimisation", 2144.5))],
      foot=("Dubaï éliminé : une option européenne sert les trois", T("europeenne", 2161))),
 dict(id="k_juge", kind="CARD", tpl="lines", src=(2173.6, 2192.5), kicker="Une décision difficile : un procès sans juge",
      lines=[("Tes envies contradictoires plaident", T("avocats", 2178.5), "small"), ("La hiérarchie écrite, c'est le juge", T("juge", 2186.5), "accent"),
             ("Les verdicts tombent vite", T("verdicts", 2189), "small")]),
 dict(id="k_cesoir", kind="CARD", tpl="phonelist", src=(2197.2, 2205.7), title="Dès ce soir", app="Notes", kicker="Ta hiérarchie écrite",
      items=[("3 priorités", T("trois", 2198.4), "ok"), ("Classées", T("classees", 2199.5), "ok"), ("Écrites", T("ecrites", 2201), "ok"),
             ("Chaque décision devient un test de conformité", T("test", 2204), "info")]),

 # ---------------------------------------------------------------- 5
 dict(id="ch5", kind="FULL", tpl="chapter", src=(2208.3, 2213.0), n=5, title="Le conseil d'administration imaginaire"),
 dict(id="k_tete", kind="CARD", tpl="lines", src=(2213.0, 2223.2), kicker="Pour les décisions les plus lourdes",
      lines=[("Sors de ta propre tête", T("sors", 2215.5), "accent"), ("Deux techniques", T("deux", 2222), "small")]),
 dict(id="ami", kind="SPLIT", tpl="compare", src=(2225.0, 2249.4), title="Que conseillerais-je à mon meilleur ami ?",
      left=dict(h="Pour les autres", tone="ok", at=T("autres", 2235.4), rows=[("Tu vois clair, tu tranches en 2 minutes", T("clair", 2236.2))]),
      right=dict(h="Pour toi", tone="gold", at=T("toi", 2239.5), rows=[("La peur brouille tout", T("peur", 2240))]),
      foot=[("Tu passes d'accusé à conseiller", T("passes", 2244.2))]),
 dict(id="k_80", kind="CARD", tpl="lines", src=(2249.7, 2262.7), kicker="Technique 2 · plus puissante",
      lines=[("Le toi de 80 ans", T("80", 2253), "accent"), ("regarde ce moment précis de ta vie", T("regarder", 2257), "small")]),
 dict(id="regrets", kind="SPLIT", tpl="steps", src=(2263.0, 2277.5), title="Ce que disent les études sur le regret", numbered=False,
      items=[("On regrette rarement ce qu'on a tenté", T("regrettent", 2272)), ("On regrette ce qu'on n'a pas osé", T("regrettent", 2275))],
      note="À long terme, les regrets d'inaction dominent · Gilovich & Medvec, Psychological Review, 1995"),
 dict(id="k_mentor", kind="CARD", tpl="lines", src=(2282.0, 2313.0), kicker="Et si ça ne suffit pas",
      lines=[("Quelqu'un qui a déjà traversé cette décision", T("traverse", 2285), "small"), ("Pas l'entourage qui projette ses peurs", T("entourage", 2289.5), "small strike", T("heure", 2303)),
             ("1 heure avec la bonne personne > 1 an de doute", T("heure", 2303), "accent")]),

 # ---------------------------------------------------------------- fin
 dict(id="bilan", kind="SPLIT", tpl="steps", src=(2319.1, 2351.2), title="Ton plan d'action, pour chaque décision", numbered=True,
      items=[("Réversible ? Décide en 24 heures", T("reversible", 2324.2)), ("Calcule le coût de l'inaction", T("calcule", 2329.4)),
             ("10 minutes, 10 mois, 10 ans", T("10", 2335)), ("Tes 3 priorités, écrites et classées", T("priorites", 2340.5)),
             ("Ton meilleur ami, et le toi de 80 ans", T("meilleur", 2346))]),
 dict(id="k_flou2", kind="CARD", tpl="lines", src=(2351.1, 2367.5), kicker="Une décision n'est jamais difficile en soi",
      lines=[("Elle est floue", T("floue", 2355.5), "small"), ("Ces outils enlèvent le flou", T("enlevent", 2359.5), "small"),
             ("La bonne option devient évidente", T("evidente", 2365.5), "accent")]),
 dict(id="k_suite", kind="CARD", tpl="lines", src=(2369.8, 2386.3), kicker="Tu sais maintenant quoi faire",
      lines=[("Abonne-toi", T("abonne", 2377), "accent"), ("Chaque semaine, une nouvelle vidéo", T("semaine", 2379), "small")]),
 dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Abonne-toi", tag="Chaque semaine : argent, décisions, liberté"),
]

def load_edl():
    return [tuple(x) for x in json.load(open(os.path.join(HERE, 'build', 'edl.json')))]
