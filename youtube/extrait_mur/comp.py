"""Composite the 15 s extract: new wall (+ books, + gold logo frame) behind her and the chair.
usage: python3 comp.py OUT(.mp4|.png) [T]"""
import sys, os, subprocess, cv2, numpy as np, onnxruntime as ort
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
SRC = S + 'yt/raw15.mov'
OUT = sys.argv[1]; T = float(sys.argv[2]) if len(sys.argv) > 2 else 0.
STILL = OUT.endswith('.png')
newbg = cv2.imread(S + 'yt/wall.png').astype(np.float32)
if os.path.exists(S + 'yt/decor.png'):                     # wall + books + logo frame (decor.py)
    newbg = cv2.imread(S + 'yt/decor.png').astype(np.float32)
reg = cv2.imread(S + ('yt/region_decor.png' if os.path.exists(S + 'yt/region_decor.png') else 'yt/region.png'), 0).astype(np.float32) / 255
bold = cv2.imread(S + 'yt/bold.png').astype(np.float32)
med = cv2.imread(S + 'yt/med.png').astype(np.float32)
bold_ch = bold                                              # old plate: only used to locate the chair blob
if os.path.exists(S + 'yt/bold2.png'):                      # clean window plate (plate2.py): no body remnants behind shoulders/hair
    bold = cv2.imread(S + 'yt/bold2.png').astype(np.float32)
H, W = reg.shape
probe = np.zeros((H, W), bool); probe[650:880, 1400:1900] = True     # unchanged dark wall: exposure probe
# chair box (only matters above the sill, where it stands against the bright window)
CH = np.zeros((H, W), np.float32); CH[120:612, 690:1335] = 1
# keep only the chair itself (largest dark blob of the window plate), not stray dark slat/frame lines
_d = ((bold_ch.mean(-1) < 165) * CH).astype(np.uint8)
_n, _lab, _st, _ = cv2.connectedComponentsWithStats(_d)
_k = 1 + int(np.argmax(_st[1:, cv2.CC_STAT_AREA])) if _n > 1 else 0
CH = cv2.dilate((_lab == _k).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32) * CH if _k else CH
sess = ort.InferenceSession(S + 'bg/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4; dr = np.array([.375], np.float32)
def matte(fr):
    global rec
    src = (fr[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]; return o[1][0, 0]
cap = cv2.VideoCapture(SRC); fps = cap.get(5); n = int(cap.get(7))
i0 = int(round(T * fps))
for _ in range(10):                                         # warm the recurrent matte
    ok, f = cap.read(); matte(f)
cap.set(1, 0)
for j in range(i0):                                         # exact seek: decode sequentially (set() is inexact on this file)
    ok, f = cap.read()
    if j >= i0 - 6: matte(f)
if not STILL:
    enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                            '-r', str(fps), '-i', '-', '-i', S + 'yt/voix_seg.wav', '-ss', '0.37', '-map', '0:v', '-map', '1:a',
                            '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k',
                            '-shortest', OUT], stdin=subprocess.PIPE)
rng = np.random.default_rng(7); prev = None
CA = np.load(S + 'yt/chair_a.npy')                         # static matte: pixels where the window is (almost) never seen = chair (+ her core)
CHAIRZ = cv2.dilate((CA > .02).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0     # no edge re-matting near the chair outline
CHAIRZ &= (cv2.erode((CA > .98).astype(np.uint8), np.ones((41, 41), np.uint8)) == 0)
KB = np.ones((31, 31), np.uint8); KG = np.ones((61, 61), np.uint8); KS = np.ones((7, 7), np.uint8)
ABOVE = np.zeros((H, W), bool); ABOVE[:620] = True
for i in range(i0, n if not STILL else i0 + 1):
    ok, f = cap.read()
    if not ok: break
    ff = f.astype(np.float32)
    a = matte(f)
    gain = np.median(ff[probe].mean(-1) / np.maximum(med[probe].mean(-1), 1))
    lum = ff.mean(-1)
    # --- luminance re-matting of the soft/motion-blurred edges against the known bright window
    Bf = bold * gain; Bl = Bf.mean(-1)
    core = (a > .97).astype(np.float32)
    wsum = cv2.GaussianBlur(core, (0, 0), 14)
    Floc = cv2.GaussianBlur(ff * core[..., None], (0, 0), 14) / np.maximum(wsum, 1e-3)[..., None]
    Fl = Floc.mean(-1)
    den = Bl - Fl
    al = np.clip((Bl - lum) / np.maximum(den, 1), 0, 1)
    m8 = (a > .5).astype(np.uint8)
    band = (cv2.dilate(m8, KB) > 0) & (cv2.erode(m8, KS) == 0) & (den > 60) & (Fl < 170) & (wsum > .02) & ABOVE & ~CHAIRZ
    al = np.clip((al - .12) / .88, 0, 1)
    a = np.where(band, al, a).astype(np.float32)
    # guard: whatever clearly differs from the clean window plate near her is her (fingers, hair, motion blur) -> never erased
    dd = np.abs(ff - Bf).mean(-1)
    near = (cv2.dilate(m8, KG) > 0) & ABOVE
    a = np.maximum(a, np.clip((dd - 22) / 45, 0, 1) * near).astype(np.float32)
    a = cv2.GaussianBlur(a, (0, 0), .6)
    # chair = dark against the bright window, soft
    ka = CA
    fgA = np.maximum(a, ka)                                   # what stays in front: her + chair
    A3 = fgA[..., None]
    B = bold * gain
    aF = np.clip(ff - (1 - A3) * B, 0, 255 * A3)                # remove the window light from soft edges
    # edge colour: in the re-matted band trust the local solid foreground colour more as alpha drops (kills blue/white smears)
    bw = (band & (a < .95)).astype(np.float32)[..., None]
    Fest = aF / np.maximum(A3, 1e-3)
    w = A3
    aF = aF * (1 - bw) + A3 * (w * Fest + (1 - w) * Floc) * bw
    chaironly = (ka * np.clip(1 - a * 2, 0, 1))[..., None]          # chair, not her: neutral black/grey (no window blue)
    aF = aF * (1 - chaironly) + aF.mean(-1, keepdims=True) * np.array([1.0, 1.0, 1.04], np.float32) * chaironly
    bg = newbg * gain + rng.normal(0, 1.4, (H, W, 1)).astype(np.float32)
    comp = aF + bg * (1 - A3)
    o = ff * (1 - reg[..., None]) + comp * reg[..., None]
    o = np.clip(o, 0, 255).astype(np.uint8)
    if STILL: cv2.imwrite(OUT, o); break
    enc.stdin.write(o.tobytes())
if not STILL: enc.stdin.close(); enc.wait()
print('DONE', OUT)
