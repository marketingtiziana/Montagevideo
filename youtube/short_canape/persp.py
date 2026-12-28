"""Camera + wall geometry of the static selfie shot, measured on the clip median.
Painting wall: top edge of the old canvas (slope .767) and the ceiling molding (slope .91) meet at V1.
Verticals lean -0.027 px/px at x90 (pillar edge) and +0.022 at x585 (canvas edge) -> meet at VV, high above.
With principal point at the frame centre, V1.VV orthogonality gives f ~ 1100 px; the perpendicular
(left) wall's horizontals then vanish at V2 on the same horizon."""
import numpy as np
P = np.array([360., 640.])
V1 = np.array([1402., 754.])
VV = np.array([373., -10450.])
F = float(np.sqrt(-np.dot(V1 - P, VV - P)))
K = np.array([[F, 0, P[0]], [0, F, P[1]], [0, 0, 1.]])
Ki = np.linalg.inv(K)
def _dir(v):
    d = Ki @ np.array([v[0], v[1], 1.]); return d / np.linalg.norm(d)
D1 = _dir(V1)                       # painting wall, horizontal (towards the right / away)
DV = -_dir(VV)                      # vertical, pointing DOWN in the image
D2 = np.cross(DV, D1); D2 /= np.linalg.norm(D2)   # left wall horizontal, perpendicular to both
if (K @ D2)[2] < 0: D2 = -D2
V2 = (K @ D2)[:2] / (K @ D2)[2]
def proj(X): x = K @ X; return x[:2] / x[2]
def wall_rect(tl_img, hdir, w, h):
    """Rectangle on a wall: top-left at image point tl_img (depth 1), width w along hdir (to the right
    in the image), height h downward, both in units of that depth. Returns TL, TR, BR, BL image points."""
    X0 = Ki @ np.array([tl_img[0], tl_img[1], 1.]); X0 /= X0[2]
    if proj(X0 + hdir * .01)[0] < tl_img[0]: hdir = -hdir
    return np.float32([proj(X0), proj(X0 + hdir * w), proj(X0 + hdir * w + DV * h), proj(X0 + DV * h)])
if __name__ == '__main__':
    print('f', F, 'V2', V2)
