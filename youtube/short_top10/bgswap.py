"""Variante d'un short avec le décor « bureau Fynovates » (image générée) à la place du fond réel.
Détourage : Robust Video Matting (ONNX). Le bureau réel (au premier plan) est conservé.
usage : python3 bgswap.py <id>   puis   python3 short.py <id> --stage cards,audio,subs,compose"""
import os, sys, subprocess, cv2, numpy as np, onnxruntime as ort
import short as SH
E = SH.E
HERE = os.path.dirname(os.path.abspath(__file__))
RVM = os.environ.get('RVM', '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/bg/rvm.onnx')
BG = os.path.join(HERE, 'bureau_fynovates.png')
X0, X1 = 640, 1326          # bande traitée (contient tous les cadrages verticaux A/B/C)
DESK_Y = 893                # bord avant du bureau réel dans l'image 1920x1080 : conservé tel quel
REG = (680, 0, 606, 1077)   # le décor (9:16) est posé sur le cadrage le plus large

sess = ort.InferenceSession(RVM, providers=['CPUExecutionProvider'])

def background():
    b = cv2.imread(BG).astype(np.float32)
    # le logo généré tombe derrière la tête : on l'efface (texture du mur prise juste dessous)
    # et on le repose plus petit, à droite du visage, visible dans les trois cadrages
    LX0, LX1, LY0, LY1 = 425, 748, 262, 362
    logo = b[LY0:LY1, LX0:LX1].copy()
    b[LY0:LY1, LX0:LX1] = b[LY1 + 40:LY1 + 40 + (LY1 - LY0), LX0:LX1]
    x, y, w, h = REG
    s = max(w / b.shape[1], h / b.shape[0]) * 1.04
    b = cv2.resize(b, (round(b.shape[1] * s), round(b.shape[0] * s)), interpolation=cv2.INTER_AREA)
    b = cv2.GaussianBlur(b, (0, 0), 1.6)                       # mise au point sur le sujet
    full = np.zeros((1080, 1920, 3), np.float32)
    ox = x + (w - b.shape[1]) // 2 - X0; oy = y + h - b.shape[0]
    band = np.zeros((1080, X1 - X0, 3), np.float32)
    sx0, sy0 = max(0, -ox), max(0, -oy)
    dx0, dy0 = max(0, ox), max(0, oy)
    ww = min(band.shape[1] - dx0, b.shape[1] - sx0); hh = min(1080 - dy0, b.shape[0] - sy0)
    band[dy0:dy0 + hh, dx0:dx0 + ww] = b[sy0:sy0 + hh, sx0:sx0 + ww]
    # logo réduit, centré sur x≈1158 / y≈235 de l'image 1920x1080
    lw = 112; lh = round(logo.shape[0] * lw / logo.shape[1])
    lg = cv2.resize(logo, (lw, lh), interpolation=cv2.INTER_AREA)
    lg = cv2.GaussianBlur(lg, (0, 0), .7)
    cx, cy = 1158 - X0, 235
    m = np.ones((lh, lw, 1), np.float32)
    f = 6; ramp = np.minimum(np.arange(lw) + 1, np.arange(lw)[::-1] + 1) / f
    rv = np.minimum(np.arange(lh) + 1, np.arange(lh)[::-1] + 1) / f
    m = np.clip(np.minimum(rv[:, None], ramp[None, :]), 0, 1)[..., None]
    y0, x0 = cy - lh // 2, cx - lw // 2
    band[y0:y0 + lh, x0:x0 + lw] = lg * m + band[y0:y0 + lh, x0:x0 + lw] * (1 - m)
    return band

BAND_BG = background()
yy = np.arange(1080, dtype=np.float32)[:, None, None]
DESK = np.clip((yy - DESK_Y) / 6 + .5, 0, 1)                    # 1 = garder l'image réelle

def stage_cam_bg(ep, segs):
    d = os.path.join(SH.BUILD, ep['id']); os.makedirs(d, exist_ok=True); parts = []; ss = set(SH.shot_starts(segs)); n = -1; prev = None
    cap = cv2.VideoCapture(SH.MEZZ)
    for i, (s, e) in enumerate(segs):
        if i in ss:
            n += 1; fr = SH.ORDER[n % len(SH.ORDER)]
            if fr == prev: n += 1; fr = SH.ORDER[n % len(SH.ORDER)]
            prev = fr
        w, x, y = SH.FRAMES[prev]; h = round(w * 16 / 9)
        out = os.path.join(d, f'c{i:03d}.mp4'); parts.append(out)
        ff = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{X1 - X0}x1080', '-r', str(SH.FPS), '-i', '-',
                               '-vf', f'crop={w}:{h}:{x - X0}:{y},scale={SH.W}:{SH.Hh}:flags=lanczos,{SH.GRADE},format=yuv420p',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-r', str(SH.FPS), out], stdin=subprocess.PIPE)
        cap.set(cv2.CAP_PROP_POS_FRAMES, s)
        rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
        for k in range(e - s):
            ok, img = cap.read()
            band = img[:, X0:X1]
            src = (band[:, :, ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
            # quelques passes à vide au début de chaque segment pour stabiliser la mémoire du modèle
            for _ in range(3 if k == 0 else 1):
                fgr, pha, *rec = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': np.array([.5], np.float32)})
            a = pha[0, 0][..., None]
            a = np.maximum(a, DESK)
            comp = band.astype(np.float32) * a + BAND_BG * (1 - a)
            ff.stdin.write(np.clip(comp, 0, 255).astype(np.uint8).tobytes())
        ff.stdin.close(); ff.wait()
        print(f'  segment {i + 1}/{len(segs)}', flush=True)
    lst = os.path.join(d, 'cam_list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(d, 'cam.mp4')], check=True)
    for p in parts: os.remove(p)

if __name__ == '__main__':
    SH.stage_cam = stage_cam_bg
    SH.run(sys.argv[1], ['cam'])
