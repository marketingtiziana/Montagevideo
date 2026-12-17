"""Sous-titres FR des Shorts T001 : corrections de transcription + outils de découpe en cartons (utilisés par shorts/engine.py)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
FIX = [
    (r"Je conçois tous les jours", "Je côtoie tous les jours"), (r"à 7 chiffres,", "à 7 chiffres."),
    (r"ne se calculent pas en euros", "ne calculent pas en euros"), (r"Pour toi, 400 euros, C'est", "Pour toi, 400 euros, c'est"),
    (r"faire fois 7", "faire ×7"), (r"mais délégleux", "délègue-le."), (r"Il joue avec les règles", "Ils jouent avec les règles"),
    (r"les a lu et pas les autres qui gagnent", "les a lues, et pas les autres. Qui gagne ?"), (r"classe moine", "classe moyenne"),
    (r"plus de cher", "plus cher"), (r"école\.'est", "école. C'est"), (r"On continue 4\.", "On continue ? 4."),
    (r"Ils entourent", "Ils s'entourent"), (r"la phrase Tu es la moyenne des cinq personnes que tu fréquentes \?", "la phrase « Tu es la moyenne des cinq personnes que tu fréquentes » ?"),
    (r"Les 1 % si effroidement\.", "Les 1 %, si. Et froidement."), (r"qu'il mépris\b", "qu'il méprise"), (r"sur ce qui voit", "sur ce qu'il voit"),
    (r"Combien parler? de", "Combien parlent de"), (r"tu m'étras", "tu mettras"), (r"structurez mon", "structurer mon"),
    (r"depuis de six mois", "depuis plus de six mois"), (r"(\w) '(\w)", r"\1'\2"), (r"l'échec qui est mondial", "l'échiquier mondial"),
    (r"payez les factures", "payer les factures"), (r"dans un an\?", "dans un an ?"), (r"abonne-moi", "abonne-toi"),
    (r"A la semaine prochaine", "À la semaine prochaine !"), (r"gratité", "gratuité"), (r"coutait", "coûtait"), (r"Six mois de réflexion\.", "Six mois de réflexion,"),

    (r"90 jours c'est le temps", "90 jours, c'est le temps"),
    (r"décolle Pas cinq ans pas un jour quand les conditions seraient réunies 90 jours\.", "décolle. Pas cinq ans, pas un jour « quand les conditions seront réunies ». 90 jours."),
    (r"prochains 1\.", "prochains jours. 1."), (r"Tu as ton plan", "tu as ton plan"), (r"staguent", "stagnent"),
    (r"Troisième chose,? (jours?)", r"Troisième chose, \1"), (r"\bjour (\d+) à", r"jours \1 à"), (r"\bJour de (\d+) à", r"Jours \1 à"), (r"\bJour (\d+) à", r"Jours \1 à"),
    (r"le plus de marge Pas", "le plus de marge ? Pas"), (r"d'accord simple\.", "d'accord ? Image simple."),
    (r"80 % de la marche", "80 % de la marge"), (r"savets", "SAV"), (r"il l'a enlevé", "il a enlevé"),
    (r"sous-pricés, Pourquoi", "sous-pricés. Pourquoi"), (r"Le calcul que personne fait,", "Le calcul que personne ne fait :"),
    (r"doubler profit de vente 600", "doubler ton profit par vente : 600"), (r"au passage tu gagnes", "au passage, tu gagnes"),
    (r"en travaillant au moins", "en travaillant moins"), (r"sont des meilleurs clients", "sont de meilleurs clients"),
    (r"leurs syndromes", "leur syndrome"), (r"n'importe quelle freelance", "n'importe quel freelance"),
    (r"et sature Troisième chose", "et sature-la. Troisième chose,"), (r"L'erreur être partout", "L'erreur : être partout"),
    (r"question de thématique \?", "question de mathématiques."), (r"prospection direct\b", "prospection directe"), (r"pub méta", "pub Meta"),
    (r"l'expertise le contenu long,", "l'expertise ? Le contenu long,"),
    (r"format un format comme cette vidéo par exemple et ensuite le mot important", "un format comme cette vidéo, par exemple. Et ensuite, le mot important :"),
    (r"saturation pas je pose deux fois par semaine et je verrai bien", "saturation. Pas « je poste deux fois par semaine et je verrai bien »"),
    (r"de prospections", "de prospection"), (r"la donnée crée Et l'optimisation,", "la donnée crée l'optimisation,"),
    (r"ignores tes clients", "ignores : tes clients"), (r"Un peu l'idée Trois", "Un peu l'idée ? Trois"), (r"Listez tous les enceint", "Liste tous tes anciens"),
    (r"ce qu'ils ont changé pour eux, par le marketing", "ce qui a changé pour eux. Pas le marketing"), (r"Créer l'art\.", "Crée-la."),
    (r"il il y a six mois présente le nous mes", "il y a six mois ? Présente-le-nous. Mes"), (r"bouche-oreille", "bouche-à-oreille"),
    (r"ça se déclenche ça ne s'attend pas sur 90 jours c'est", "ça se déclenche, ça ne s'attend pas. Sur 90 jours, c'est"),
    (r"aux meilleurs ratios et forts résultats zéro coût d'acquisition cycle de cycle devant court", "au meilleur ratio effort-résultat : zéro coût d'acquisition, cycle de vente court"),
    (r"Véroïté chiffres", "Vérifie tes chiffres"), (r"instruments\.-ce que", "instruments. Est-ce que"), (r"Lise d'entrant", "Leads entrants"),
    (r"ta marche net réelle", "ta marge nette réelle"), (r"à la donner", "à la donnée"), (r"C'est un musque", "c'est un muscle"),
    (r"dans leurs poches", "dans leur poche"), (r"personne leur avait dit", "personne ne leur avait dit"), (r"les règles change\.", "les règles changent."),
    (r"avant la fin de T, 90 jours, fait", "avant la fin de tes 90 jours : fais"), (r"(\w) '(\w)", r"\1'\2"),
    (r"Le choix du canal", "Le choix du canal"), (r"L'action cette semaine augmente", "L'action cette semaine : augmente"),

    (r"Ta vie actuelle C'est", "Ta vie actuelle, c'est"), (r"ou pas Premier outil,", "ou pas. Premier outil,"),
    (r"revenir en arrière Il existe", "revenir en arrière ? Il existe"), (r"Une fois passé,", "Une fois passée,"),
    (r"Testez une nouvelle offre, changez de banque,", "Tester une nouvelle offre, changer de banque,"),
    (r"lancez une chaîne YouTube, recrutez", "lancer une chaîne YouTube, recruter"), (r"Vente ton entreprise, signe", "Vendre ton entreprise, signer"),
    (r"quittez ta raison fiscale", "quitter ta résidence fiscale"), (r"Porte à 100 uniques", "Porte à sens unique"), (r"qui les enferment", "qui les enferme"),
    (r"La règle décision réversible 24 heures maximum et tu trancheras avec les data réelles", "La règle : décision réversible, 24 heures maximum, et tu trancheras avec les datas réelles"),
    (r"hypothèses, décisions irréversibles\.", "hypothèses. Décision irréversible :"), (r"tu entours", "tu t'entoures"),
    (r"Le coût de l'inaction Arrête", "Le coût de l'inaction. Arrête"),
    (r"c'est choisir\. Le statu quo, et le statu quo a un prix, Il", "c'est choisir le statu quo. Et le statu quo a un prix. Il"),
    (r"car réel de consultation\.", "Cas réel de consultation :"), (r"Ce qu'il ne voit pas, Chaque", "Ce qu'il ne voit pas : chaque"),
    (r"réfléchi 4000 euros mois", "réfléchi 14 mois"), (r"parti en fumée", "partis en fumée"), (r"L'action Pour toute", "L'action : pour toute"),
    (r"en opportunité\.", "en opportunités."), (r"visible, La décision", "visible, la décision"), (r"Trois, la règle", "3. La règle"),
    (r"Que fais-je, que vais-je", "Que vais-je"), (r"dans dix ans Pourquoi ça marche La peur", "dans dix ans ? Pourquoi ça marche ? La peur"),
    (r"Cette règle en fait force la caméra de dézoomer", "Cette règle, en fait, force la caméra à dézoomer"), (r"annoncé à sa famille", "annoncer à sa famille"),
    (r"cette dépense, plaisir à 3000 euros dans dix minutes", "cette dépense plaisir à 3 000 euros : dans dix minutes"),
    (r"les bonnes décisions, inconfortables et bloquent", "les bonnes décisions inconfortables et bloque"),
    (r"écrit sur trois de vie, dans l'ordre, pas 10, 3, classé\.", "écris tes trois priorités de vie, dans l'ordre. Pas 10 : 3, classées."),
    (r"On pose c'est Hershey,", "On pose sa hiérarchie :"), (r"Toutes décisions futures deviennent", "Toute décision future devient"),
    (r"imaginaire pour les décisions", "imaginaire. Pour les décisions"), (r"La première, que", "La première : que"), (r"te faisait changer", "te fait changer"),
    (r"de l'accusé au conseiller", "d'accusé à conseiller"), (r"le toit des 80 ans", "le toi de 80 ans"), (r"ce toit de 80 ans Je te", "ce toi de 80 ans ? Je te"),
    (r"Les Les gens", "Les gens"), (r"4\. T'es trois", "4. Tes trois"), (r"meilleur ami Que dirait", "meilleur ami ? Que dirait"),
    (r"vidéo peut-être Tu sais", "vidéo, peut-être ? Tu sais"), (r"(\w) '(\w)", r"\1'\2"), (r"minutes\.\.\.", "minutes,"), (r"solution\.\.\. La", "solution… La"),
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
        if o is None or (dur > 0 and kept / 41 < 0.4 and kt < 0.25): continue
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

