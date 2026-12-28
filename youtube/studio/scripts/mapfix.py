import cv2, numpy as np, sys
inp, out = sys.argv[1], sys.argv[2]
bg = cv2.imread(inp); H, W = bg.shape[:2]
L = bg.astype(np.float32).mean(-1)
y0, y1, x0, x1 = 500, 830, 3368, 3840            # everything east of the Europe hub: arcs/dots to the Levant, India, China
loc = cv2.medianBlur(bg[y0:y1, x0:x1], 31).astype(np.float32).mean(-1)
m = ((L[y0:y1, x0:x1] - loc) > 9).astype(np.uint8)
M = np.zeros((H, W), np.uint8); M[y0:y1, x0:x1] = cv2.dilate(m, np.ones((7, 7), np.uint8))
for (cx, cy) in [(3490, 694), (3650, 740), (3815, 650), (3835, 650)]:
    cv2.circle(M, (cx, cy), 26, 1, -1)
# warm tint on map points (UK) -> neutral
b, g, r = [bg[..., i].astype(np.float32) for i in range(3)]
warm = ((r - b) > 12); warm[:, :3200] = False; warm[:450] = False; warm[900:] = False
res = cv2.inpaint(bg, M, 7, cv2.INPAINT_TELEA).astype(np.float32)
gray = res.mean(-1, keepdims=True); res[warm] = (gray[warm] * np.array([1.02, 1.0, .98]))
# clean arc: Western Europe hub -> UAE, same look as the generated arcs (thin white line + soft glow)
P0, P2 = np.array([3345., 600.]), np.array([3592., 778.]); P1 = (P0 + P2) / 2 + np.array([40., -95.])
t = np.linspace(0, 1, 400)[:, None]; pts = ((1 - t) ** 2 * P0 + 2 * (1 - t) * t * P1 + t ** 2 * P2).astype(np.int32)
ln = np.zeros((H, W), np.float32); cv2.polylines(ln, [pts], False, 1, 2, cv2.LINE_AA)
dot = np.zeros((H, W), np.float32); cv2.circle(dot, tuple(P2.astype(int)), 6, 1, -1, cv2.LINE_AA); cv2.circle(dot, (3330, 568), 5, 1, -1, cv2.LINE_AA)   # UAE + UK (London)
glow = ln * .85 + cv2.GaussianBlur(ln, (0, 0), 4) * .6 + cv2.GaussianBlur(dot, (0, 0), 3) * 1.2 + cv2.GaussianBlur(dot, (0, 0), 16) * 2.2
res = np.clip(res + glow[..., None] * np.array([255, 250, 245]) * .85, 0, 255).astype(np.uint8)
cv2.imwrite(out, res)
cv2.imwrite('z_mapfix.jpg', res[400:900, 3100:3840])
