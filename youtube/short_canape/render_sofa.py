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
    return o[1][0, 0]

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
boxes = np.zeros((sh, sw), np.float32)
boxes[905:1055, 595:] = 1          # wicker basket chair, right of her arm
boxes[1170:, :95] = 1              # brown chair corner, bottom left
boxes = cv2.GaussianBlur(boxes, (0, 0), 6)
prev = {}
warm = np.array([0.95, 1.0, 1.04], np.float32)   # BGR: nudge the daylight-cool skin towards the warm set
for i in range(n):
    ok, f = cap.read()
    if not ok: break
    a = matte(f)
    dP = cv2.GaussianBlur(np.abs(f.astype(np.float32) - med).max(-1), (0, 0), 1.5)
    rev = np.clip(1 - (dP - 14) / 10, 0, 1) * boxes
    rev = cv2.GaussianBlur(rev, (0, 0), 1)
    a = a * (1 - rev)
    if 'a' in prev:                               # tiny temporal smoothing against edge shimmer
        a = .25 * prev['a'] + .75 * a
    prev['a'] = a
    # --- composite at 1080x1920
    fu = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32) * warm
    au = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    # light wrap: let a little of the warm set bleed onto her edges
    wrap = cv2.GaussianBlur(bg, (0, 0), 12)
    edge = np.clip(au * (1 - cv2.GaussianBlur(au, (0, 0), 6)[..., None]) * 2.2, 0, 1) * .35
    fg = fu * (1 - edge) + wrap * edge
    o = fg * au + bg * (1 - au)
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    if i % 100 == 0: print(i, n, flush=True)
enc.stdin.close(); enc.wait()
print('DONE', OUT)
