"""Integration composite: put the camera subject over a generated office background
without keying tells (no bright fringe, matched colour, depth of field, grain, light wrap)."""
import cv2, numpy as np

DESK_Y = 893  # real desk kept below this line (mezz coords)

def prep_bg(bg, cam_ref, size=(1920, 1080), blur=2.2):
    """Resize, soften (depth of field) and colour-match the bg to the camera image stats."""
    bg = cv2.resize(bg, size, interpolation=cv2.INTER_AREA)
    bg = cv2.GaussianBlur(bg, (0, 0), blur)
    lb = cv2.cvtColor(bg, cv2.COLOR_BGR2LAB).astype(np.float32)
    lc = cv2.cvtColor(cam_ref, cv2.COLOR_BGR2LAB).astype(np.float32)
    # gentle match: pull bg mean/std 40% toward camera wall stats (upper half of frame)
    ref = lc[:500]
    for c in range(3):
        m, s = lb[..., c].mean(), lb[..., c].std()
        mr, sr = ref[..., c].mean(), ref[..., c].std()
        k = .4 if c == 0 else .25
        lb[..., c] = (lb[..., c] - m) * (1 + k * (sr / s - 1)) + m + k * (mr - m) * (.5 if c == 0 else 1)
    return cv2.cvtColor(np.clip(lb, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)

def desk_mask(h, w):
    y = np.arange(h, dtype=np.float32)[:, None]
    return np.clip((y - DESK_Y) / 6 + .5, 0, 1) * np.ones((1, w), np.float32)

def composite(I, a, P, B, rng, chair=None, grain=3.0, wrap=.35):
    """I cam frame uint8, a alpha [0,1] HxW, P clean plate (float), B prepared bg (float).
    chair: optional (rgb float, alpha) layer placed between bg and subject."""
    I = I.astype(np.float32)
    h, w = a.shape
    D = desk_mask(h, w)
    # 1) unmix edge colours: remove the old (bright) background contribution
    ae = np.clip(a, 1e-3, 1)[..., None]
    F = (I - (1 - ae) * P) / ae
    # interior colour estimate to stabilise thin semi-transparent strands
    core = (a > .97).astype(np.float32)
    k = (0, 0)
    num = cv2.GaussianBlur(I * core[..., None], k, 9)
    den = cv2.GaussianBlur(core, k, 9)[..., None]
    C = np.where(den > 1e-3, num / np.maximum(den, 1e-3), I)
    wedge = np.clip((.85 - a) / .6, 0, 1)[..., None]
    F = np.clip(F, 0, 255)
    F = F * (1 - wedge) + np.minimum(F, C * 1.08 + 6) * wedge  # never brighter than nearby hair
    F = np.where(a[..., None] > .995, I, F)
    # 2) slight alpha choke (kills the halo ring) — but keep desk region untouched
    a2 = np.clip((a - .05) / .9, 0, 1) ** 1.15
    a2 = np.maximum(a2, D)
    F = np.where(D[..., None] > .5, I, F)
    # 3) background stack: bg (+ optional chair)
    BB = B.copy()
    if chair is not None:
        crgb, ca = chair
        BB = BB * (1 - ca[..., None]) + crgb * ca[..., None]
    # 4) light wrap: bg light bleeding onto the subject's edges
    edge = np.clip(cv2.GaussianBlur(1 - a2, (0, 0), 6) * a2, 0, 1)
    BBb = cv2.GaussianBlur(BB, (0, 0), 10)
    F = F * (1 - wrap * edge[..., None]) + BBb * (wrap * edge[..., None])
    # 5) grain on bg so it matches camera noise
    n = rng.normal(0, grain, (h, w, 1)).astype(np.float32)
    BBn = BB + n
    out = F * a2[..., None] + BBn * (1 - a2[..., None])
    return np.clip(out, 0, 255).astype(np.uint8)

def prep_chair(path, size=(1920, 1080), cx=905, top=185, back_w=560, blur=1.2, dim=.7):
    """Backrest-only chair layer (armrests removed: in a real seated shot they sit hidden
    below desk level). Returns (rgb, alpha) on a frame-size canvas."""
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED).astype(np.float32)
    al = im[..., 3] / 255.
    h, w = al.shape
    cols = np.where((al[:h // 4] > .5).any(0))[0]
    c0, c1 = cols[0], cols[-1]
    rows = np.where((al > .5).any(1))[0]
    r0 = rows[0]
    # keep only the backrest columns (feathered), down to the seat front
    colmask = np.zeros(w, np.float32); colmask[c0 + 6:c1 - 6] = 1
    colmask = cv2.GaussianBlur(colmask[None], (0, 0), 4)[0]
    al = al * colmask[None]
    s = back_w / (c1 - c0)
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    al = cv2.resize(al, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    bx = int((c0 + c1) / 2 * s); by = int(r0 * s)
    W, H = size
    rgb = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32)
    x0, y0 = cx - bx, top - by
    xs, ys = max(0, x0), max(0, y0)
    xe, ye = min(W, x0 + im.shape[1]), min(H, y0 + im.shape[0])
    rgb[ys:ye, xs:xe] = im[ys - y0:ye - y0, xs - x0:xe - x0, :3]
    a[ys:ye, xs:xe] = al[ys - y0:ye - y0, xs - x0:xe - x0]
    # warm, lower-contrast grade to sit in the room light
    rgb = (rgb - 40) * .85 + 40
    rgb = rgb * np.array([.92, .97, 1.05], np.float32) * dim
    rgb = cv2.GaussianBlur(rgb, (0, 0), blur); a = cv2.GaussianBlur(a, (0, 0), blur)
    return rgb, a

def chair_shading(chair, subj_a, B):
    """Contact shadows: subject darkens the backrest, chair darkens the wall."""
    crgb, ca = chair
    M = np.float32([[1, 0, 10], [0, 1, 18]])
    sa = cv2.warpAffine(subj_a, M, (subj_a.shape[1], subj_a.shape[0]))
    occ = cv2.GaussianBlur(sa, (0, 0), 28)
    crgb = crgb * (1 - .55 * occ[..., None])
    # top of backrest catches a little light (rim) — subtle gradient top->bottom
    ys = np.linspace(1.08, .85, crgb.shape[0], dtype=np.float32)[:, None, None]
    crgb = crgb * ys
    cs = cv2.warpAffine(ca, np.float32([[1, 0, 22], [0, 1, 26]]), (ca.shape[1], ca.shape[0]))
    wall = cv2.GaussianBlur(cs, (0, 0), 35)
    B = B * (1 - .45 * wall[..., None])
    return (crgb, ca), B

def remove_old_chair(img, a, person, mic_box=(850, 1050), desk_y=DESK_Y):
    """Drop dark, neutral pixels the matte kept but the person-segmenter rejects (old chair)."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    dark = (hsv[..., 2] < 70) & (hsv[..., 1] < 90)
    cand = dark & (a > .3) & (person < .6)
    cand[desk_y:] = False
    cand[:, mic_box[0]:mic_box[1]] = False
    c = cv2.dilate(cand.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
    c = cv2.GaussianBlur(c, (0, 0), 3)
    return a * (1 - c)
