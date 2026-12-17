"""Put the Genjutsu (blazer) version of the speaker back into the clean local set.
Genjutsu re-renders the whole frame (241 frames @24 fps for our 259 @25): frame i <-> GJ frame i*240/258.
The speaker+blazer is matted out of the Genjutsu frame with RVM and laid over the clean local composite,
so the set, chair and desk come from our render; the new mic is laid on top last."""
import sys, subprocess, cv2, numpy as np, onnxruntime as ort
BASE, GJ, OUT = sys.argv[1:4]
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/bg'
W, H, DESK = 1920, 1080, 897
setimg = cv2.imread(S + '/nb1_mic2.png').astype(np.float32)
mica = cv2.GaussianBlur(np.load(S + '/micmask2.npy').astype(np.float32), (0, 0), 1.0)[..., None]
yy = np.arange(H, dtype=np.float32)[:, None]
cut = np.clip((DESK + 2 - yy) / 4, 0, 1)
sess = ort.InferenceSession(S + '/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4; dr = np.array([.4], np.float32)
def matte(fr):
    global rec
    src = (fr[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]; return o[1][0, 0]
cg = cv2.VideoCapture(GJ); G = []
while True:
    ok, f = cg.read()
    if not ok: break
    G.append(f)
cb = cv2.VideoCapture(BASE); n = int(cb.get(cv2.CAP_PROP_FRAME_COUNT))
for k in range(12): matte(G[0])                      # warm-up
enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '25', '-i', '-',
                        '-i', BASE, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p',
                        '-c:a', 'copy', '-shortest', OUT], stdin=subprocess.PIPE)
for i in range(n):
    ok, b = cb.read()
    if not ok: break
    g = G[min(len(G) - 1, int(round(i * (len(G) - 1) / (n - 1))))]
    a = matte(g)
    a = np.clip((a - .3) / .6, 0, 1)
    a = cv2.erode(a, np.ones((5, 5), np.uint8)) * cut[:, 0][:, None]   # drop the light rim Genjutsu paints round the shoulders
    a = cv2.GaussianBlur(a, (0, 0), 1.2)[..., None]
    o = g.astype(np.float32) * a + b.astype(np.float32) * (1 - a)
    o = o * (1 - mica) + setimg * mica
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('DONE', OUT)
