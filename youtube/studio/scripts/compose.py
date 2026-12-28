"""Final still: Seedream decor (aligned, books fixed) + ORIGINAL subject/mic/desk pixels + real Fynovates logo as backlit wall sign.
usage: python3 compose.py BG4K.png OUTNAME LOGO_CX LOGO_TOP"""
import sys, cv2, numpy as np
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
B = '/home/user/Montagevideo/youtube/v7/assets/brand/'
bgp, name, LCX, LTOP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
src = cv2.imread(S + 'studio/cand212.png').astype(np.float32); H, W = src.shape[:2]
a = cv2.imread(S + 'studio/a_rvm.png', 0).astype(np.float32) / 255
plate = cv2.imread(S + 'yt/bold2.png').astype(np.float32); med = cv2.imread(S + 'yt/med.png').astype(np.float32)
probe = np.zeros((H, W), bool); probe[650:880, 1400:1900] = True
gain = np.median(src[probe].mean(-1) / np.maximum(med[probe].mean(-1), 1))
Bp = plate * gain
# --- alpha: RVM + guard (anything clearly different from the clean window near her is her) + desk/mic below the desk edge
m8 = (a > .5).astype(np.uint8)
near = cv2.dilate(m8, np.ones((61, 61), np.uint8)) > 0
WIN = np.zeros((H, W), bool); WIN[:615] = True
dd = np.abs(src - Bp).mean(-1)
CA = np.load(S + 'yt/chair_a.npy')
CHAIR = cv2.dilate((CA > .3).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0       # old gaming chair: never kept (new chair comes from the decor)
a = np.where(WIN & near, np.maximum(a, np.clip((dd - 22) / 45, 0, 1)), a)
yy, xx = np.mgrid[0:H, 0:W]
edge = 900 + xx * 8.5 / W
desk = np.clip((yy - edge + 1) / 2, 0, 1)
CAe = cv2.GaussianBlur(cv2.erode(np.clip(CA.astype(np.float32) * 2 - .3, 0, 1), np.ones((5, 5), np.uint8)), (0, 0), .8)
a = np.maximum(a, np.where(WIN, CAe, 0)).astype(np.float32)     # keep the black leather chair: same footprint, clean hair/shoulder contours
a = np.maximum(a, desk).astype(np.float32)
# contour ring against the old bright window: luminance re-matting with the local solid colour (no light rim)
m5 = (a > .5).astype(np.uint8)
RING = WIN & (cv2.dilate(m5, np.ones((5, 5), np.uint8)) > 0) & (cv2.erode(m5, np.ones((7, 7), np.uint8)) == 0) & (CA < .3)
deep = (cv2.erode(m5, np.ones((9, 9), np.uint8)) > 0).astype(np.float32)
FL = cv2.GaussianBlur(src * deep[..., None], (0, 0), 4) / np.maximum(cv2.GaussianBlur(deep, (0, 0), 4), 1e-3)[..., None]
Bl = Bp.mean(-1); Fl = FL.mean(-1); den = Bl - Fl
alr = np.clip((Bl - src.mean(-1)) / np.maximum(den, 1), 0, 1)
okr = RING & (den > 50)
a = np.where(okr, np.minimum(a, alr), a)
a = cv2.GaussianBlur(a, (0, 0), .7)          # 1-2 px soft contour
A = a[..., None]; cv2.imwrite(S + 'studio/alpha_dbg.png', (a * 255).astype(np.uint8))
# --- decontaminate edges from the old window light (only where the old background was the bright window)
aF = src.copy()
dec = np.clip(src - (1 - A) * Bp, 0, 255 * A)
aF = np.where(WIN[..., None], dec, src * A)
# edge colour: trust the local solid colour more as alpha drops (no dark or light rim on fingers / hair)
core = (a > .97).astype(np.float32)
Floc = FL
band = ((WIN & (a > .02) & (a < .97)) | okr)[..., None].astype(np.float32)
Fest = dec / np.maximum(A, 1e-3)
aF = aF * (1 - band) + A * (A ** 3 * Fest + (1 - A ** 3) * Floc) * band
# --- background 4K: depth of field + grain
bg = cv2.imread(bgp).astype(np.float32)
bg = cv2.GaussianBlur(bg, (0, 0), 2.2)
# --- logo: real files, white relief backlit sign on the wall
ic = cv2.imread(B + 'icon_navy.png'); glyph = (ic.mean(-1) > 128).astype(np.float32)          # the white "F." of the official icon
ys, xs = np.nonzero(glyph); glyph = glyph[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
wm = cv2.imread(B + 'wordmark_white.png', cv2.IMREAD_UNCHANGED)[..., 3].astype(np.float32) / 255
WW = int(sys.argv[5]) if len(sys.argv) > 5 else 430; wmr = cv2.resize(wm, (WW, round(wm.shape[0] * WW / wm.shape[1])), interpolation=cv2.INTER_AREA)
GH = round(WW * 150 / 430); gr = cv2.resize(glyph, (round(glyph.shape[1] * GH / glyph.shape[0]), GH), interpolation=cv2.INTER_AREA)
L = np.zeros(bg.shape[:2], np.float32)
gx = LCX - gr.shape[1] // 2; L[LTOP:LTOP + GH, gx:gx + gr.shape[1]] = gr
wy = LTOP + GH + 48; wx = LCX - WW // 2; L[wy:wy + wmr.shape[0], wx:wx + WW] = np.maximum(L[wy:wy + wmr.shape[0], wx:wx + WW], wmr)
sh = cv2.GaussianBlur(np.roll(np.roll(L, 7, 0), 5, 1), (0, 0), 5)                       # short contact shadow
bg *= (1 - .45 * sh)[..., None]
halo = cv2.GaussianBlur(L, (0, 0), 28) * .55 + cv2.GaussianBlur(L, (0, 0), 9) * .35      # cool white backlight halo
bg += halo[..., None] * np.array([255, 244, 236], np.float32) * .55
face = cv2.GaussianBlur(L, (0, 0), 1.6)[..., None]                                       # same softness as the wall
bg = bg * (1 - face) + np.array([246, 244, 242], np.float32) * face
rng = np.random.default_rng(3); bg += rng.normal(0, 1.8, bg.shape[:2])[..., None]
# --- composite at 4K (subject = original pixels, x2 Lanczos)
U = lambda im, f=cv2.INTER_LANCZOS4: cv2.resize(im, (3840, 2160), interpolation=f)
A4 = np.clip(U(a, cv2.INTER_LINEAR), 0, 1)[..., None]
F4 = U(aF)
out4 = np.clip(F4 + bg * (1 - A4), 0, 255).astype(np.uint8)
print('logo px hidden by subject:', int(((L > .2) & (A4[..., 0] > .05)).sum()), 'of', int((L > .2).sum()))
cv2.imwrite(S + f'studio/{name}_3840.png', out4)
cv2.imwrite(S + f'studio/{name}_3840.jpg', out4, [cv2.IMWRITE_JPEG_QUALITY, 95])
# --- native 1080 (subject strictly original pixels)
bg1 = cv2.resize(bg, (W, H), interpolation=cv2.INTER_AREA)
out1 = np.clip(aF + bg1 * (1 - A), 0, 255).astype(np.uint8)
cv2.imwrite(S + f'studio/{name}_1920.png', out1)
print('ok', gain)
