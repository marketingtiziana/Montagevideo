"""Static chair matte: pixels (inside the chair box, above the sill) that are dark in nearly every frame of the clip.
Her hair core may be included too (also foreground, harmless). Soft ramp on the dark-frequency."""
import cv2, numpy as np
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
R = 640; H, W = 1080, 1920
cap = cv2.VideoCapture(S + 'yt/raw15.mov'); cnt = np.zeros((R, W), np.float32); n = 0
while True:
    ok, f = cap.read()
    if not ok: break
    g = f[:R].astype(np.int16); l = g.mean(-1)
    cnt += (l > 100) & (np.abs(g[..., 0] - g[..., 2]) < 15); n += 1          # neutral bright = window, frame or sill seen here (chair is dark)
frac = cnt / n
box = np.zeros((R, W), np.float32); box[60:R, 680:1345] = 1
ca = np.clip((.06 - frac) / .05, 0, 1) * box      # chair = window (almost) never seen there
m = (ca > .5).astype(np.uint8)
k, lab, st, _ = cv2.connectedComponentsWithStats(m)
keep = np.zeros_like(m)
for i in range(1, k):
    if st[i, cv2.CC_STAT_AREA] > 3000: keep[lab == i] = 1
ca = ca * cv2.dilate(keep, np.ones((5, 5), np.uint8))
ca = cv2.GaussianBlur(ca, (0, 0), 1.0)
CA = np.zeros((H, W), np.float32); CA[:R] = ca
np.save(S + 'yt/chair_a.npy', CA)
r7 = cv2.imread(S + 'yt/r7.png')
v = r7[:R].astype(np.float32) * .35 + np.dstack([ca * 255] * 3) * .65
cv2.imwrite(S + 'yt/chair_prev.jpg', cv2.resize(np.clip(v, 0, 255).astype(np.uint8)[60:R, 600:1420], (820, 580)))
print('frames', n)
