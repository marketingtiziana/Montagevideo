"""Manifeste des Shorts L4 (FAQ « Les questions qu'on nous pose avant de s'expatrier », rush 08/07, T001, temps mezz = son − 3 s).
Règles : rien d'inventé ; passages non sourcés ou inexacts coupés (voir ../edl.py et r0708_l4/edl.py) ; nuances du fact-check affichées à l'écran
(scratchpad/r0708b/factcheck.md, lignes 2 à 15). Les instants d'apparition sont calés sur les mots prononcés (fonction T).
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
 # ------------------------------------------------------------------ L4-1
 dict(id="l4_01", topic="Le piège de l'expatriation à moitié", src=(79.3, 146.3),
      cta=("Commente", "DIAGNOSTIC", "pour savoir si ton expatriation est réelle"), scenes=[
    dict(type="search_phone", t0=79.3, t1=86.55, kicker="Le piège", query="société à l'étranger",
         type_t=79.7, strike_t=T("suit", 85), results=[],
         lines=[("L'expatriation à moitié", T("expatriation", 80), "warn"), ("Une vie qui ne suit pas", T("vie", 85), "")]),
    dict(type="stamp_phone", t0=86.55, t1=93.6, kicker="Le piège", title="Société à l'étranger, vie en France",
         stamp="Danger", stamp_t=T("danger", 88), sub="Ça se vérifie dès le départ", sub_t=T("depart", 91.5)),
    dict(type="checklist_phone", t0=93.6, t1=106.3, kicker="Concrètement", title="Ce que ça change pour toi",
         app_title="Ta structure", app_sub="Fynovates", items=[("Légale", T("legal", 101), "shield"), ("Tenue", T("tenu", 102.5), "check")],
         cards=[K(560, "Un contrôle ?", "Une structure réelle y résiste bien mieux", T("controle", 103), s="Aucune garantie absolue · LPF art. L64")]),
    dict(type="compare_cards", t0=106.3, t1=112.4, kicker="Et surtout", title="Une fiscalité alignée sur ta vie",
         cards=[C("Tu récupères", "Du temps et de la clarté", "chart", T("recuperes", 106.4)),
                C("Ta fiscalité", "Correspond enfin à là où tu vis vraiment", "house", T("correspond", 109), "acc")]),
    dict(type="compare_cards", t0=112.4, t1=122.2, kicker="C'est de l'évasion fiscale ?", title="Optimiser n'est pas frauder",
         cards=[C("La fraude", "C'est cacher", "cross", T("non", 115), "warn", "CGI art. 1741"),
                C("Nous", "On déclare tout, partout où il faut", "check", T("declare", 117.5), "acc")]),
    dict(type="compare_cards", t0=122.2, t1=146.3, kicker="Je dois vraiment quitter la France ?", title="Pour que ce soit solide : oui",
         cards=[C("Il faut", "Une expatriation réelle", "pin", T("expatriation", 142), "acc", "Résident en France = revenus mondiaux · CGI art. 4 A"),
                C("« Sur le papier »", "Ça ne tient pas", "cross", T("papier", 144), "warn", "CGI art. 4 B")]),
 ]),
 # ------------------------------------------------------------------ L4-2
 dict(id="l4_02", topic="Je risque un redressement ?", src=(167.1, 224.8),
      cta=("Commente", "CONTROLE", "pour savoir si ta structure tient la route"), scenes=[
    dict(type="search_phone", t0=167.1, t1=174.35, kicker="Je risque un redressement ?", query="risque redressement",
         type_t=167.5, strike_t=T("resiste", 172.5), results=[],
         lines=[("Une vraie expatriation derrière", T("vraie", 171.5), "acc"), ("Résiste bien mieux à un contrôle", T("resiste", 172.5), "")]),
    dict(type="stamp_phone", t0=174.35, t1=181.3, kicker="Ce qui déclenche les redressements", title="Le montage bidon sur le papier",
         stamp="Fictif", stamp_t=T("bidon", 176.5), sub="Exactement ce qu'on refuse de faire", sub_t=T("refuse", 179.5)),
    dict(type="compare_cards", t0=181.3, t1=189.0, kicker="Le fisc peut me retrouver ?", title="L'échange entre pays est automatique",
         cards=[C("Tes comptes financiers", "Échangés entre pays (CRS, DAC2)", "search", T("echange", 184.5), "", "Directive 2014/107/UE · norme OCDE CRS"),
                C("Les revenus des plateformes", "Transmis aussi (DAC7)", "chart", T("transparent", 187), "warn", "impots.gouv.fr · DPI-DAC7")]),
    dict(type="compare_cards", t0=189.0, t1=198.0, kicker="C'est pour ça que", title="La seule stratégie viable",
         cards=[C("100 % légale", "La seule qui tient", "shield", T("legale", 194), "acc"),
                C("Le reste", "C'est jouer à la roulette russe", "warn", T("reste", 195), "warn")]),
    dict(type="checklist_phone", t0=198.0, t1=210.0, kicker="Et si la loi change ?", title="Une structure solide et adaptable",
         app_title="Ta structure", app_sub="Dans la durée", items=[("Veille permanente", T("veille", 200), "search"), ("Solide et adaptable", T("solide", 202.5), "shield"),
                                                                ("Ajustée si le cadre bouge", T("cadre", 208), "check")]),
    dict(type="compare_cards", t0=210.0, t1=224.8, kicker="Des sociétés offshore ?", title="Pas de boîtes aux lettres exotiques",
         cards=[C("L'opacité", "On ne fait pas", "cross", T("opacite", 215), "warn"),
                C("UK, US", "Des juridictions sérieuses, reconnues", "pin", T("uk", 218.5), "acc"),
                C("Et derrière", "Une vraie activité", "briefcase", T("activite", 223))]),
 ]),
 # ------------------------------------------------------------------ L4-3
 dict(id="l4_03", topic="Résidence fiscale : pas qu'une histoire de jours", src=(275.0, 350.3),
      cta=("Commente", "RESIDENCE", "pour savoir où tu es vraiment résident"), scenes=[
    dict(type="checklist_phone", t0=275.0, t1=290.2, kicker="Combien de temps hors de France ?", title="Pas qu'une histoire de jours",
         app_title="Résidence", app_sub="Ce que la France regarde", items=[("Ton foyer", T("foyer", 281.5), "house"), ("Ta famille", T("famille", 282.6), "family"),
                                                                         ("Tes intérêts économiques", T("centre", 283.4), "chart")],
         cards=[K(600, "Un seul critère suffit", "Foyer, séjour principal, activité pro, intérêts éco", T("justement", 286.5), "warn", s="CGI art. 4 B · BOI-IR-CHAMP-10")]),
    dict(type="compare_cards", t0=290.2, t1=303.5, kicker="Garder un appartement en France ?", title="Ça dépend de comment tu l'utilises",
         cards=[C("Un pied-à-terre", "N'est pas forcément un foyer", "house", T("pied", 294.5), "acc"),
                C("Mais des nuances importantes", "Un logement disponible en permanence peut peser", "warn", T("nuances", 297), "warn", "CGI art. 4 B et 164 C · conventions fiscales")]),
    dict(type="compare_cards", t0=303.5, t1=318.7, kicker="Et ma famille, mes enfants ?", title="Souvent LE point qui fait basculer",
         cards=[C("Si ta famille reste en France", "Ton foyer reste en France, en principe", "family", T("famille", 309.6), "warn", "CGI art. 4 B, 1°"),
                C("On en parle", "Dès le début, sans détour", "people", T("parle", 316.5))]),
    dict(type="compare_cards", t0=318.7, t1=329.6, kicker="Quel pays choisir ?", title="Il n'y a pas de meilleur pays",
         cards=[C("Le pays adapté", "À ton activité, ton mode de vie, tes objectifs", "pin", T("adapte", 323), "acc"),
                C("C'est tout l'enjeu", "Du diagnostic", "search", T("enjeu", 327.8))]),
    dict(type="compare_cards", t0=329.6, t1=343.15, kicker="Dubaï, l'Eldorado ?", title="Pas une évidence",
         cards=[C("Pour certains profils", "Oui", "check", T("certains", 333.5), "acc"),
                C("Pour beaucoup d'autres", "Un mauvais choix vendu comme une évidence", "warn", T("beaucoup", 335), "warn"),
                C("On ne pousse pas", "Une destination à la mode", "cross", T("pousse", 338.8))]),
    dict(type="compare_cards", t0=343.15, t1=350.3, kicker="Je peux rester en Europe ?", title="Souvent, oui",
         cards=[C("Pas besoin", "D'aller au bout du monde", "pin", T("bout", 347)),
                C("Pour avoir", "Une structure intelligente", "shield", T("structure", 348.5), "acc")]),
 ]),
 # ------------------------------------------------------------------ L4-4
 dict(id="l4_04", topic="UK LTD ou LLC : quelle différence ?", src=(363.6, 424.6),
      cta=("Commente", "STRUCTURE", "pour choisir la bonne structure"), scenes=[
    dict(type="compare_cards", t0=363.6, t1=376.2, kicker="UK LTD ou LLC ?", title="Deux logiques fiscales différentes",
         cards=[C("La UK LTD", "Impôt sur les sociétés britannique : 19 à 25 %", "briefcase", T("deux", 366.3), "", "Selon le bénéfice · gov.uk, Corporation Tax rates"),
                C("La LLC américaine", "En principe transparente : imposée chez l'associé", "pin", T("logique", 367.5), "acc", "Associé unique · IRS, « disregarded entity »"),
                C("Le bon choix dépend", "De tes clients, ton pays, ta rémunération", "check", T("depend", 369.7))]),
    dict(type="stamp_phone", t0=376.2, t1=388.1, kicker="Et la TVA ?", title="Le sujet que tout le monde sous-estime",
         stamp="Sous-estimée", stamp_t=T("sous", 380), sub="Gérée dès la conception, pas en rattrapage", sub_t=T("conception", 384)),
    dict(type="compare_cards", t0=388.1, t1=401.4, kicker="Facturer mes clients français ?", title="Oui, dans la grande majorité des cas",
         cards=[C("À condition", "Que ton expatriation soit réelle", "shield", T("oui", 390.3), "warn", "Sinon : imposable en France (CGI art. 155 A)"),
                C("Des règles à respecter", "TVA et facturation", "check", T("regles", 393), "", "CGI art. 259"),
                C("Bien cadré", "Rien d'insurmontable", "rocket", T("insurmontable", 397.8), "acc")]),
    dict(type="checklist_phone", t0=401.4, t1=413.4, kicker="Comment je me paie ?", title="Selon ta structure et ton pays",
         app_title="Ta rémunération", app_sub="Les options", items=[("Salaire", T("salaires", 404), "briefcase"), ("Dividendes", T("dividendes", 404.5), "chart"),
                                                                ("Un mix des deux", T("mix", 405.5), "check")],
         cards=[K(600, "Optimisée avec le reste", "Un ensemble à prendre en compte", T("optimise", 408.3))]),
    dict(type="compare_cards", t0=413.4, t1=424.6, kicker="Le compte bancaire ?", title="Compliqué à ouvrir seul",
         cards=[C("Seul", "Ça peut être compliqué", "lock", T("seul", 416.5), "warn"),
                C("Avec nous", "L'accès aux bons établissements", "vault", T("debloque", 420), "acc")]),
 ]),
]
