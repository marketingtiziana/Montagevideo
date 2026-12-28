"""10 s extract: real speaker (RVM matte) inside the Nano Banana Pro set.
Layers: empty set plate -> live desk reflection -> speaker -> new mic (cut from the set)."""
import sys, os, subprocess, cv2, numpy as np, onnxruntime as ort
sys.path.insert(0, os.path.dirname(__file__))
import comp
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad'
BG = S + '/bg'
MEZZ, VOICE = S + '/s0806/mezz.mp4', S + '/s0806/voice_proc.wav'
T0, T1 = float(sys.argv[1]), float(sys.argv[2])
OUT = sys.argv[3]
FPS, W, H = 25, 1920, 1080
DESK = 897           # desk edge in the set plate

plate = cv2.imread(BG + '/empty_aligned.png').astype(np.float32)
setimg = cv2.imread(BG + '/nb1_mic2.png').astype(np.float32)      # new mic, widened/shifted to cover the old one
micm = np.load(BG + '/micmask2.npy').astype(np.float32)
amed = np.load(BG + '/amed.npy').astype(np.float32)               # clip-median matte: stable silhouette
clipmed = cv2.imread(BG + '/clipmed.png').astype(np.float32)      # clip-median frame
mica = cv2.GaussianBlur(micm, (0, 0), 1.0)
P = cv2.imread(BG + '/plate.png').astype(np.float32)      # clean plate of the real room (edge unmixing)
# old-mic parts the new mic leaves visible: precise static mask built from the clip median
sliver = cv2.imread(BG + '/sliver3.png', 0)
slf = cv2.GaussianBlur((sliver > 0).astype(np.float32), (0, 0), 1.5)[..., None]
slf = np.maximum(slf, (sliver > 0)[..., None] * 1.0)

sess = ort.InferenceSession(BG + '/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
dr = np.array([.4], np.float32)
def matte(fr):
    global rec
    src = (fr[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]
    return o[1][0, 0]

import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path=BG + '/selfie.tflite'), output_confidence_masks=True))

yy = np.arange(H, dtype=np.float32)[:, None]
cut = np.clip((DESK + 2 - yy) / 4, 0, 1)          # speaker layer stops at the desk edge
refl_fade = np.clip(1 - (yy - DESK) / 150, 0, 1) * (yy > DESK)
rng = np.random.default_rng(1)

cap = cv2.VideoCapture(MEZZ)
cap.set(cv2.CAP_PROP_POS_MSEC, (T0 - .6) * 1000)
for _ in range(15):                                 # warm the recurrent matte up
    ok, f = cap.read(); matte(f)
cap.set(cv2.CAP_PROP_POS_MSEC, T0 * 1000)
n = int(round((T1 - T0) * FPS))
enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                        '-i', '-', '-ss', str(T0), '-t', str(T1 - T0), '-i', VOICE,
                        '-af', 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', OUT], stdin=subprocess.PIPE)
prev = dict()
def ema(key, x, k):
    p = prev.get(key)
    y = x if p is None else p * k + x * (1 - k)
    prev[key] = y
    return y
for i in range(n):
    ok, f = cap.read()
    if not ok: break
    g = cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 2)
    mot = np.abs(g - prev['g']) if 'g' in prev else np.full(g.shape, 99, np.float32)
    prev['g'] = g
    still = np.clip(1 - (mot - 2.5) / 5, 0, 1)            # 1 where the source pixel does not move
    still = cv2.GaussianBlur(still, (0, 0), 3)
    al = matte(f)
    # where the pixel still looks like its clip median, use the clip-median matte (rock stable, no old chair);
    # where something moves (hands, head, hair), use the live matte
    diff = cv2.GaussianBlur(np.abs(f.astype(np.float32) - clipmed).max(-1), (0, 0), 2)
    match = np.clip(1 - (diff - 10) / 12, 0, 1)
    a = amed * match + al * (1 - match)
    if 'a' in prev:
        k = .5 * still
        a = prev['a'] * k + a * (1 - k)
    prev['a'] = a
    a_blend = a.copy()
    # old chair revealed when she moves: matches the real-room clean plate, dark and neutral -> background
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f[..., ::-1])))
    hair = r.confidence_masks[1].numpy_view()
    if hair.ndim == 3: hair = hair[..., 0]
    hair = cv2.GaussianBlur(hair.astype(np.float32), (0, 0), 1.5)
    if 'hair' in prev: hair = prev['hair'] * (.4 * still) + hair * (1 - .4 * still)
    prev['hair'] = hair
    hsv0 = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    dP = cv2.GaussianBlur(np.abs(f.astype(np.float32) - P).max(-1), (0, 0), 2)
    rev = ((dP < 22) & (hsv0[..., 2] < 70) & (hsv0[..., 1] < 70)).astype(np.float32)
    rev[:120] = 0; rev[400:] = 0; rev[:, :600] = 0; rev[:, 1320:] = 0
    rev = cv2.GaussianBlur(cv2.morphologyEx(rev, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), (0, 0), 2)
    if 'rev' in prev: rev = np.maximum(rev, prev['rev'] * .6 * still)
    prev['rev'] = rev
    a = a * (1 - rev * (1 - np.clip((hair - .55) / .25, 0, 1)))   # never remove her hair
    hcore = cv2.erode((hair > .8).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
    a = np.maximum(a, cv2.GaussianBlur(hcore, (0, 0), 1.5) * np.clip(al * 2, 0, 1))   # sure hair stays opaque (only where the matte also sees her)
    # skin the person segmenter is sure about stays opaque (never dark pixels: the old chair is black)
    person = 1 - r.confidence_masks[0].numpy_view()
    if person.ndim == 3: person = person[..., 0]
    bright = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[..., 2] > 85
    core = cv2.erode(((person > .85) & bright).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32)
    a = np.maximum(a, cv2.GaussianBlur(core, (0, 0), 1.5))
    a = np.maximum(a, slf[..., 0])        # the old mic sat in front of her body: no hole behind it
    # old-mic slivers: inpaint, soften, stabilise over time, feather
    fill = cv2.inpaint(f, sliver, 9, cv2.INPAINT_NS).astype(np.float32)
    fill = cv2.GaussianBlur(fill, (0, 0), 1)
    if 'fill' in prev:
        kf = (.8 * still)[..., None]
        fill = prev['fill'] * kf + fill * (1 - kf)
    prev['fill'] = fill
    f2 = (f.astype(np.float32) * (1 - slf) + fill * slf).astype(np.uint8)
    a = a * cut[:, 0][:, None]
    if os.environ.get('DUMP') and i % 25 == 0:
        np.savez_compressed(f"{os.environ['DUMP']}/d{i:03d}.npz", al=al, ab=a_blend, rev=rev, a=a, f=f)
    # speaker over the empty set (no desk keep: the set has its own desk)
    comp.DESK_Y = 2000
    o = comp.composite(f2, a, P, plate, rng, grain=1.2, wrap=.3).astype(np.float32)
    # live reflection of the speaker in the glossy desk
    fl = cv2.flip(o * a[..., None], 0); fa = cv2.flip(a, 0)
    sh = 2 * DESK - H
    M = np.float32([[1, 0, 0], [0, 1, sh]])
    rf = cv2.warpAffine(fl, M, (W, H)); ra = cv2.warpAffine(fa, M, (W, H))
    rf = cv2.GaussianBlur(rf, (0, 0), 2.5); ra = cv2.GaussianBlur(ra, (0, 0), 2.5)
    k = (.22 * refl_fade[:, 0][:, None] * ra)[..., None]
    o = o * (1 - k) + rf / np.maximum(ra[..., None], 1e-3) * k
    # new mic in front
    o = o * (1 - mica[..., None]) + setimg * mica[..., None]
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    if i % 50 == 0: print(i, n, flush=True)
enc.stdin.close(); enc.wait()
print('DONE', OUT)
