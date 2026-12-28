"""Pass 1: hand-held camera motion (affine to frame 0, measured on the real background) for every frame,
plus a median of the lower-right corner warped to frame 0 coordinates (the wicker chair seen through her hair).
usage: python3 track_bg.py SRC.mp4 OUTDIR"""
import sys, cv2, numpy as np, onnxruntime as ort
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad'
SRC, OD = sys.argv[1], sys.argv[2]
sess = ort.InferenceSession(S + '/bg/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
dr = np.array([.4], np.float32)
def matte(fr):
    global rec
    src = (fr[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]
    return o[1][0, 0]
orb = cv2.ORB_create(1500)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
cap = cv2.VideoCapture(SRC)
for _ in range(10):
    ok, f = cap.read(); matte(f)
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
Ms, crops = [], []
ref_kp = ref_des = None; M_s = None
i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    a = matte(f)
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    bgm = cv2.erode((a < .05).astype(np.uint8), np.ones((25, 25), np.uint8)) * 255
    kp, des = orb.detectAndCompute(g, bgm)
    M = None
    if ref_des is None:
        ref_kp, ref_des = kp, des; M = np.float32([[1, 0, 0], [0, 1, 0]])
    elif des is not None and len(kp) > 30:
        mt = bf.match(ref_des, des)
        if len(mt) > 25:
            p0 = np.float32([ref_kp[m.queryIdx].pt for m in mt]); p1 = np.float32([kp[m.trainIdx].pt for m in mt])
            M, inl = cv2.estimateAffinePartial2D(p0, p1, ransacReprojThreshold=3)
            if M is None or inl.sum() < 20: M = None
    if M is None: M = M_s if M_s is not None else np.float32([[1, 0, 0], [0, 1, 0]])
    M_s = M if M_s is None else .7 * M_s + .3 * M
    Ms.append(M_s.copy())
    if i % 3 == 0:
        inv = cv2.invertAffineTransform(M_s)
        crops.append(cv2.warpAffine(f, inv, (f.shape[1], f.shape[0]))[600:, 420:])
    if i % 200 == 0: print(i, flush=True)
    i += 1
np.save(OD + '/Ms.npy', np.array(Ms))
med = np.median(np.array(crops), axis=0).astype(np.uint8)
cv2.imwrite(OD + '/corner_med.png', med)
print('DONE', len(Ms))
