"""Mesure la synchro lèvres/son sur une vidéo finale.
usage: python3 lipsync.py video.mp4 clips.json [max_clips]
Pour chaque plan caméra long : détection du visage (Haar), énergie de mouvement
de la bouche image par image, corrélée à l'énergie de la voix (bande 300-3000 Hz).
Décalage > 0 : le son arrive APRÈS le mouvement des lèvres.
"""
import sys, json, subprocess, numpy as np, cv2

VID, CL = sys.argv[1], sys.argv[2]
MAXC = int(sys.argv[3]) if len(sys.argv) > 3 else 30
FPS, W, H = 25, 960, 540
DET = cv2.FaceDetectorYN.create('/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/models/yunet.onnx', '', (W, H), 0.7)
c = json.load(open(CL)); cl = c if isinstance(c, list) else c['clips']
src = [x for x in cl if x['kind'] == 'src' and x['e_f'] - x['s_f'] >= 150]
step = max(1, len(src) // MAXC); src = src[::step][:MAXC]

def audio_env(t0, n):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t0:.3f}', '-i', VID, '-t', f'{n / FPS:.3f}',
        '-af', 'highpass=f=300,lowpass=f=3000', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    h = 16000 // FPS
    return np.array([np.sqrt(np.mean(a[i * h:(i + 1) * h] ** 2) + 1e-12) for i in range(min(n, len(a) // h))])

def mouth_motion(t0, n):
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t0:.3f}', '-i', VID, '-frames:v', str(n),
        '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    box, prev, sig, ok = None, None, [], 0
    for i in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        im = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        if i % 3 == 0:
            _, f = DET.detect(im)
            if f is not None and len(f):
                r = max(f, key=lambda r: r[2] * r[3])
                if r[2] > 70:   # visage assez grand (pas une vignette minuscule)
                    mx, my = (r[10] + r[12]) / 2, (r[11] + r[13]) / 2; mw = abs(r[12] - r[10]) * 1.6 + 8
                    box = (int(mx - mw / 2), int(my - mw * 0.35), int(mw), int(mw * 0.8)); ok += 1
                else: box = None
            else: box = None
        if box is None: sig.append((np.nan, np.nan)); prev = None; continue
        x, y, w, h = box
        if x < 0 or y < 0 or x + w > W or y + h > H: sig.append((np.nan, np.nan)); prev = None; continue
        roi = cv2.resize(g[y:y + h, x:x + w], (48, 24)).astype(np.float32)
        sig.append((np.nan if prev is None else np.mean(np.abs(roi - prev)), float(np.std(roi[6:20, 12:36]))))
        prev = roi
    p.stdout.close(); p.wait()
    return np.array(sig).reshape(-1, 2), ok

def xcorr(m, e, L=8):
    k = ~np.isnan(m) & ~np.isnan(e)
    out = []
    for lag in range(-L, L + 1):          # audio décalé de lag images par rapport à l'image
        a = m[max(0, -lag):len(m) - max(0, lag)]; b = e[max(0, lag):len(e) - max(0, -lag)]
        kk = ~np.isnan(a) & ~np.isnan(b)
        a, b = a[kk], b[kk]
        out.append(np.corrcoef(a, b)[0, 1] if len(a) > 50 else np.nan)
    return np.array(out)

store = []
for x in src:
    t0, n = x['o_f'] / FPS, x['e_f'] - x['s_f']
    m, ok = mouth_motion(t0, n)
    if ok < n // 10: continue
    e = audio_env(t0, n)[:len(m)]; m = m[:len(e)]
    store.append((t0, x.get('framing'), m, e)); print('plan', round(t0, 1), x.get('framing'), 'ok', ok, flush=True)
import pickle; pickle.dump(store, open(sys.argv[4] if len(sys.argv) > 4 else 'lips.pkl', 'wb'))
