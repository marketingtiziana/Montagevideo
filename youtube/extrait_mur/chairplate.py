"""Static chair matte + clean window background from the clip, using her RVM matte to exclude her:
chair = dark whenever not covered by her; window = mean colour of the pixel whenever not covered by her (rest inpainted)."""
import cv2, numpy as np, onnxruntime as ort
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
R = 660; H, W = 1080, 1920
sess = ort.InferenceSession(S + 'bg/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4; dr = np.array([.375], np.float32)
cap = cv2.VideoCapture(S + 'yt/raw15.mov')
vis = np.zeros((R, W), np.float32); darkv = np.zeros((R, W), np.float32)
csum = np.zeros((R, W, 3), np.float32); i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    src = (f[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr}); rec = o[2:6]
    i += 1
    if i < 10 or i % 2: continue
    a = cv2.dilate(o[1][0, 0, :R], np.ones((9, 9), np.uint8))
    free = (a < .05).astype(np.float32)
    g = f[:R].astype(np.float32)
    vis += free; darkv += free * (g.mean(-1) < 120); csum += g * free[..., None]
print('frames used', i)
frac = darkv / np.maximum(vis, 1)
box = np.zeros((R, W), np.float32); box[60:645, 680:1345] = 1
ca = np.clip((frac - .3) / .4, 0, 1) * box * (vis > 3)
n, lab, st, _ = cv2.connectedComponentsWithStats((ca > .5).astype(np.uint8))
keep = np.zeros_like(ca)
for k in range(1, n):
    if st[k, cv2.CC_STAT_AREA] > 3000: keep[lab == k] = 1
ca = cv2.GaussianBlur(ca * cv2.dilate(keep, np.ones((5, 5), np.uint8)), (0, 0), .8)
# fill chair where it was always hidden behind her (between the two visible chair wings): convex-ish close
CA = np.zeros((H, W), np.float32); CA[:R] = ca
win = csum / np.maximum(vis, 1)[..., None]
hole = ((vis < 3) | (ca > .02)).astype(np.uint8)
hole = cv2.dilate(hole, np.ones((11, 11), np.uint8))
wi = cv2.inpaint(np.clip(win, 0, 255).astype(np.uint8), hole, 15, cv2.INPAINT_TELEA).astype(np.float32)
win = win * (1 - hole[..., None]) + wi * hole[..., None]
bold = cv2.imread(S + 'yt/bold.png').astype(np.float32); bold[:R] = win
np.save(S + 'yt/chair_a.npy', CA)
cv2.imwrite(S + 'yt/bwin.png', np.clip(bold, 0, 255).astype(np.uint8))
cv2.imwrite(S + 'yt/chair_prev.jpg', np.hstack([cv2.resize((CA[:R] * 255).astype(np.uint8), (960, 330)), cv2.resize(cv2.cvtColor(np.clip(win, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), (960, 330))]))
print('ok')
