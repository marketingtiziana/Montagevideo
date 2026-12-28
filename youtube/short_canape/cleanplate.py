"""Clean plate of the empty room: per-pixel mean over the frames where the matte says nobody is there."""
import cv2, numpy as np, onnxruntime as ort
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad'
sess = ort.InferenceSession(S + '/bg/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4; dr = np.array([.4], np.float32)
med = cv2.imread(S + '/sofa/med_full.png').astype(np.float32)
ref = np.zeros(med.shape[:2], bool); ref[:300, :40] = True; ref[:120, 640:] = True
cap = cv2.VideoCapture(S + '/sofa/src.mp4')
acc = np.zeros(med.shape, np.float64); cnt = np.zeros(med.shape[:2], np.float64); i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    src = (f[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]
    if i >= 10:
        a = o[1][0, 0]
        free = cv2.erode((a < .01).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(np.float64)   # well away from her
        ff = f.astype(np.float32)
        g = np.median(ff[ref].mean(-1) / np.maximum(med[ref].mean(-1), 1))
        acc += (ff / g) * free[..., None]; cnt += free
    i += 1
clean = (acc / np.maximum(cnt, 1)[..., None]).astype(np.float32)
hole = (cnt < 8).astype(np.uint8)
print('frames', i, 'hole px', hole.sum())
clean = cv2.inpaint(np.clip(clean, 0, 255).astype(np.uint8), hole * 255, 9, cv2.INPAINT_TELEA)
cv2.imwrite(S + '/sofa/clean.png', clean); np.save(S + '/sofa/clean_cnt.npy', cnt.astype(np.float32))
