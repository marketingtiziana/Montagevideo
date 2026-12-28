"""Sous-titres FR : corrige la transcription, la cale sur la timeline montée, écrit .srt et .ass."""
import json, os, re
from timeline import G, FPS, COLD_OPEN, HERE
from plan import build_clips
from gfx_tpls import PIP_TPLS

CLIPS, TOTAL_F = build_clips()

# Corrections relues à partir de l'audio (transcription automatique -> texte exact).
# ⚠ = passage à réécouter (voir VERIFICATIONS.md)
FIX = [
    # --- T002 ---
    (r"Et la porte d'entrée\. Le tout premier pas", "Et la porte d'entrée, le tout premier pas"), (r"Où en êtes-vous vraiment Le diagnostic", "Où en êtes-vous vraiment ? Le diagnostic"),
    (r"court-t-elle déjà'est une", "court-elle déjà ? C'est une"), (r"lieux factuels", "lieux factuel"),
    (r"l'adresse, dodge den à l'UTA, le numéro fiscal, la compétude", "l'adresse à Ogden dans l'Utah, le numéro fiscal, la complétude"),
    (r"engage la responsabilité Pourquoi", "engage la responsabilité professionnelle. Pourquoi"), (r"a un nom une signature derrière", "a un nom et une signature derrière"),
    (r"qui tient pas un formulaire précoller dans l'urgence un protocole", "qui tient : pas un formulaire bricolé dans l'urgence, un protocole"),
    (r"Il reste d'un côté votre fisc locale de l'autre", "L'IRS d'un côté, votre fisc local de l'autre"),
    (r"ce que vous déposé ou On établit", "ce que vous avez déposé ou pas. On établit"), (r"Je vais être très clair sur", "Je vais être très claire sur"),
    (r"au bout de fil", "au bout du fil"), (r"est simple, est de vous donner", "est simple : vous donner"), (r"empêche peut-être dormir", "empêche peut-être de dormir"),
    (r"n'est pas de ce rendez-vous", "n'est pas de prendre ce rendez-vous"),
    (r"je vous l'ai dit je la dirais à un proche, cette à une particularité", "je vous la dis comme je la dirais à un proche : cette amende a une particularité"),
    (r"je verrai ça plus tard\. Dans ce dossier et c'est exactement", "« je verrai ça plus tard ». Dans ce dossier, c'est exactement"),
    (r"construit et la porte d'entrée", "construit Fynovates. Et la porte d'entrée"),
    (r"où est-il dans l'association de marque envoyée mais jamais réellement reçue", "ou est-il parmi les dépôts envoyés mais jamais réellement reçus"),
    (r"deux façons cohérentes", "de façon cohérente"), (r"sécurisons votre lia ce côté", "sécurisons votre liasse côté"),
    (r"celle de votre local", "celle de votre fisc local"), (r"par an et par une amende", "par an, et une amende"), (r"redrissement", "redressement"),
    (r"pendant qu'il l'est encore tant", "pendant qu'il est encore temps"), (r"Chaque lias est préparé", "Chaque liasse est préparée"),
    (r"A cheminement", "Acheminement"), (r"signée pour un CPA", "signée par un CPA"), (r"[Ff]inovitz", "Fynovates"),
    (r"le pire des signaux Et enfin", "le pire des signaux. Et enfin"), (r"proprement est dans les règles", "proprement et dans les règles"),
    (r"tout à l Vous vous souvenez", "tout à l'heure. Vous vous souvenez"), (r"preuve de sérieux, Je vais", "preuve de sérieux. Je vais"),
    (r"situation lieu de l'assainir", "situation au lieu de l'assainir"), (r"les cabines américains", "les cabinets américains"),
    (r"épaules, décomprononcent le mot IRS", "épaules dès qu'on prononce le mot IRS"),
    (r"un fossé, Et dans ce fossé des milliers de personnes comme Marc, ce que", "un fossé. Et dans ce fossé, des milliers de personnes comme Marc. Ce que"),
    (r"la mauvaise fois", "la mauvaise foi"), (r"précis contre l'intutif", "précis, contre-intuitif,"), (r"ce mécanismes que", "ce mécanisme que"),
    (r"plus jamais la En fait", "plus jamais la même. En fait"), (r"je sais'elles", "je sais qu'elles"),
    (r"vous êtes reconnus", "vous êtes reconnu"), (r"ne vous en verra jamais", "ne vous enverra jamais"),
    (r"ce qu'est ou une déclaration", "ce qu'est une déclaration"),
    (r"qui vous laisserez", "qui vous laisserait"), (r"n'a encaissé pas un seul euro", "n'a pas encaissé un seul euro"),
    (r"être tranquille\.", "être tranquilles."), (r"soit à Delaware", "soit au Delaware"), (r"un Stripe ou vers un Mercury", "un Stripe ou un Mercury"),
    (r"Reveux de Business", "Revolut Business"), (r"et considérer que le volet illustratif", "et considéré que le volet administratif"),
    (r"parce si c'est", "parce que si c'est"), (r"[Ll]a nature de cette [Ll]a plupart", "La nature de cette amende. La plupart"),
    (r"est-ce que l'administration américaine Appelle", "c'est ce que l'administration américaine appelle"),
    (r"ou incorrecte\.", "ou incorrect."), (r"absent en retard au jugé incomplet", "absent, en retard ou jugé incomplet"),
    (r"Le mot incomplet »", "Le mot « incomplet »"), (r"comme jamais reçu(?!s)", "comme jamais reçus"),
    (r"25 ?,5 dollars", "25 000 dollars"), (r"passez un délai", "passé un délai"),
    (r"Un constraite suspendu, un mercurie bloqué", "Un compte Stripe suspendu, un Mercury bloqué"),
    (r"front, parce que la majorité", "front, que la majorité"), (r"l'Amérique votre propre", "l'Amérique, votre propre"),
    (r"société est non déclaré", "société et non déclaré"), (r"porte ouverte \?", "porte ouverte."), (r"croisé, Ce type", "croisé, ce type"),
    (r"80%, 80%", "80 %"), (r"80%", "80 %"), (r"80 %, [Vv]ous voyez", "80 %. Vous voyez"), (r"maintenant, allez perdre", "maintenant, vous allez perdre"), (r"le piège Beaucoup", "le piège ? Beaucoup"),
    (r"seul problème\. [Aa]méricains\.", "seul problème : américain."),
    (r"ce que cette peut donner l'impression'elle n'est pas sans-issue", "ce que cette situation peut laisser croire, elle n'est pas sans issue"),
    (r"remonte à plusieurs y compris", "remonte à plusieurs années, y compris"), (r"d'avoir mal Il existe", "d'avoir mal fait. Il existe"),
    (r"parler de quelqu Marc", "parler de quelqu'un : Marc"), (r"bien\. [Aa] deux ans", "bien. Il y a deux ans"),
    (r"des milliers d via", "des milliers d'autres, via"), (r"en quelques pour quelques", "en quelques clics, pour quelques"),
    (r"« Votre société américaine en cinq minutes\.", "« Votre société américaine en cinq minutes »."),
    (r"exactement qu'il a obtenu", "exactement ce qu'il a obtenu"), (r"le vol administratif", "le volet administratif"),
    (r"aucune alarme, aucun le silence", "aucune alarme, le silence"), (r"lu le poste", "lu le post"),
    (r"cliqué sur créer ma société", "cliqué sur « Créer ma société »"),
    (r"l'argent C'est logique\.'est intuitif c'est exactement le mauvais instrument parce", "l'argent ? C'est logique, c'est intuitif, et c'est exactement le mauvais instrument. Parce"),
    (r"chiffre d'affaires ils regardent pas votre transaction déclarable", "chiffre d'affaires, ils regardent vos transactions déclarables"),
    (r"ce que vous croyez compté et que l'administration", "ce que vous croyez compter et ce que l'administration"),
    (r"n'oublirez jamais plus", "n'oublierez plus jamais"), (r"Et bien, votre LLC", "Eh bien, votre LLC"),
    (r"qui n'est déjà déclarée", "qui naît déjà déclarée"), (r"elle enle dans le système avec des obligations Qu'elle", "elle entre dans le système avec des obligations. Qu'elle"),
    (r"Vous comprenez(?! \?)", "Vous comprenez ?"), (r"un site-project", "un side project"), (r"le registre d'agent", "le Registered Agent"),
    (r"tout ça Presque certainement", "tout ça ? Presque certainement"), (r"on est d'accord Aux yeux", "on est d'accord ? Aux yeux"),
    (r"démarré\.(?:'existence\.)?'est pour ça", "démarré. C'est pour ça"),
    (r"je n'ai pas fait le chiffre d'affaires, donc je n'ai rien à déclarer est", "je n'ai pas fait de chiffre d'affaires, donc je n'ai rien à déclarer » est"),
    (r"le 11-20-10-PRO format", "le 1120 pro forma"), (r"C'est l'alias que", "C'est la liasse que"), (r"transparente détenu par", "transparente détenue par"),
    (r"(?<![Vv]ous )[Vv]ous souvenez quand", "Vous vous souvenez quand"), (r"existe deux dépôts", "existe des dépôts"),
    (r"à l'OBGEN dans l'UTA", "à Ogden, dans l'Utah"), (r"Envoyer ailleurs, eh ben en fait elle", "Envoyée ailleurs, eh bien en fait, elle"),
    (r"incomplet et qui vaut à jamais déposer", "incomplet équivaut à jamais déposé"), (r"le problème On peut", "le problème ? On peut"),
    (r"la Monde pleine", "l'amende pleine"), (r"dans ce domaine plus dangereuse", "dans ce domaine est plus dangereuse"),
    (r"enfin en qu'il pouvait", "enfin comme il pouvait"), (r"Sauf l'enveloppe", "Sauf que l'enveloppe"),
    (r"quelque de pire", "quelque chose de pire"), (r"une LLC qui croyait déclarée", "une LLC qu'il croyait déclarée"),
    (r"tournait toujours en Alors", "tournait toujours, en fait. Alors"), (r"ce motif j'aurais dit que", "ce motif dont je vous ai dit que"),
    (r"promis d'en parler", "promis de parler"), (r"de bonne sa propre jurisprudence", "de bonne foi. Et sa propre jurisprudence"),
    (r"peut dans les bons cas peut demander", "peut, dans les bons cas, demander"),
    (r"Ce n'est jamais automatique et l'IRS reste seul des dictionnaires", "ce n'est jamais automatique et l'IRS reste seul décisionnaire"),
    (r"(?<!Sur )[Ll]e papier, c'est limpide", "Sur le papier, c'est limpide"), (r"d'endosser ce redressement", "d'adosser ce redressement"),
    (r"Vous voyez(?! ?[?l])", "Vous voyez ?"), (r"Pourquoi eux Vous", "Pourquoi eux ? Vous"),
    (r"offres le coste sont ce qu'on appelle des préparateurs en fait", "offres low cost sont ce qu'on appelle des préparateurs fantômes, en fait"),
    (r"formulaire en caisse, leur zone horaire, et refusent", "formulaire, encaissent leurs honoraires, et refusent"),
    (r"rien fait qu'économiser", "rien fait économiser"),
    (r"laissé s'enfiler, l'a signé par un CP agréé", "laissé sans filet. Une liasse signée par un CPA agréé"),
    (r"mon pays ne sera jamais que générecé et se compte", "mon pays ne saura jamais que j'ai une LLC et ce compte"),
    (r"devant la seconde Et le", "devant la seconde ? Et le"), (r"majeuration", "majoration"), (r"(?<!L)LC\b", "LLC"),
    (r"imposables, Cette convention", "imposables. Cette convention"),
    (r"d'impôt, américain, ne s'oppose pas", "d'impôt américain ne s'opposent pas"), (r"La seule c'est de déclarer", "La seule condition, c'est de déclarer"),
    # --- T001 ---
    (r"La monde tombe", "L'amende tombe"), (r"il ne le sait pas !", "il ne le sait pas."),
    (r"le post-reddit", "le post Reddit"), (r"ventre en action déclarable", "une transaction déclarable"),
    (r"anistratif", "administratif"), (r"hélicité", "LLC"),
    (r"F\.O\.U\.S\.D\.E", "« foreign-owned U.S. DE »"), (r"FOUSDE", "foreign-owned U.S. DE"),
    (r"section 1\.6038-1 du Code Fiscal américain", "section 1.6038A-1 de la réglementation fiscale américaine"),
    (r"Formulaire 50-472", "formulaire 5472"), (r"Formulaire 11-20 pro-format", "formulaire 1120 pro forma"),
    (r"C'est l'alias, l'un", "C'est la liasse : l'un"), (r"c'est l'alias, l'un", "c'est la liasse : l'un"),
    (r"ne n'est pas de votre", "ne naît pas de votre"), (r"elle n'est de l'existence", "elle naît de l'existence"),
    (r"où s'amène,", "où ça mène ?"), (r"née déclarée?", "née déclarante"), (r"à démarrer", "a démarré"),
    (r"case numéro 1 des amends de 25 mille dollars", "cause numéro 1 des amendes de 25 000 dollars"),
    (r"prendre votre dépôt", "rendre votre dépôt"), (r"gosses prépareurs", "ghost preparers"),
    (r"ce sont des ou des individus", "ce sont des plateformes ou des individus"), (r"même qui refusent", "mais qui refusent"),
    (r"à Hocken, Dans l'UTA,", "à Ogden, dans l'Utah."), (r"à Ogden, Dans l'UTA,", "à Ogden, dans l'Utah."), (r"à Hocken", "à Ogden"),
    (r"1973 Roulon-White Boulevard M-S 6112 ATTENTION PIN UNIT OJON-UTA 84201", "1973 Rulon White Blvd, M/S 6112, Attn: PIN Unit, Ogden, UT 84201"),
    (r"est un traité comme", "est traité comme"), (r"comme un total de dépôts?", "comme un défaut de dépôt"),
    (r"effort de fois,", "effort de bonne foi"), (r"La vraie c'est est-ce", "La vraie question, c'est : est-ce"),
    (r"rendre carré ", "rendre carrée "), (r"Comment on reconstruit", "comment on reconstruit"), (r"routage, hotgen,", "routage vers Ogden,"),
    (r"agri-IRS", "agréé IRS"), (r"mécanisme\. Administratif", "mécanisme administratif"), (r"peur, je suis là", "peur. Je suis là"),
    (r"déclarable Dès", "déclarable dès"), (r"nourrisson\. Aurait", "nourrisson qui aurait"), (r"chiffre, C'est", "chiffre, c'est"),
    (r"monde entier le lien", "monde entier. Le lien"), (r"normes Ou si", "normes ou si"), (r"irréductibles En", "irréductibles. En"),
    # --- T001 ---
    (r"Une peut vous", "Une vérification de quelques minutes peut vous"), (r"valeur réelle en dehors, dossier", "valeur réelle. En dehors, dossier"),
    (r"par année 3 ans", "par année. 3 ans"), (r"transactions déclarable\b", "transactions déclarables"),
    (r"vos transactions déclarable\.", "vos transactions déclarables."), (r"Pire encore, elles se comptent", "Pire encore, elle se compte"),
    (r"« foreign-owned U\.S\. DE »", "« foreign-owned US DE »"), (r"elle n'est d'une", "elle naît d'une"),
    (r"CRS, Donc mon", "CRS, donc mon"), (r"substantiellement incomplètes\.", "substantiellement incomplet."),
    (r"privé\.'est", "privé. C'est"), (r"vous l'oubliez encore", "vous l'oubliez ? Encore"),
    (r"que vous déjà", "que vous deviez déjà"), (r"pas si vous réussissez maintenant", "pas si vous réussissez : maintenant"),
    (r"post reddit", "post Reddit"), (r"Il regarde votre transaction déclarable", "Il regarde vos transactions déclarables"),
    (r"votre société née, déclarée", "votre société est née déclarante"), (r"nourrisson qui avait", "nourrisson qui aurait"),
    (r"En 90 jours, après notification, elles grimpent", "90 jours après notification, elle grimpe"),
    (r"dollars supplémentaires\.? Pire", "dollars supplémentaires par période de 30 jours. Pire"),
    (r"elles se comptent par année 3 ans", "elles se comptent par année. 3 ans"), (r"3 fois la monde", "3 fois l'amende"),
    (r"54\.712", "5472"), (r"54\.72", "5472"), (r"54\.\.\.", "5472"),
    (r"votre stripe sera", "votre Stripe sera"), (r"une F-O-U-S-D-E", "une « foreign-owned US DE »"),
    (r"contre-perceau", "compte perso"), (r"une conformité", "une non-conformité"),
    (r"votre stripe, votre mercurie ou votre voice, gelé", "votre Stripe, votre Mercury ou votre Wise gelés"),
    (r"coupés en Deuxième", "coupés. Deuxième"), (r"Etats-Unis", "États-Unis"), (r"faux\. et un compte", "faux. Un compte"),
    (r"faux, un compte", "faux. Un compte"), (r"faux\. un compte", "faux. Un compte"),
    (r"activité occulte majorissée, majoration 80%", "activité occulte, majoration de 80 %"), (r"détail que prouve", "détail qui prouve"),
    (r"à l'OJGUN dans l'UTA", "à Ogden, dans l'Utah"), (r"à L'Obsgen, dans l'UTA", "à Ogden, dans l'Utah"),
    (r"il se perd à Montplaine", "il se perd, amende pleine"), (r"au Crible côté IRS et côté Déclarations", "au crible côté IRS et côté déclarations"),
    (r"Commentez Diagnostique", "Commentez DIAGNOSTIC"), (r"Commentez diagnostic", "Commentez DIAGNOSTIC"),
    (r"le mot « diagnostic »", "le mot « DIAGNOSTIC »"), (r"messages privés", "message privé"),
    (r"pas de déclarations Et", "pas de déclaration. Et"), (r"cinq minutes en caisse", "cinq minutes chrono"),
    (r"ne n'est pas de votre activité, elle n'est d'une", "ne naît pas de votre activité, elle naît d'une"),
    (r"Restored Agent", "Registered Agent"), (r"est née déclarée", "est née déclarante"),
    (r"le 11-20 pro format", "le 1120 pro forma"), (r"un 11-20 pro-format", "un 1120 pro forma"),
    (r"port de sortie discrète", "porte de sortie discrète"), (r"vérifie vous-même", "vérifiez vous-même"),
    (r"guide anti-amende 25K", "guide anti-amende 25 K"), (r"n'est pas devenu", "n'est pas devenue"), (r"Elle est devenue le jour", "Elle l'est devenue le jour"),
    (r"Une NLC", "Une LLC"), (r"du Code Fiscal Américain", "de la réglementation fiscale américaine"),
    (r"au premier redépensés", "au premier euro dépensé"), (r"traitez comme", "traité comme"),
    (r"de substances?(?: essentielles)? incomplètes?,? de substantiellement", "de substantiellement"),
    (r"votre l'IAS", "votre liasse"), (r"l'Identifiant Officiel de Préparateur", "l'identifiant officiel de préparateur"),
    (r"un ghost préparé", "Un « ghost preparer »"), (r"face à la montre", "face à l'amende"),
    (r"vérifiez qui tient", "vérifiez ce qui tient"), (r"gratuit contre chaque", "gratuit contrôle chaque"),
    (r"routage organe, FTN, complitude", "routage vers Ogden, FTIN, complétude"),
    (r"en dehors dossier", "en dehors, dossier"), (r"125 %", "125 %"),
    (r"naissance, Votre", "naissance : votre"), (r"ce ce n'est", "ce n'est"), (r"comme comme", "comme"),
]
HIGHLIGHT = [r"\b\d[\d  ]*(?: ?%| ?€| euros| jours| km| ans)?", r"10-3-5", r"exit tax", r"résidence fiscale",
             r"résidence fiscale"]
PAPER = {'SPLIT', 'chapter', 'recap'}    # fonds ivoire -> texte encre

def load_words():
    return json.load(open(os.path.join(HERE, 'words_flat.json')))

def stream(words, t0, t1, mapper):
    """Caractères (c, ts, te) des mots dont le milieu est gardé, en temps de sortie."""
    out = []
    for w in words:
        mid = (w['s'] + w['e']) / 2
        if not (t0 <= mid < t1): continue
        # point gardé le plus proche du milieu du mot (un mot « étiré » peut chevaucher une coupe de silence)
        o = None; kept = 0
        for k in range(0, 41):               # premier point gardé en partant du début du mot
            tt = w['s'] + k * (w['e'] - w['s']) / 40
            if mapper(tt) is not None:
                kept += 1
                if o is None: o = mapper(tt); mid = tt
        dur = w['e'] - w['s']; kt = dur * kept / 41
        # mot presque entièrement coupé : pas de sous-titre (un mot « étiré » sur un silence compressé reste)
        if o is None or (dur > 0 and kept / 41 < 0.25 and kt < 0.25): continue
        ds = o - mid
        ts = w['s'] + ds; te = ts + min(w['e'] - w['s'], 0.8)   # mot « étiré » : durée plafonnée
        raw = w['w'] if (w['w'].startswith(' ') or w['w'][:1] in "'-,.?!") else ' ' + w['w']
        if not out: raw = raw.lstrip()
        n = len(raw)
        for i, ch in enumerate(raw): out.append([ch, ts + (te - ts) * i / n, ts + (te - ts) * (i + 1) / n])
    return out

def apply_fixes(chars):
    for pat, rep in FIX:
        while True:
            txt = ''.join(c[0] for c in chars)
            m = re.search(pat, txt)
            if not m: break
            r = m.expand(rep)
            if txt[m.start():m.end()] == r: break
            i, j = m.start(), m.end()
            ts, te = chars[i][1], chars[j - 1][2]
            new = [[ch, ts + (te - ts) * k / len(r), ts + (te - ts) * (k + 1) / len(r)] for k, ch in enumerate(r)]
            chars = chars[:i] + new + chars[j:]
            if rep.find(re.sub(r'\\.', '', pat)) >= 0: break
    return chars

def words_of(chars):
    ws, cur = [], []
    for c in chars:
        if c[0] == ' ':
            if cur: ws.append(cur); cur = []
        else: cur.append(c)
    if cur: ws.append(cur)
    return [dict(t=''.join(c[0] for c in w), s=w[0][1], e=w[-1][2]) for w in ws]

def make_cues(ws, maxlen=76):
    cues, cur = [], []
    def flush():
        if cur: cues.append(dict(text=' '.join(w['t'] for w in cur), s=cur[0]['s'], e=cur[-1]['e']))
    for i, w in enumerate(ws):
        rest = 0
        for x in ws[i:]:
            rest += len(x['t']) + 1
            if x['t'][-1] in '.?!': break
        cur_len = len(' '.join(x['t'] for x in cur))
        too_long = cur_len + len(w['t']) + 1 > maxlen and not (cur_len + rest <= 90)
        if cur and (w['s'] - cur[-1]['e'] > 0.9 or too_long):
            # couper de préférence après une virgule
            txt = [x['t'] for x in cur]
            k = max([j for j, t in enumerate(txt[:-1]) if t.endswith(',')] or [-1])
            if k >= 2 and len(' '.join(txt[k+1:] + [w['t']])) < maxlen:
                keep, cur = cur[:k+1], cur[k+1:]
                cues.append(dict(text=' '.join(x['t'] for x in keep), s=keep[0]['s'], e=keep[-1]['e']))
            else:
                flush(); cur = []
        cur.append(w)
        if w['t'][-1] in '.?!' and not w['t'].endswith('...'):
            if len(' '.join(x['t'] for x in cur)) >= 12 or (i + 1 < len(ws) and ws[i+1]['s'] - w['e'] > 0.5):
                flush(); cur = []
    flush()
    # durées : min 1,0 s, fin = fin du dernier mot + 0,25 s, sans chevauchement
    for i, c in enumerate(cues):
        nxt = cues[i+1]['s'] if i + 1 < len(cues) else c['e'] + 2
        c['e'] = min(max(c['e'] + 0.25, c['s'] + 1.0), nxt - 0.04)
    return cues

def two_lines(t, maxl=40):
    if len(t) <= maxl: return [t]
    sp = [i for i, ch in enumerate(t) if ch == ' ']
    weak = {'de', 'la', 'le', 'les', 'à', 'et', 'un', 'une', 'des', 'du', 'ta', 'ton', 'tes', 'en', 'au', 'sur', 'pas', 'ne', 'que', 'qui', 'pour', 'avec', 'dans', "l'", "d'"}
    def score(i):
        prev = t[:i].split(' ')[-1].lower()
        return abs(i - len(t) / 2) - (14 if t[i-1] in ',:;.?!' else 0) + (12 if prev in weak else 0)
    best = min(sp, key=score)
    return [t[:best], t[best+1:]]

def nbsp(t):
    t = re.sub(r" ([:;?!»%€])", " \\1", t); t = t.replace("« ", "« ")
    return t

def build():
    words = load_words()
    cold = [c for c in CLIPS if c.get('cold')][0]
    cmap = lambda t: (cold['o_f'] + t * FPS - cold['s_f']) / FPS if cold['s_f'] <= t * FPS < cold['e_f'] else None
    from plan import src2out
    ch = apply_fixes(stream(words, *COLD_OPEN, cmap))
    from edl import START, END
    body = apply_fixes(stream(words, START - 0.3, END + 0.3, lambda t: src2out(t, CLIPS)))
    cues = make_cues(words_of(ch)) + make_cues(words_of(body))
    for i, c in enumerate(cues):
        c['text'] = nbsp(c['text'])
        if i == 0 or cues[i-1]['text'].rstrip()[-1:] in '.?!':
            c['text'] = c['text'][:1].upper() + c['text'][1:]
    return cues

def ts_srt(t):
    ms = int(round(t * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
def ts_ass(t):
    cs = int(round(t * 100)); return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"

def bg_at(t, man):
    for g in man:
        if g['start'] <= t < g['end']:
            tpl = next(x['tpl'] for x in G if x['id'] == g['id'])
            # fonds clairs uniquement : panneaux ivoire (SPLIT classiques) et récapitulatif ; cartes, frise et chapitres sont navy
            if (g['kind'] == 'SPLIT' and tpl not in PIP_TPLS) or tpl == 'recap': return 'Paper'
    return 'Main'

def write(cues):
    man = json.load(open(os.path.join(HERE, 'build', 'gfx_manifest.json')))
    with open(os.path.join(HERE, 'build', 'sous-titres_FR.srt'), 'w') as f:
        for i, c in enumerate(cues, 1):
            f.write(f"{i}\n{ts_srt(c['s'])} --> {ts_srt(c['e'])}\n" + '\n'.join(two_lines(c['text'])) + "\n\n")
    hl = re.compile('|'.join(f'(?:{h})' for h in HIGHLIGHT))
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Inter SemiBold,48,&H00FFFFFF,&H00FFFFFF,&H50100820,&H96000000,0,0,0,0,100,100,0.3,0,1,2.6,1.6,2,200,200,60,1
Style: Paper,Inter SemiBold,48,&H002E080D,&H00FFFFFF,&H00F8F3F4,&H00000000,0,0,0,0,100,100,0.3,0,1,0,0,2,200,200,60,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    gold = {'Main': r'{\c&HFF9FA9&}', 'Paper': r'{\c&HFF9FA9&}'}
    with open(os.path.join(HERE, 'build', 'subs.ass'), 'w') as f:
        f.write(head)
        for c in cues:
            st = bg_at((c['s'] + c['e']) / 2, man)
            lines = two_lines(c['text'])
            txt = r'\N'.join(lines)   # V5 : sans surlignage de mots
            f.write(f"Dialogue: 0,{ts_ass(c['s'])},{ts_ass(c['e'])},{st},,0,0,0,,{{\\fad(90,90)}}{txt}\n")
    return len(cues)

def m_ok(l): return True

if __name__ == '__main__':
    cues = build()
    n = write(cues)
    print(n, 'sous-titres')
    for c in cues[:12] + cues[100:108]: print(f"{c['s']:7.2f}-{c['e']:7.2f} {c['text']}")
