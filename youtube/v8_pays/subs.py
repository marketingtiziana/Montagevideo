"""Sous-titres FR : corrige la transcription, la cale sur la timeline montée, écrit .srt et .ass."""
import json, os, re
from timeline import G, FPS, COLD_OPEN, HERE
from plan import build_clips
from gfx_tpls import PIP_TPLS

CLIPS, TOTAL_F = build_clips()

# Corrections relues à partir de l'audio (transcription automatique -> texte exact).
# ⚠ = passage à réécouter (voir VERIFICATIONS.md)
FIX = [
    (r"peut nier ton", "peut devenir ton"), (r"vie\?", "vie ?"), (r"0 ?% d'impôts", "0 % d'impôt"),
    (r"dans le bonheur", "dans le bon ordre"), (r"pays d'expatriation fiscalité", "pays d'expatriation : fiscalité"),
    (r"je donne deux techniques", "je te donne deux techniques"),
    (r"Allez, la malaisie par exemple est", "La Malaisie, par exemple, est"), (r"malaisie", "Malaisie"),
    (r"de disruption minimale", "de disruption minimal"), (r"au milieu de tension", "au milieu de tensions"),
    (r"à un cours réel", "a un coût réel"), (r"historique législative", "historique législatif"),
    (r"méfiance à un pays", "méfiance : un pays"), (r"contre-courant de tous ce que", "contre-courant de tout ce que"),
    (r"0 ?% dans le régime et dans le viseur", "0 % dans le viseur"), (r"organisations internationale ", "organisations internationales "),
    (r"10 ?% de flat tax", "10 % de flat tax"), (r"durciront et toi", "durciront, et toi"),
    (r"difficultés budgétaires", "difficulté budgétaire"), (r"votalité", "volatilité"),
    (r"\bavec avec\b", "avec"),
    (r"\bEst Est-ce", "Est-ce"),
    (r"1\. Quel", "Un : quel"), (r"2\. Est-ce", "Deux : est-ce"), (r"3\. Est-ce", "Trois : est-ce"),
    (r"Dividende, plus-value, crypto, situation en A évidemment", "Dividendes, plus-values, crypto, salaires évidemment"),
    (r"convention de non double imposition", "convention de non-double imposition"),
    (r"stable, assumée, intégrée", "stable, assumé, intégré"), (r"protège ton patrimoine \?", "protège ton patrimoine."),
    (r"fragile et le met en danger \?", "fragile le met en danger."),
    (r"entrepreneur attentionnel", "entrepreneur international"), (r"un compte 106 mois", "un compte sans six mois"),
    (r"combatant", "combattant"), (r"Et le point critique", "Et c'est le point critique"), (r"Enfin la devise", "Enfin, la devise"),
    (r"20 ?% et fasse", "20 % efface"), (r"20 ?% en un an", "20 % en un an"),
    (r"Le régime simple des revenus et ton épargne reste en devises fortes", "La règle simple : tes revenus et ton épargne restent en devises fortes"),
    (r"euros, dollars et la monnaie locale ne sert", "euros, dollars, et la monnaie locale ne sert"),
    (r"l'échange d'information bancaire", "l'échange automatique d'informations bancaires"),
    (r"résence fiscale", "résidence fiscale"), (r"résidence permanence", "résidence permanente"),
    (r"Le visa, investisseur", "Le visa investisseur"), (r"à un vrai statut", "à un vrai statut"),
    (r"durable, le vrai business", "durable. Le vrai business"),
    (r"c'est la assurance", "c'est l'assurance"), (r"de plein droit, Ou si", "de plein droit, ou si"),
    (r"présente d'habitude, La bonne", "présente d'habitude. La bonne"), (r"est-ce que c'est cher, c'est", "« est-ce que c'est cher ? », c'est"),
    (r"pour ce que je paye \?", "pour ce que je paie ? »"), (r"c'est qu'est-ce que", "c'est « qu'est-ce que"),
    (r"ostentatoire \?", "ostentatoire."), (r"expatries", "expatriés"), (r"plus, Et par ne moins,", "plus et y épargnent moins."),
    (r"te le réinvestit", "tu le réinvestis"), (r"loyer en deux pièces correctes, course", "loyer d'un deux-pièces correct, courses"),
    (r"une restaurant santé", "une assurance santé"), (r"marches filmées", "marche filmées"),
    (r"les fameux small streets", "les fameux « walking tours »"),
    (r"Instagram\. d'expatrier\.", "Instagram d'expatriés."), (r"c'est en six d'attente", "c'est six mois d'attente"),
    (r"fiscalité, pérenne", "fiscalité pérenne"), (r"ratio coqualité de vie", "ratio coût-qualité de vie"),
    (r"connaître\. Toi, un exemple", "connaître : toi. Un exemple"), (r"exceptionnelle, nature, quatre vies", "exceptionnelle : nature, cadre de vie"),
    (r"aux risques", "au risque"), (r"fiscallement", "fiscalement"),
    (r"choisir une destination", "choisir une destination"), (r"dans ses 5 critères\. ton", "de ces 5 critères : ton"),
    (r"pour ton projet\. Les pays", "pour ton projet : les pays"),
    (r"Ciao!", "Ciao !"), (r"ciao !", "ciao !"),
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
        if cur: cues.append(dict(text=' '.join(w['t'] for w in cur), s=cur[0]['s'], e=cur[-1]['e'], ws=list(cur)))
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
                cues.append(dict(text=' '.join(x['t'] for x in keep), s=keep[0]['s'], e=keep[-1]['e'], ws=list(keep)))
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
    from plan import src2out
    ch = []
    from edl import START, END
    body = apply_fixes(stream(words, START - 0.3, END + 0.3, lambda t: src2out(t, CLIPS)))
    cues = make_cues(words_of(ch)) + make_cues(words_of(body))
    for i, c in enumerate(cues):
        c['text'] = nbsp(c['text'])
        if i == 0 or cues[i-1]['text'].rstrip()[-1:] in '.?!':
            c['text'] = c['text'][:1].upper() + c['text'][1:]
            if c.get('ws'): c['ws'][0] = dict(c['ws'][0], t=c['ws'][0]['t'][:1].upper() + c['ws'][0]['t'][1:])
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
            pass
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
Style: Main,Fraunces Medium,54,&H00FFFFFF,&H00FFFFFF,&H6A2E080D,&HA0000000,0,0,0,0,100,100,0.2,0,1,1.8,2.2,2,220,220,66,1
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
            txt = kinetic(c, lines)   # mots qui apparaissent un à un (style référence)
            f.write(f"Dialogue: 0,{ts_ass(c['s'])},{ts_ass(c['e'])},{st},,0,0,0,,{{\\fad(60,120)}}{txt}\n")
    return len(cues)

def m_ok(l): return True

def kinetic(c, lines):
    ws = c.get('ws') or [dict(t=x, s=c['s'], e=c['s']) for x in c['text'].split(' ')]
    L = two_lines(' '.join(w['t'] for w in ws))
    n1 = len(L[0].split(' ')) if len(L) > 1 else len(ws)
    out = []
    for k, w in enumerate(ws):
        t = nbsp(w['t'])
        ms = max(0, int(round((w['s'] - c['s']) * 1000)))
        tok = f"{{\\alpha&HFF&\\t({ms},{ms + 110},\\alpha&H00&)}}{t}" if ms > 30 else f"{{\\alpha&H00&}}{t}"
        sep = '' if k == 0 else (r'\N' if k == n1 else ('\\h' if t[:1] in ':;?!»%' else ' '))
        out.append(sep + tok)
    return ''.join(out)

if __name__ == '__main__':
    cues = build()
    n = write(cues)
    print(n, 'sous-titres')
    for c in cues[:12] + cues[100:108]: print(f"{c['s']:7.2f}-{c['e']:7.2f} {c['text']}")
