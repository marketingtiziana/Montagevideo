"""Clean window plate: per-pixel median of frames where the pixel is confidently background (RVM),
pixels never seen -> row-wise interpolation (horizontal blinds). Writes yt/bold2.png + yt/bold2_cnt.npy"""
import cv2, numpy as np, onnxruntime as ort
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
sess = ort.InferenceSession(S + 'bg/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4; dr = np.array([.375], np.float32)
def matte(fr):
    global rec
    src = (fr[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]; return o[1][0, 0]
R = 660
med = cv2.imread(S + 'yt/med.png').astype(np.float32)
probe = np.zeros((1080, 1920), bool); probe[650:880, 1400:1900] = True
cap = cv2.VideoCapture(S + 'yt/raw15.mov'); stack = []; masks = []; k = 0
CA = np.load(S + 'yt/chair_a.npy')
while True:
    ok, f = cap.read()
    if not ok: break
    a = matte(f)
    if k % 4 == 0:
        g = np.median(f[probe].astype(np.float32).mean(-1) / np.maximum(med[probe].mean(-1), 1))
        fg = cv2.dilate(((a > .02) | (CA > .02)).astype(np.uint8)[:R], np.ones((25, 25), np.uint8))
        stack.append(np.clip(f[:R].astype(np.float32) / g, 0, 255).astype(np.uint8)); masks.append(fg == 0)
    k += 1
st = np.stack(stack); ms = np.stack(masks)
cnt = ms.sum(0); print('frames', len(stack), 'never seen px', int((cnt == 0).sum()))
plate = np.zeros((R, 1920, 3), np.float32)
for y0 in range(0, R, 40):
    blk = np.where(ms[:, y0:y0+40, :, None], st[:, y0:y0+40].astype(np.float32), np.nan)
    plate[y0:y0+40] = np.nanmedian(blk, 0)
valid = cnt >= 3
xs = np.arange(1920)
for y in range(R):
    v = valid[y]
    if v.all() or not v.any(): continue
    for c in range(3):
        plate[y, ~v, c] = np.interp(xs[~v], xs[v], plate[y, v, c])
plate = np.nan_to_num(plate)
bold = cv2.imread(S + 'yt/bold.png').astype(np.float32)
out = bold.copy(); out[:R] = plate
# soften the interpolated zone a bit vertically only (keep slat lines)
inter = ~valid
bl = cv2.GaussianBlur(out[:R], (1, 0) if False else (0, 0), sigmaX=6, sigmaY=1.2)
out[:R][inter] = bl[inter]
cv2.imwrite(S + 'yt/bold2.png', np.clip(out, 0, 255).astype(np.uint8)); np.save(S + 'yt/bold2_cnt.npy', cnt)
cv2.imwrite(S + 'qa/bold2_s.jpg', cv2.resize(np.clip(out, 0, 255).astype(np.uint8), (960, 540)))
