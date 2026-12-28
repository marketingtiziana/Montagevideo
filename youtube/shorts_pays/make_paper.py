"""Texture « feuille blanche légèrement froissée » 1080x1920 : plis = facettes (somme de |plans|), éclairage rasant haut-gauche, grain fin."""
import numpy as np, cv2, sys
W, H = 1080, 1920; rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
h = np.zeros((H, W), np.float32)
for sig, amp in ((140, 26.0), (70, 12.0), (32, 5.0), (14, 1.6)):
    n = cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), sig)
    n /= n.std() + 1e-6
    h += amp * (1 - np.abs(n))            # bruit « ridged » : crêtes fines = plis
h = cv2.GaussianBlur(h, (0, 0), 1.2)
gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3)
nz = 1.0 / np.sqrt(gx ** 2 + gy ** 2 + 1); L = np.array([-.55, -.65, .52]); L /= np.linalg.norm(L)
shade = (-gx * L[0] - gy * L[1] + L[2]) * nz
shade = shade - np.median(shade); shade /= shade.std() * 1.6
v = 0.975 + 0.022 * np.tanh(shade)
v += cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), .7) * .006
vig = 1 - .05 * (((x - W / 2) / W) ** 2 + ((y - H / 2) / H) ** 2) * 2
v = v * vig
img = np.stack([v * 0.985, v * 0.99, v * 1.0], -1)        # blanc très légèrement froid (BGR)
cv2.imwrite(sys.argv[1], np.clip(img * 255, 0, 255).astype(np.uint8))
