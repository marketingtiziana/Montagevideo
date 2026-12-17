"""« Les 10 meilleurs pays pour s'expatrier en 2027 » : montage 16:9 (1920x1080) au style des shorts pays, habillage Fynovates.
- caméra plein cadre, recadrages A / B / C alternés à chaque coupe, poussée lente ;
- cartes « collage » sobres (1 visuel + 1-2 mots) sur papier ivoire / nuit navy / B-roll assombri, caméra incrustée en haut à droite ;
- B-roll plein écran ou polaroïd incrusté (≥ 2,5 s), fondus doux, aucun flash ni son de transition ;
- sous-titres Lexend, mots-clés sur bout de papier déchiré souligné violet ;
- accroche papier déchiré + synthé « Tiziana · Fondatrice, Fynovates » ; fond musical discret (~17 dB sous la voix).
usage : python3 engine.py <id> [--stage cam,cards,audio,subs,compose] [--preview]
"""
import json, os, re, sys, subprocess, copy, importlib.util, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); YT = os.path.dirname(HERE)
V8, SP = os.path.join(YT, 'v8_pays'), os.path.join(YT, 'shorts_pays')
sys.path.insert(0, HERE)
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
sys.path.insert(1, V8)
EDL = _load('edl_v8', os.path.join(V8, 'edl.py'))
sys.path.insert(0, SP)
SPE = _load('spe', os.path.join(SP, 'engine.py'))          # fonctions audio partagées (ambient, read_wav…)
for _m in ('manifest', 'hook'): sys.modules.pop(_m, None)
sys.path.insert(0, HERE)
import sketch as SKT
from manifest import EPISODES
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/s0806'
MEZZ, VOICE = S + '/mezz.mp4', S + '/voice_proc.wav'
RENDER = os.path.join(V8, 'assets', 'render.js')
BUILD, OUT = os.path.join(HERE, 'build'), os.path.join(HERE, 'output')
BROLL_DIR = os.path.join(HERE, 'assets', 'broll')
FPS, W, Hh, SR = 25, 1920, 1080, 48000
GRADE = SPE.GRADE
FRAMES = {'A': (1920, 0, 0), 'B': (1632, 150, 30), 'C': (1376, 272, 40)}   # largeur, x, y (hauteur = l·9/16), visage x≈960
ORDER = ['A', 'C', 'B', 'A', 'B', 'C']
PIP = (1548, 66, 312, 416)                   # incrustation caméra (portrait) pendant les cartes
PIP_SRC = (600, 0, 720, 960)                 # zone caméra recadrée pour l'incrustation (visage)
SUB_Y_CAM, SUB_Y_CARD, SUB_X_CARD = 968, 930, 800
NAVY_BGR = np.array([46, 8, 13], np.float32)
WORDS_A = os.environ.get('V9_WORDS', os.path.join(BUILD, 'words_A.json'))
ease5, rounded_mask = SPE.ease5, SPE.rounded_mask
GAP_MIN = 3 * FPS                            # fenêtre caméra minimale entre deux habillages plein écran

# ------------------------------------------------------------------ découpage (règles de la vidéo longue v8 : silences ramenés à 0,18–0,24 s)
def load_words():
    return json.load(open(WORDS_A))

def segments(a, b, skip=()):
    EDL.START, EDL.END = a, b
    EDL.DROPS = [(x, y, '') for x, y in skip]
    EDL.words = load_words
    segs = EDL.build()
    return [(round(s * FPS), round(e * FPS)) for s, e in segs if e - s > 0.2]

mapper = SPE.mapper

def card_spans(ep, o):
    sp = []
    for c in ep['cards']:
        a, b = round(o(c['src'][0]) * FPS), round(o(c['src'][1]) * FPS)
        if ep.get('hook'): a = max(a, round(ep['hook_dur'] * FPS))
        sp.append((a, b))
    for k in range(len(sp) - 1):              # pas de « flash » caméra < 3 s entre deux cartes : elles s'enchaînent en fondu
        if 0 < sp[k + 1][0] - sp[k][1] < GAP_MIN: sp[k] = (sp[k][0], sp[k + 1][0])
    return sp

def to_local(x, o, t0):
    """Temps source (float) -> secondes de sortie relatives au début de la carte ; les entiers (coordonnées, tailles) restent tels quels."""
    if isinstance(x, dict): return {k: (v if k in ('src', 'bg') else to_local(v, o, t0)) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return type(x)(to_local(v, o, t0) for v in x)
    if isinstance(x, float): return round(o(x) - t0, 3)
    return x

HERE_DIR = os.path.dirname(os.path.abspath(__file__))

def html_jobs(jobs):
    env = dict(os.environ, VW='1920', VH='1080'); run = []
    for j in jobs:
        if j[0] == 'node':                    # chaque séquence est compressée en WebP dès qu'elle est rendue (disque)
            j = ['sh', '-c', subprocess.list2cmdline(j) + ' && python3 ' + os.path.join(HERE_DIR, 'squash.py') + ' ' + j[3]]
        run.append(subprocess.Popen(j, env=env))
        while sum(p.poll() is None for p in run) >= 3:
            run[[p.poll() is None for p in run].index(True)].wait()
    for p in run: p.wait()

def stage_cards(ep, o, total):
    d = os.path.join(BUILD, ep['id']); jobs = []
    spans = card_spans(ep, o)
    for k, (c, (a, b)) in enumerate(zip(ep['cards'], spans)):
        if b <= a: continue
        cd = os.path.join(d, f'card{k:02d}'); os.makedirs(cd, exist_ok=True)
        for f in os.listdir(cd):
            if f.endswith(('.png', '.webp')): os.remove(os.path.join(cd, f))
        loc = to_local(copy.deepcopy(c), o, a / FPS); loc['dur'] = (b - a) / FPS
        lim = max(.3, min(loc['dur'] - 2.0, loc['dur'] * .6)); els = []
        for e in loc['els']:                  # tout apparaît dans la première partie de la carte et reste
            e = list(e); ti = 5 if e[0] in ('icon', 'text', 'arrow', 'circle', 'box', 'graph', 'num') else 4
            if isinstance(e[ti], (int, float)): e[ti] = round(min(max(e[ti], 0), lim), 3)
            els.append(tuple(e))
        loc['els'] = els
        if loc.get('note'): loc['note'] = (loc['note'][0], loc['note'][1], min(max(0, loc['note'][2]), lim))
        open(os.path.join(cd, 'index.html'), 'w').write(SKT.page(loc))
        jobs.append(['node', RENDER, os.path.join(cd, 'index.html'), cd, f'{(b - a) / FPS:.3f}', str(FPS)])
    for name, (t0, dur, html) in overlays(ep, o).items():
        od = os.path.join(d, name); os.makedirs(od, exist_ok=True)
        for f in os.listdir(od):
            if f.endswith(('.png', '.webp')): os.remove(os.path.join(od, f))
        open(os.path.join(od, 'index.html'), 'w').write(html)
        jobs.append(['node', RENDER, os.path.join(od, 'index.html'), od, f'{dur:.3f}', str(FPS)])
    html_jobs(jobs)

# ------------------------------------------------------------------ calques transparents (accroche, synthé)
def overlays(ep, o):
    import overlays as OV
    out = {}
    if ep.get('hook'): out['hook'] = (0.0, ep['hook_dur'], OV.hook(ep['hook'], ep['hook_dur']))
    if ep.get('lower'):
        t0 = o(ep['lower'][0])
        out['lower'] = (t0, ep['lower'][1], OV.lower_third(ep['lower'][1]))
    return out

# ------------------------------------------------------------------ caméra
MIN_SHOT = 5.0 * FPS                          # un cadrage tient au moins 5 s : pas de plan d'une seconde qui change de valeur

def shot_starts(psegs):
    """Indices des segments qui ouvrent un nouveau plan (changement de cadrage)."""
    out, acc = [0], 0
    for i, (s, e) in enumerate(psegs):
        if i and acc >= MIN_SHOT: out.append(i); acc = 0
        acc += e - s
    if len(out) > 1:                          # dernier plan trop court : on le fusionne avec le précédent
        tail = sum(e - s for s, e in psegs[out[-1]:])
        if tail < MIN_SHOT * .6: out.pop()
    return out

def stage_cam(ep, psegs):
    d = os.path.join(BUILD, ep['id']); os.makedirs(d, exist_ok=True); parts = []; prev = None
    ss = set(shot_starts(psegs)); n = -1
    for i, (s, e) in enumerate(psegs):
        if i in ss:
            n += 1; fr = ORDER[n % len(ORDER)]
            if fr == prev: n += 1; fr = ORDER[n % len(ORDER)]
            prev = fr
        w, x, y = FRAMES[prev]; h = round(w * 9 / 16)
        out = os.path.join(d, f'c{i:03d}.mp4'); parts.append(out)
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{s / FPS:.4f}', '-i', MEZZ, '-frames:v', str(e - s), '-an',
                        '-vf', f'crop={w}:{h}:{x}:{y},scale=1920:1080:flags=lanczos,{GRADE},format=yuv420p',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-r', str(FPS), out], check=True)
    lst = os.path.join(d, 'cam_list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(d, 'cam.mp4')], check=True)
    for p in parts: os.remove(p)
    stage_pip(ep, psegs)

def stage_pip(ep, psegs):
    """Incrustation : toujours le cadre large (A), visage stable ; morceau par morceau (pas de filtre à 300 entrées)."""
    d = os.path.join(BUILD, ep['id']); parts = []
    for i, (s, e) in enumerate(psegs):
        out = os.path.join(d, f'p{i:03d}.mp4'); parts.append(out)
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{s / FPS:.4f}', '-i', MEZZ, '-frames:v', str(e - s), '-an',
                        '-vf', f'crop={PIP_SRC[2]}:{PIP_SRC[3]}:{PIP_SRC[0]}:{PIP_SRC[1]},scale={PIP[2]}:{PIP[3]}:flags=lanczos,{GRADE},format=yuv420p',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-r', str(FPS), out], check=True)
    lst = os.path.join(d, 'pip_list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(d, 'pip.mp4')], check=True)
    for p in parts: os.remove(p)

# ------------------------------------------------------------------ son : voix montée + fond discret ~17 dB sous la voix
def stage_audio(ep, segs, total):
    d = os.path.join(BUILD, ep['id']); n = int(total / FPS * SR)
    v = SPE.read_wav(VOICE); out = np.zeros(n + SR, np.float32)
    fade = int(.008 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32); pos = 0
    for s, e in segs:
        seg = v[int(s / FPS * SR):int(e / FPS * SR)].copy(); seg[:fade] *= ramp; seg[-fade:] *= ramp[::-1]
        out[pos:pos + len(seg)] += seg; pos += len(seg)
    SPE.write_wav(os.path.join(d, 'voice.wav'), out[:n])
    mus = SPE.ambient(n)
    vb = out[:n][:n // 4800 * 4800].reshape(-1, 4800); vr = np.sqrt((vb ** 2).mean(1)); vs = vr[vr > np.percentile(vr, 40)].mean()
    cs = np.cumsum(np.concatenate([[0], mus])); K = 401
    lp = (cs[K:] - cs[:-K]) / K; lp = np.concatenate([np.full(K // 2, lp[0]), lp, np.full(len(mus) - len(lp) - K // 2, lp[-1])])
    mus = (mus - lp).astype(np.float32)
    mus *= vs * 10 ** (-17 / 20) / max(1e-6, np.sqrt((mus ** 2).mean()))
    mus[:SR // 2] *= np.linspace(0, 1, SR // 2); mus[-int(2 * SR):] *= np.linspace(1, 0, int(2 * SR))
    SPE.write_wav(os.path.join(d, 'music.wav'), mus)
    fc = ("[0:a]asplit=2[v][vk];[1:a][vk]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=600[md];"
          "[v][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.0:LRA=9")
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', os.path.join(d, 'voice.wav'), '-i', os.path.join(d, 'music.wav'),
                    '-filter_complex', fc, '-ar', str(SR), os.path.join(d, 'mix.wav')], check=True)

# ------------------------------------------------------------------ sous-titres
def norm(w): return re.sub(r"[«»,.?!:;…\"]", '', w).lower().replace('’', "'")

def chunks(ws, kws, maxw=5, maxc=30):
    kwl = [k.lower().split() for k in kws]; tag = [None] * len(ws)
    for g, k in enumerate(kwl):
        for i in range(len(ws) - len(k) + 1):
            if all(norm(ws[i + j]['t']) == k[j] for j in range(len(k))) and all(tag[i + j] is None for j in range(len(k))):
                for j in range(len(k)): tag[i + j] = g
    out, cur = [], []
    def flush():
        nonlocal cur
        if cur: out.append(dict(ws=cur, kw=False)); cur = []
    i = 0
    while i < len(ws):
        if tag[i] is not None:
            flush(); g = tag[i]; L = len(kwl[g]); out.append(dict(ws=ws[i:i + L], kw=True)); i += L; continue
        w = ws[i]
        if cur and (len(cur) >= maxw or sum(len(x['t']) + 1 for x in cur) + len(w['t']) > maxc): flush()
        cur.append(w)
        if w['t'][-1:] in ',.?!:;': flush()
        i += 1
    flush()
    for k, c in enumerate(out):
        c['s'] = c['ws'][0]['s']
        nxt = out[k + 1]['ws'][0]['s'] if k + 1 < len(out) else None
        end = c['ws'][-1]['e'] + .3
        c['e'] = min(nxt, max(end, c['ws'][-1]['e'] + .05)) if nxt is not None and nxt - c['ws'][-1]['e'] < .6 else end
        c['txt'] = re.sub(r'[,.;:]+$', '', ' '.join(x['t'] for x in c['ws']))
    return out

from PIL import ImageFont
_PF = {}
def scrap_lines(SB, a_, b_, x, y, txt, first, seed):
    """Mot clé sur un bout de papier blanc déchiré (dessin ASS), Lexend navy, trait violet dessous."""
    fs = 62
    if fs not in _PF: _PF[fs] = ImageFont.truetype('/root/.fonts/LexendSemiBold.ttf', fs)
    tw = _PF[fs].getlength(txt)
    if tw > 1100: fs = int(fs * 1100 / tw); tw = 1100
    w, h = tw + 64, fs * 1.45
    rng = np.random.default_rng(seed * 7 + len(txt))
    top = [(x_, rng.uniform(0, 6)) for x_ in np.arange(0, w + 1, 22)]
    bot = [(x_, h - rng.uniform(0, 6)) for x_ in np.arange(w, -1, -22)]
    path = 'm ' + ' l '.join(f'{p:.0f} {q:.0f}' for p, q in top + [(w, h * .5)] + bot + [(0, h * .5)])
    rt = float(rng.uniform(-2.2, 1.2))
    an = (r'\fscx108\fscy108\frz%.1f\alpha&HFF&\t(0,120,\alpha&H00&)\t(0,260,0.6,\fscx100\fscy100\frz%.1f)' % (rt - 2.5, rt)) if first else r'\frz%.1f' % rt
    T0, T1 = SB.ts_ass(a_), SB.ts_ass(b_)
    ul_w = tw * .96; ul = f'm 0 0 l {ul_w:.0f} 0 l {ul_w:.0f} 6 l 0 6'
    ul_an = (r'\clip(%d,%d,%d,%d)\t(250,600,\clip(%d,%d,%d,%d))' % (x - ul_w / 2, y - 200, x - ul_w / 2, y + 200, x - ul_w / 2, y - 200, x + ul_w / 2, y + 200)) if first else ''
    body = ''.join((ch if ch == ' ' else (r'{\alpha&HFF&\t(%d,%d,\alpha&H00&)}' % (90 + i * 14, 210 + i * 14) if first else '') + ch) for i, ch in enumerate(txt))
    return [f"Dialogue: 2,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x + 6},{y + 9}){an}\\bord0\\shad0\\1c&H2E080D&\\1a&HA8&\\blur5\\p1}}{path}",
            f"Dialogue: 3,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x},{y}){an}\\bord0\\shad0\\1c&HFFFFFF&\\p1}}{path}",
            f"Dialogue: 4,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x},{y + fs * .52:.0f}){ul_an}\\frz{rt:.1f}\\bord0\\shad0\\1c&HFF4B5B&\\p1}}{ul}",
            f"Dialogue: 5,{T0},{T1},KP,,0,0,0,,{{\\an5\\pos({x},{y + 2}){an}\\fs{fs}}}{body}"]

def stage_subs(ep, o, kept, total, spans):
    import subs as SB
    SB.FIX = ep.get('fix', [])
    sw = ep.get('subwords')
    if sw and os.path.exists(os.path.join(BUILD, sw)):
        # mots transcrits sur la voix MONTÉE : déjà en temps de sortie, aucun mot perdu autour des coupes
        chars = []
        for w in json.load(open(os.path.join(BUILD, sw))):
            raw = w['w'] if (w['w'].startswith(' ') or w['w'][:1] in "'-,.?!") else ' ' + w['w']
            if not chars: raw = raw.lstrip()
            if not raw.strip(): continue
            ts, te = w['s'], w['s'] + max(.05, min(w['e'] - w['s'], .8)); n = len(raw)
            chars += [[ch, ts + (te - ts) * i / n, ts + (te - ts) * (i + 1) / n] for i, ch in enumerate(raw)]
        ws = SB.words_of(SB.apply_fixes(chars))
    else:
        W_ = [w for w in load_words() if not any(x <= (w['s'] + w['e']) / 2 < y for x, y in ep.get('skip', ()))]
        ws = SB.words_of(SB.apply_fixes(SB.stream(W_, ep['src'][0], ep['src'][1], kept)))
    if ws: ws[0]['t'] = ws[0]['t'][:1].upper() + ws[0]['t'][1:]
    for p_, w_ in zip(ws, ws[1:]):
        if w_['s'] < p_['e']: w_['s'] = p_['e']; w_['e'] = max(w_['e'], w_['s'] + .05)
    cs = chunks(ws, ep.get('kw', []))
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Lexend Medium,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90100820,0,0,0,0,100,100,0,0,1,0,2.5,5,70,70,0,1
Style: P,Lexend Medium,56,&H002E080D,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,70,70,0,1
Style: KP,Lexend SemiBold,62,&H002E080D,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    cards = ep['cards']
    def card_at(t):
        for c, (a, b) in zip(cards, spans):
            if (a + 6) / FPS - .02 <= t < (b - 6) / FPS: return c
        return None
    lines, srt = [], []
    h0 = ep['hook_dur'] if ep.get('hook') else 0.0
    bounds = sorted({(a + 6) / FPS for a, b in spans if b > a} | {(b - 6) / FPS for a, b in spans if b > a})
    for c in cs:
        e = min(c['e'], total / FPS - .02)
        if e <= c['s']: continue
        srt.append((max(0, c['s']), e, ' '.join(x['t'] for x in c['ws'])))
        s0 = max(c['s'], h0, 0)
        if e - s0 < .12: continue
        cutp = [s0] + [x for x in bounds if s0 < x < e] + [e]
        for k in range(len(cutp) - 1):
            a_, b_ = cutp[k], cutp[k + 1]
            if b_ - a_ < .12: continue
            cd = card_at(a_ + .01)
            on_paper = cd is not None and not cd.get('dark') and not cd.get('bg')
            x, y = (SUB_X_CARD, SUB_Y_CARD) if cd is not None else (960, SUB_Y_CAM)
            if c['kw']:
                lines.extend(scrap_lines(SB, a_, b_, x, y, c['txt'], k == 0, len(lines))); continue
            st = 'P' if on_paper else 'C'
            pop = r'\fscx94\fscy94\t(0,110,\fscx100\fscy100)' if k == 0 else ''
            lines.append(f"Dialogue: 1,{SB.ts_ass(a_)},{SB.ts_ass(b_)},{st},,0,0,0,,{{\\an5\\pos({x},{y}){pop}}}{c['txt']}")
    d = os.path.join(BUILD, ep['id'])
    open(os.path.join(d, 'subs.ass'), 'w').write(head + '\n'.join(lines) + '\n')
    os.makedirs(os.path.join(OUT, 'subtitles'), exist_ok=True)
    with open(os.path.join(OUT, 'subtitles', ep['id'] + '.srt'), 'w') as f:
        for k, (a, b, t) in enumerate(srt, 1): f.write(f"{k}\n{SB.ts_srt(a)} --> {SB.ts_srt(b)}\n{t}\n\n")

# ------------------------------------------------------------------ B-roll
def grade(img):
    f = img.astype(np.float32); g = f.mean(2, keepdims=True); f = g + (f - g) * .82
    f = f * np.array([1.03, 1.0, .98], np.float32)          # très léger froid (palette navy / violet)
    return (10 + f * .95).clip(0, 255).astype(np.uint8)

class Clip:
    def __init__(self, name): self.cap = cv2.VideoCapture(os.path.join(BROLL_DIR, name + '.mp4'))
    def read(self):
        ok, img = self.cap.read()
        if not ok: self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0); ok, img = self.cap.read()
        return img

class Broll:
    """broll=[(t0, t1, fichier, 'full'|'pip')] : plein écran en fondu enchaîné doux, ou polaroïd incrusté (côté gauche ou droit)."""
    TB = 8
    def __init__(self, ep, o, spans):
        self.items = []
        for t0, t1, name, mode in ep.get('broll', ()):
            a, b = round(o(t0) * FPS), round(o(t1) * FPS)
            for ca, cb in spans:                # B-roll collé à une carte : il passe dessous (aucun retour caméra éclair)
                if a < ca and ca - GAP_MIN < b: b = ca + 14
                if ca <= a < cb + GAP_MIN: a = cb - 14
            if ep.get('hook'): a = max(a, round(ep['hook_dur'] * FPS))
            if b - a >= 62: self.items.append([a, b, name, mode, None, False])
        for p_, n_ in zip(self.items, self.items[1:]):
            if n_[0] - p_[1] < GAP_MIN and p_[3] == n_[3] == 'full': p_[1] = n_[0] + self.TB; p_[5] = True
    def apply(self, f, frame):
        for k, it in enumerate(self.items):
            a, b, name, mode, cap, hold = it
            if not (a <= f < b): continue
            if cap is None: it[4] = cap = Clip(name)
            img = grade(cap.read())
            n = f - a; t_in = ease5((n + 1) / self.TB); t_out = 1.0 if hold else ease5((b - f) / self.TB); t = min(t_in, t_out)
            z = 1.0 + .05 * (n / max(1, b - a))
            img = cv2.warpAffine(img, np.float32([[z, 0, 960 * (1 - z)], [0, z, 540 * (1 - z)]]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            if mode == 'full':
                frame = (img.astype(np.float32) * t + frame.astype(np.float32) * (1 - t)).astype(np.uint8) if t < 1 else img
            else:
                w, h, bw = 600, 338, 14
                x, y, rot = (1250, 120, -3.0) if mode == 'pip' else (70, 120, 3.0)     # 'pipl' : à gauche
                pic = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
                card = np.empty((h + 2 * bw, w + 2 * bw, 3), np.uint8); card[:] = (255, 255, 255); card[bw:bw + h, bw:bw + w] = pic
                R = cv2.getRotationMatrix2D(((w + 2 * bw) / 2, (h + 2 * bw) / 2), rot, 1.0)
                R[0, 2] += x + w / 2 - (w + 2 * bw) / 2; R[1, 2] += y + h / 2 - (h + 2 * bw) / 2
                warped = cv2.warpAffine(card, R, (W, Hh), flags=cv2.INTER_LINEAR)
                m = cv2.warpAffine(np.ones(card.shape[:2], np.float32), R, (W, Hh), flags=cv2.INTER_LINEAR)[:, :, None]
                shd = cv2.GaussianBlur(np.roll(m[:, :, 0], (16, 10), (0, 1)), (0, 0), 16)[:, :, None] * .38 * t
                fr = frame.astype(np.float32) * (1 - shd)
                frame = (warped.astype(np.float32) * m * t + fr * (1 - m * t)).astype(np.uint8)
        return frame

# ------------------------------------------------------------------ assemblage
def read_overlay(d, name, f):
    return read_frame(os.path.join(d, name, f'f{f:04d}.png'))

def read_frame(p):
    for q in (p, p[:-4] + '.webp'):
        if os.path.exists(q): return cv2.imread(q, cv2.IMREAD_UNCHANGED)
    return None

def over(frame, ov):
    if ov is None or ov.shape[2] != 4: return frame
    al = ov[:, :, 3:4].astype(np.float32) / 255
    return (ov[:, :, :3] * al + frame.astype(np.float32) * (1 - al)).astype(np.uint8)

def stage_compose(ep, o, psegs, total, spans, preview=False):
    d = os.path.join(BUILD, ep['id'])
    starts, acc = [], 0
    for s, e in psegs: starts.append(acc); acc += e - s
    starts = [starts[i] for i in shot_starts(psegs)]
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(d, 'cam.mp4'), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    pdec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(d, 'pip.mp4'), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    os.makedirs(OUT, exist_ok=True)
    outf = os.path.join(OUT, f"{ep['id']}.mp4")
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
                            '-i', os.path.join(d, 'mix.wav'), '-vf', f"ass='{os.path.join(d, 'subs.ass')}'", '-map', '0:v', '-map', '1:a',
                            '-c:v', 'libx264', '-preset', 'faster' if preview else 'medium', '-crf', '22' if preview else '18', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', outf], stdin=subprocess.PIPE)
    px, py, pw, ph = PIP; pmask = rounded_mask(pw, ph, 22); bw = 5
    bmask = rounded_mask(pw + 2 * bw, ph + 2 * bw, 22 + bw)
    shadow = cv2.GaussianBlur(np.pad(bmask[:, :, 0], 40), (0, 0), 14)[:, :, None] * .28
    fsz, psz = W * Hh * 3, pw * ph * 3
    broll = Broll(ep, o, spans); bgcap = {}; last_card = None
    ovs = {k: (round(v[0] * FPS), round((v[0] + v[1]) * FPS)) for k, v in overlays(ep, o).items()}
    for f in range(total):
        cam = np.frombuffer(dec.stdout.read(fsz), np.uint8).reshape(Hh, W, 3)
        pb = pdec.stdout.read(psz); pip = np.frombuffer(pb, np.uint8).reshape(ph, pw, 3) if len(pb) == psz else pip
        k = max(i for i, st in enumerate(starts) if st <= f)
        seg_len = (starts[k + 1] if k + 1 < len(starts) else total) - starts[k]
        z = 1.0 + 0.025 * (f - starts[k]) / max(12, seg_len)
        frame = cv2.warpAffine(cam, np.float32([[z, 0, 960 * (1 - z)], [0, z, 420 * (1 - z)]]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        frame = broll.apply(f, frame)
        ci = next((i for i, (a, b) in enumerate(spans) if a <= f < b), None)
        if ci is not None:
            a, b = spans[ci]; cdef = ep['cards'][ci]
            card = read_frame(os.path.join(d, f'card{ci:02d}', f'f{min(f - a, b - a - 1):04d}.png'))
            if card.shape[2] == 4:
                if cdef.get('bg'):
                    if ci not in bgcap: bgcap[ci] = Clip(cdef['bg'])
                    bimg = bgcap[ci].read(); zb = 1.0 + .05 * (f - a) / max(1, b - a)
                    bimg = cv2.warpAffine(bimg, np.float32([[zb, 0, 960 * (1 - zb)], [0, zb, 540 * (1 - zb)]]), (W, Hh), borderMode=cv2.BORDER_REFLECT)
                    base = grade(bimg).astype(np.float32) * .42 + NAVY_BGR * .40
                    al = card[:, :, 3:4].astype(np.float32) / 255
                    cf = card[:, :, :3] * al + base * (1 - al)
                else: cf = card[:, :, :3].astype(np.float32)
            else: cf = card.astype(np.float32)
            y0, x0 = py - bw - 40 + 10, px - bw - 40
            hh_, ww_ = shadow.shape[:2]; cf[y0:y0 + hh_, x0:x0 + ww_] *= (1 - shadow[:Hh - y0, :W - x0])
            reg = cf[py - bw:py + ph + bw, px - bw:px + pw + bw]
            reg[:] = 255 * bmask + reg * (1 - bmask)
            reg = cf[py:py + ph, px:px + pw]; reg[:] = pip.astype(np.float32) * pmask + reg * (1 - pmask)
            comp = cf; TF = 6
            adj_prev = ci > 0 and spans[ci - 1][1] == a
            adj_next = ci + 1 < len(spans) and spans[ci + 1][0] == b
            k_in, k_out = f - a, b - 1 - f
            src = last_card if (adj_prev and last_card is not None) else frame.astype(np.float32)
            if k_in < TF and a > 0: t_ = ease5((k_in + 1) / (TF + 1)); comp = comp * t_ + src * (1 - t_)
            elif k_out < TF and b < total and not adj_next: t_ = ease5((k_out + 1) / (TF + 1)); comp = comp * t_ + frame.astype(np.float32) * (1 - t_)
            if k_in >= TF: last_card = comp
            frame = comp.clip(0, 255).astype(np.uint8)
        for name, (oa, ob) in ovs.items():
            if oa <= f < ob: frame = over(frame, read_overlay(d, name, f - oa))
        enc.stdin.write(np.ascontiguousarray(frame).tobytes())
    enc.stdin.close(); enc.wait(); dec.kill(); pdec.kill()
    return outf

def check_rhythm(ep, o, psegs, total, spans, min_cam=3.0, min_item=3.0):
    """Contrôle des transitions : aucune carte / B-roll / fenêtre caméra entre deux habillages plus courte que ~3 s."""
    items = [(a, b, f'carte {k}') for k, (a, b) in enumerate(spans)]
    br = Broll(ep, o, spans)
    items += [(a, b, f'broll {n} {m}') for a, b, n, m, _, _ in br.items if m == 'full']
    for t0, t1, n, m in ep.get('broll', ()):
        if not any(it[2] == n for it in br.items): print(f'  ! broll {n} ({t0}) supprimé (chevauche une carte ou trop court)')
    items.sort(); bad = 0
    for a, b, nm in items:
        if (b - a) / FPS < min_item: print(f'  ! {nm} trop court : {(b - a) / FPS:.1f}s à {a / FPS:.1f}s'); bad += 1
    for (a1, b1, n1), (a2, b2, n2) in zip(items, items[1:]):
        g = (a2 - b1) / FPS
        if 0 < g < min_cam: print(f'  ! caméra seulement {g:.1f}s entre {n1} et {n2} ({b1 / FPS:.1f}s)'); bad += 1
        if g < -20 / FPS and not (n1.startswith('carte') and n2.startswith('carte')): print(f'  ! chevauchement {n1} / {n2} à {a2 / FPS:.1f}s')
    ss = shot_starts(psegs); st = [sum(e - s for s, e in psegs[:i]) for i in ss]
    print(f'  rythme : {len(ss)} plans caméra, plus court {min(b - a for a, b in zip(st, st[1:] + [total])) / FPS:.1f}s, {bad} alerte(s)', flush=True)
    return bad

def run(eid, stages, preview=False):
    ep = next(e for e in EPISODES if e['id'] == eid)
    segs = segments(*ep['src'], ep.get('skip', ())); o, kept, total = mapper(segs)
    psegs = SPE.picture_segments(segs, max_len=999.0) if False else segs
    os.makedirs(os.path.join(BUILD, eid), exist_ok=True)
    spans = card_spans(ep, o)
    print(eid, f'{total / FPS:.1f}s', len(psegs), 'plans', len(ep['cards']), 'cartes', flush=True)
    json.dump(dict(segs=segs, spans=spans, total=total), open(os.path.join(BUILD, eid, 'timeline.json'), 'w'))
    check_rhythm(ep, o, psegs, total, spans)
    if 'cam' in stages: stage_cam(ep, psegs)
    if 'pip' in stages: stage_pip(ep, psegs)
    if 'cards' in stages: stage_cards(ep, o, total)
    if 'audio' in stages: stage_audio(ep, segs, total)
    if 'subs' in stages: stage_subs(ep, o, kept, total, spans)
    if 'compose' in stages: print('OK', stage_compose(ep, o, psegs, total, spans, preview), flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    st = a[a.index('--stage') + 1].split(',') if '--stage' in a else ['cam', 'cards', 'audio', 'subs', 'compose']
    run(a[0], st, '--preview' in a)
