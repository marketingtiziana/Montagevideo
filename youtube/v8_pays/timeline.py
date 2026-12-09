"""Timeline de montage — « Comment choisir ton pays d'expatriation en 2027 ? »

Temps « source » en secondes locales : t=0 <=> 0:14:30 de C028L001_260806BZ - REDUCIDO.mp4
(son : 260806-T001.WAV traité, voir s0806/prep.sh). Style : vidéo de référence (éditorial, serif, mots-clés
en capitales, listes 01/02/03, comparaisons, cartons plein écran francs), couleurs Fynovates.

Structure de sortie : [accroche (intro coupée)] -> [carton titre] -> [corps] -> [écran de fin]
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

FPS = 25
COLD_OPEN = None
HOOK_END = 986.40            # l'accroche (question + anecdote) passe avant le carton titre
TITLE_DUR = 3.4
END_DUR = 9.0
CHAP_WORD = "Critère"
HUD_LABELS = {1: "Stabilité", 2: "Fiscalité", 3: "Banque et devise", 4: "Statut de résident", 5: "Coût de la vie"}

# plans serrés (phrases fortes) et zooms d'emphase (punch-in), en temps source
CLOSE = [(1171.8, 1177.6), (1358.4, 1363.9), (1758.6, 1760.0), (1853.7, 1858.8)]
PUNCH = [964.8, 1043.6, 1075.5, 1148.5, 1175.6, 1193.0, 1210.3, 1319.8, 1360.1, 1408.6, 1458.4, 1485.0, 1525.3,
         1574.0, 1642.2, 1672.4, 1705.0, 1753.1, 1786.0, 1806.6, 1858.4]

R, Lf = 'right', 'left'
G = [
 # ---------------------------------------------------------------- accroche
 dict(id="k_q", kind="CARD", tpl="kw", side=R, src=(957.6, 964.1), kicker="La question qu'on me pose le plus", big="Le *meilleur* pays ?", size=104),
 dict(id="k_mauvaise", kind="CARD", tpl="kstack", side=R, src=(964.2, 970.3), kicker="C'est la mauvaise question",
      lines=[("Le meilleur pays sur le papier…", 965.9), ("… peut devenir ton *pire cauchemar*", 967.4, "accent")]),
 dict(id="anecdote", kind="FULL", tpl="rcompare", src=(970.5, 986.3), kicker="Ce que j'ai vu", title="Le pays « parfait »… deux ans plus tard",
      left=dict(k="Au départ", h="0 % d'impôt", t=972.6, rows=[("Le pays parfait sur le papier", 973.4, "ok")]),
      right=dict(k="Deux ans plus tard", h="Retour épuisés", t=977.0,
                 rows=[("Un compte bancaire bloqué", 980.3, "no"), ("Une loi fiscale changée du jour au lendemain", 982.5, "no")])),
 dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="Fynovates · Expatriation", title="Comment choisir ton pays d'expatriation", year="EN 2027"),

 # ---------------------------------------------------------------- annonce
 dict(id="k_classement", kind="CARD", tpl="kw", side=R, src=(986.5, 992.0), kicker="Aujourd'hui", big="Pas de *classement*",
      sub="On va faire mieux.", t_sub=991.3, size=92),
 dict(id="methode", kind="CARD", tpl="rlist", side=R, src=(992.1, 1029.9), kicker="Choisir ton pays d'expatriation en 2027", title="La méthode : *5 critères*, dans le bon ordre",
      items=[("Fiscalité, visa, coût de la vie", "Oui, mais pas seulement", 1012.9),
             ("Les 2 critères que tout le monde oublie", "Ceux qui font toute la différence", 1016.1),
             ("2 techniques de terrain", "Pour auditer un pays toi-même avant d'y mettre les pieds", 1021.7)], dim=False),

 # ---------------------------------------------------------------- critère 1
 dict(id="ch1", kind="FULL", tpl="chapter", src=(1033.3, 1037.0), n=1, title="La stabilité politique et juridique", sub="Et ce n'est pas la fiscalité."),
 dict(id="k_socle", kind="CARD", tpl="kw", side=Lf, src=(1040.0, 1045.2), kicker="Pas le critère le plus sexy, mais", big="Le *socle*", sub="de tout le reste", t_sub=1044.0, size=120),
 dict(id="k_piege", kind="CARD", tpl="kstack", side=Lf, src=(1045.3, 1051.0), kicker="Un pays instable",
      lines=[("Ta belle optimisation", 1047.0), ("→ un *piège*", 1049.6, "big accent")]),
 dict(id="k_deux", kind="CARD", tpl="rlist", side=R, src=(1051.9, 1058.2), kicker="Concrètement", title="La stabilité, c'est *deux choses*",
      items=[("La stabilité politique", "", 1055.4), ("La stabilité juridique", "", 1056.2)], dim=False),
 dict(id="lt_name", kind="LT", tpl="lowerthird", src=(1058.5, 1066.0), name="Tiziana", role="Fondatrice · Fynovates"),
 dict(id="k_depart", kind="CARD", tpl="kw", side=R, src=(1068.1, 1077.3), kicker="Zone de conflit · sanctions internationales", big="Départ *précipité*", size=88),
 dict(id="k_vends", kind="CARD", tpl="kstack", side=R, src=(1077.5, 1084.6), kicker="Quand tu pars précipitamment",
      lines=[("Tu vends mal", 1079.8, "no"), ("Tu liquides mal", 1080.7, "no"), ("Tu perds de la valeur", 1082.0, "no")]),
 dict(id="k_malaisie", kind="CARD", tpl="kstack", side=Lf, src=(1084.9, 1100.2), kicker="Exemple · la Malaisie, souvent citée en modèle",
      lines=[("Une diplomatie *non alignée*", 1090.9), ("Un risque de disruption *faible*", 1097.3)],
      note="Pas sans tension pour autant : différends territoriaux en mer de Chine méridionale.", t_note=1098.0),
 dict(id="k_juridique", kind="CARD", tpl="kw", side=R, src=(1100.3, 1108.6), kicker="Ensuite", big="Stabilité *juridique*",
      sub="Les règles du jeu changent-elles tous les deux ans ?", t_sub=1106.0, size=84),
 dict(id="thai", kind="FULL", tpl="rtimeline", src=(1108.8, 1121.2), kicker="Exemple · la Thaïlande", title="Des règles qui ont bougé *plusieurs fois*",
      events=[("2024", "Revenus étrangers rapatriés : *imposables*", 1112.4), ("Juillet 2024", "Exemption de visa : 30 → *60 jours*", 1115.6),
              ("Août 2026", "Visa DTV : conditions *durcies*", 1117.4), ("Septembre 2026", "Exemption de visa : retour à *30 jours*", 1118.7)],
      note="thailawonline.com · nationthailand.com · thailand.prd.go.th (2024-2026)", t_note=1110.0),
 dict(id="k_cout", kind="CARD", tpl="kw", side=Lf, src=(1121.5, 1131.2), kicker="Sur 5 ou 10 ans, l'imprévisibilité a", big="Un coût *réel*", size=104),
 dict(id="doc_histo", kind="FULL", tpl="rdoc", src=(1136.2, 1151.0), kicker="Mon conseil pratique", title="Avant le taux d'imposition…",
      sub="Regarde l'historique législatif du pays sur *5 ans*.", doc="Historique législatif", doc_sub="5 dernières années",
      rows=[("Des changements rétroactifs ?", 1141.7), ("Des annonces contradictoires ?", 1145.6)], stamp=("Méfiance", 1148.4)),

 # ---------------------------------------------------------------- critère 2
 dict(id="ch2", kind="FULL", tpl="chapter", src=(1162.1, 1165.2), n=2, title="La fiscalité", sub="La stabilité vaut plus que le taux."),
 dict(id="k_contre", kind="CARD", tpl="kw", side=R, src=(1165.3, 1171.4), kicker="De tout ce que tu vois sur YouTube", big="À *contre-courant*", size=96),
 dict(id="k_taux", kind="CARD", tpl="kstack", side=R, src=(1171.8, 1178.0), kicker="Le critère principal",
      lines=[("Le taux d'imposition", 1171.8, "strike", 1173.6), ("La *pérennité* du taux", 1175.6, "accent ok")]),
 dict(id="ch_taux", kind="FULL", tpl="rchart", src=(1178.1, 1200.5), kicker="Je m'explique", title="0 % sous pression, ou 10 % *stable* ?",
      series=[dict(k="Pays à 0 % dans le viseur", label="Les règles *se durciront*", t=1179.4, color="#FF7A7F", w=4,
                   pts=[(0, .06), (.42, .06), (.5, .3), (.62, .34), (.7, .58), (1, .62)], lab_at=(1100, 120), dur=2.2),
              dict(k="Flat tax à 10 % depuis 15 ans", label="Stable, *assumée*, durable", t=1186.3, color="#A99FFF", w=6,
                   pts=[(0, .38), (1, .38)], lab_at=(1100, 262), dur=1.6)],
      yticks=[(.06, "0 %"), (.38, "10 %")], foot=("Le second est *souvent le meilleur choix*.", 1192.2),
      note="Illustration. Exemple de stabilité : la Bulgarie, 10 % d'IS depuis 2007 et 10 % d'IR depuis 2008 (Deloitte, 2026).", note_tag="Illustration", t_note=1189.0),
 dict(id="k_sable", kind="CARD", tpl="kw", side=Lf, src=(1205.4, 1211.4), kicker="Les règles se durciront, et toi…", big="Bâti sur du *sable*", size=96, t=1209.2),
 dict(id="k_budget", kind="CARD", tpl="kstack", side=Lf, src=(1211.6, 1224.8), kicker="Un piège plus discret",
      lines=[("Les pays en difficulté *budgétaire*", 1213.7), ("Qui regardent-ils en premier ?", 1219.5, "small"), ("Les résidents étrangers *fortunés*", 1221.7)]),
 dict(id="k_volatil", kind="CARD", tpl="kw", side=Lf, src=(1224.9, 1232.4), kicker="C'est ce qu'on appelle la", big="Volatilité *fiscale*",
      sub="Ton économie d'impôt devient une provision pour risque.", t_sub=1227.8, size=88,
      note="Ex. récents : Maurice (tranche à 35 % pour les hauts revenus), le Costa Rica (projet de loi 25.796).", note_tag="Exemples", t_note=1229.0),
 dict(id="q_fisc", kind="CARD", tpl="rlist", side=R, src=(1232.6, 1260.2), kicker="Analyser la fiscalité d'un pays", title="Pose-toi *3 questions*",
      items=[("Quel est le taux réel sur mes types de revenus ?", "Dividendes, plus-values, crypto… jamais le même traitement", 1238.8),
             ("Une convention fiscale avec les pays de tes clients et de tes actifs ?", "", 1250.1)]),
 dict(id="q_fisc3", kind="CARD", tpl="rlist", side=R, src=(1260.3, 1277.6), n0=3, title="Un régime *stable et assumé*…",
      items=[("… intégré au modèle économique du pays ?", "Ou une promotion temporaire pour attirer du monde ?", 1261.9)]),
 dict(id="cmp_fisc", kind="FULL", tpl="rcompare", src=(1277.7, 1287.6), title="Quelle fiscalité ?",
      left=dict(k="Modérée et solide", h="Elle *protège*", t=1277.8, rows=[("ton patrimoine", 1280.0, "ok")]),
      right=dict(k="Spectaculaire et fragile", h="Elle *met en danger*", t=1281.7, rows=[("ton patrimoine", 1286.5, "no")])),

 # ---------------------------------------------------------------- critère 3
 dict(id="ch3", kind="FULL", tpl="chapter", src=(1295.0, 1301.7), n=3, title="La banque et la devise", sub="Le critère le plus oublié."),
 dict(id="k_effondre", kind="CARD", tpl="kstack", side=R, src=(1302.0, 1321.0), kicker="La meilleure fiscalité du monde ne sert à rien si…",
      lines=[("ta banque locale est *fragile*", 1306.7), ("l'État peut *bloquer* tes transferts", 1309.4), ("la monnaie perd *20 %* en un an", 1314.0),
             ("Tout ton montage s'effondre.", 1318.8, "accent")], size=46),
 dict(id="v_banques", kind="CARD", tpl="rlist", side=Lf, src=(1321.4, 1338.4), kicker="Trois choses à vérifier", title="La solidité des banques",
      items=[("Des banques locales saines ?", "", 1326.5), ("Un compte ouvert sans 6 mois de parcours du combattant ?", "Pour un entrepreneur international", 1331.0)], dim=False),
 dict(id="k_capitaux", kind="CARD", tpl="kw", side=R, src=(1338.6, 1358.2), kicker="02 · Le point critique", big="Contrôle des *capitaux*", size=82,
      sub="Des sorties d'argent restreintes du jour au lendemain : ton argent est à toi, mais tu ne peux pas le bouger.", t_sub=1346.2,
      note="Exemples historiques : Chypre (2013), Grèce (2015), Argentine, Liban.", note_tag="Exemples", t_note=1350.0),
 dict(id="prison", kind="FULL", tpl="rquote", src=(1358.4, 1365.6), kicker="C'est ce que j'appelle", icon="vault", size=120, y=380,
      lines=[("La *prison dorée.*", 1359.8)], sub=("Pas d'impôt, mais un *capital captif*.", 1361.1), sub_y=620),
 dict(id="ch_fx", kind="FULL", tpl="rchart", src=(1365.8, 1384.0), kicker="Enfin, la devise", title="Une *taxe cachée* permanente",
      series=[dict(k="Ton économie d'impôt", label="Effacée par une dévaluation de *20 %*", t=1374.5, color="#A99FFF", w=6,
                   pts=[(0, .82), (.2, .8), (.38, .83), (.5, .74), (.62, .7), (.74, .56), (.86, .52), (1, .42)], lab_at=(560, 330), dur=2.6,
                   marks=[dict(x=1, y=.42, y0=.82, txt="−20 %", t=1379.2)])],
      foot=("Monnaie instable = exonération effacée.", 1380.5), note="Illustration : évolution d'une monnaie locale face à l'euro.", t_note=1376.0),
 dict(id="k_regle", kind="CARD", tpl="kstack", side=Lf, src=(1384.1, 1395.3), kicker="La règle simple",
      lines=[("Revenus et épargne : en *devises fortes*", 1385.5), ("Euro, dollar", 1389.2, "small"), ("Monnaie locale : les dépenses du quotidien", 1390.5, "small")]),
 dict(id="k_transp", kind="CARD", tpl="kw", side=R, src=(1395.5, 1415.3), kicker="Dernière chose sur ce critère", big="La *transparence*", size=88,
      sub="Avec l'échange automatique d'informations bancaires, ta banque communique : ta résidence fiscale doit être *réelle et incontestable*.", t_sub=1399.0,
      note="Norme commune de déclaration (CRS) de l'OCDE : plus de 110 juridictions.", t_note=1402.0),

 # ---------------------------------------------------------------- critère 4
 dict(id="ch4", kind="FULL", tpl="chapter", src=(1423.9, 1427.6), n=4, title="Ton statut de résident", sub="Présence physique ne veut pas dire statut solide."),
 dict(id="k_distinct", kind="CARD", tpl="kstack", side=R, src=(1427.7, 1437.8), kicker="La distinction que personne ne fait",
      lines=[("Être *physiquement* dans un pays", 1431.2), ("Être *légalement* installé", 1433.0, "eq")]),
 dict(id="visa1", kind="CARD", tpl="rlist", side=Lf, src=(1438.1, 1459.6), kicker="Les 3 familles de visa", title="Le visa *nomade*",
      items=[("Le plus simple, le plus agile", "Souvent : un numéro fiscal, un bail", 1441.9),
             ("Souvent, pas de résidence permanente", "Tu es toléré, mais pas installé", 1448.3)], dim=False,
      note="Dans beaucoup de pays seulement : en Espagne, le visa nomade compte pour la résidence longue durée (loi 28/2022).", t_note=1452.9),
 dict(id="visa2", kind="CARD", tpl="rlist", side=Lf, src=(1460.3, 1476.5), n0=2, title="Le visa *investisseur*",
      items=[("Du capital engagé dans le pays", "En échange : une stabilité bien supérieure", 1462.3)],
      note="Quand il existe encore : l'Espagne a supprimé son « golden visa » (avril 2025), le Portugal en a retiré l'immobilier (2023), Andorre a relevé ses seuils (2026).",
      note_tag="À jour", t_note=1466.5),
 dict(id="visa3", kind="CARD", tpl="rlist", side=Lf, src=(1476.6, 1490.4), n0=3, title="Le *vrai business*",
      items=[("Une activité réelle, avec de la substance économique", "Souvent le meilleur ancrage : un statut qui repose sur du tangible", 1476.7)]),
 dict(id="k_long", kind="CARD", tpl="kw", side=R, src=(1490.7, 1503.7), kicker="Dès le premier jour", big="Le *long terme*", size=104,
      sub="Ce pays peut-il un jour devenir vraiment le tien ?", t_sub=1499.3),
 dict(id="cmp_pass", kind="FULL", tpl="rcompare", src=(1503.8, 1522.0), title="Invité permanent, ou futur citoyen ?",
      left=dict(k="Certaines régions · notamment en Asie", h="Un invité *permanent*", t=1503.9,
                rows=[("20 ans sans résidence définitive ni nationalité", 1507.9, "no")]),
      right=dict(k="D'autres · notamment en Amérique latine", h="Un chemin vers le *passeport*", t=1515.4,
                 rows=[("Une naturalisation plus accessible", 1517.8, "ok")]),
      note="Conditions qui évoluent : l'Argentine a durci l'accès à la nationalité (DNU 366/2025).", t_note=1517.0),
 dict(id="k_pass2", kind="CARD", tpl="kw", side=R, src=(1522.8, 1527.9), kicker="Un deuxième passeport", big="L'assurance *ultime*", sub="de ton indépendance", t_sub=1525.3, size=96),
 dict(id="doc_titre", kind="FULL", tpl="rdoc", src=(1528.0, 1543.3), kicker="Le test est simple", title="Ton titre de séjour…",
      doc="Titre de séjour", doc_sub="Résident · renouvellement", sub="… ou dans 5 ans, une porte fermée au nez, après avoir *tout investi* sur place ?",
      rows=[("Renouvelable de plein droit ?", 1530.2), ("Révocable dans 5 ans ?", 1534.7)]),

 # ---------------------------------------------------------------- critère 5
 dict(id="ch5", kind="FULL", tpl="chapter", src=(1560.3, 1564.3), n=5, title="Le coût de la vie", sub="Mais pas comme on te le présente d'habitude."),
 dict(id="k_ratio", kind="CARD", tpl="kw", side=R, src=(1564.4, 1576.0), kicker="La bonne question", big="Le *ratio*", size=130,
      sub="Qu'est-ce que j'obtiens pour ce que je paie ?", t_sub=1567.6),
 dict(id="cmp_dxb", kind="FULL", tpl="rcompare", src=(1576.1, 1598.3), kicker="L'exemple parfait", title="Dubaï ou Kuala Lumpur ?",
      left=dict(k="Dubaï", h="0 % d'impôt sur le revenu", t=1580.4,
                rows=[("Un coût de la vie élevé", 1582.6, "no"), ("La consommation ostentatoire", 1584.3, "no"), ("On y gagne plus… on y épargne moins", 1588.6, "no")]),
      right=dict(k="Kuala Lumpur", h="Un très haut niveau de vie", t=1592.9,
                 rows=[("Pour une fraction du coût", 1596.4, "ok"), ("Un écart que tu peux réinvestir", 1597.0, "ok")]),
      note="Fiscalité des Émirats : pas d'impôt sur le revenu des personnes physiques (PwC Tax Summaries). Coût de la vie : ordre de grandeur.", t_note=1581.0),
 dict(id="k_excedent", kind="CARD", tpl="kstack", side=Lf, src=(1598.4, 1606.0), kicker="L'excédent",
      lines=[("Réinvesti dans ton *activité*", 1599.5), ("et ton *patrimoine*", 1602.2), ("au lieu de le brûler en train de vie", 1603.4, "small")]),
 dict(id="sec_terrain", kind="FULL", tpl="section", src=(1610.0, 1614.4), big="+2", kick="Promis au début", title="Deux techniques de terrain"),
 dict(id="ticket", kind="CARD", tpl="receipt", side=R, src=(1614.5, 1643.4), kicker="Technique 1 · le ticket de caisse", y=120,
      title="Panier type", sub="Toujours le même", t_tot=1630.1,
      rows=[("Loyer · 2 pièces correct", "…", 1620.1), ("Courses de la semaine", "…", 1622.4), ("Un repas au restaurant", "…", 1623.9),
            ("Assurance santé", "…", 1626.0), ("École (si enfants)", "…", 1628.0)], tot=("Pays A · B · C", "poste par poste"),
      foot=("Les *vrais prix*, demandés à de vrais résidents.", 1637.5)),
 dict(id="balade", kind="CARD", tpl="rlist", side=Lf, src=(1644.3, 1675.0), n0=2, kicker="Technique 2", title="La *balade vidéo*",
      items=[("Des vidéos de marche filmées", "Sur YouTube, dans les quartiers où tu vivrais", 1648.3),
             ("Sans filtre, sans marketing", "Rues, trottoirs, propreté, ambiance, sécurité", 1657.3),
             ("30 min de visionnage", "t'en apprennent plus que 10 comptes Instagram d'expatriés", 1667.5)]),
 dict(id="k_sante", kind="CARD", tpl="kw", side=R, src=(1676.2, 1690.5), kicker="Ce qu'on oublie à 30 ans et qu'on regrette à 50", big="La *santé*", size=130),
 dict(id="cmp_sante", kind="FULL", tpl="rcompare", src=(1690.6, 1706.0), title="Voir un spécialiste",
      left=dict(k="Bangkok · Kuala Lumpur", h="En quelques *jours*", t=1690.7, rows=[("Dans le privé, avec des spécialistes de classe mondiale", 1694.8, "ok")]),
      right=dict(k="En Europe", h="Parfois *plusieurs mois*", t=1698.8, rows=[("D'attente, selon la spécialité", 1699.8, "no")]),
      foot=("Pour un dirigeant : un critère de continuité d'activité.", 1701.2),
      note="Délais variables selon la spécialité et le territoire ; l'accès rapide se fait dans le secteur privé, et a un coût.", t_note=1696.0),

 # ---------------------------------------------------------------- synthèse
 dict(id="recap", kind="FULL", tpl="recap", src=(1710.2, 1722.6), kicker="Maintenant, remets tout ensemble", title="Les 5 critères",
      steps=[("Stabilité", 1713.5), ("Fiscalité pérenne", 1714.5), ("Banque solide", 1716.4), ("Statut sécurisé", 1717.4), ("Ratio coût / qualité de vie", 1719.0)]),
 dict(id="k_toi", kind="CARD", tpl="kw", side=R, src=(1727.1, 1736.6), kicker="Le classement final dépend d'une variable qu'aucune vidéo ne peut connaître", big="*Toi.*", size=170, t=1734.6),
 dict(id="cmp_cr", kind="FULL", tpl="rcompare", src=(1736.7, 1758.4), kicker="Exemple concret", title="Le Costa Rica",
      left=dict(k="Pour une famille", h="Une destination *exceptionnelle*", t=1738.5, rows=[("Nature, cadre de vie", 1741.5, "ok")]),
      right=dict(k="Pour un entrepreneur solo", h="Probablement une *erreur stratégique*", t=1743.0,
                 rows=[("Besoin de networking, d'événements, d'un écosystème d'affaires", 1745.2, "no")]),
      foot=("Même pays, deux verdicts opposés.", 1754.5),
      note="À surveiller : projet de loi 25.796 (2026) sur l'imposition des revenus passifs de source étrangère.", note_tag="À surveiller", t_note=1746.0),
 dict(id="q_best", kind="FULL", tpl="rquote", src=(1758.6, 1772.1), size=88, y=300,
      lines=[("Le meilleur pays *n'existe pas.*", 1758.8, "br")],
      sub=("Il existe un meilleur pays pour *ton activité, ta famille, ton horizon de temps et ta tolérance au risque*.", 1764.7), sub_y=560),
 dict(id="k_sortie", kind="CARD", tpl="kw", side=Lf, src=(1772.2, 1791.0), kicker="La pièce que cette vidéo ne peut pas traiter", big="Ta sortie de *France*", size=84,
      sub="Mal préparée : tu risques de rester fiscalement français à l'autre bout du monde. *Le pire des deux mondes.*", t_sub=1778.0,
      note="Art. 4 B du CGI : foyer ou séjour principal, activité principale ou centre des intérêts économiques (un seul suffit).", note_tag="Légifrance", t_note=1781.0),
 dict(id="k_vacances", kind="CARD", tpl="kw", side=R, src=(1793.1, 1803.8), kicker="Choisir son pays d'expatriation, ce n'est pas", big="Des *vacances*", sub="avec un bonus fiscal", t_sub=1801.3, size=110, t=1800.5),
 dict(id="q_archi", kind="FULL", tpl="rquote", src=(1803.9, 1814.8), kicker="Ce que je veux que tu retiennes", size=92, y=330,
      lines=[("Une décision", 1804.0), ("d'*architecture de vie.*", 1806.5)],
      sub=("Avec une *méthode*, pas avec un coup de cœur ou une vidéo virale.", 1809.3), sub_y=640),
 dict(id="cta", kind="CARD", tpl="rcta", side=R, src=(1815.1, 1853.4), kicker="Réserve un appel avec mon équipe", title="Ta situation au filtre des *5 critères*",
      items=[("Ton activité, tes revenus, ta famille, tes contraintes", 1831.5), ("Les pays réellement compatibles avec ton profil", 1841.5),
             ("La structure adaptée", 1845.3), ("Les étapes dans le bon ordre, sortie de France comprise", 1847.0)],
      btn="Lien dans la description", t_btn=1823.4, y=150),
 dict(id="k_fin", kind="CARD", tpl="kw", side=R, src=(1853.7, 1859.4), kicker="Ton expatriation, tu ne la choisis qu'une fois", big="Autant la choisir *bien*", size=86, t=1857.9),

 dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Ton expatriation, autant la choisir bien."),
]

def load_edl():
    return [tuple(x) for x in json.load(open(os.path.join(HERE, 'build', 'edl.json')))]
