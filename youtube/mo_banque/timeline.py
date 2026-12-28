"""Timeline de montage — vidéo 100 % motion design « Comptes à l'étranger : ce que voit vraiment le fisc ».

Les temps sont ceux de la narration assemblée (build/lines.json, voix ElevenLabs « Kael », générée par tts.py).
Chaque apparition est accrochée à un mot du script : at('S09', 'seule') = début de ce mot dans la réplique S09.
Aucune banque n'est citée ; les références juridiques affichées sont détaillées dans livrables/SOURCES_ET_VERIFICATIONS.md.
"""
import json, os
from icons import ICO
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 25
TITLE_DUR = 3.2
END_DUR = 9.0
CHAP_WORD = "Chapitre"
HUD_LABELS = {1: "Déclarer", 2: "Les sanctions", 3: "L'échange automatique", 4: "Ta banque", 5: "Perso et société"}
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

SP = "sp_comptes_etranger.png"     # capture service-public.gouv.fr, actualité A18891 (18/05/2026)
SP_TAB = "Avez-vous bien déclaré vos comptes domiciliés à l'étranger ? | Service Public"
SP_SRC = "Source : service-public.gouv.fr · « Avez-vous bien déclaré vos comptes domiciliés à l'étranger ? » (18/05/2026)"

PUNCH = []
G = []
if LN:
    PUNCH = [at('S02', 'voit'), at('S09', 'seule'), at('S16', '500'), at('S21', 'dix'), at('S30', 'personne'), at('S50', 'déclarer')]
    G = [
     # ------------------------------------------------------------ ouverture
     dict(id="multiply", kind="FULL", tpl="multiply", src=(0.0, e('S02') + .3), t0=0.15, t1=at('S01', 'partout'), t_word=at('S02', 'pensent'),
          cell="IBAN", kicker="Un compte à l'étranger", word="Invisible pour le fisc ?", sub="« Si le compte n'est pas en France… »", t_sub=at('S02', 'compte')),
     dict(id="k_informe", kind="CARD", tpl="lines", src=(s('S03') - .1, e('S03') + .25), kicker="En réalité",
          lines=[("L'administration peut en être informée", at('S03', 'informée'), "accent small"), ("sans que tu aies rien dit", at('S03', 'rien'), "small")], size=74),
     dict(id="title", kind="FULL", tpl="title", out_only=True, kicker="Banque · Fiscalité internationale", title="Comptes à l'étranger : ce que voit vraiment le fisc"),
     dict(id="feed", kind="FULL", tpl="comments", src=(s('S04') - .2, e('S05') + .3), kicker="La question qu'on nous pose en appel",
          quote="« Est-ce que je dois le déclarer ? »",
          post="J'ai ouvert un compte dans une néobanque pour mes voyages et mes paiements en ligne. Je dois le déclarer ?",
          comments=[("Camille", "Pareil, je ne savais pas qu'il fallait.", at('S04', 'néobanque')), ("Yanis", "Mon IBAN ne commence pas par FR…", at('S04', 'étranger')),
                    ("Sarah", "Et le compte de ma LTD ?", at('S05', 'loi')), ("Marc", "Ma banque me demande plein de justificatifs.", at('S05', 'banque'))],
          count="La loi · Les échanges · Ta banque", t_count=at('S05', 'reçoit'), warn="… et comment rester serein", t_warn=at('S05', 'serein')),
     dict(id="k_info", kind="CARD", tpl="lines", src=span2('S06', 'S06'), kicker="Avant de commencer",
          lines=[("Vidéo informative", at('S06', 'informative')), ("Ne remplace pas un conseil adapté à ta situation", at('S06', 'remplace'), "small")], size=58),

     # ------------------------------------------------------------ chapitre 1
     dict(id="ch1", kind="FULL", tpl="chapter", src=span2('S07', 'S07', .3, .3), n=1, title="Déclarer chaque compte, chaque année"),
     dict(id="k_verbes", kind="CARD", tpl="lines", src=span2('S08', 'S09'), kicker="CGI · art. 1649 A · comptes à l'étranger",
          lines=[("Ouverts", at('S08', 'ouverts')), ("Détenus", at('S08', 'détenus')), ("Utilisés", at('S08', 'utilisés'), "accent"),
                 ("Clos", at('S08', 'clos')), ("Même fermé dans l'année · même utilisé une fois", at('S09', 'fermé'), "small")], size=62, y=230),
     dict(id="sp", kind="FULL", tpl="macbook", src=(s('S10') - .25, e('S13') + .35),
          pages=[dict(img=SP, crop=(560, 4060, 2320, 4980), url="service-public.gouv.fr", t=s('S10') - .25, tab=SP_TAB,
                      marks=[((640, 4275, 2240, 4467), at('S10', 'case')), ((640, 4675, 2240, 4723), at('S10', 'compte'))], source=SP_SRC),
                 dict(img=SP, crop=(560, 4880, 2320, 5800), url="service-public.gouv.fr", t=s('S11'), tab=SP_TAB,
                      marks=[((640, 5187, 2240, 5283), at('S11', 'domiciliée')), ((712, 5523, 2240, 5619), at('S11', 'IBAN'))], source=SP_SRC),
                 dict(img=SP, crop=(560, 3300, 2320, 4220), url="service-public.gouv.fr", t=s('S12'), tab=SP_TAB,
                      marks=[((672, 3451, 2240, 3763), at('S12', 'adossé'))], source=SP_SRC),
                 dict(img=SP, crop=(560, 2300, 2320, 3220), url="service-public.gouv.fr", t=s('S13'), tab=SP_TAB,
                      marks=[((640, 2387, 2240, 2627), at('S13', 'procuration'))], source=SP_SRC)]),
     dict(id="ce2023", kind="FULL", tpl="tree", src=span2('S14', 'S14'), kicker="Conseil d'État · 8 mars 2023 · n° 463267", title="Le compte d'une société, aussi",
          t_root=at('S14', 'société'), root_k="Compte bancaire à l'étranger", root="Qui doit le déclarer ?",
          leaves=[dict(k="Titulaire", v="Une société étrangère", s="Même commerciale", t=at('S14', 'société', 1)),
                  dict(k="Utilisateur", v="Un résident français", s="Qui utilise ce compte", t=at('S14', 'utilisait')),
                  dict(k="Résultat", v="À déclarer", s="Formulaire 3916, même sans en être titulaire", t=at('S14', 'déclarer'), tone="warn")]),

     # ------------------------------------------------------------ chapitre 2
     dict(id="ch2", kind="FULL", tpl="chapter", src=span2('S15', 'S15', .3, .3), n=2, title="Ce que coûte un oubli"),
     dict(id="amende", kind="FULL", tpl="costs", src=span2('S16', 'S17'), kicker="CGI · art. 1736 IV-2", title="L'amende, compte par compte",
          items=[("1 500 € par compte non déclaré", at('S16', 'amende')), ("Pour chaque année concernée", at('S16', 'année')),
                 ("10 000 € par compte sans convention d'assistance", at('S17', '000'))],
          t_years=at('S16', 'année'), years=4, total="Une amende par compte, et par année"),
     dict(id="k_presomption", kind="CARD", tpl="lines", src=span2('S18', 'S18'), kicker="CGI · art. 1649 A, 3e alinéa",
          lines=[("Argent passé par un compte non déclaré", at('S18', 'transite'), "small"), ("= revenu imposable", at('S18', 'revenu'), "accent"),
                 ("sauf preuve contraire", at('S18', 'preuve'), "small")], size=72),
     dict(id="k_80", kind="CARD", tpl="lines", src=span2('S19', 'S19'), kicker="CGI · art. 1729-0 A",
          lines=[("Rappel d'impôt lié au compte", at('S19', 'rappel'), "small"), ("Jusqu'à + 80 %", at('S19', 'majoré'), "warn")], size=80),
     dict(id="origine", kind="FULL", tpl="cascade", src=span2('S20', 'S20'), kicker="LPF · art. L23 C · CGI · art. 755", title="L'origine des sommes",
          steps=[("L'administration demande l'origine des avoirs", "Délai de réponse : 60 jours", at('S20', 'demander')),
                 ("Pas de justification", "", at('S20', 'justifies'))], q="Sans justification ?",
          t_fin=at('S20', 'donation'), fin_k="Conséquence possible", fin="Taxé comme une donation", fin_s="Au taux le plus élevé"),
     dict(id="reprise", kind="FULL", tpl="vs", src=span2('S21', 'S21'), t_neq=at('S21', 'dix'),
          left=dict(icon=ICO['clock'], k="En principe", v="3 ans", s="Délai de reprise de l'administration", t=at('S21', 'délai')),
          right=dict(icon=ICO['card'], k="Compte non déclaré", v="10 ans", s="LPF · art. L169", t=at('S21', 'dix')),
          foot=("Sauf si tes soldes n'ont jamais dépassé 50 000 € dans l'année", at('S21', 'prouves'))),
     dict(id="k_oubli", kind="CARD", tpl="lines", src=span2('S22', 'S22'), kicker="Bref",
          lines=[("Un compte oublié", at('S22', 'oublié')), ("ne coûte pas seulement une amende", at('S22', 'seulement'), "accent small")]),

     # ------------------------------------------------------------ chapitre 3
     dict(id="ch3", kind="FULL", tpl="chapter", src=span2('S23', 'S23', .3, .3), n=3, title="Ce que l'administration reçoit déjà"),
     dict(id="ncd", kind="FULL", tpl="mapfly", src=span2('S24', 'S26'), kicker="Échange automatique d'informations", title="La norme commune de déclaration",
          cam=[(None, 10.0, 30.0, 330), (at('S25', 'transmettent'), 8.0, 48.0, 900)],
          hl=["040", "056", "100", "191", "196", "203", "208", "233", "246", "276", "300", "348", "372", "380", "428", "440", "442", "470", "528", "616", "620", "642", "703", "705", "724", "752"],
          pins=[("Pays du compte", 13.4, 52.5, at('S24', 'institutions'), False), ("Ton pays de résidence", 2.35, 46.6, at('S25', 'résident'), True)],
          cards=[dict(h="OCDE · 2014", v="Les institutions identifient ta résidence fiscale", t=at('S24', 'identifient')),
                 dict(h="Transmission", v="À leur administration, puis à ton pays de résidence", t=at('S25', 'envoie')),
                 dict(h="Union européenne", v="Directive 2014/107/UE, dite DAC 2", t=at('S26', 'directive'))]),
     dict(id="donnees", kind="FULL", tpl="ipad", src=span2('S27', 'S28'), doc="Échange automatique · ce qui est transmis", pre="", pre_long="Transmis :", hold=40, side_w=560, pre_w=10,
          arts=[("", "Ton identité", at('S27', 'identité')), ("", "Ton adresse", at('S27', 'adresse')), ("", "Ton numéro fiscal", at('S27', 'numéro')),
                ("", "Le numéro du compte", at('S27', 'numéro', 1)), ("", "Le solde en fin d'année", at('S27', 'solde')), ("", "Intérêts et autres revenus", at('S27', 'intérêts'))],
          t_rule=at('S28', 'certifier'), rule="À l'ouverture : <b>tu certifies ta résidence fiscale</b>"),
     dict(id="fatca", kind="FULL", tpl="double", src=span2('S29', 'S29'), kicker="Accord FATCA · 2013", title="France – États-Unis",
          coin="⇄", t_coin=at('S29', 'FATCA'),
          left=dict(k="Côté français", n="France", s="Les banques déclarent au fisc français", t=at('S29', 'États-Unis')),
          right=dict(k="Côté américain", n="États-Unis", s="Informations sur certains comptes de résidents français", t=at('S29', 'transmettent')),
          stamp="Dans les deux sens", t_stamp=at('S29', 'sens'), arrow="Infos",
          shield="Sans les soldes, pour l'instant", t_shield=at('S29', 'soldes')),
     dict(id="k_sait", kind="CARD", tpl="lines", src=span2('S30', 'S30'), kicker="Retiens l'idée",
          lines=[("Pas déclaré", at('S30', 'déclarer')), ("≠ pas connu", at('S30', 'personne'), "accent")], size=86),

     # ------------------------------------------------------------ chapitre 4
     dict(id="ch4", kind="FULL", tpl="chapter", src=span2('S31', 'S31', .3, .3), n=4, title="Pourquoi ta banque te pose autant de questions"),
     dict(id="kyc", kind="FULL", tpl="profile", src=span2('S32', 'S35'), kicker="Code monétaire et financier · L561-5 et suivants", title="La lutte contre le blanchiment",
          name="Ton dossier", role="Ce que la banque doit vérifier à l'ouverture",
          rows=[('flag', "Ton identité", "Sur document probant · L561-5", at('S32', 'identité')),
                ('home', "L'usage du compte", "Objet et nature · L561-5-1", at('S33', 'objet')),
                ('chart', "Tes opérations", "Vigilance constante · L561-6", at('S34', 'vigilance'))],
          end="Sinon : aucune opération · L561-8", t_end=at('S35', 'aucune'),
          cards=[dict(h="Pas de la curiosité", v="Une obligation légale de la banque", t=at('S32', 'blanchiment')),
                 dict(h="Cohérence", v="Tes opérations doivent coller à ce qu'elle sait de toi", t=at('S34', 'cohérentes')),
                 dict(h="Si c'est impossible", v="Pas de relation nouée ni poursuivie", t=at('S35', 'nouer'), tone="warn")]),
     dict(id="dac", kind="FULL", tpl="tree", src=span2('S36', 'S37'), kicker="Code monétaire et financier · art. L312-1", title="Le droit au compte, et ses limites",
          t_root=at('S36', 'droit'), root_k="En France", root="Droit au compte",
          leaves=[dict(k="Après un refus", v="La Banque de France désigne une banque", s="Si tu n'as pas d'autre compte en France", t=at('S36', 'Banque')),
                  dict(k="Ce que tu obtiens", v="Un compte de dépôt", s="Avec des services bancaires de base", t=at('S36', 'services'), tone="ok"),
                  dict(k="Limites", v="Fermeture possible", s="Dans les cas prévus, dont la vigilance impossible", t=at('S37', 'fermer'), tone="warn")]),

     # ------------------------------------------------------------ chapitre 5
     dict(id="ch5", kind="FULL", tpl="chapter", src=span2('S38', 'S38', .3, .3), n=5, title="Compte perso, compte de société, et ce qu'il faut préparer"),
     dict(id="perso", kind="FULL", tpl="vs", src=span2('S39', 'S41'), t_neq=at('S39', 'simple'),
          left=dict(icon=ICO['building'], k="Compte de la société", v="Les recettes de ta société", s="Une LTD est juridiquement distincte de ses associés", t=at('S39', 'société', 1)),
          right=dict(icon=ICO['person'], k="Ton compte personnel", v="Ce que tu en tires", s="Au Royaume-Uni : salaire, dividendes, prêt d'administrateur suivi", t=at('S39', 'tien')),
          foot=("Ne mélange pas les deux : tes flux doivent rester justifiables", at('S41', 'brouille'))),
     dict(id="k_societe", kind="CARD", tpl="lines", src=span2('S42', 'S42'), kicker="Résident fiscal français",
          lines=[("Tu utilises le compte de ta société à l'étranger ?", at('S42', 'utilises'), "small"), ("Il entre dans ta déclaration 3916", at('S42', 'déclaration'), "accent small")], size=72),
     dict(id="prep", kind="FULL", tpl="ipad", src=(s('S43') - .25, e('S47') + .4), doc="Ouvrir ou garder un compte · 4 points", pre="", pre_long="Point", hold=60, side_w=600, pre_w=30,
          arts=[("1", "Identité et adresse à jour", s('S44')), ("2", "L'usage du compte expliqué", s('S45')),
                ("3", "Résidence, activité et flux cohérents", s('S46')), ("4", "L'origine de ton argent documentée", s('S47'))],
          t_rule=at('S46', 'correspondre'), rule="Ce que tu dis à ta banque = <b>ce que tu déclares</b>"),
     dict(id="k_pas", kind="CARD", tpl="lines", src=span2('S48', 'S48'), kicker="Ce qu'il ne faut pas faire",
          lines=[("Oublier un compte qui dort", at('S48', 'dort'), "small warn"), ("Donner une résidence fiscale inexacte", at('S48', 'résidence'), "small warn"),
                 ("Faire transiter sans pouvoir expliquer", at('S48', 'transiter'), "small warn")], size=72),

     # ------------------------------------------------------------ conclusion
     dict(id="recap", kind="FULL", tpl="recap", src=(s('S49') - .25, e('S52') + .4), title="Pour conclure",
          steps=["Un compte à l'étranger n'a rien d'interdit : le problème, c'est de ne pas le déclarer",
                 "Chaque compte ouvert, détenu, utilisé ou clos se déclare, chaque année",
                 "Ta protection : la cohérence entre résidence, activité, comptes et déclarations"], at=[s('S50'), s('S51'), s('S52')], hot=-1, hot_label=""),
     dict(id="cta", kind="CARD", tpl="cta", src=span2('S53', 'S53', .2, .6), kicker="Fais le point sur ta situation", title="Réserve un appel avec l'équipe Fynovates",
          items=[("Tes comptes", at('S53', 'comptes')), ("Ta résidence", at('S53', 'résidence')), ("Ta structure", at('S53', 'structure'))]),
     dict(id="endcard", kind="FULL", tpl="outro", out_only=True, line="Ta meilleure protection, c'est la cohérence."),
    ]
    for g in G:
        g.setdefault('nopip', True)
