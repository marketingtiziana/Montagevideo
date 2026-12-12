"""Compose la vidéo LLC image par image : plateau navy animé (charte Fynovates) + graphismes PNG + sous-titres + mix.

Aucune image filmée. usage : python3 composite.py [--preview] [--from S --to S] [--out fichier.mp4]
"""
import json, os, subprocess, sys, numpy as np, cv2
from timeline import FPS, HERE, PUNCH
MED = os.path.join(HERE, 'build', 'media'); GFX = os.path.join(HERE, 'build', 'gfx')
W, H = 1920, 1080
args = sys.argv[1:]
def opt(k, d=None): return args[args.index(k) + 1] if k in args else d
PREVIEW = '--preview' in args
man = json.load(open(os.path.join(HERE, 'build', 'gfx_manifest.json')))
L = json.load(open(os.path.join(HERE, 'build', 'lines.json')))
TOTAL = L['total']
T0, T1 = float(opt('--from', 0)), float(opt('--to', TOTAL))
OUTF = opt('--out', os.path.join(MED, 'preview_720p.mp4' if PREVIEW else 'final_1080p.mp4'))
N0, N1 = int(round(T0 * FPS)), int(round(T1 * FPS))
CH = sorted([g for g in man if g['tpl'] == 'chapter'], key=lambda g: g['start'])
REC = [g for g in man if g['id'] == 'recap'][0]
HUD = [(c['end'], (CH[i + 1]['start'] if i + 1 < len(CH) else REC['start']), i + 1) for i, c in enumerate(CH)]
SCENES = sorted([(g['start'], g['end']) for g in man if g['kind'] == 'FULL'])

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3

# plateau : dégradé radial navy (identique aux fonds .ink) + grille violette qui dérive lentement
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - 0.30 * W) / (1.2 * W)) ** 2 + ((yy - 0.35 * H) / (0.9 * H)) ** 2)
c0, c1, c2 = np.array([0x50, 0x15, 0x1B], np.float32), np.array([0x2E, 0x08, 0x0D], np.float32), np.array([0x1A, 0x04, 0x07], np.float32)
k1 = np.clip(r / 0.55, 0, 1)[..., None]; k2 = np.clip((r - 0.55) / 0.45, 0, 1)[..., None]
STAGE = (c0 * (1 - k1) + c1 * k1) * (1 - k2) + c2 * k2
def grid(off):
    g = np.zeros((H, W), np.float32); s = 96
    g[(np.arange(H) + int(off)) % s == 0, :] = 1; g[:, (np.arange(W) + int(off * .5)) % s == 0] = 1
    return g

def png(gid, i, _c={}):
    d = os.path.join(GFX, gid)
    if gid not in _c: _c[gid] = len([f for f in os.listdir(d) if f.endswith('.png')])
    i = max(0, min(_c[gid] - 1, i))
    return cv2.imread(os.path.join(d, f'f{i:04d}.png'), cv2.IMREAD_UNCHANGED)

def blend(dst, rgba):
    if rgba is None: return dst
    if rgba.ndim == 2: rgba = cv2.cvtColor(rgba, cv2.COLOR_GRAY2BGR)
    if rgba.shape[2] == 3: return rgba.copy()
    a = rgba[:, :, 3:4].astype(np.float32) / 255
    return (rgba[:, :, :3].astype(np.float32) * a + dst.astype(np.float32) * (1 - a)).astype(np.uint8)

def camera(frame, t):
    """Même caméra virtuelle que les vidéos face caméra : poussée lente par scène (sens alterné) + punch-in sur les mots forts."""
    k = next((i for i, (a, b) in enumerate(SCENES) if a <= t < b), None)
    z = 1.0
    if k is not None:
        a, b = SCENES[k]; u = (t - a) / max(.5, b - a)
        z = 1.0 + 0.03 * (u if k % 2 == 0 else 1 - u)
        for p in PUNCH:
            if a <= p <= t < b: z += 0.05 * ease((t - p) / 0.25)
    if z <= 1.0005: return frame
    M = np.float32([[z, 0, 960 * (1 - z)], [0, z, 540 * (1 - z)]])
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def hud_alpha(t):
    for a, b, n in HUD:
        if a <= t < b: return n, max(0, min(1, (t - a) / .3, (b - t) / .3))
    return None, 0

def main():
    subs = os.path.join(HERE, 'build', 'subs.ass')
    vf = f"ass='{subs}'" + (",scale=1280:720:flags=lanczos" if PREVIEW else "")
    enc_v = (['-c:v', 'libx264', '-preset', 'faster', '-crf', '24', '-maxrate', '2.2M', '-bufsize', '4M'] if PREVIEW
             else ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', '12M', '-bufsize', '24M', '-profile:v', 'high', '-g', '50'])
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-ss', f'{T0:.3f}', '-t', f'{T1 - T0:.3f}', '-i', os.path.join(MED, 'mix.wav'),
                            '-vf', f"setpts=PTS+{T0}/TB,{vf},setpts=PTS-STARTPTS", '-map', '0:v', '-map', '1:a'] + enc_v +
                           ['-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k' if PREVIEW else '320k', '-movflags', '+faststart', OUTF], stdin=subprocess.PIPE)
    for f in range(N0, N1):
        t = f / FPS
        g = grid(t * 6) * 0.13
        frame = (STAGE + g[..., None] * np.array([255, 159, 169], np.float32) * 0.55).clip(0, 255).astype(np.uint8)
        act = [x for x in man if x['start'] <= t < x['end']]
        order = {'FULL': 0, 'SPLIT': 0, 'CARD': 1, 'LT': 2}
        full = [x for x in act if x['kind'] in ('FULL', 'SPLIT')]
        for x in sorted(full, key=lambda x: x['start']):
            frame = blend(frame, png(x['id'], int(round((t - x['start']) * FPS))))
        frame = camera(frame, t)
        for x in sorted([x for x in act if x['kind'] in ('CARD', 'LT')], key=lambda x: order[x['kind']]):
            frame = blend(frame, png(x['id'], int(round((t - x['start']) * FPS))))
        n, al = hud_alpha(t)
        if n and al > .01 and not full:
            hud = png(f'hud_{n}', 0).copy(); hud[:, :, 3] = (hud[:, :, 3].astype(np.float32) * al).astype(np.uint8)
            frame = blend(frame, hud)
        enc.stdin.write(frame.tobytes())
        if f % 500 == 0: print(f'{t:7.1f}s / {T1:.1f}s', flush=True)
    enc.stdin.close(); enc.wait(); print('OK', OUTF)

if __name__ == '__main__': main()
