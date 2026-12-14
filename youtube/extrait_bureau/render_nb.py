"""10 s extract: real speaker (RVM matte) inside the Nano Banana Pro set.
Layers: empty set plate -> live desk reflection -> speaker -> new mic (cut from the set)."""
import sys, os, subprocess, cv2, numpy as np, onnxruntime as ort
sys.path.insert(0, os.path.dirname(__file__))
import comp
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad'
BG = S + '/bg'
MEZZ, VOICE = S + '/s0806/mezz.mp4', S + '/s0806/voice_proc.wav'
T0, T1 = float(sys.argv[1]), float(sys.argv[2])
OUT = sys.argv[3]
FPS, W, H = 25, 1920, 1080
DESK = 897           # desk edge in the set plate

plate = cv2.imread(BG + '/empty_aligned.png').astype(np.float32)
setimg = cv2.imread(BG + '/nb1_aligned.png').astype(np.float32)
micm = np.load(BG + '/micmask_nb.npy').astype(np.float32)
mica = cv2.GaussianBlur(micm, (0, 0), 1.0)
P = cv2.imread(BG + '/plate.png').astype(np.float32)      # clean plate of the real room (edge unmixing)
old_mic = comp.mic_mask()
old_mic[DESK - 4:] = 0
sliver = ((old_mic > 0) & (micm < .5)).astype(np.uint8) * 255
sliver = cv2.dilate(sliver, np.ones((5, 5), np.uint8))

sess = ort.InferenceSession(BG + '/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
dr = np.array([.4], np.float32)
def matte(fr):
    global rec
    src = (fr[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]
    return o[1][0, 0]

import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path=BG + '/selfie.tflite'), output_confidence_masks=True))

yy = np.arange(H, dtype=np.float32)[:, None]
cut = np.clip((DESK + 2 - yy) / 4, 0, 1)          # speaker layer stops at the desk edge
refl_fade = np.clip(1 - (yy - DESK) / 150, 0, 1) * (yy > DESK)
rng = np.random.default_rng(1)

cap = cv2.VideoCapture(MEZZ)
cap.set(cv2.CAP_PROP_POS_MSEC, (T0 - .6) * 1000)
for _ in range(15):                                 # warm the recurrent matte up
    ok, f = cap.read(); matte(f)
cap.set(cv2.CAP_PROP_POS_MSEC, T0 * 1000)
n = int(round((T1 - T0) * FPS))
enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                        '-i', '-', '-ss', str(T0), '-t', str(T1 - T0), '-i', VOICE,
                        '-af', 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', OUT], stdin=subprocess.PIPE)
for i in range(n):
    ok, f = cap.read()
    if not ok: break
    a = matte(f)
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f[..., ::-1])))
    person = 1 - r.confidence_masks[0].numpy_view()
    if person.ndim == 3: person = person[..., 0]
    a = comp.remove_old_chair(f, a, person)
    f2 = cv2.inpaint(f, sliver, 5, cv2.INPAINT_TELEA)   # old-mic edges the new mic does not hide
    a = a * cut[:, 0][:, None]
    # speaker over the empty set (no desk keep: the set has its own desk)
    comp.DESK_Y = 2000
    o = comp.composite(f2, a, P, plate, rng, grain=2.2, wrap=.3).astype(np.float32)
    # live reflection of the speaker in the glossy desk
    fl = cv2.flip(o * a[..., None], 0); fa = cv2.flip(a, 0)
    sh = 2 * DESK - H
    M = np.float32([[1, 0, 0], [0, 1, sh]])
    rf = cv2.warpAffine(fl, M, (W, H)); ra = cv2.warpAffine(fa, M, (W, H))
    rf = cv2.GaussianBlur(rf, (0, 0), 2.5); ra = cv2.GaussianBlur(ra, (0, 0), 2.5)
    k = (.22 * refl_fade[:, 0][:, None] * ra)[..., None]
    o = o * (1 - k) + rf / np.maximum(ra[..., None], 1e-3) * k
    # new mic in front
    o = o * (1 - mica[..., None]) + setimg * mica[..., None]
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    if i % 50 == 0: print(i, n, flush=True)
enc.stdin.close(); enc.wait()
print('DONE', OUT)
