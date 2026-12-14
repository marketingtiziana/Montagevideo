"""Static plates for the 15 s YouTube extract (raw rush, fixed camera):
 - wall.png   : the dark grey wall that sits under the windows, extended over the whole window area
 - region.png : where the background is replaced (windows, blinds, sill, plant corner)
 - bold.png   : the OLD background (windows) estimated everywhere, to clean hair edges"""
import cv2, numpy as np
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/yt/'
med = cv2.imread(S + 'med.png').astype(np.float32)
H, W = med.shape[:2]
SILL = 627                                   # first row of the dark wall under the sill
# wall colour per column from the band just under the sill, smoothed; occluded columns (her) interpolated
band = med[SILL + 8:SILL + 40]
lum = band.mean(-1)
ok = (lum.mean(0) < 70) & (lum.std(0) < 6) & ((cols_ := np.arange(W)) > 0) & ((np.arange(W) < 455) | (np.arange(W) > 1340))   # bare wall only (not her)
cols = np.arange(W)
base = np.stack([np.interp(cols, cols[ok], band.mean(0)[ok, c]) for c in range(3)], -1)
base = cv2.GaussianBlur(base[None], (0, 0), 40)[0]
# upward: the same paint, slightly lighter towards the top (soft daylight from above, off frame)
yy = np.arange(H, dtype=np.float32)[:, None, None]
lift = 1 + .16 * np.clip((SILL - yy) / SILL, 0, 1) ** 1.3
wall = base[None] * lift
rng = np.random.default_rng(3)
tex = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 2.2) * 2.2   # paint texture
wall = wall + tex[..., None]
# region to replace: everything above the sill line + the plant corner down to the side-desk top
reg = np.zeros((H, W), np.float32)
reg[:SILL] = 1
desk_top = lambda x: 700 - 12 * x / 410.       # side desk top edge (measured)
for x in range(0, 430):
    reg[:int(desk_top(x)), x] = 1
reg = cv2.GaussianBlur(reg, (0, 0), 1.5)
# below the sill the wall is the original one: blend the first rows so the join is invisible
j = np.clip((yy[..., 0] - (SILL - 6)) / 12, 0, 1) * np.ones((1, W), np.float32)
j[:, :440] = 0                                  # plant corner: synthetic wall all the way down to the side desk
newbg = wall * (1 - j[..., None]) + med * j[..., None]
cv2.imwrite(S + 'wall.png', np.clip(newbg, 0, 255).astype(np.uint8))
cv2.imwrite(S + 'region.png', (reg * 255).astype(np.uint8))
# old background (windows) where she/chair hide it: inpaint the median there
occl = np.zeros((H, W), np.uint8); occl[100:SILL + 5, 470:1340] = 255
dark = (cv2.cvtColor(med.astype(np.uint8), cv2.COLOR_BGR2GRAY) < 150).astype(np.uint8) * 255
occl = cv2.bitwise_and(occl, dark)
occl = cv2.dilate(occl, np.ones((15, 15), np.uint8))
bold = cv2.inpaint(med.astype(np.uint8), occl, 15, cv2.INPAINT_TELEA)
cv2.imwrite(S + 'bold.png', bold)
prev = np.clip(newbg * reg[..., None] + med * (1 - reg[..., None]), 0, 255).astype(np.uint8)
cv2.imwrite(S + 'plate_prev.jpg', cv2.resize(prev, (960, 540)))
print('ok', ok.sum())
