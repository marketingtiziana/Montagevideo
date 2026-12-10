"""Détourage + noir et blanc d'une photo (BiRefNet lite, licence MIT, ONNX) -> PNG transparent recadré.
usage : python3 cutout.py entree.jpg sortie.png"""
import sys, os, numpy as np, cv2, onnxruntime as ort
MODEL = os.environ.get('BIREF', '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/models/birefnet_lite.onnx')
_s = None
def mask(img):
    global _s
    if _s is None:
        so = ort.SessionOptions(); so.intra_op_num_threads = 4
        _s = ort.InferenceSession(MODEL, so, providers=['CPUExecutionProvider'])
    x = cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), (1024, 1024)).astype(np.float32) / 255
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    y = _s.run(None, {_s.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[-1][0, 0]
    y = 1 / (1 + np.exp(-y)) if y.min() < 0 or y.max() > 1 else y
    return cv2.resize(y, (img.shape[1], img.shape[0]))
def cut(src, dst, maxs=900):
    img = cv2.imread(src); m = mask(img)
    m = np.clip((m - .08) / .84, 0, 1)
    ys, xs = np.where(m > .5); pad = 12
    y0, y1, x0, x1 = max(0, ys.min() - pad), min(img.shape[0], ys.max() + pad), max(0, xs.min() - pad), min(img.shape[1], xs.max() + pad)
    img, m = img[y0:y1, x0:x1], m[y0:y1, x0:x1]
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    lo, hi = np.percentile(g[m > .5], [2, 98]); g = np.clip((g - lo) / max(.05, hi - lo), 0, 1)
    g = g ** 1.05 * .92 + .03                                   # noir et blanc contrasté, sans blancs brûlés
    out = np.dstack([g * 255] * 3 + [m * 255]).astype(np.uint8)
    k = maxs / max(out.shape[:2])
    if k < 1: out = cv2.resize(out, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    cv2.imwrite(dst, out)
if __name__ == '__main__': cut(sys.argv[1], sys.argv[2])
