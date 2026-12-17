"""Timeline de montage — vidéo 100 % motion design « LLC : choisir selon ta résidence, pas selon la mode ».

Les temps sont ceux de la narration assemblée (build/lines.json, voix ElevenLabs « Kael », générée par tts.py).
Chaque apparition est accrochée à un mot du script : at('S09', 'deuxième') = début de ce mot dans la réplique S09.
"""
import json, os
from icons import ICO
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 25
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Chapitre"
HUD_LABELS = {1: "Le piège de la mode", 2: "Ce qu'est une LLC", 3: "Ta résidence", 4: "Les erreurs", 5: "La méthode"}
COLD_OPEN = (0, 0)

_L = json.load(open(os.path.join(HERE, 'build', 'lines.json'))) if os.path.exists(os.path.join(HERE, 'build', 'lines.json')) else dict(lines=[])
_W = json.load(open(os.path.join(HERE, 'words_flat.json'))) if os.path.exists(os.path.join(HERE, 'words_flat.json')) else []
LN = {l['id']: l for l in _L['lines']}

def s(lid): return LN[lid]['s']
def e(lid): return LN[lid]['e']
def at(lid, word=None, k=0):
    """Début du k-ième mot de la réplique contenant `word` (sans casse ni ponctuation)."""
    if word is None: return s(lid)
    ws = [w for w in _W if w['line'] == lid and word.lower() in w['w'].lower()]
    if not ws: raise KeyError(f'{lid}: « {word} » introuvable')
    return ws[min(k, len(ws) - 1)]['s']
def span2(a, b, pre=.25, post=.35): return (round(s(a) - pre, 2), round(e(b) + post, 2))

PUNCH = []
G = []
if LN:
    PUNCH = [at('S01', 'LLC'), at('S03', 'pourquoi'), at('S22', 'non'), at('S36', 'magie'), at('S45', 'automatiquement'), at('S58', 'tout')]
    G = [
     dict(id="multiply", kind="FULL", tpl="multiply", src=(0.0, e('S02') + .3), t0=0.15, t1=at('S02', 'miracle'), t_word=at('S01', 'LLC'),
          kicker="Tout le monde parle de", word="LLC", sub="La « solution miracle » ?", t_sub=at('S02', 'solution')),
     dict(id="k_pourquoi", kind="CARD", tpl="lines", src=(s('S03') - .1, e('S03') + .25), kicker="Mais combien savent",
          lines=[("pourquoi ils en ont une ?", at('S03', 'pourquoi'), "accent")], size=86),
     dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="Structure juridique · Résidence fiscale", title="LLC : le piège de la mode"),
     dict(id="k_reflexe", kind="CARD", tpl="lines", src=span2('S04', 'S05'), kicker="Le réflexe le plus répandu",
          lines=[("« Tout le monde a une LLC…", at('S04', 'tout')), ("… donc j'en veux une »", at('S04', 'donc'), "small"),
                 ("Choisir selon ta résidence", at('S05', 'résidence'), "accent"), ("pas selon la mode", at('S05', 'mode'), "small strike", at('S05', 'mode') + .4)]),
     dict(id="k_info", kind="CARD", tpl="lines", src=span2('S06', 'S06'), kicker="Avant de commencer",
          lines=[("Vidéo informative", at('S06', 'informative')), ("Pas un conseil juridique ou fiscal personnalisé", at('S06', 'remplace'), "small")], size=58),

     dict(id="ch1", kind="FULL", tpl="chapter", src=span2('S07', 'S07', .3, .3), n=1, title="Le piège de la mode"),
     dict(id="feed", kind="FULL", tpl="comments", src=(s('S08') - .2, e('S10') + .3), kicker="Le scénario est presque toujours le même",
          quote="« Dans quel État américain je l'ouvre ? »",
          post="J'ai ouvert ma LLC en ligne en quelques jours. Meilleure décision de l'année.",
          comments=[("Thomas", "Tu l'as ouverte dans quel État ?", at('S09', 'deuxième')), ("Inès", "Je fais pareil la semaine prochaine !", at('S09', 'ami')),
                    ("Hugo", "Delaware ou Wyoming ?", at('S10', 'vite')), ("Léa", "Tout le monde en a une, maintenant.", at('S10', 'dans'))],
          count="La question qui a disparu", t_count=at('S10', 'question'), warn="« Est-ce que c'est adapté à ma situation ? »", t_warn=at('S10', 'adapté')),
     dict(id="k_mime", kind="CARD", tpl="lines", src=span2('S11', 'S11'), kicker="Le mimétisme entrepreneurial",
          lines=[("On copie la structure…", at('S11', 'copie')), ("… sans copier la situation", at('S11', 'sans'), "accent")]),
     dict(id="k_engage", kind="CARD", tpl="lines", src=span2('S12', 'S12'), kicker="Une structure juridique engage",
          lines=[("Ta fiscalité", at('S12', 'fiscalité')), ("Tes obligations déclaratives", at('S12', 'obligations')),
                 ("Ta responsabilité", at('S12', 'responsabilité')), ("Pendant des années", at('S12', 'années'), "accent small")]),
     dict(id="k_copie", kind="CARD", tpl="lines", src=span2('S13', 'S13'), kicker="La personne que tu copies",
          lines=[("n'a pas ta résidence", at('S13', 'résidence'), "small"), ("ni ton activité", at('S13', 'activité'), "small"), ("ni tes clients", at('S13', 'clients'), "small warn")]),

     dict(id="ch2", kind="FULL", tpl="chapter", src=span2('S14', 'S14', .3, .3), n=2, title="Ce qu'une LLC est réellement"),
     dict(id="irs", kind="FULL", tpl="macbook", src=span2('S15', 'S15'),
          pages=[dict(img="irs_smllc.png", crop=(240, 380, 2700, 1560), url="irs.gov", t=s('S15'), tab="Single member limited liability companies | Internal Revenue Service",
                      marks=[((300, 480, 1790, 570), at('S15', 'Limited')), ((885, 696, 1990, 745), at('S15', 'société'))],
                      source="Source : irs.gov · « Single member limited liability companies » (« an entity created by state statute »)")]),
     dict(id="usa", kind="FULL", tpl="mapfly", src=span2('S16', 'S16'), kicker="Droit des États", title="Une loi par État",
          cam=[(None, -98.0, 39.0, 900), (at('S16', 'chaque'), -95.0, 40.0, 1250)], hl=["840"],
          pins=[("Delaware", -75.5, 39.0, at('S16', 'chaque'), True), ("Wyoming", -107.5, 43.0, at('S16', 'propre'), True)],
          cards=[dict(h="Pas de droit fédéral unique", v="Chaque État a sa propre loi", t=at('S16', 'chaque')),
                 dict(h="Et aussi", v="Ses propres frais, ses formalités", t=at('S16', 'frais'))]),
     dict(id="tree", kind="FULL", tpl="tree", src=span2('S17', 'S18'), kicker="Côté fiscal américain", title="Une classification par défaut",
          t_root=at('S17', 'statut'), root_k="Pour l'IRS", root="LLC",
          leaves=[dict(k="1 associé", v="Entité « disregarded »", s="L'IRS regarde directement le propriétaire", t=at('S17', 'associé'), tone="ok"),
                  dict(k="2 associés ou plus", v="Société de personnes", s="Partnership, par défaut", t=at('S18', 'plusieurs')),
                  dict(k="Sur option", v="Société de capitaux", s="Election via le formulaire 8832", t=at('S18', 'choisir'), tone="warn")],
          verify="IRS : SMLLC disregarded par défaut, multi-membres = partnership, option corporation via Form 8832 (irs.gov, 27/07/2026)"),
     dict(id="shell", kind="FULL", tpl="double", src=span2('S19', 'S19'), kicker="Retiens bien cette idée", title="Une coquille juridique",
          coin="LLC", t_coin=at('S19', 'coquille'),
          left=dict(k="Regard 1", n="Les États-Unis", s="Leur propre classification", t=at('S19', 'dépend')),
          right=dict(k="Regard 2", n="Ton pays", s="Sa propre analyse", t=at('S19', 'chaque')),
          stamp="Deux lectures possibles", t_stamp=at('S19', 'regarde'), arrow="Lecture"),
     dict(id="vs", kind="FULL", tpl="vs", src=span2('S20', 'S21'), t_neq=at('S20', 'confondre'),
          left=dict(icon=ICO['building'], k="Structure juridique", v="Où la société est immatriculée", s="Exemple : le Wyoming", t=at('S20', 'structure')),
          right=dict(icon=ICO['person'], k="Résidence fiscale", v="Là où tu vis réellement", s="Ton foyer, ton activité, tes intérêts", t=at('S20', 'résidence')),
          foot=("Créer une société ≠ déménager fiscalement", at('S21', 'déménager'))),
     dict(id="k_non", kind="CARD", tpl="lines", src=span2('S22', 'S22'), kicker="Donc non",
          lines=[("Pas automatiquement non imposable", at('S22', 'automatiquement'), "accent"),
                 ("Pas d'impôt fédéral US…", at('S22', 'impôt')), ("… ≠ pas d'impôt chez toi", at('S22', 'réclamer'), "warn small")], size=58,
          verify="IRS : non-résident imposé aux US sur l'ECI et les revenus FDAP de source US ; aucun effet sur l'impôt du pays de résidence"),

     dict(id="ch3", kind="FULL", tpl="chapter", src=span2('S23', 'S23', .3, .3), n=3, title="Le facteur que tout le monde oublie : ta résidence"),
     dict(id="monde", kind="FULL", tpl="mapfly", src=span2('S24', 'S24'), kicker="Le cœur du sujet", title="Une même LLC, des résultats opposés",
          cam=[(None, 20.0, 35.0, 420), (at('S24', 'même'), 25.0, 35.0, 520)], hl=["250", "784"],
          pins=[("France", 2.35, 46.6, at('S24', 'LLC'), True), ("Europe", 13.4, 52.5, at('S24', 'résultats'), False),
                ("Émirats", 54.4, 24.4, at('S24', 'radicalement'), True)],
          cards=[dict(h="Ce qui change tout", v="L'endroit où tu es résident fiscal", t=at('S24', 'résident'))]),
     dict(id="cas1", kind="FULL", tpl="mapfly", src=span2('S25', 'S28'), kicker="Cas n°1", title="Résident fiscal français",
          cam=[(None, 10.0, 46.0, 900), (at('S25', 'français'), 2.4, 46.6, 3600), (at('S28', 'Lyon'), 4.8, 45.8, 7000)], hl=["250"],
          pins=[("France", 2.35, 46.6, at('S25', 'français'), True), ("Lyon", 4.84, 45.76, at('S28', 'Lyon'), False)],
          cards=[dict(h="Règle", v="Imposé sur ses revenus mondiaux", s="La LLC ne fait pas sortir de ce cadre", t=at('S26', 'mondiaux')),
                 dict(h="Sa propre analyse", v="La France compare la LLC aux sociétés françaises", s="Conclusion pas forcément identique à celle des États-Unis", t=at('S27', 'compare')),
                 dict(h="Direction depuis Lyon", v="Direction effective, établissement en France", s="La question peut se poser", t=at('S28', 'direction'), tone="warn")],
          verify="art. 4 A / 4 B CGI ; méthode de qualification : CE 24/11/2014 n°363556 « Artemis » (general partnership) ; BOI-INT-CVB-USA-10-20 ; siège de direction effective : BOI-IS-CHAMP-60-10-20"),
     dict(id="cas2", kind="FULL", tpl="mapfly", src=span2('S29', 'S30'), kicker="Cas n°2", title="Résident d'un autre pays européen",
          cam=[(None, 4.0, 47.0, 3000), (at('S29', 'européen'), 12.0, 50.0, 1900)], hl=["276", "724", "056", "380", "528"],
          pins=[("Allemagne", 13.4, 52.5, at('S29', 'européen'), False), ("Espagne", -3.7, 40.4, at('S30', 'classification'), False),
                ("Italie", 12.5, 41.9, at('S30', 'anti-abus'), False)],
          cards=[dict(h="Chaque pays", v="Ses règles de classification", t=at('S30', 'classification')),
                 dict(h="Et", v="Ses dispositifs anti-abus", t=at('S30', 'anti-abus')),
                 dict(h="Attention", v="Ce qui fonctionne ici peut être requalifié là", t=at('S30', 'requalifié'), tone="warn")],
          verify="pays cités à titre d'illustration, sans règle propre affichée"),
     dict(id="cas3", kind="FULL", tpl="mapfly", src=span2('S31', 'S33'), kicker="Cas n°3", title="Réellement résident aux Émirats",
          cam=[(None, 20.0, 40.0, 1900), (at('S31', 'Émirats'), 54.4, 24.4, 4200)], hl=["784"],
          pins=[("Émirats", 54.4, 24.4, at('S31', 'Émirats'), True)],
          cards=[dict(h="Réellement", v="Des critères vérifiables", s="Temps sur place, logement, centre des intérêts", t=at('S32', 'critères')),
                 dict(h="Particuliers", v="Pas d'impôt sur les salaires ni les revenus d'investissement", t=at('S33', 'salaires'), tone="ok"),
                 dict(h="Sociétés", v="Impôt sur les sociétés depuis 2023", t=at('S33', '2023')),
                 dict(h="La vraie question", v="Une LLC t'apporte-t-elle quelque chose ?", t=at('S33', 'apporte'), tone="warn")],
          verify="Cabinet Decision 85/2022 (183 j / 90 j + conditions / centre des intérêts) ; IS 9 % au-delà de 375 000 AED, exercices ouverts dès le 01/06/2023 ; revenus personnels d'emploi et d'investissement hors champ"),
     dict(id="cas4", kind="FULL", tpl="mapfly", src=span2('S34', 'S35'), kicker="Cas n°4", title="Tu changes vraiment de résidence",
          cam=[(None, 2.4, 46.6, 2600), (at('S34', 'changes'), 28.0, 36.0, 900)], hl=["250"],
          pins=[("Départ", 2.35, 48.86, at('S34', 'changes'), True), ("Arrivée", 54.4, 24.4, at('S35', 'destination'), False)],
          cards=[dict(h="L'ordre des opérations", v="La date du départ", t=at('S35', 'date')),
                 dict(h="L'ordre des opérations", v="Ce que tu détiens en partant", t=at('S35', 'détiens')),
                 dict(h="L'ordre des opérations", v="Où l'activité est réellement pilotée", t=at('S35', 'pilotée'), tone="warn")]),
     dict(id="k_quatre", kind="CARD", tpl="lines", src=span2('S36', 'S36'), kicker="Quatre situations",
          lines=[("1 même LLC", at('S36', 'même')), ("4 conséquences fiscales différentes", at('S36', 'conséquences'), "accent small"),
                 ("Aucune juridiction avantageuse par magie", at('S36', 'magie'), "small warn")]),

     dict(id="ch4", kind="FULL", tpl="chapter", src=span2('S37', 'S37', .3, .3), n=4, title="Les erreurs qui peuvent coûter cher"),
     dict(id="err1", kind="FULL", tpl="error", src=span2('S38', 'S38'), n=1, title="Créer la LLC avant d'étudier ton pays de résidence",
          sub="Les conséquences se jouent d'abord là où tu vis.", t_sub=at('S38', 'conséquences')),
     dict(id="err2", kind="FULL", tpl="error", src=span2('S39', 'S39'), n=2, title="Confondre lieu d'incorporation et résidence fiscale",
          sub="L'adresse de ta société au Delaware ne dit rien de l'endroit où tu vis.", t_sub=at('S39', 'adresse')),
     dict(id="err3", kind="FULL", tpl="error", src=span2('S40', 'S40'), n=3, title="Ignorer la direction effective",
          sub="Là où se prennent réellement les décisions, là peut se trouver l'imposition.", t_sub=at('S40', 'décisions')),
     dict(id="err4", kind="FULL", tpl="error", src=(s('S41') - .25, at('S41', 'Aux') - .05), n=4, title="Négliger les obligations déclaratives"),
     dict(id="f5472", kind="FULL", tpl="macbook", src=(at('S41', 'Aux') - .05, e('S41') + .3),
          pages=[dict(img="irs_5472_file.png", crop=(1000, 120, 2640, 860), url="irs.gov", t=at('S41', 'Aux') - .05, tab="Instructions for Form 5472 | Internal Revenue Service",
                      marks=[((1080, 381, 2565, 606), at('S41', 'formulaire'))], source="Source : irs.gov · Instructions du formulaire 5472 (rév. 12/2024)"),
                 dict(img="irs_5472_pen.png", crop=(1000, 230, 2640, 900), url="irs.gov", t=at('S41', 'oubli'), tab="Penalties · Instructions for Form 5472 | IRS",
                      marks=[((1080, 387, 2565, 501), at('S41', 'vingt-cinq'))], source="Source : irs.gov · pénalité de 25 000 $ par formulaire non déposé")],
          verify="Form 5472 + 1120 pro forma pour une SMLLC détenue par un étranger ; pénalité 25 000 $ (instructions rév. 12/2024)"),
     dict(id="f3916", kind="FULL", tpl="macbook", src=span2('S42', 'S42'),
          pages=[dict(img="sp_comptes.png", crop=(560, 380, 2300, 1260), url="service-public.gouv.fr", t=s('S42'), tab="Avez-vous bien déclaré vos comptes à l'étranger ? | Service Public",
                      marks=[((640, 492, 2190, 621), at('S42', 'amende')), ((640, 999, 2240, 1161), at('S42', 'chaque'))],
                      source="Source : service-public.gouv.fr · comptes à l'étranger (formulaire 3916, amende de 1 500 € par compte)")]),
     dict(id="err5", kind="FULL", tpl="error", src=span2('S43', 'S43'), n=5, title="Oublier la transparence et la classification des entités",
          sub="Transparente pour un pays, opaque pour l'autre : des conséquences très différentes.", t_sub=at('S43', 'transparente', 1)),
     dict(id="costs", kind="FULL", tpl="costs", src=span2('S44', 'S44'), kicker="Erreur n°6", title="Sous-estimer le coût de conformité",
          items=[("Frais annuels de l'État", at('S44', 'Frais')), ("Agent enregistré", at('S44', 'agent')), ("Comptabilité", at('S44', 'comptabilité')),
                 ("Déclarations", at('S44', 'déclarations')), ("Banque", at('S44', 'banque'))],
          t_years=at('S44', 'récurrent'), years=5, total="Un coût récurrent, chaque année"),
     dict(id="err7", kind="FULL", tpl="error", src=span2('S45', 'S45'), n=7, title="Croire qu'une LLC évite automatiquement l'impôt",
          sub="Celle qui résume toutes les autres.", t_sub=at('S45', 'résume'), tag="Ce n'est pas le cas", t_tag=at('S45', 'pas')),

     dict(id="ch5", kind="FULL", tpl="chapter", src=span2('S46', 'S46', .3, .3), n=5, title="Comment choisir intelligemment"),
     dict(id="q7", kind="FULL", tpl="ipad", src=(s('S47') - .25, e('S55') + .4), doc="Avant de créer une structure · 7 questions", pre="Q", pre_long="Question", hold=60, side_w=600, pre_w=44,
          arts=[("1", "Où suis-je réellement résident fiscal ?", s('S48')), ("2", "Où mon entreprise est-elle dirigée ?", s('S49')),
                ("3", "Où se trouvent mes clients ?", s('S50')), ("4", "Quelle est la nature de mon activité ?", s('S51')),
                ("5", "Où mes revenus sont-ils imposables ?", s('S52')), ("6", "Quelles obligations déclaratives ?", s('S53')),
                ("7", "Quel coût réel sur plusieurs années ?", s('S54'))],
          t_rule=at('S55', 'analyser'), rule="Une réponse manque ? <b>Fais analyser ta situation</b>"),
     dict(id="k_meilleure", kind="CARD", tpl="lines", src=span2('S56', 'S56'), kicker="La meilleure structure",
          lines=[("n'est pas la plus populaire", at('S56', 'populaire'), "strike", at('S56', 'populaire') + .5),
                 ("C'est celle qui correspond à ta réalité", at('S56', 'correspond'), "accent small"),
                 ("Juridique · fiscale · opérationnelle", at('S56', 'juridique'), "small")]),

     dict(id="recap", kind="FULL", tpl="recap", src=(s('S57') - .25, e('S60') + .4), title="Pour conclure",
          steps=["Ne choisis pas une LLC parce que tout le monde en a une", "Choisis selon ta résidence, ton activité et ta stratégie",
                 "Comprends ta situation avant de copier celle des autres"], at=[s('S58'), s('S59'), s('S60')], hot=-1, hot_label=""),
     dict(id="cta", kind="CARD", tpl="cta", src=span2('S61', 'S61', .2, .6), kicker="Fais le point sur ta situation", title="Réserve un appel avec l'équipe Fynovates",
          items=[("Ta résidence", at('S61', 'résidence')), ("Ton activité", at('S61', 'activité')), ("Ta structure", at('S61', 'structure'))]),
     dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Une bonne optimisation commence par comprendre sa situation."),
    ]
    for g in G:
        g.setdefault('nopip', True)

