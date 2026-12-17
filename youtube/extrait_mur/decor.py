"""decor.png = wall.png + books/folders (Higgsfield edit of corner_in) + gold glass frame with FYNOVATES logo.
Also writes region_decor.png (region extended under the books)."""
import cv2, numpy as np
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
B = '/home/user/Montagevideo/youtube/v8_pays/assets/brand/'
wall = cv2.imread(S + 'yt/wall.png').astype(np.float32)
reg = cv2.imread(S + 'yt/region.png', 0).astype(np.float32) / 255
gen = cv2.imread(S + 'yt/gen/books.png').astype(np.float32)
inp = cv2.imread(S + 'yt/corner_in.png').astype(np.float32)

# --- books: difference mask in 1024 space, restricted to the desk corner (hand excluded)
d = np.abs(gen - inp).max(-1)
m = (d > 14).astype(np.uint8)
lim = np.zeros_like(m); lim[270:680, 0:830] = 1
m *= lim
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
keep = np.zeros_like(m)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 3000: keep[lab == i] = 1
m = cv2.dilate(keep, np.ones((5, 5), np.uint8)).astype(np.float32)
# colour match the generated wall drift, soften to the lens depth of field
ratio = inp[100:300, 300:700].reshape(-1, 3).mean(0) / gen[100:300, 300:700].reshape(-1, 3).mean(0)
g = cv2.GaussianBlur(gen * ratio, (0, 0), 1.7)
m = cv2.GaussianBlur(m, (0, 0), 2.0)
g = cv2.resize(g, (580, 580), interpolation=cv2.INTER_AREA)
m = cv2.resize(m, (580, 580), interpolation=cv2.INTER_AREA)
Y0, X0 = 340, 0
sub = wall[Y0:Y0 + 580, X0:X0 + 580]
sub[:] = g * m[..., None] + sub * (1 - m[..., None])
reg2 = reg.copy()
reg2[Y0:Y0 + 580, X0:X0 + 580] = np.maximum(reg2[Y0:Y0 + 580, X0:X0 + 580], m)

# --- gold glass frame on the right wall (frontal wall: plain rectangle)
fx0, fy0, fw, fh = 1490, 170, 280, 220
wall_c = wall[fy0:fy0 + fh, fx0:fx0 + fw].copy()
H, W = wall.shape[:2]
# soft drop shadow
sh = np.zeros((H, W), np.float32); sh[fy0 + 6:fy0 + fh + 10, fx0 + 5:fx0 + fw + 8] = 1
sh = cv2.GaussianBlur(sh, (0, 0), 7) * .35
wall *= (1 - sh)[..., None]
SC = 4
fwS, fhS = fw * SC, fh * SC
art = np.zeros((fhS, fwS, 3), np.float32); alpha = np.zeros((fhS, fwS), np.float32)
yy, xx = np.mgrid[0:fhS, 0:fwS].astype(np.float32)
bw = 9 * SC
border = (xx < bw) | (xx >= fwS - bw) | (yy < bw) | (yy >= fhS - bw)
# gold gradient with bevel highlight
t = (xx + yy) / (fwS + fhS)
gold = np.stack([40 + 30 * t, 140 + 40 * t, 190 + 30 * t], -1)              # BGR warm gold
edge = np.minimum.reduce([xx, fwS - 1 - xx, yy, fhS - 1 - yy])
bev = np.clip(1 - np.abs(edge - bw / 2) / (bw / 2), 0, 1)
gold = gold * (.72 + .45 * bev[..., None])
inner_line = (edge >= bw) & (edge < bw + SC)                                 # thin dark lip inside the gold
# glass: wall seen through, slightly lifted + diagonal sheen
inside = cv2.resize(wall_c, (fwS, fhS), interpolation=cv2.INTER_CUBIC) * 1.06 + 4
sheen = np.clip(1 - np.abs((xx - yy * 1.3) - fwS * .25) / (fwS * .10), 0, 1) * 18
sheen += np.clip(1 - np.abs((xx - yy * 1.3) - fwS * .55) / (fwS * .04), 0, 1) * 10
art[:] = inside + sheen[..., None]
# logo (white) centred
ic = cv2.imread(B + 'icon_white_knockout.png', cv2.IMREAD_UNCHANGED).astype(np.float32)
wm = cv2.imread(B + 'wordmark_white.png', cv2.IMREAD_UNCHANGED).astype(np.float32)
isz = int(fhS * .36); ic = cv2.resize(ic, (isz, isz), interpolation=cv2.INTER_AREA)
ww = int(fwS * .62); wh = int(wm.shape[0] * ww / wm.shape[1]); wm = cv2.resize(wm, (ww, wh), interpolation=cv2.INTER_AREA)
gap = int(fhS * .07); tot = isz + gap + wh; top = (fhS - tot) // 2
def put(img, x, y):
    a = img[..., 3:4] / 255 * .93; reg_ = art[y:y + img.shape[0], x:x + img.shape[1]]
    reg_[:] = img[..., :3] * a + reg_ * (1 - a)
put(ic, (fwS - isz) // 2, top); put(wm, (fwS - ww) // 2, top + isz + gap)
art[border] = gold[border]
art[inner_line] *= .55
art = cv2.resize(art, (fw, fh), interpolation=cv2.INTER_AREA)
art = cv2.GaussianBlur(art, (0, 0), .6)
# match local wall light (wall darker downward)
wall[fy0:fy0 + fh, fx0:fx0 + fw] = art
cv2.imwrite(S + 'yt/decor.png', np.clip(wall, 0, 255).astype(np.uint8))
cv2.imwrite(S + 'yt/region_decor.png', np.clip(reg2 * 255, 0, 255).astype(np.uint8))
print('ok books px', int((m > .5).sum()))
