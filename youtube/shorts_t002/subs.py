"""Sous-titres FR des Shorts T001 : corrections de transcription + outils de découpe en cartons (utilisés par shorts/engine.py)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
FIX = [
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
        if o is None or (dur > 0 and kt < max(0.10, min(0.4 * dur, 0.25))): continue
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
            if not m or txt[m.start():m.end()] == rep: break
            i, j = m.start(), m.end()
            ts, te = chars[i][1], chars[j - 1][2]
            new = [[ch, ts + (te - ts) * k / len(rep), ts + (te - ts) * (k + 1) / len(rep)] for k, ch in enumerate(rep)]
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
        return abs(i - len(t) / 2) - (14 if t[i-1] in ',:;.?!' else 0) + (12 if prev in weak else 0) + (100 if max(i, len(t) - i - 1) > 46 else 0)
    best = min(sp, key=score)
    return [t[:best], t[best+1:]]

def nbsp(t):
    t = re.sub(r" ([:;?!»%€])", " \\1", t); t = t.replace("« ", "« ")
    return t

def ts_srt(t):
    ms = int(round(t * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
def ts_ass(t):
    cs = int(round(t * 100)); return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"

