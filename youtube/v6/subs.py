"""Sous-titres FR : corrige la transcription, la cale sur la timeline montée, écrit .srt et .ass."""
import json, os, re
from timeline import G, FPS, COLD_OPEN, HERE
from plan import build_clips
from gfx_tpls import PIP_TPLS

CLIPS, TOTAL_F = build_clips()

# Corrections relues à partir de l'audio (transcription automatique -> texte exact).
# ⚠ = passage à réécouter (voir VERIFICATIONS.md)
FIX = [
    (r"T'inquiète, il y a", "« T'inquiète, il y a"), (r"entre les deux pays\. Cette phrase", "entre les deux pays ». Cette phrase"),
    (r"groupes Facebook d'Expatrier", "groupes Facebook d'expatriés"),
    (r"décident littéralement de où et combien tu payes", "décident littéralement d'où et de combien tu paies"),
    (r"appris à les lire, aujourd'hui", "appris à les lire. Aujourd'hui"),
    (r"ta vie d'expatrier, Et pour", "ta vie d'expatrié. Et pour"),
    (r"Julien pour être imposé", "Julien pourrait être imposé"),
    (r"en France et par son pays", "en France, et par son pays"),
    (r"d'imposer par catégorie", "d'imposer, catégorie par catégorie"), (r"catégorie par catégorie de revenus\. Les loyers, tel pays\.", "catégorie par catégorie de revenus. Les loyers : tel pays."),
    (r"Les dividendes, tel partage\.", "Les dividendes : tel partage."), (r"Les salaires, telle règle\.", "Les salaires : telle règle."),
    (r"elles organisent", "elle organise"), (r"le modèle de OCDE", "le modèle de l'OCDE"),
    (r"négociées, on y reviendra, c'est", "négociées. On y reviendra : c'est"),
    (r"Partie 2, étape 1 de la lecture, où", "Partie 2. Étape 1 de la lecture : où"),
    (r"l'état de", "l'État de"), (r"l'Etat qui la verse ou", "l'État qui la verse. Ou"), (r"ton état de", "ton État de"), (r"Ton état de", "Ton État de"),
    (r"fiscallement", "fiscalement"), (r"il arrive très qu'une", "il arrive très souvent qu'une"),
    (r"La France dit « il est résident chez nous »\. Le pays dit « non, c'est chez nous, mais il y a un conflit »\.", "La France dit : « Il est résident chez nous ». Le pays dit : « Non, c'est chez nous ». Il y a un conflit."),
    (r"la Convention", "la convention"), (r"La Convention", "La convention"), (r"tiebreaker rules", "tie-breaker rules"),
    (r"permanent\?", "permanent ?"), (r"vitaux\?", "vitaux ?"), (r"départagé\?", "départagé ?"),
    (r"Son loyer permanent", "Son foyer permanent"), (r"pour ces revenus français", "pour ses revenus français"),
    (r"les mentions\.", "les pensions."), (r"bénéfices d'entreprises", "bénéfices d'entreprise"), (r"propriétés intellectuelles", "propriété intellectuelle"),
    (r"sur titre en général\. et les", "sur titres en général, et les"), (r"ça veut dire l'autre pays", "ça veut dire que l'autre pays"),
    (r"taxe sur ses loyers", "taxe ses loyers"), (r"0%", "0 %"), (r"25 ?%", "25 %"), (r"183 jours", "183 jours"),
    (r"exénore", "exonère"), (r"tombent des nus", "tombent des nues"), (r"Généralement, plafonner", "Généralement plafonné"),
    (r"conventions récente de", "conventions récentes de"), (r"En un mot sur la paperasse", "Un mot sur la paperasse"),
    (r"rien son inconformité", "rien sans conformité"), (r"décide de où part", "décident d'où part"),
    (r"Construise ta stratégie avec, croiser", "Construire ta stratégie avec, croiser"),
    (r"prépares expatriation", "prépares une expatriation"), (r"On analyse la situation", "On analyse ta situation"),
    (r"ta résence fiscale", "ta résidence fiscale"), (r"traité, et étapes", "traité, et les étapes"),
    (r"jouent sur toi", "jouent pour toi"),                                       # ⚠ « sur » ou « pour » : à réécouter
    (r"Ciao!", "Ciao !"), (r"ciao!", "Ciao !"), (r"\. Ciao", ". Ciao"),
    (r"99 ?%", "99 %"), (r"« t'inquiète, il y a une convention »", "« t'inquiète, il y a une convention »"),
    (r"^Voilà pourquoi", "Voilà pourquoi"),
    (r"ça existe Commençons", "ça existe ? Commençons"),
    (r"C'est parti Partie 1", "C'est parti ! Partie 1"),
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
        o = None
        if True:
            for k in range(0, 41):           # premier point gardé en partant du début du mot
                tt = w['s'] + k * (w['e'] - w['s']) / 40
                if mapper(tt) is not None: o = mapper(tt); mid = tt; break
        if o is None: continue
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
