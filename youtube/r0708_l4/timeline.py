"""Timeline de montage — L4 FAQ « Les questions qu'on nous pose avant de s'expatrier » (rush 08/07, T001).

Temps « source » en secondes = temps mezz (son 260708-T001 − 3 s ; caméras 1 et 2 calées dessus).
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
COLD_OPEN = (174.40, 178.55)   # « Ce qui déclenche les redressements, c'est le montage bidon sur le papier. Exactement ce qu'on refuse de faire. »
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Partie"
CHAP_TOTAL = 5
HUD_LABELS = {1: "Légal et solide", 2: "Ton profil", 3: "Ta vie", 4: "Structure et argent", 5: "L'accompagnement"}

CLOSE = [(79.5, 89.0), (174.4, 180.9), (496.0, 499.0), (504.5, 511.2)]
PUNCH = [55.0, 116.0, 178.0, 198.0, 288.5, 311.5, 338.5, 382.0, 452.0, 497.5, 509.0, 595.0]

G = [
 dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="Expatriation · FAQ", title="Les questions qu'on nous pose avant de s'expatrier"),

 # ---------------------------------------------------------------- présentation
 dict(id="lt_name", kind="LT", tpl="lowerthird", src=(24.2, 31.0), name="Tiziana", role="Fondatrice du cabinet Fynovates"),
 dict(id="k_promesse", kind="CARD", tpl="phonelist", src=(34.9, 48.0), title="Chez Fynovates", app="Notes", kicker="Pas du rêve façon gourou",
      items=[("Des structures réelles", T("structures", 37), "ok"), ("Une expatriation avec de la substance", T("substance", 40), "ok"),
             ("Une comptabilité tenue", T("comptabilite", 42), "ok"), ("Une conformité TVA solide", T("tva", 44), "ok")]),
 dict(id="methode", kind="SPLIT", tpl="steps", src=(56.3, 79.4), title="Notre méthode en 4 temps", numbered=True,
      items=[("Ta situation actuelle", T("situation", 62)), ("La structure adaptée", T("concoit", 67)),
             ("On monte, on déclare, on sécurise", T("monte", 70.9)), ("On reste, dans la durée", T("reste", 73))]),
 dict(id="k_piege", kind="CARD", tpl="lines", src=(79.5, 89.4), kicker="Le piège",
      lines=[("L'expatriation à moitié", T("expatriation", 80), "accent"), ("Une société à l'étranger…", T("societe", 82.9), "small"),
             ("… et une vie qui ne suit pas", T("vie", 84), "small")]),
 dict(id="k_change", kind="CARD", tpl="phonelist", src=(93.8, 111.6), title="Ce que ça change pour toi", app="Notes", kicker="Concrètement",
      items=[("Une structure légale et tenue", T("legal", 96), "ok"), ("Un contrôle ne te fait pas peur", T("controle", 103), "ok"),
             ("Du temps et de la clarté", T("temps", 106.4), "ok"), ("Une fiscalité alignée sur ta vie", T("fiscale", 108), "ok")]),

 # ---------------------------------------------------------------- 1
 dict(id="ch1", kind="FULL", tpl="chapter", src=(112.3, 114.7), n=1, title="Légal et solide"),
 dict(id="fraude", kind="SPLIT", tpl="compare", src=(114.8, 121.6), title="Optimiser n'est pas frauder",
      left=dict(h="La fraude", tone="ok", at=T("non", 114.8), rows=[("Cacher", T("non", 114.8))]),
      right=dict(h="Notre approche", tone="gold", at=T("nous", 117), rows=[("Tout déclarer, partout où il faut", T("declare", 117.5))])),
 dict(id="k_reel", kind="CARD", tpl="lines", src=(139.8, 148.4), kicker="Je dois vraiment quitter la France ?",
      lines=[("Une expatriation réelle", T("expatriation", 141), "accent"), ("« Sur le papier »", T("papier", 144), "small strike", T("tient", 145.5))]),
 dict(id="k_cout", kind="CARD", tpl="lines", src=(148.7, 153.0), kicker="Combien ça coûte ?",
      lines=[("Ça dépend de ta situation", T("depend", 149.5), "small"), ("D'abord, un diagnostic", T("diagnostic", 152), "accent")]),
 dict(id="k_pourqui", kind="CARD", tpl="lines", src=(153.0, 167.0), kicker="C'est pour qui ?",
      lines=[("Les entrepreneurs digitaux", T("entrepreneurs", 158), "small"), ("Pas le bon moment ? On te le dit", T("moment", 163), "accent")]),
 dict(id="k_controle", kind="CARD", tpl="lines", src=(167.3, 180.8), kicker="Je risque un redressement ?",
      lines=[("Une vraie expatriation derrière", T("vraie", 171.5), "small"), ("Ce qui déclenche les redressements :", T("declenche", 174.5), "small"),
             ("les montages fictifs", T("montage", 176.5), "accent")]),
 dict(id="k_echange", kind="CARD", tpl="phonelist", src=(181.6, 197.4), title="Le fisc peut-il me retrouver ?", app="Notes", kicker="Échange automatique d'informations",
      items=[("Les pays échangent leurs informations", T("echange", 183), "info"), ("Tout est transparent", T("transparent", 187), "warn"),
             ("Seule stratégie viable : 100 % légale", T("legale", 193), "ok")]),
 dict(id="k_loi", kind="CARD", tpl="lines", src=(197.5, 206.0), kicker="Et si la loi change ?",
      lines=[("Une veille permanente", T("veille", 199), "small"), ("Une structure solide et adaptable", T("solide", 201), "accent")]),
 dict(id="k_offshore", kind="CARD", tpl="lines", src=(206.0, 225.2), kicker="Des sociétés offshore ?",
      lines=[("Boîtes aux lettres exotiques", T("boites", 213), "small strike", T("serieuses", 217)), ("Des juridictions sérieuses", T("serieuses", 217), "accent"),
             ("avec une vraie activité derrière", T("activite", 221), "small")]),

 # ---------------------------------------------------------------- 2
 dict(id="ch2", kind="FULL", tpl="chapter", src=(225.3, 228.6), n=2, title="Ton profil"),
 dict(id="k_niveau", kind="CARD", tpl="lines", src=(228.6, 236.9), kicker="À partir de quel niveau ?",
      lines=[("Un certain volume d'activité", T("frais", 229.7), "small"), ("En dessous : pas encore le moment", T("dessous", 232), "accent")]),
 dict(id="k_salarie", kind="CARD", tpl="lines", src=(237.1, 249.2), kicker="Salariée avec un business à côté ?",
      lines=[("Ça change tout", T("change", 239.5), "accent"), ("Des règles précises à respecter", T("regles", 241), "small")]),
 dict(id="k_societe", kind="CARD", tpl="phonelist", src=(249.4, 261.7), title="J'ai déjà une société en France", app="Notes", kicker="Trois options",
      items=[("Transformer", T("transformer", 252), "info"), ("Transférer", T("transferer", 254), "info"), ("Repartir proprement", T("repartir", 254.5), "ok")]),
 dict(id="k_online", kind="CARD", tpl="lines", src=(261.9, 275.0), kicker="Mon activité est 100 % en ligne",
      lines=[("C'est même le profil idéal", T("ideal", 264), "accent"), ("Une vraie liberté de structuration", T("liberte", 270), "small")]),
 dict(id="k_criteres", kind="CARD", tpl="phonelist", src=(275.2, 289.2), title="Ce que la France regarde", app="Notes", kicker="Pas qu'une histoire de jours",
      items=[("Ton foyer", T("foyer", 280), "warn"), ("Ta famille", T("famille", 280.5), "warn"), ("Ton centre de vie économique", T("centre", 281), "warn")]),

 # ---------------------------------------------------------------- 3
 dict(id="ch3", kind="FULL", tpl="chapter", src=(290.3, 292.3), n=3, title="Ta vie"),
 dict(id="k_appart", kind="CARD", tpl="lines", src=(292.4, 298.6), kicker="Garder un appartement en France ?",
      lines=[("Ça dépend de l'usage", T("depend", 292.4), "small"), ("Un pied-à-terre n'est pas forcément un foyer", T("pied", 294.5), "accent"),
             ("Mais il y a des nuances", T("nuances", 297), "small")]),
 dict(id="k_famille", kind="CARD", tpl="lines", src=(304.0, 318.6), kicker="Et ma famille, mes enfants ?",
      lines=[("Souvent LE point qui fait basculer", T("souvent", 306.4), "small"), ("Si ta famille reste…", T("si", 309.4), "small"),
             ("ton centre de vie reste", T("reste", 311), "accent")]),
 dict(id="k_pays", kind="CARD", tpl="lines", src=(319.0, 327.5), kicker="Quel pays choisir ?",
      lines=[("Pas de « meilleur pays »", T("meilleur", 320), "small"), ("Le pays adapté à toi", T("adapte", 321.5), "accent")]),
 dict(id="dubai", kind="SPLIT", tpl="compare", src=(327.6, 339.5), title="Dubaï, l'Eldorado ?",
      left=dict(h="Pour certains profils", tone="gold", at=T("certains", 331), rows=[("Oui", T("oui", 333))]),
      right=dict(h="Pour beaucoup d'autres", tone="ok", at=T("beaucoup", 334.5), rows=[("Un mauvais choix vendu comme une évidence", T("mauvais", 335.5))])),
 dict(id="k_europe", kind="CARD", tpl="lines", src=(339.5, 350.5), kicker="Je peux rester en Europe ?",
      lines=[("Souvent, oui", T("souvent", 341), "accent"), ("Pas besoin d'aller au bout du monde", T("bout", 346), "small")]),
 dict(id="k_retour", kind="CARD", tpl="lines", src=(350.7, 361.0), kicker="Et si je veux revenir en France ?",
      lines=[("Ça s'anticipe", T("anticipe", 352.5), "accent"), ("Une bonne stratégie prévoit la porte de sortie", T("strategie", 355), "small")]),

 # ---------------------------------------------------------------- 4
 dict(id="ch4", kind="FULL", tpl="chapter", src=(363.9, 366.3), n=4, title="Structure et argent"),
 dict(id="ltd", kind="SPLIT", tpl="steps", src=(366.3, 376.2), title="UK LTD ou LLC : deux logiques fiscales", numbered=False,
      items=[("Tes clients", T("clients", 369.5)), ("Ton pays de résidence", T("pays", 371)), ("Ta façon de te rémunérer", T("remunerer", 372.5))],
      foot=("Pas de copier-coller", T("copie", 374))),
 dict(id="k_tva", kind="CARD", tpl="lines", src=(376.4, 387.9), kicker="Et la TVA ?",
      lines=[("Le sujet que tout le monde sous-estime", T("sujet", 378), "small"), ("Gérée dès la conception", T("conception", 384), "accent")]),
 dict(id="k_clients", kind="CARD", tpl="lines", src=(388.2, 401.5), kicker="Facturer mes clients français ?",
      lines=[("Oui, dans la grande majorité des cas", T("oui", 390.3), "accent"), ("Avec des règles de TVA et de facturation", T("regles", 393), "small")]),
 dict(id="k_paye", kind="CARD", tpl="phonelist", src=(401.9, 413.6), title="Comment je me paie ?", app="Notes", kicker="Selon ta structure et ton pays",
      items=[("Salaire", T("salaires", 404), "info"), ("Dividendes", T("dividendes", 404.5), "info"), ("Un mix des deux", T("mix", 405.5), "ok")]),
 dict(id="k_banque", kind="CARD", tpl="lines", src=(413.8, 424.0), kicker="Le compte bancaire ?",
      lines=[("Compliqué à ouvrir seul", T("seul", 416.5), "small"), ("On t'ouvre l'accès aux bons établissements", T("debloque", 419.9), "accent")]),
 dict(id="k_delai", kind="CARD", tpl="lines", src=(424.0, 433.0), kicker="Combien de temps ça prend ?",
      lines=[("Ça dépend du pays et de ta situation", T("depend", 425), "small"), ("Un calendrier clair dès le départ", T("calendrier", 430), "accent")]),

 # ---------------------------------------------------------------- 5
 dict(id="ch5", kind="FULL", tpl="chapter", src=(435.3, 439.5), n=5, title="L'accompagnement"),
 dict(id="tout", kind="SPLIT", tpl="compare", src=(439.8, 447.0), title="Qui fait quoi ?",
      left=dict(h="Fynovates", tone="gold", at=T("prend", 439.9), rows=[("Création, démarches, déclarations", T("creation", 441))]),
      right=dict(h="Toi", tone="ok", at=T("toi", 443.5), rows=[("Tu fournis tes infos, tu valides", T("fournis", 443.8))])),
 dict(id="k_apres", kind="CARD", tpl="lines", src=(447.0, 462.0), kicker="Après la création, je me débrouille ?",
      lines=[("Surtout pas", T("surtout", 449), "small"), ("Notre différence n°1", T("difference", 451), "accent"),
             ("Comptabilité, conformité, suivi dans la durée", T("comptabilite", 454.5), "small")]),
 dict(id="k_frais", kind="CARD", tpl="lines", src=(474.0, 483.0), kicker="Des frais cachés ?",
      lines=[("Non", T("non", 475), "accent"), ("Tu sais ce que tu paies, et pourquoi", T("sais", 476), "small")]),
 dict(id="k_youtube", kind="CARD", tpl="lines", src=(485.8, 499.5), kicker="Pourquoi pas tout seul, avec YouTube ?",
      lines=[("Tu peux…", T("peux", 489.6), "small"), ("mais YouTube ne signe pas tes déclarations", T("youtube", 496.1), "accent")]),
 dict(id="k_honnete", kind="CARD", tpl="lines", src=(499.7, 511.5), kicker="Et si ce n'est pas fait pour moi ?",
      lines=[("« Reste en France pour l'instant »", T("reste", 505), "accent"), ("Notre crédibilité vaut plus qu'une vente forcée", T("credibilite", 507), "small")]),
 dict(id="k_diag", kind="CARD", tpl="phonelist", src=(512.3, 541.8), title="Le diagnostic", app="Notes", kicker="Un échange sur ta situation réelle",
      items=[("Ton activité", T("activite", 532), "info"), ("Ton chiffre d'affaires", T("chiffre", 532.8), "info"), ("Ta vie", T("vie", 533.5), "info"),
             ("Ce qui est possible pour toi", T("possible", 535), "ok"), ("Une vision claire", T("vision", 538.5), "ok")]),
 dict(id="k_contact", kind="CARD", tpl="phonechat", src=(542.3, 549.2), avatar="T", title="Tiziana", sub="Fynovates",
      msgs=[("Toi", "r", "Diagnostic", T("diagnostic", 544.4)), ("Tiziana", "l", "Je te réponds personnellement", T("reponds", 546.4))]),
 dict(id="k_preparer", kind="CARD", tpl="phonelist", src=(549.4, 558.6), title="À préparer", app="Notes", kicker="Rien de compliqué",
      items=[("Ton activité", T("activite", 553), "info"), ("Ton chiffre d'affaires approximatif", T("chiffre", 554), "info"), ("Où tu en es dans ta réflexion", T("ou", 556), "info")]),
 dict(id="k_payant", kind="CARD", tpl="lines", src=(558.6, 569.5), kicker="Le diagnostic est payant ?",
      lines=[("Le premier échange : voir si ça matche", T("premier", 560), "small"), ("Ce qui est gratuit ou non : dit clairement", T("gratuit", 566), "accent")]),
 dict(id="k_pas_sure", kind="CARD", tpl="lines", src=(569.6, 580.0), kicker="Pas sûre de vouloir t'expatrier ?",
      lines=[("C'est le bon moment pour en parler", T("moment", 574.5), "accent"), ("Clarifier avant toute décision", T("clarifier", 578), "small")]),
 dict(id="k_tous", kind="CARD", tpl="lines", src=(580.0, 596.3), kicker="Vous prenez tout le monde ?",
      lines=[("Non", T("non", 585), "accent"), ("Ceux pour qui c'est réellement pertinent", T("pertinent", 592), "small"),
             ("C'est ce qui garantit la qualité du suivi", T("qualite", 594.5), "small")]),
 dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Écris « diagnostic » en message privé", tag="Fynovates · expatriation et structuration internationale"),
]

def load_edl():
    return [tuple(x) for x in json.load(open(os.path.join(HERE, 'build', 'edl.json')))]
