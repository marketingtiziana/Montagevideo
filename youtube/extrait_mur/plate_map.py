"""Add the light-wood world-map frame (Nano Banana Pro edit of decor) to decor.png, scaled down to stay clear of her hands.
usage: python3 plate_map.py GEN.png [SCALE]"""
import sys, cv2, numpy as np
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
SC = float(sys.argv[2]) if len(sys.argv) > 2 else .85
base = cv2.imread(S + 'yt/decor_nb0.png').astype(np.float32); H, W = base.shape[:2]
gen = cv2.resize(cv2.imread(sys.argv[1]), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
g1 = base.mean(-1); g2 = gen.mean(-1)
msk = np.full((H, W), 255, np.uint8); msk[0:440, 0:640] = 0; msk[600:, 500:1400] = 0
wm = np.eye(2, 3, dtype=np.float32)
cc, wm = cv2.findTransformECC(g1, g2, wm, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), msk, 5)
gen = cv2.warpAffine(gen, wm, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
pr = (slice(500, 600), slice(250, 450))
gen *= base[pr].reshape(-1, 3).mean(0) / gen[pr].reshape(-1, 3).mean(0)
d = np.abs(gen - base).max(-1); d[440:] = 0; d[:, 640:] = 0
m = (d > 10).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
x, y, w, h = st[k, :4]; print('ecc', round(cc, 4), 'frame bbox', x, y, w, h)
m = cv2.dilate((lab == k).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
m = cv2.GaussianBlur(m, (0, 0), 3)
# scale patch + mask about the top-left of the frame
M = np.float32([[SC, 0, x * (1 - SC)], [0, SC, y * (1 - SC)]])
gp = cv2.warpAffine(gen, M, (W, H), flags=cv2.INTER_AREA); mp = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)
out = base * (1 - mp[..., None]) + gp * mp[..., None]
print('new bbox', x, y, int(x + w * SC), int(y + h * SC))
cv2.imwrite(S + 'yt/decor.png', np.clip(out, 0, 255).astype(np.uint8))
cv2.imwrite(S + 'yt/decor_prev.jpg', cv2.resize(np.clip(out, 0, 255).astype(np.uint8), (1280, 720)))
