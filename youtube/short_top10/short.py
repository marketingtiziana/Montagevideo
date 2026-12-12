"""Short 9:16 (1080x1920) tiré de « Les 10 meilleurs pays pour s'expatrier en 2027 » — style de la vidéo longue, en plus poussé :
- caméra plein cadre vertical, recadrages A / C / B alternés (punch-in) toutes les ~2,6-3,5 s, poussée lente ;
- motion design et B-roll en PLEIN ÉCRAN : aucune incrustation caméra (pas d'encart avec le visage) ;
- cartes Fynovates (ivoire / nuit navy, Lexend, papier déchiré) + compteur animé, camembert, schéma vertical ;
- accroche en ouverture, barre de progression, sous-titres Lexend avec mots-clés sur papier déchiré ;
- voix montée sur les mêmes coupes que la vidéo longue (silences ramenés à 0,18–0,24 s), fond musical discret ~17 dB sous la voix.
usage : python3 short.py <id> [--stage cam,cards,audio,subs,compose] [--preview]
"""
import json, os, re, sys, copy, subprocess, importlib.util, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); YT = os.path.dirname(HERE); V9 = os.path.join(YT, 'v9_top10')
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
sys.path.insert(0, V9)
E = _load('v9e', os.path.join(V9, 'engine.py'))          # découpage, son, sous-titres, B-roll : mêmes réglages que la vidéo longue
sys.path.insert(0, HERE)
import sk9 as SK
from shorts import SHORTS

BUILD, OUT = os.path.join(HERE, 'build'), os.path.join(HERE, 'output')
E.BUILD, E.OUT = BUILD, OUT
FPS, W, Hh = 25, 1080, 1920
MEZZ, RENDER, GRADE = E.MEZZ, E.RENDER, E.GRADE
FRAMES = {'A': (606, 680, 0), 'B': (520, 722, 22), 'C': (450, 758, 46)}   # largeur, x, y dans l'image 1920x1080 (hauteur = l·16/9)
ORDER = ['A', 'C', 'B', 'A', 'B', 'C']
MIN_SHOT = int(2.6 * FPS)
SUB_Y_CAM, SUB_Y_CARD = 1330, 1500
TF = 6                                                     # fondu d'entrée / sortie des habillages (images)
ease5 = E.ease5

# ------------------------------------------------------------------ caméra
def shot_starts(segs):
    out, acc = [0], 0
    for i, (s, e) in enumerate(segs):
        if i and acc >= MIN_SHOT: out.append(i); acc = 0
        acc += e - s
    if len(out) > 1 and sum(e - s for s, e in segs[out[-1]:]) < MIN_SHOT * .6: out.pop()
    return out

def stage_cam(ep, segs):
    d = os.path.join(BUILD, ep['id']); os.makedirs(d, exist_ok=True); parts = []; ss = set(shot_starts(segs)); n = -1; prev = None
    for i, (s, e) in enumerate(segs):
        if i in ss:
            n += 1; fr = ORDER[n % len(ORDER)]
            if fr == prev: n += 1; fr = ORDER[n % len(ORDER)]
            prev = fr
        w, x, y = FRAMES[prev]; h = round(w * 16 / 9)
        out = os.path.join(d, f'c{i:03d}.mp4'); parts.append(out)
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{s / FPS:.4f}', '-i', MEZZ, '-frames:v', str(e - s), '-an',
                        '-vf', f'crop={w}:{h}:{x}:{y},scale={W}:{Hh}:flags=lanczos,{GRADE},format=yuv420p',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-r', str(FPS), out], check=True)
    lst = os.path.join(d, 'cam_list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(d, 'cam.mp4')], check=True)
    for p in parts: os.remove(p)

# ------------------------------------------------------------------ habillages plein écran : cartes et B-roll sur une même piste
def items(ep, o):
    """[(a, b, 'card', k) | (a, b, 'broll', nom)] en images de sortie, triés ; deux habillages séparés de < 3 s s'enchaînent."""
    it = [(round(o(c['src'][0]) * FPS), round(o(c['src'][1]) * FPS), 'card', k) for k, c in enumerate(ep['cards'])]
    it += [(round(o(t0) * FPS), round(o(t1) * FPS), 'broll', n) for t0, t1, n in ep.get('broll', ())]
    it.sort()
    for k in range(len(it) - 1):
        if 0 < it[k + 1][0] - it[k][1] < 3 * FPS: it[k] = (it[k][0], it[k + 1][0]) + it[k][2:]
    return it

def html_jobs(jobs):
    env = dict(os.environ, VW=str(W), VH=str(Hh)); run = []
    for j in jobs:
        j = ['sh', '-c', subprocess.list2cmdline(j) + ' && python3 ' + os.path.join(V9, 'squash.py') + ' ' + j[3]]
        run.append(subprocess.Popen(j, env=env))
        while sum(p.poll() is None for p in run) >= 3: run[[p.poll() is None for p in run].index(True)].wait()
    for p in run: p.wait()

def to_local(x, o, t0):
    if isinstance(x, dict): return {k: (v if k in ('src',) else to_local(v, o, t0)) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return type(x)(to_local(v, o, t0) for v in x)
    if isinstance(x, float): return round(o(x) - t0, 3)
    return x

def clean(dd):
    os.makedirs(dd, exist_ok=True)
    for f in os.listdir(dd):
        if f.endswith(('.png', '.webp')): os.remove(os.path.join(dd, f))

def stage_cards(ep, o, total):
    d = os.path.join(BUILD, ep['id']); jobs = []
    for a, b, kind, k in items(ep, o):
        if kind != 'card' or b <= a: continue
        c = ep['cards'][k]; cd = os.path.join(d, f'card{k:02d}'); clean(cd)
        loc = to_local(copy.deepcopy(c), o, a / FPS); loc['dur'] = (b - a) / FPS
        open(os.path.join(cd, 'index.html'), 'w').write(SK.page(loc))
        jobs.append(['node', RENDER, os.path.join(cd, 'index.html'), cd, f'{(b - a) / FPS:.3f}', str(FPS)])
    for name, (t0, dur, html) in overlays(ep, o, total).items():
        od = os.path.join(d, name); clean(od); open(os.path.join(od, 'index.html'), 'w').write(html)
        jobs.append(['node', RENDER, os.path.join(od, 'index.html'), od, f'{dur:.3f}', str(FPS)])
    html_jobs(jobs)

# ------------------------------------------------------------------ calques transparents : accroche, renvoi vers la vidéo complète
HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Lex;src:url('file://{SK.FONTS}/b_45b4c66f2c.woff2') format('woff2');font-weight:100 900}}
@font-face{{font-family:Lex;src:url('file://{SK.FONTS}/b_83ea954453.woff2') format('woff2');font-weight:100 900;unicode-range:U+0100-02BA,U+2020,U+20A0-20AB}}
html,body{{margin:0;width:{W}px;height:{Hh}px;background:transparent;overflow:hidden;font-family:Lex;-webkit-font-smoothing:antialiased}}
.w{{display:inline-block;animation:wi .45s cubic-bezier(.16,1,.3,1) both}}
@keyframes wi{{from{{opacity:0;transform:translateY(.3em)}}to{{opacity:1;transform:none}}}}
.sheet{{position:relative;display:inline-block;filter:drop-shadow(0 14px 22px rgba(13,8,46,.45))}}
.sheet:before{{content:'';position:absolute;inset:0;background:linear-gradient(175deg,#FFFFFF,#F1F0F7);
  clip-path:polygon(0% 5%,5% 1%,11% 4%,18% 0%,26% 4%,33% 1%,41% 5%,49% 1%,57% 4%,64% 0%,72% 4%,80% 1%,88% 5%,95% 1%,100% 6%,99% 50%,100% 95%,94% 99%,87% 96%,79% 100%,71% 96%,63% 99%,55% 95%,47% 100%,39% 96%,31% 99%,23% 95%,15% 100%,8% 96%,1% 99%,0% 94%,1% 50%)}}
"""
TAIL = '<i id="m"></i><script>document.fonts.ready.then(()=>{window.READY=true});</script></body></html>'

def words(txt, t0, step=.08):
    return ' '.join(f'<span class="w" style="animation-delay:{t0 + i * step:.2f}s">{w}</span>' for i, w in enumerate(txt.split()))

def hook_html(h, dur):
    tag, big, sub = h
    return HEAD + f"""
.wrap{{position:absolute;left:50%;top:1040px;transform:translate(-50%,-50%);text-align:center;animation:out .3s ease {dur - .3:.2f}s forwards}}
.tag{{display:inline-block;padding:12px 26px;border-radius:40px;background:{SK.V};color:#fff;font-size:34px;font-weight:600;letter-spacing:.02em;
  box-shadow:0 10px 24px rgba(13,8,46,.35);animation:pop .45s cubic-bezier(.3,1.5,.5,1) .05s both}}
.sheet{{margin-top:22px;padding:18px 54px 26px;transform:rotate(-2deg);animation:slap .5s cubic-bezier(.16,1,.3,1) .2s both}}
.big{{position:relative;font-size:150px;font-weight:750;letter-spacing:-.03em;color:{SK.INK};line-height:1}}
.sub{{margin:26px auto 0;width:960px;font-size:60px;line-height:1.2;font-weight:650;color:#fff;text-shadow:0 4px 26px rgba(0,0,0,.6)}}
.sub b{{color:#C9C2FF}}
@keyframes pop{{from{{opacity:0;transform:scale(.8)}}}}
@keyframes slap{{from{{opacity:0;transform:rotate(-6deg) scale(1.25)}}}}
@keyframes out{{to{{opacity:0;transform:translate(-50%,-50%) scale(.96)}}}}
</style></head><body><div class="wrap"><div class="tag">{tag}</div><br><div class="sheet"><div class="big">{big}</div></div>
<div class="sub">{words(sub, .75, .12)}</div></div><i id="m"></i><script>document.fonts.ready.then(()=>{{const b=document.querySelector('.big'),s=document.querySelector('.sheet');
if(s.offsetWidth>980)b.style.fontSize=(150*870/(s.offsetWidth-108)).toFixed(0)+'px';window.READY=true}});</script></body></html>"""

def end_html(txt, dur):
    return HEAD + f"""
.pill{{position:absolute;left:50%;top:1040px;transform:translate(-50%,-50%);display:flex;align-items:center;gap:20px;padding:20px 34px 20px 22px;border-radius:28px;
  background:rgba(255,255,255,.97);box-shadow:0 18px 40px rgba(13,8,46,.35);white-space:nowrap;animation:inn .55s cubic-bezier(.16,1,.3,1) both}}
.pill img{{width:58px;height:58px;border-radius:14px}}
.t{{font-size:40px;font-weight:650;color:{SK.INK}}} .t b{{color:{SK.V}}}
@keyframes inn{{from{{opacity:0;transform:translate(-50%,-30%) scale(.94)}}}}
</style></head><body><div class="pill"><img src="file://{SK.BRAND}/icon_navy.png"><div class="t">{txt}</div></div>""" + TAIL

def overlays(ep, o, total):
    out = {}
    if ep.get('hook'): out['hook'] = (0.0, ep['hook_dur'], hook_html(ep['hook'], ep['hook_dur']))
    last_end = max((b for a, b, *_ in items(ep, o)), default=0)
    if ep.get('end') and last_end < total - FPS:
        t0 = o(ep['end'][0]); out['end'] = (t0, total / FPS - t0, end_html(ep['end'][1], total / FPS - t0))
    return out

# ------------------------------------------------------------------ sous-titres (même typographie que la vidéo longue, gabarit vertical)
def stage_subs(ep, o, kept, total, its):
    SB = E.SB if hasattr(E, 'SB') else __import__('subs')
    SB.FIX = ep.get('fix', [])
    W_ = [w for w in (long_words() if ep.get('longwords', True) else E.load_words()) if not any(x <= (w['s'] + w['e']) / 2 < y for x, y in ep.get('skip', ()))]
    ws = SB.words_of(SB.apply_fixes(SB.stream(W_, ep['src'][0], ep['src'][1], kept)))
    if ws: ws[0]['t'] = ws[0]['t'][:1].upper() + ws[0]['t'][1:]
    for p_, w_ in zip(ws, ws[1:]):
        if w_['s'] < p_['e']: w_['s'] = p_['e']; w_['e'] = max(w_['e'], w_['s'] + .05)
    cs = E.chunks(ws, ep.get('kw', []), maxw=4, maxc=22)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {Hh}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Lexend SemiBold,98,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90100820,0,0,0,0,100,100,0,0,1,0,3,5,60,60,0,1
Style: P,Lexend SemiBold,92,&H002E080D,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: KP,Lexend SemiBold,96,&H002E080D,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    cov = [(a, b, ep['cards'][k] if kind == 'card' else None) for a, b, kind, k in its]
    def at(t):
        for a, b, c in cov:
            if (a + TF) / FPS - .02 <= t < (b - TF) / FPS: return True, c
        return False, None
    bounds = sorted({(a + TF) / FPS for a, b, _ in cov} | {(b - TF) / FPS for a, b, _ in cov})
    h0 = ep['hook_dur'] if ep.get('hook') else 0.0
    lines, srt = [], []
    for c in cs:
        e = min(c['e'], total / FPS - .02)
        if e <= c['s']: continue
        srt.append((max(0, c['s']), e, ' '.join(x['t'] for x in c['ws'])))
        s0 = max(c['s'], h0)
        if e - s0 < .12: continue
        cutp = [s0] + [x for x in bounds if s0 < x < e] + [e]
        for k in range(len(cutp) - 1):
            a_, b_ = cutp[k], cutp[k + 1]
            if b_ - a_ < .12: continue
            cov_, cd = at(a_ + .01)
            on_paper = cd is not None and not cd.get('dark')
            y = SUB_Y_CARD if cov_ else SUB_Y_CAM
            if c['kw']:
                lines.extend(scrap(SB, a_, b_, W // 2, y, c['txt'], k == 0, len(lines))); continue
            st = 'P' if on_paper else 'C'
            pop = r'\fscx90\fscy90\t(0,120,\fscx100\fscy100)' if k == 0 else ''
            lines.append(f"Dialogue: 1,{SB.ts_ass(a_)},{SB.ts_ass(b_)},{st},,0,0,0,,{{\\an5\\pos({W // 2},{y}){pop}}}{c['txt']}")
    d = os.path.join(BUILD, ep['id'])
    open(os.path.join(d, 'subs.ass'), 'w').write(head + '\n'.join(lines) + '\n')
    os.makedirs(os.path.join(OUT, 'subtitles'), exist_ok=True)
    with open(os.path.join(OUT, 'subtitles', ep['id'] + '.srt'), 'w') as f:
        for k, (a, b, t) in enumerate(srt, 1): f.write(f"{k}\n{SB.ts_srt(a)} --> {SB.ts_srt(b)}\n{t}\n\n")

def long_words():
    """Mots de la vidéo longue (transcrits sur la voix montée, reprises insérées à la main) ramenés en temps source."""
    tl = json.load(open(os.path.join(V9, 'build', 'top10_full', 'timeline.json')))
    starts, acc = [], 0
    for a, b in tl['segs']: starts.append(acc); acc += b - a
    def src(t):
        f = t * FPS
        for (a, b), st in zip(tl['segs'], starts):
            if f < st + (b - a): return (a + f - st) / FPS
        return None
    out = []
    for w in json.load(open(os.path.join(V9, 'build', 'words_full_out.json'))):
        s_, e_ = src(w['s']), src(w['e'])
        if s_ is None: continue
        if e_ is None or e_ < s_ or e_ - s_ > 2: e_ = s_ + (w['e'] - w['s'])
        out.append(dict(w=w['w'], s=s_, e=e_))
    return out

def scrap(SB, a_, b_, x, y, txt, first, seed):
    """Mot-clé sur bout de papier déchiré (repris de la vidéo longue, largeur limitée au format vertical)."""
    from PIL import ImageFont
    fs = 96; K = .66                                              # libass rend Lexend ≈ 0,66 × la taille PIL
    tw = ImageFont.truetype('/root/.fonts/LexendSemiBold.ttf', round(fs * K)).getlength(txt)
    if tw > 860: fs = int(fs * 860 / tw); tw = 860
    w, h = tw + 56, fs * K * 1.5
    rng = np.random.default_rng(seed * 7 + len(txt))
    top = [(x_, rng.uniform(0, 6)) for x_ in np.arange(0, w + 1, 22)]
    bot = [(x_, h - rng.uniform(0, 6)) for x_ in np.arange(w, -1, -22)]
    path = 'm ' + ' l '.join(f'{p:.0f} {q:.0f}' for p, q in top + [(w, h * .5)] + bot + [(0, h * .5)])
    rt = float(rng.uniform(-2.2, 1.2))
    an = (r'\fscx112\fscy112\frz%.1f\alpha&HFF&\t(0,120,\alpha&H00&)\t(0,260,0.6,\fscx100\fscy100\frz%.1f)' % (rt - 3, rt)) if first else r'\frz%.1f' % rt
    T0, T1 = SB.ts_ass(a_), SB.ts_ass(b_)
    ul_w = tw * .96; ul = f'm 0 0 l {ul_w:.0f} 0 l {ul_w:.0f} 7 l 0 7'
    ul_an = (r'\clip(%d,%d,%d,%d)\t(250,600,\clip(%d,%d,%d,%d))' % (x - ul_w / 2, y - 200, x - ul_w / 2, y + 200, x - ul_w / 2, y - 200, x + ul_w / 2, y + 200)) if first else ''
    body = ''.join((ch if ch == ' ' else (r'{\alpha&HFF&\t(%d,%d,\alpha&H00&)}' % (90 + i * 14, 210 + i * 14) if first else '') + ch) for i, ch in enumerate(txt))
    return [f"Dialogue: 2,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x + 6},{y + 9}){an}\\bord0\\shad0\\1c&H2E080D&\\1a&HA8&\\blur5\\p1}}{path}",
            f"Dialogue: 3,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x},{y}){an}\\bord0\\shad0\\1c&HFFFFFF&\\p1}}{path}",
            f"Dialogue: 4,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x},{y + fs * K * .55:.0f}){ul_an}\\frz{rt:.1f}\\bord0\\shad0\\1c&HFF4B5B&\\p1}}{ul}",
            f"Dialogue: 5,{T0},{T1},KP,,0,0,0,,{{\\an5\\pos({x},{y + 2}){an}\\fs{fs}}}{body}"]

# ------------------------------------------------------------------ assemblage
def broll_frame(cap, n, length):
    img = E.grade(cap.read()); h, w = img.shape[:2]
    cw = round(h * 9 / 16); x0 = (w - cw) // 2                      # recadrage vertical au centre
    z = 1.0 + .07 * n / max(1, length)                               # poussée lente
    img = cv2.resize(img[:, x0:x0 + cw], (W, Hh), interpolation=cv2.INTER_CUBIC)
    return cv2.warpAffine(img, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, Hh / 2 * (1 - z)]]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def stage_compose(ep, o, segs, total, its, preview=False):
    d = os.path.join(BUILD, ep['id'])
    st, acc = [], 0
    for s, e in segs: st.append(acc); acc += e - s
    starts = [st[i] for i in shot_starts(segs)]
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(d, 'cam.mp4'), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    os.makedirs(OUT, exist_ok=True); outf = os.path.join(OUT, f"{ep['id']}.mp4")
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-',
                            '-i', os.path.join(d, 'mix.wav'), '-vf', f"ass='{os.path.join(d, 'subs.ass')}'", '-map', '0:v', '-map', '1:a',
                            '-c:v', 'libx264', '-preset', 'faster' if preview else 'slow', '-crf', '22' if preview else '17', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', outf], stdin=subprocess.PIPE)
    caps = {}; ovs = {k: (round(v[0] * FPS), round((v[0] + v[1]) * FPS)) for k, v in overlays(ep, o, total).items()}
    fsz = W * Hh * 3; prev_layer = None
    for f in range(total):
        cam = np.frombuffer(dec.stdout.read(fsz), np.uint8).reshape(Hh, W, 3)
        k = max(i for i, s_ in enumerate(starts) if s_ <= f)
        L = (starts[k + 1] if k + 1 < len(starts) else total) - starts[k]
        z = 1.0 + 0.035 * (f - starts[k]) / max(12, L)
        frame = cv2.warpAffine(cam, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, 700 * (1 - z)]]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        ii = next((i for i, (a, b, _, _) in enumerate(its) if a <= f < b), None)
        if ii is not None:
            a, b, kind, key = its[ii]
            if kind == 'card':
                card = E.read_frame(os.path.join(d, f'card{key:02d}', f'f{min(f - a, b - a - 1):04d}.png'))
                layer = card[:, :, :3].astype(np.float32)
            else:
                if ii not in caps: caps[ii] = E.Clip(key)
                layer = broll_frame(caps[ii], f - a, b - a).astype(np.float32)
            adj_prev = ii > 0 and its[ii - 1][1] == a
            adj_next = ii + 1 < len(its) and its[ii + 1][0] == b
            k_in, k_out = f - a, b - 1 - f; comp = layer
            if k_in < TF and a > 0:
                t_ = ease5((k_in + 1) / (TF + 1)); src = prev_layer if (adj_prev and prev_layer is not None) else frame.astype(np.float32)
                comp = layer * t_ + src * (1 - t_)
            elif k_out < TF and b < total and not adj_next:
                t_ = ease5((k_out + 1) / (TF + 1)); comp = layer * t_ + frame.astype(np.float32) * (1 - t_)
            prev_layer = layer
            frame = comp.clip(0, 255).astype(np.uint8)
        for name, (oa, ob) in ovs.items():
            if oa <= f < ob: frame = E.over(frame, E.read_frame(os.path.join(d, name, f'f{f - oa:04d}.png')))
        # barre de progression (haut de l'écran)
        frame = frame.copy(); px = int(W * (f + 1) / total)
        frame[0:9] = (frame[0:9].astype(np.float32) * .55 + 255 * .45).astype(np.uint8); frame[0:9, :px] = (255, 75, 91)
        enc.stdin.write(np.ascontiguousarray(frame).tobytes())
    enc.stdin.close(); enc.wait(); dec.kill()
    return outf

def check(ep, segs, total, its):
    bad = 0
    for a, b, kind, k in its:
        if (b - a) / FPS < 2.5: print(f'  ! {kind} {k} trop court : {(b - a) / FPS:.1f}s à {a / FPS:.1f}s'); bad += 1
    for (a1, b1, *_), (a2, b2, *_) in zip(its, its[1:]):
        g = (a2 - b1) / FPS
        if 0 < g < 3: print(f'  ! caméra seulement {g:.1f}s à {b1 / FPS:.1f}s'); bad += 1
    ss = shot_starts(segs); st = [sum(e - s for s, e in segs[:i]) for i in ss]
    cam = total - sum(b - a for a, b, *_ in its)
    print(f'  {len(ss)} plans caméra (plus court {min(b - a for a, b in zip(st, st[1:] + [total])) / FPS:.1f}s), '
          f'habillages plein écran {100 - 100 * cam / total:.0f} %, {bad} alerte(s)', flush=True)

def run(sid, stages, preview=False):
    ep = next(s for s in SHORTS if s['id'] == sid)
    segs = E.segments(*ep['src'], ep.get('skip', ())); o, kept, total = E.mapper(segs)
    os.makedirs(os.path.join(BUILD, sid), exist_ok=True)
    its = items(ep, o)
    print(sid, f'{total / FPS:.1f}s', len(segs), 'segments', len(its), 'habillages', flush=True)
    json.dump(dict(segs=segs, items=its, total=total), open(os.path.join(BUILD, sid, 'timeline.json'), 'w'))
    check(ep, segs, total, its)
    if 'cam' in stages: stage_cam(ep, segs)
    if 'cards' in stages: stage_cards(ep, o, total)
    if 'audio' in stages: E.stage_audio(ep, segs, total)
    if 'subs' in stages: stage_subs(ep, o, kept, total, its)
    if 'compose' in stages: print('OK', stage_compose(ep, o, segs, total, its, preview), flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    st = a[a.index('--stage') + 1].split(',') if '--stage' in a else ['cam', 'cards', 'audio', 'subs', 'compose']
    run(a[0], st, '--preview' in a)
