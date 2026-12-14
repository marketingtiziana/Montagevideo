"""Background plate from a Nano Banana Pro edit of raw frame r7: align to the video, remove her/chair from it
(row-wise fill of the plain wall), colour-match, write decor.png + region_decor.png used by comp.py.
usage: python3 plate_nb.py GEN.png"""
import sys, cv2, numpy as np, onnxruntime as ort
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
SILL = 627
r7 = cv2.imread(S + 'yt/r7.png'); H, W = r7.shape[:2]
gen = cv2.resize(cv2.imread(sys.argv[1]), (W, H), interpolation=cv2.INTER_AREA)
# --- align (affine ECC) on the untouched lower part: desk, her arms, mic
g1 = cv2.cvtColor(r7, cv2.COLOR_BGR2GRAY).astype(np.float32); g2 = cv2.cvtColor(gen, cv2.COLOR_BGR2GRAY).astype(np.float32)
msk = np.zeros((H, W), np.uint8); msk[700:1060, 500:1900] = 255
wm = np.eye(2, 3, dtype=np.float32)
cc, wm = cv2.findTransformECC(g1, g2, wm, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), msk, 5)
print('ecc', round(cc, 4), wm.round(4).tolist())
gen = cv2.warpAffine(gen, wm, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
# --- colour match on the lower wall (exposure probe of comp.py)
pr = (slice(650, 880), slice(1400, 1900))
ratio = r7[pr].reshape(-1, 3).astype(np.float32).mean(0) / gen[pr].reshape(-1, 3).mean(0)
print('ratio', ratio.round(3)); gen *= ratio
# --- her + chair in r7 -> hole in the plate
sess = ort.InferenceSession(S + 'bg/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
src = (r7[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
for _ in range(6):
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': np.array([.25], np.float32)}); rec = o[2:6]
a = o[1][0, 0]
lum = r7.astype(np.float32).mean(-1)
ka = np.zeros((H, W), np.float32); ka[60:SILL, 650:1360] = (lum[60:SILL, 650:1360] < 165)
hole = ((a > .03) | (ka > 0)).astype(np.uint8)
hole[:, :470] = 0; hole[:, 1420:] = 0              # never touch the books / logo frame
hole = cv2.dilate(hole, np.ones((41, 41), np.uint8)); hole[SILL + 80:] = 0
plate = gen.copy()
for y in range(H):
    xs = np.where(hole[y])[0]
    if len(xs) == 0: continue
    x0, x1 = xs.min() - 1, xs.max() + 1
    l = gen[y, max(x0 - 30, 0):x0 + 1].mean(0); r = gen[y, x1:min(x1 + 31, W)].mean(0)
    t = np.linspace(0, 1, x1 - x0 + 1)[:, None]
    plate[y, x0:x1 + 1] = l * (1 - t) + r * t
fill = cv2.GaussianBlur(plate, (0, 0), 25)
hf = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 6)[..., None]
plate = gen * (1 - hf) + fill * hf + np.random.default_rng(3).normal(0, 1.6, (H, W, 1)).astype(np.float32) * hf
cv2.imwrite(S + 'yt/decor.png', np.clip(plate, 0, 255).astype(np.uint8))
# --- region: everything above the sill + the left corner (books) down to the side-desk top
reg = np.zeros((H, W), np.float32); reg[:SILL] = 1
for x in range(0, 560):
    reg[:int(700 - 12 * x / 410) + 3, x] = 1
reg[SILL - 8:SILL + 8] = np.maximum(reg[SILL - 8:SILL + 8], 0)
reg = cv2.GaussianBlur(reg, (0, 0), 4)
reg[:SILL - 12] = 1
cv2.imwrite(S + 'yt/region_decor.png', np.clip(reg * 255, 0, 255).astype(np.uint8))
cv2.imwrite(S + 'yt/plate_nb_prev.jpg', cv2.resize(np.clip(plate, 0, 255).astype(np.uint8), (960, 540)))
print('ok')
