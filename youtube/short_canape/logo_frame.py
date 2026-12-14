"""Small Fynovates frame hung on the left wall behind her (static, under the room light).
build(med) -> (rgb, mask, shadow_mult) at source size, to merge into the static background."""
import cv2, numpy as np
B = '/home/user/Montagevideo/youtube/v8_pays/assets/brand/'
# The panel behind her (x 90..355) is the left wall of the room corner at x 355, perpendicular to the
# painting's wall: the frame is a true rectangle on that plane (camera model in persp.py).
import persp
TLI = (136., 38.)            # top-left corner in the image
RW, RH = .20, .2667            # real size in units of the corner's depth (3:4 portrait)
X0, Y0, FW, FH = 130., 40., 170., 340.   # rough bbox, for the light reference
DW, DH = 96., 128.                         # design canvas (3:4)
SC = 8                                     # design supersampling

def _over(dst, png, x, y, w):
    im = cv2.imread(B + png, cv2.IMREAD_UNCHANGED).astype(np.float32)
    h = int(round(im.shape[0] * w / im.shape[1]))
    im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
    a = im[..., 3:] / 255 if im.shape[2] == 4 else np.ones((h, w, 1), np.float32)
    dst[y:y + h, x:x + w] = im[..., :3] * a + dst[y:y + h, x:x + w] * (1 - a)
    return h

def design():
    W, H = int(DW * SC), int(DH * SC)
    d = np.zeros((H, W, 3), np.float32)
    fr = int(3.2 * SC)                                   # thin black wood moulding
    d[:] = (34, 32, 30)
    d[fr // 3:fr // 3 + 2, :] = d[:, fr // 3:fr // 3 + 2] = (60, 56, 52)          # faint highlight on the moulding
    d[fr:H - fr, fr:W - fr] = (238, 240, 241)            # white mat
    bev = int(.6 * SC)
    d[fr:fr + bev, fr:W - fr] = (205, 207, 208)          # mat bevel shadow (top/left)
    d[fr:H - fr, fr:fr + bev] = (215, 217, 218)
    iw = int(W * .46); ix = (W - iw) // 2; iy = int(H * .2)
    ih = _over(d, 'icon_navy.png', ix, iy, iw)
    ww = int(W * .80); wx = (W - ww) // 2
    _over(d, 'wordmark_navy.png', wx, iy + ih + int(H * .09), ww)
    return d

def build(med):
    sh, sw = med.shape[:2]
    d = design(); H, W = d.shape[:2]
    quad = persp.wall_rect(TLI, persp.D1, RW, RH)   # same wall direction as the map (user)
    print('logo quad', quad.round(1).tolist())
    K = 4                                                # warp on a 4x canvas, then area-downscale = clean edges
    q4 = quad * K
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, H], [0, H]]), q4)
    rgb4 = cv2.warpPerspective(d, M, (sw * K, sh * K), flags=cv2.INTER_LINEAR)
    m4 = cv2.warpPerspective(np.ones((H, W), np.float32), M, (sw * K, sh * K), flags=cv2.INTER_LINEAR)
    rgb = cv2.resize(rgb4, (sw, sh), interpolation=cv2.INTER_AREA)
    m = cv2.resize(m4, (sw, sh), interpolation=cv2.INTER_AREA)
    rgb = cv2.GaussianBlur(rgb, (0, 0), .55); m = np.clip(cv2.GaussianBlur(m, (0, 0), .55), 0, 1)   # wall softness
    rgb = rgb / np.maximum(m[..., None], 1e-3)
    # room light: the wall's own colour and falloff at that spot (white mat = wall white)
    wl = cv2.GaussianBlur(med, (0, 0), 18)
    ref = np.median(wl[int(Y0):int(Y0 + FH), int(X0):int(X0 + FW)].reshape(-1, 3), 0)
    rgb = rgb * (wl / np.maximum(ref, 1)) * (ref / 240.)[None, None] * 1.0
    lum = rgb.mean(-1, keepdims=True); rgb = lum + (rgb - lum) * .92 + 6   # daylight lift, like the canvas
    # soft cast shadow (light from the window, upper left) + tight contact shadow
    sm = np.roll(np.roll(m, 3, 0), 3, 1)
    sh_ = .20 * cv2.GaussianBlur(sm, (0, 0), 5) + .12 * cv2.GaussianBlur(np.roll(m, 1, 0), (0, 0), 1.2)
    shadow = 1 - np.clip(sh_, 0, .45) * (1 - m)
    return rgb, m, shadow
