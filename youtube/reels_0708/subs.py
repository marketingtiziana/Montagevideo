"""Sous-titres FR des Shorts T001 : corrections de transcription + outils de découpe en cartons (utilisés par shorts/engine.py)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
FIX = [
    # --- réels 08/07 : erreurs de transcription (son vérifié) ---
    (r"\b([lL])e fils\b", r"\1e fisc"), (r"\bau fils\b", "au fisc"), (r"\b[Ff]ils français", "fisc français"),
    (r"[Cc]omment diagnostique ?[.?]", "commente « DIAGNOSTIC »."), (r"commande poker\.", "commente « POKER »."),
    (r"commande TVA\.", "commente « TVA »."), (r"commente TVA\.", "commente « TVA »."), (r"écrits-moi Youtube\.", "écris-moi « YOUTUBE »."),
    (r"commande[- ][Cc]adeau\.", "commente « CADEAU »."), (r"commande Astuce\.", "commente « ASTUCE »."), (r"commande Fiverr\.", "commente « FIVERR »."),
    (r"comme en sneaker\.", "commente « SNEAKER »."), (r"100 % règle si tu veux", "100 % en règle. Si tu veux"),
    (r"domicilation", "domiciliation"), (r"société à étranger", "société à l'étranger"),
    (r"l'écotisation sociale", "les cotisations sociales"), (r"réglame", "réclame"), (r"l'état\b", "l'État"), (r"l'Etat\b", "l'État"),
    (r"trois états", "trois États"), (r"Etats-Unis", "États-Unis"),
    (r"LA DÉCISION", "la décision"), (r"proprement\. et 100", "proprement et 100"), (r"changent énormément", "change énormément"),
    (r"Donc, c'est du jeu\. Je touche tout\.", "Donc c'est du jeu, je touche tout ?"),
    (r"19 l'Allemagne, 21 la Belgique, 23, 20%\.", "19 % en Allemagne, 21 % en Belgique, 23 %, 20 %."),
    (r"une TVA gérée", "une TVA à gérer"), (r"dès départ", "dès le départ"),
    (r"YouTube, le pays c'est", "YouTube te paie : c'est"), (r"étranger, même tu vis", "étranger, si tu vis"),
    (r"le fait se laisse", "le faceless"), (r"fait se laisse", "faceless"), (r"se trouve cerveau", "se trouve le cerveau"),
    (r"toi qui fait tout", "toi qui fais tout"), (r"te cas gérer un logo et ça ne fait ce qu'il le voit\.", "te caches derrière un logo, et ça, le fisc le voit."),
    (r"c'est à rémunération", "c'est une rémunération"),
    (r"de œufs de flou", "de flou"), (r"Donner par générosité", "Donné par générosité"), (r"s'est taxée", "est taxée"),
    (r"C'est ce, ça se déclare", "Ça se déclare"), (r"t'expliquer truc", "t'expliquer un truc"),
    (r"[Pp]ropres firmes", "prop firms"), (r"[Pp]ropre firme", "prop firm"), (r"founded", "funded"), (r"profits split", "profit split"),
    (r"traideurs de cours", "traders de court"), (r"(revendeurs|agences|gens) de cours", r"\1 de court"), (r"t'as généré pour", "t'as générés pour"),
    (r"New York ou de ciné", "New York ou de Sydney"), (r"Upwork, prennent", "Upwork prennent"), (r"(\d)%", r"\1 %"),
    (r"ce que tu es en caisse", "ce que tu encaisses"), (r"Pour le fisc que t'es", "Pour le fisc, t'es"), (r"tes pères partent", "tes paires partent"),
    (r"un revendeur t'achètes", "un revendeur achète"), (r"tu t'enlaces", "tu t'en lasses"), (r"Ils regardent une seule", "Il regarde une seule"),
    (r"t'envoies 50", "t'envoie 50"), (r"pub pour META", "pub pour Meta"), (r"plège", "piège"),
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

