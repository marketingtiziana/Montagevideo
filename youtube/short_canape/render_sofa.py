"""Vertical selfie short: speaker keyed (RVM) onto the Fynovates lounge (sofa) plate.
The plate follows the phone's hand-held motion (measured on the real background), soft portrait-mode blur.
usage: python3 render_sofa.py SRC.mp4 OUT.mp4 [T0 DUR]"""
import sys, subprocess, cv2, numpy as np, onnxruntime as ort
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad'
SRC, OUT = sys.argv[1], sys.argv[2]
T0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.
DUR = float(sys.argv[4]) if len(sys.argv) > 4 else None
W, H = 1080, 1920
ZOOM = 1.3                                    # sofa large enough to read behind a close selfie

plate0 = cv2.imread('salon_canape.png').astype(np.float32)
# --- 3 pm look: the generated set is an evening mood (warm cove light). Re-light it as a bright afternoon:
p = plate0 / 255.
p = p ** 0.78                                             # open up the mids (daylight-filled room)
p *= np.array([1.07, 1.0, 0.93], np.float32)              # BGR: daylight white balance, wood stays warm but not orange
ph, pw = p.shape[:2]
xx = np.linspace(0, 1, pw, dtype=np.float32)[None, :, None]
yy = np.linspace(0, 1, ph, dtype=np.float32)[:, None, None]
win = np.exp(-xx / .35) * (.55 + .45 * np.exp(-((yy - .45) / .45) ** 2))   # window on the left wall
p = p + win * np.array([.16, .15, .13], np.float32) * (1.05 - p)          # soft neutral daylight wash, stronger near the window
lum = p.mean(-1, keepdims=True)
p = lum + (p - lum) * .9                                  # afternoon light is a bit less saturated than lamp light
plate0 = np.clip(p, 0, 1) * 255
PW, PH = int(W * ZOOM), int(H * ZOOM)
plate0 = cv2.resize(plate0, (PW, PH), interpolation=cv2.INTER_CUBIC)
plate0 = cv2.GaussianBlur(plate0, (0, 0), 2.2)          # portrait-mode softness

sess = ort.InferenceSession(S + '/bg/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
dr = np.array([.4], np.float32)
def matte(fr):
    global rec
    src = (fr[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]
    return o[1][0, 0], (o[0][0].transpose(1, 2, 0)[..., ::-1] * 255)

seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path=S + '/bg/selfie.tflite'), output_confidence_masks=True))
orb = cv2.ORB_create(1500)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

cap = cv2.VideoCapture(SRC)
fps = cap.get(cv2.CAP_PROP_FPS)
sw, sh = int(cap.get(3)), int(cap.get(4))
nf = int(cap.get(7))
i0 = int(round(T0 * fps))
n = nf - i0 if DUR is None else int(round(DUR * fps))
if i0 > 0:
    cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, i0 - 10))
    for _ in range(min(10, i0)):
        ok, f = cap.read(); matte(f)
else:                                          # warm the recurrent matte on the first frames, then rewind
    for _ in range(10):
        ok, f = cap.read(); matte(f)
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                        '-r', str(fps), '-i', '-', '-ss', str(T0)] + (['-t', str(DUR)] if DUR else []) +
                       ['-i', SRC, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)

# the phone sits still (measured: < 1 px drift over the clip) -> fixed set, framed so the sofa back sits at shoulder height
off_y = int(.555 * PH - .44 * H)
off_x = int(.19 * PW)                       # whole Fynovates plaque in frame
bg = plate0[off_y:off_y + H, off_x:off_x + W].copy()
# real-room objects glued to her matte (wicker chair seen through her hair, brown chair corner):
# they never move, so wherever the frame still matches the clip median inside those boxes, it is background
med = cv2.imread(S + '/sofa/med_full.png').astype(np.float32)
mhsv = cv2.cvtColor(med.astype(np.uint8), cv2.COLOR_BGR2HSV)
wick = np.zeros((sh, sw), np.float32)
wick[895:1065, 590:] = 1                                   # wicker basket chair, right of her arm
wick *= ((mhsv[..., 0] < 25) & (mhsv[..., 1] > 70)).astype(np.float32)   # only where the median really is wicker
wick = cv2.GaussianBlur(cv2.dilate(wick, np.ones((9, 9), np.uint8)), (0, 0), 3)
chair = np.zeros((sh, sw), np.float32)
chair[1120:, :150] = 1                                     # brown leather chair, bottom-left corner
chair = cv2.GaussianBlur(chair, (0, 0), 6)
ref_pts = np.zeros((sh, sw), bool); ref_pts[:300, :40] = True; ref_pts[:120, 640:] = True   # bare wall: exposure probe
prev = {}
warm = np.array([0.98, 1.0, 1.015], np.float32)  # BGR: tiny warm bounce from the wood, she stays in daylight
yy_o = np.arange(H, dtype=np.float32)[:, None]
sofa_zone = np.clip((yy_o - .425 * H) / 40, 0, 1)         # contact shadow only on the sofa, never on the far wall
rng = np.random.default_rng(3)
for i in range(n):
    ok, f = cap.read()
    if not ok: break
    a, fgr = matte(f)
    ff = f.astype(np.float32)
    gain = np.median(ff[ref_pts].mean(-1) / np.maximum(med[ref_pts].mean(-1), 1))   # phone auto-exposure drift
    dP = cv2.GaussianBlur(np.abs(ff - med * gain).max(-1), (0, 0), 2)
    rev = np.clip(1 - (dP - 22) / 14, 0, 1) * wick
    fh = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    brown = ((fh[..., 2] < 135) & ((fh[..., 0] < 25) | (fh[..., 0] > 160)) & (fh[..., 1] > 40)).astype(np.float32)
    rev = np.maximum(rev, cv2.GaussianBlur(brown, (0, 0), 2) * chair)
    rev = cv2.GaussianBlur(rev, (0, 0), 1)
    a = a * (1 - rev)
    if 'a' in prev:                               # tiny temporal smoothing against edge shimmer
        a = .25 * prev['a'] + .75 * a
    prev['a'] = a
    # --- composite at 1080x1920
    # matte's own foreground colours at the soft edges (no white-wall halo), the untouched frame where she is solid
    k = np.clip((a - .02) / .9, 0, 1)[..., None] ** 2
    fsrc = ff * k + np.clip(fgr, 0, 255) * (1 - k)
    fu = cv2.resize(fsrc, (W, H), interpolation=cv2.INTER_LANCZOS4) * warm
    au = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    # light wrap: let a little of the warm set bleed onto her edges
    # contact shadow: she leans back into the sofa, the cushions darken around her (light from the left window -> shadow falls right)
    shd = cv2.GaussianBlur(au[..., 0], (0, 0), 28)
    shd = cv2.warpAffine(shd, np.float32([[1, 0, 22], [0, 1, 18]]), (W, H))
    occ = 1 - .42 * np.clip(shd * 1.6, 0, 1) * sofa_zone
    bgf = bg * occ[..., None] + rng.normal(0, 2.2, (H, W, 1)).astype(np.float32)   # phone-like sensor grain on the set
    wrap = cv2.GaussianBlur(bgf, (0, 0), 12)
    edge = np.clip(au * (1 - cv2.GaussianBlur(au, (0, 0), 6)[..., None]) * 2.2, 0, 1) * .35
    fg = fu * (1 - edge) + wrap * edge
    o = fg * au + bgf * (1 - au)
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    if i % 100 == 0: print(i, n, flush=True)
enc.stdin.close(); enc.wait()
print('DONE', OUT)
