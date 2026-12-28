import cv2, numpy as np
bg = cv2.imread('bg4k_v1_books.png'); H, W = bg.shape[:2]
OX, OY = 2600, 150
L = bg.astype(np.float32).mean(-1)
M = np.zeros((H, W), np.uint8)
def thin(x0, y0, x1, y1, thr=9, k=31):
    X0, Y0, X1, Y1 = x0 + OX, y0 + OY, x1 + OX, y1 + OY
    loc = cv2.medianBlur(bg[Y0:Y1, X0:X1], k).astype(np.float32).mean(-1)
    m = (np.abs(L[Y0:Y1, X0:X1] - loc) > thr).astype(np.uint8)
    M[Y0:Y1, X0:X1] |= cv2.dilate(m, np.ones((7, 7), np.uint8))
def box(x0, y0, x1, y1):
    M[y0 + OY:y1 + OY, x0 + OX:x1 + OX] = 1
# text labels
box(278, 474, 352, 496); box(455, 742, 520, 766); box(972, 540, 1030, 562); box(1178, 816, 1240, 842); box(812, 330, 850, 346)
# arcs / dots to China and India, Brazil arc
thin(900, 380, 1240, 510); thin(895, 545, 1000, 600)
thin(480, 470, 655, 740); thin(735, 383, 910, 425)
for (cx, cy) in [(1118, 467), (972, 580), (495, 725)]:
    cv2.circle(M, (cx + OX, cy + OY), 26, 1, -1)
res = cv2.inpaint(bg, M, 7, cv2.INPAINT_TELEA).astype(np.float32)
# clean arc: Western Europe hub -> Colombia (+ dot)
P0, P2 = np.array([690. + OX, 410. + OY]), np.array([400. + OX, 680. + OY]); P1 = (P0 + P2) / 2 + np.array([-10., -120.])
t = np.linspace(0, 1, 500)[:, None]; pts = ((1 - t) ** 2 * P0 + 2 * (1 - t) * t * P1 + t ** 2 * P2).astype(np.int32)
ln = np.zeros((H, W), np.float32); cv2.polylines(ln, [pts], False, 1, 2, cv2.LINE_AA)
dot = np.zeros((H, W), np.float32); cv2.circle(dot, tuple(P2.astype(int)), 6, 1, -1, cv2.LINE_AA)
glow = ln * .85 + cv2.GaussianBlur(ln, (0, 0), 4) * .6 + cv2.GaussianBlur(dot, (0, 0), 3) * 1.0 + cv2.GaussianBlur(dot, (0, 0), 16) * 1.6
res = np.clip(res + glow[..., None] * np.array([255, 250, 245]) * .85, 0, 255).astype(np.uint8)
cv2.imwrite('bg4k_v1_final.png', res)
cv2.imwrite('z_map1.jpg', cv2.resize(res[150:1350, 2600:3840], (930, 900)))
