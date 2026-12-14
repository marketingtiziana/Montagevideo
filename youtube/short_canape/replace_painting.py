"""Keep the real room, swap only the painting on the right wall (static phone).
New art = gold/navy world map from the Fynovates set image, put in the same perspective, under the room light;
decor objects standing in front of the painting and the speaker herself stay in front.
usage: python3 replace_painting.py SRC.mp4 OUT.mp4 [T0 DUR]   (OUT ending in .png -> one still at T0)"""
import sys, subprocess, cv2, numpy as np, onnxruntime as ort
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad'
SRC, OUT = sys.argv[1], sys.argv[2]
T0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.
DUR = float(sys.argv[4]) if len(sys.argv) > 4 else None
STILL = OUT.endswith('.png')

med = cv2.imread(S + '/sofa/med_full.png').astype(np.float32)        # clip median = the empty room (phone never moves)
sh, sw = med.shape[:2]

# --- painting geometry (measured on the clip): left edge, top edge slope, vanishing point on the wall
TL, BL = (582., 124.), (594., 705.)          # canvas taken lower: it now hides the decor shelf
VP = (950., 400.)
xr = 775.                                                            # right edge, just outside the frame (Americas visible)
def on_line(p, q, x): return (x, p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0]))
TR, BR = on_line(TL, VP, xr), on_line(BL, VP, xr)
quad = np.float32([TL, TR, BR, BL])

art = cv2.imread('salon_canape.png')[361:573, 182:494].astype(np.float32)   # framed world map
ah, aw = art.shape[:2]
Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [aw, 0], [aw, ah], [0, ah]]), quad)
artw = cv2.warpPerspective(art, Hm, (sw, sh), flags=cv2.INTER_CUBIC)
pm = cv2.warpPerspective(np.ones((ah, aw), np.float32), Hm, (sw, sh))
pm = cv2.erode(pm, np.ones((3, 3), np.uint8))

# room light on the new canvas: the old print's own light falloff (heavily blurred, content averaged out)
old_l = cv2.cvtColor(med.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
shade = cv2.GaussianBlur(old_l * pm, (0, 0), 45) / np.maximum(cv2.GaussianBlur(pm, (0, 0), 45), 1e-3)
shade = shade / np.median(shade[pm > .5])
artw = artw * np.clip(shade, .75, 1.25)[..., None]
artw = artw * .9 + 18                                                # behind glass, in daylight: slightly lifted blacks
artw = cv2.GaussianBlur(artw, (0, 0), 1.1)                           # same softness as the wall (focus on her)
lum = artw.mean(-1, keepdims=True); artw = lum + (artw - lum) * .9

# nothing in front of the canvas any more: the shelf objects (plant, red piece, vase, leaves) under/next to it
# become plain white wall, rebuilt from the surrounding wall of the clip median
zone = np.zeros((sh, sw), np.uint8)
zone[470:790, 586:] = 1
zone[pm > .5] = 0
wall = cv2.inpaint(med.astype(np.uint8), zone * 255, 25, cv2.INPAINT_TELEA).astype(np.float32)
wall = cv2.GaussianBlur(wall, (0, 0), 6)                                # a smooth, softly lit wall
newstatic = artw * pm[..., None] + wall * (1 - pm[..., None])
paint = cv2.GaussianBlur(np.maximum(pm, zone.astype(np.float32)), (0, 0), .8)
# small Fynovates frame on the left wall behind her (see logo_frame.py)
import logo_frame
lrgb, lm, lshadow = logo_frame.build(med)
lzone = np.clip(np.maximum(lm, (1 - lshadow) * 40), 0, 1)
newstatic = newstatic * (1 - lzone[..., None]) + (med * lshadow[..., None] * (1 - lm[..., None]) + lrgb * lm[..., None]) * lzone[..., None]
paint = np.maximum(paint, lzone)
ref_pts = np.zeros((sh, sw), bool); ref_pts[:300, :40] = True; ref_pts[:120, 640:] = True   # bare wall: exposure probe

sess = ort.InferenceSession(S + '/bg/rvm.onnx', providers=['CPUExecutionProvider'])
rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
dr = np.array([.4], np.float32)
def matte(fr):
    global rec
    src = (fr[..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = sess.run(None, {'src': src, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    rec = o[2:6]
    return o[1][0, 0], o[0][0].transpose(1, 2, 0)[..., ::-1] * 255

cap = cv2.VideoCapture(SRC)
fps = cap.get(cv2.CAP_PROP_FPS)
i0 = int(round(T0 * fps))
n = int(cap.get(7)) - i0 if DUR is None else int(round(DUR * fps))
if STILL: n = 1
cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, i0 - 10))
for _ in range(min(10, i0) if i0 else 10):
    ok, f = cap.read(); matte(f)
cap.set(cv2.CAP_PROP_POS_FRAMES, i0)
if not STILL:
    enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{sw}x{sh}',
                            '-r', str(fps), '-i', '-', '-ss', str(T0)] + (['-t', str(DUR)] if DUR else []) +
                           ['-i', SRC, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16',
                            '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-shortest', OUT], stdin=subprocess.PIPE)
prev = {}
rng = np.random.default_rng(5)
for i in range(n):
    ok, f = cap.read()
    if not ok: break
    ff = f.astype(np.float32)
    a, fgr = matte(f)
    if 'a' in prev: a = .3 * prev['a'] + .7 * a
    prev['a'] = a
    gain = np.median(ff[ref_pts].mean(-1) / np.maximum(med[ref_pts].mean(-1), 1))   # follow the phone's auto-exposure
    newbg = newstatic * gain + rng.normal(0, 1.8, (sh, sw, 1)).astype(np.float32)          # sensor grain like the real wall
    # in front: her (matte) -> where she is semi-transparent use the matte's clean foreground colour
    k = np.clip((a - .02) / .9, 0, 1)[..., None] ** 2
    fg = ff * k + np.clip(fgr, 0, 255) * (1 - k)
    behind = paint[..., None] * (1 - a[..., None])
    o = ff * (1 - paint[..., None]) + (fg * a[..., None] + newbg * (1 - a[..., None])) * paint[..., None]
    o = np.clip(o, 0, 255).astype(np.uint8)
    if STILL: cv2.imwrite(OUT, o); break
    enc.stdin.write(o.tobytes())
    if i % 200 == 0: print(i, n, flush=True)
if not STILL:
    enc.stdin.close(); enc.wait()
print('DONE', OUT)
