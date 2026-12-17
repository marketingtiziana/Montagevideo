"""Integration composite: put the camera subject over a generated office background
without keying tells (no bright fringe, matched colour, depth of field, grain, light wrap)."""
import cv2, numpy as np

DESK_Y = 893  # real desk kept below this line (mezz coords)

def prep_bg(bg, cam_ref, size=(1920, 1080), blur=5.0):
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
    B = B * (1 - .10 * wall[..., None])  # wall is ~2 m behind: barely any shadow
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

# ---------------------------------------------------------------- object removal
MIC_SHAPES = dict(
    rects=[(886, 498, 1014, 778), (866, 606, 1034, 654), (998, 664, 1072, 704), (918, 770, 990, 900)],
)
REMOTE_BOX = (526, 966, 646, 1056)

def mic_mask(h=1080, w=1920):
    m = np.zeros((h, w), np.uint8)
    for x0, y0, x1, y1 in MIC_SHAPES['rects']:
        m[y0:y1, x0:x1] = 255
    cv2.ellipse(m, (898 + 52, 496 + 14), (62, 30), 0, 0, 360, 255, -1)  # rounded mic top
    return m

def desk_objects_mask(img):
    """Dark objects on the desk (mic base, cable, remote) — static, from one frame."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    dark = (hsv[..., 2] < 95).astype(np.uint8) * 255
    m = np.zeros(dark.shape, np.uint8)
    m[890:, 800:1060] = dark[890:, 800:1060]
    x0, y0, x1, y1 = REMOTE_BOX
    m[y0:y1, x0:x1] = 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    return cv2.dilate(m, np.ones((11, 11), np.uint8))

def desk_clean(img, dm):
    """Rebuild the desk under removed objects by copying wood from the same rows sideways."""
    out = img.astype(np.float32).copy()
    for (x0, x1, dx) in [(780, 1080, 300), (500, 680, 190)]:
        sub = dm[:, x0:x1] > 0
        ys, xs = np.nonzero(sub)
        if not len(ys):
            continue
        src = img[:, x0 + dx:x1 + dx].astype(np.float32)
        # match brightness of the source strip to the hole surroundings, row by row
        ring = cv2.dilate(dm[:, x0:x1], np.ones((25, 25), np.uint8)) > 0
        ring &= ~sub
        tgt = img[:, x0:x1].astype(np.float32)
        gain = np.ones((img.shape[0], 1, 3), np.float32)
        for y in np.unique(ys):
            r = ring[y]
            if r.any():
                gain[y, 0] = (tgt[y][r].mean(0) + 1) / (src[y][r].mean(0) + 1)
        gain = cv2.GaussianBlur(gain, (1, 0), 0, sigmaY=6) if False else cv2.blur(gain, (1, 15))
        fill = src * gain
        f = cv2.GaussianBlur(sub.astype(np.float32), (0, 0), 3)[..., None]
        out[:, x0:x1] = out[:, x0:x1] * (1 - f) + fill * f
    return np.clip(out, 0, 255).astype(np.uint8)

def remove_mic(frame, mm, desk_plate, dm):
    """Per-frame: inpaint the mic body over her top, paste the static cleaned desk."""
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    skin = ((hsv[..., 0] < 25) & (hsv[..., 1] > 45) & (hsv[..., 2] > 110)).astype(np.uint8)
    m = mm.copy()
    m[skin > 0] = 0                      # a hand passing in front stays
    m[DESK_Y:] = 0
    small = frame[440:920, 820:1100]
    fill = cv2.inpaint(small, m[440:920, 820:1100], 9, cv2.INPAINT_TELEA)
    out = frame.copy()
    f = cv2.GaussianBlur(m[440:920, 820:1100].astype(np.float32) / 255, (0, 0), 2)[..., None]
    out[440:920, 820:1100] = (small * (1 - f) + fill * f).astype(np.uint8)
    d = cv2.GaussianBlur((dm > 0).astype(np.float32), (0, 0), 2)[..., None]
    d[:DESK_Y - 4] = 0
    out = (out * (1 - d) + desk_plate * d).astype(np.uint8)
    return out

# ---------------------------------------------------------------- foreground props
def load_prop(path, height, bottom_y, cx, size=(1920, 1080), grade=(.95, .98, 1.02), dim=.92):
    """Scale an RGBA cut-out so its visible height = height, bottom at bottom_y, centred on cx."""
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED).astype(np.float32)
    al = im[..., 3] / 255.
    rows = np.where((al > .5).any(1))[0]; cols = np.where((al > .5).any(0))[0]
    im = im[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]
    s = height / im.shape[0]
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    W, H = size
    rgb = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32)
    x0 = int(cx - im.shape[1] / 2); y0 = int(bottom_y - im.shape[0])
    xs, ys = max(0, x0), max(0, y0); xe, ye = min(W, x0 + im.shape[1]), min(H, y0 + im.shape[0])
    rgb[ys:ye, xs:xe] = im[ys - y0:ye - y0, xs - x0:xe - x0, :3] * np.array(grade, np.float32) * dim
    a[ys:ye, xs:xe] = im[ys - y0:ye - y0, xs - x0:xe - x0, 3] / 255.
    return rgb, a

def framed_photo(frame_path, photo_path):
    """Fill the green placeholder of a generated frame with a real photo (perspective-warped)."""
    fr = cv2.imread(frame_path, cv2.IMREAD_UNCHANGED)
    b, g, r = [fr[..., i].astype(int) for i in range(3)]
    green = ((g > 150) & (g > r + 60) & (g > b + 60) & (fr[..., 3] > 0)).astype(np.uint8)
    cnts, _ = cv2.findContours(green, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    hull = cv2.convexHull(max(cnts, key=cv2.contourArea))
    quad = cv2.approxPolyDP(hull, .02 * cv2.arcLength(hull, True), True).reshape(-1, 2).astype(np.float32)
    if len(quad) != 4:
        x, y, w, h = cv2.boundingRect(hull); quad = np.float32([[x, y], [x + w, y], [x + w, y + h], [x, y + h]])
    # order tl, tr, br, bl
    s = quad.sum(1); d = np.diff(quad, axis=1).ravel()
    q = np.float32([quad[s.argmin()], quad[d.argmin()], quad[s.argmax()], quad[d.argmax()]])
    ph = cv2.imread(photo_path)
    tw = np.linalg.norm(q[1] - q[0]); th = np.linalg.norm(q[3] - q[0])
    # crop the photo to the placeholder aspect, keep the face (upper part)
    ar = tw / th; H, W = ph.shape[:2]
    if W / H > ar:
        nw = int(H * ar); x0 = (W - nw) // 2; ph = ph[:, x0:x0 + nw]
    else:
        nh = int(W / ar); ph = ph[int((H - nh) * .2):int((H - nh) * .2) + nh]
    h2, w2 = ph.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w2, 0], [w2, h2], [0, h2]]), q)
    warped = cv2.warpPerspective(ph, M, (fr.shape[1], fr.shape[0]), flags=cv2.INTER_AREA)
    pm = cv2.warpPerspective(np.full((h2, w2), 255, np.uint8), M, (fr.shape[1], fr.shape[0]))
    pm = cv2.erode(pm, np.ones((3, 3), np.uint8))
    out = fr.copy()
    sel = pm > 0
    out[sel, :3] = warped[sel]
    out[sel, 3] = 255
    # glass sheen: faint diagonal highlight
    yy, xx = np.mgrid[0:fr.shape[0], 0:fr.shape[1]]
    sheen = np.clip(1 - np.abs((xx - yy * .6) - fr.shape[1] * .35) / 120, 0, 1) * .10
    o = out[..., :3].astype(np.float32); o[sel] = o[sel] * (1 - sheen[sel, None]) + 255 * sheen[sel, None]
    out[..., :3] = o.astype(np.uint8)
    return out

def drop_shadow(a, dx, dy, sigma, strength):
    s = cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (a.shape[1], a.shape[0]))
    s = cv2.GaussianBlur(s, (0, 0), sigma)
    return np.clip(s * strength, 0, 1)

def put_props(out, frame_img, props, old_mask=None, skin_keep=None, desk_y=DESK_Y):
    """Inpaint old-mic slivers the new mic doesn't cover, then lay props + desk shadows."""
    o = out.copy()
    if old_mask is not None:
        cover = np.zeros(o.shape[:2], np.float32)
        for rgb, a in props:
            cover = np.maximum(cover, a)
        sliver = ((old_mask > 0) & (cover < .6)).astype(np.uint8) * 255
        if skin_keep is not None:
            sliver[skin_keep > 0] = 0
        sliver = cv2.dilate(sliver, np.ones((5, 5), np.uint8))
        up = sliver.copy(); up[desk_y - 2:] = 0          # over her body: small Telea fill
        o = cv2.inpaint(o, up, 5, cv2.INPAINT_TELEA)
        dn = sliver.copy(); dn[:desk_y - 2] = 0          # on the desk: copy wood from the same rows
        if dn.any():
            o = desk_clean(o, cv2.dilate(dn, np.ones((7, 7), np.uint8)))
    o = o.astype(np.float32)
    for rgb, a in props:
        # contact shadow on the desk only (light comes from the window on the left)
        sh = drop_shadow(a, 18, 6, 9, .55)
        sh[:desk_y] = 0
        o = o * (1 - sh[..., None])
        aa = a.copy()
        if skin_keep is not None:
            aa = aa * (1 - (skin_keep > 0))
        o = o * (1 - aa[..., None]) + rgb * aa[..., None]
    return np.clip(o, 0, 255).astype(np.uint8)
