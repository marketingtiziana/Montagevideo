"""Short react 9:16 : réaction (haut) / vidéo d'origine (bas), pause de la vidéo du bas puis réaction seule."""
import cv2, json, numpy as np, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont

UP = '/root/.claude/uploads/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/'
SRC_A = UP + '2d3970ea-fa9f6141-b74f-4bef-9bdb-fb4b9dcd4323.MP4'   # la fille dans le métro (bas)
SRC_B = UP + '42555e38-IMG_8255.MP4'                                 # Tiziana qui réagit (haut)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'output'); os.makedirs(OUT, exist_ok=True)
NAME = sys.argv[1] if len(sys.argv) > 1 else 'r01_vie_continue_sans_vous'
FPS, W, H, SEAM = 30, 1080, 1920, 960
LAG = -0.118                     # temps B = temps A + LAG (calé par corrélation audio)
A0, PAUSE = 0.12, 22.85          # extrait de A jusqu'à la pause (après « …pas être là à Noël »)
B_SEGS = [(PAUSE + LAG, 23.30), (24.15, 31.10), (31.85, 33.65), (34.15, 36.40), (36.80, 43.52), (43.90, 48.45)]
CROP_B = (0, 70, 720, 640)       # x, y, w, h  (visage dans la moitié haute)
CROP_A = (0, 185, 720, 640)      # s'arrête avant les sous-titres incrustés d'origine
VIOLET = (91, 75, 255)           # RGB Fynovates
FONT = '/root/.fonts/LexendSemiBold.ttf'
HOOK = ('La partie la plus dure', "de l'", 'expatriation')
HOOK_DUR = 3.2

# --- timeline : liste (t_out, tA ou None, tB) ---
tl = []
n1 = round((PAUSE - A0) * FPS)
for i in range(n1):
    ta = A0 + i / FPS; tl.append((ta, ta + LAG, 'A'))
cuts = []
for s, e in B_SEGS:
    cuts.append(len(tl))
    for i in range(round((e - s) * FPS)): tl.append((None, s + i / FPS, 'B'))
N = len(tl); DUR = N / FPS

# --- sous-titres (mots whisper, corrigés) ---
WD = json.load(open(os.path.join(HERE, 'words_r01.json')))
FIXA = {'administrative,': 'administratif,', '10h': '10 h'}
def out_time_A(t): return t - A0
def out_time_B(t):
    o = (PAUSE - A0)
    for s, e in B_SEGS:
        if t < s: return o
        if t <= e: return o + t - s
        o += e - s
    return o
words = []
for s, e, t in WD['a']:
    t = t.strip()
    if s >= PAUSE - .05 or t.lower().startswith('ouh'): continue
    t = FIXA.get(t, t)
    if t == 'là' and words and words[-1][2] == 'être': t = 'là à'
    words.append((out_time_A(max(s, A0)), out_time_A(e), t, 'A'))
for s, e, t in WD['b']:
    words.append((out_time_B(s), out_time_B(e), t.strip(), 'B'))
# fusion des élisions (l' + expatriation)
mw = []
for w in words:
    if mw and (w[2].startswith("'") or w[2].startswith('-')) and mw[-1][3] == w[3]:
        p = mw[-1]; mw[-1] = (p[0], w[1], p[2] + w[2], p[3])
    else: mw.append(w)
# blocs de 1 à 3 mots, coupés sur la ponctuation / changement de locuteur
chunks, cur = [], []
for w in mw:
    if cur and (len(cur) >= 3 or cur[-1][3] != w[3] or sum(len(x[2]) for x in cur) + len(w[2]) > 18):
        chunks.append(cur); cur = []
    cur.append(w)
    if w[2][-1] in ',.?!:': chunks.append(cur); cur = []
if cur: chunks.append(cur)

_F = {}
def font(sz):
    if sz not in _F: _F[sz] = ImageFont.truetype(FONT, sz)
    return _F[sz]

def draw_sub(img, t):
    ch = next((c for k, c in enumerate(chunks) if c[0][0] - .05 <= t < (chunks[k + 1][0][0] - .05 if k + 1 < len(chunks) else c[-1][1] + .4)), None)
    if not ch: return img
    y = 1112 if ch[0][3] == 'A' else 1440   # A : sur le front (pas sur les yeux / la bouche)
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil)
    f = font(66); sp = f.getlength(' ')
    toks = [w[2].rstrip(',.') if w is ch[-1] else w[2] for w in ch]
    toks = [x.upper() if False else x for x in toks]
    wl = [f.getlength(x) for x in toks]; tot = sum(wl) + sp * (len(toks) - 1)
    x = (W - tot) / 2
    age = t - ch[0][0]; sc = 1 if age > .12 else .85 + 1.25 * age
    for w, tk, l in zip(ch, toks, wl):
        on = w[0] - .05 <= t
        col = (255, 255, 255) if not (w[0] - .05 <= t < w[1] + .05) else (190, 180, 255)
        if on:
            d.text((x, y), tk, font=f, fill=col, stroke_width=7, stroke_fill=(15, 10, 40), anchor='lm')
        x += l + sp
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)

def hook_box(img, t):
    if t >= HOOK_DUR: return img
    a = min(1, t / .25) if t < HOOK_DUR - .3 else max(0, (HOOK_DUR - t) / .3)
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert('RGBA')
    lay = Image.new('RGBA', pil.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = font(60); l1, l2a, l2b = HOOK
    w1 = f.getlength(l1); w2 = f.getlength(l2a) + f.getlength(l2b); bw = max(w1, w2) + 90; bh = 190
    sc = .9 + .1 * min(1, t / .25)
    x0, y0 = (W - bw * sc) / 2, SEAM - bh * sc / 2
    d.rounded_rectangle((x0, y0, x0 + bw * sc, y0 + bh * sc), radius=int(28 * sc), fill=(255, 255, 255, int(245 * a)))
    fs = font(int(60 * sc))
    d.text((W / 2, SEAM - 40 * sc), l1, font=fs, fill=(20, 16, 50, int(255 * a)), anchor='mm')
    xs = W / 2 - (fs.getlength(l2a) + fs.getlength(l2b)) / 2
    d.text((xs, SEAM + 42 * sc), l2a, font=fs, fill=(20, 16, 50, int(255 * a)), anchor='lm')
    d.text((xs + fs.getlength(l2a), SEAM + 42 * sc), l2b, font=fs, fill=VIOLET + (int(255 * a),), anchor='lm')
    return cv2.cvtColor(np.array(Image.alpha_composite(pil, lay).convert('RGB')), cv2.COLOR_RGB2BGR)

def pause_icon(img, k):
    """k : frames depuis la pause."""
    a = min(1, k / 6); sc = 1.25 - .25 * min(1, k / 6)
    cx, cy, r = W // 2, SEAM + 300, int(70 * sc)
    ov = img.copy()
    cv2.circle(ov, (cx, cy), r, (30, 20, 30), -1, cv2.LINE_AA)
    img = cv2.addWeighted(ov, .55 * a, img, 1 - .55 * a, 0)
    ov = img.copy(); bw, bh = int(16 * sc), int(56 * sc)
    for dx in (-int(18 * sc), int(18 * sc)):
        cv2.rectangle(ov, (cx + dx - bw // 2, cy - bh // 2), (cx + dx + bw // 2, cy + bh // 2), (255, 255, 255), -1, cv2.LINE_AA)
    return cv2.addWeighted(ov, a, img, 1 - a, 0)

class Rd:
    def __init__(s, p): s.c = cv2.VideoCapture(p); s.i = -1; s.f = None
    def at(s, t):
        k = max(0, round(t * FPS))
        if k < s.i: s.c.set(cv2.CAP_PROP_POS_FRAMES, k); s.i = k - 1
        while s.i < k:
            ok, fr = s.c.read()
            if not ok: break
            s.f = fr; s.i += 1
        return s.f

def panel(fr, crop, zoom=1.0):
    x, y, w, h = crop
    if zoom != 1.0:
        cw, chh = w / zoom, h / zoom; x += (w - cw) / 2; y += (h - chh) * .35; w, h = cw, chh
    return cv2.resize(fr[int(y):int(y + h), int(x):int(x + w)], (W, SEAM), interpolation=cv2.INTER_CUBIC)

ra, rb = Rd(SRC_A), Rd(SRC_B)
ff = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', os.path.join(OUT, NAME + '_v.mp4')], stdin=subprocess.PIPE)
frozen = None; zoom = 1.0; k_pause = 0
for i, (ta, tb, ph) in enumerate(tl):
    if i in cuts[1:]: zoom = 1.07 if zoom == 1.0 else 1.0     # masque les coupes du haut
    top = panel(rb.at(tb), CROP_B, zoom)
    if ph == 'A':
        bot = panel(ra.at(ta), CROP_A); frozen = bot
    else:
        k_pause += 1
        d = .35 * min(1, k_pause / 8)
        bot = (frozen.astype(np.float32) * (1 - d) + np.array([60, 20, 30], np.float32) * d * .3).astype(np.uint8)
        bot = cv2.GaussianBlur(bot, (0, 0), 6 * min(1, k_pause / 8)) if k_pause > 0 else bot
    fr = np.vstack([top, bot])
    if ph == 'B': fr = pause_icon(fr, k_pause)
    fr[SEAM - 3:SEAM + 3] = (255, 75, 91)
    t = i / FPS
    fr = hook_box(fr, t)
    fr = draw_sub(fr, t)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()

# --- audio : A jusqu'à la pause, puis B monté avec micro-fondus ---
parts, filt = [], []
L0 = n1 / FPS
parts.append(f"[0:a]atrim={A0:.4f}:{A0 + L0:.4f},asetpts=PTS-STARTPTS,afade=t=out:st={L0 - 0.02:.4f}:d=0.02[s0]")
for j, (s, e) in enumerate(B_SEGS):
    L = round((e - s) * FPS) / FPS
    parts.append(f"[1:a]atrim={s:.4f}:{s + L:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={L - 0.02:.4f}:d=0.02[s{j + 1}]")
lab = ''.join(f'[s{j}]' for j in range(len(B_SEGS) + 1))
fc = ';'.join(parts) + f";{lab}concat=n={len(B_SEGS) + 1}:v=0:a=1,highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=9[a]"
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', SRC_A, '-i', SRC_B, '-i', os.path.join(OUT, NAME + '_v.mp4'),
                '-filter_complex', fc, '-map', '2:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest',
                os.path.join(OUT, NAME + '.mp4')], check=True)
os.remove(os.path.join(OUT, NAME + '_v.mp4'))
# loudnorm une passe sous-estime : correction de gain mesurée -> -14 LUFS
import re, shutil
fn = os.path.join(OUT, NAME + '.mp4')
for _ in range(2):
    r = subprocess.run(['ffmpeg', '-nostdin', '-i', fn, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
    if abs(I + 14) < .3: break
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', fn, '-af', f'volume={-14 - I:.2f}dB,alimiter=limit=0.89:level=false', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', fn + '.tmp.mp4'], check=True)
    shutil.move(fn + '.tmp.mp4', fn)
print('LUFS', I)

# --- SRT ---
def ts(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f'{int(h):02}:{int(m):02}:{int(s):02},{int(round((s % 1) * 1000)):03}'
with open(os.path.join(OUT, NAME + '.srt'), 'w') as fo:
    for k, c in enumerate(chunks):
        e = chunks[k + 1][0][0] if k + 1 < len(chunks) else c[-1][1] + .4
        fo.write(f"{k + 1}\n{ts(c[0][0])} --> {ts(min(e, DUR))}\n{' '.join(w[2] for w in c)}\n\n")
print('OK', NAME, f'{DUR:.1f}s')
