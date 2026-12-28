"""Old background (window + blinds) behind her, per pixel: 85th percentile over the clip (blinds are brighter
than her), and where she is always present, inpainted from the visible blinds."""
import cv2, numpy as np
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/yt/'
cap = cv2.VideoCapture(S + 'raw15.mov'); F = []; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    if i % 4 == 0: F.append(f[:660])
    i += 1
P = np.percentile(np.stack(F), 85, axis=0).astype(np.uint8)
med = cv2.imread(S + 'med.png')
out = med.copy(); out[:660] = P
lum = cv2.cvtColor(P, cv2.COLOR_BGR2GRAY)
hole = np.zeros(med.shape[:2], np.uint8)
hole[:627][lum[:627] < 140] = 255                    # never-bright pixels above the sill: her / chair / frames
hole[:, :640] = 0; hole[:, 1360:] = 0                # only in the middle (frames at the sides are real)
hole = cv2.dilate(hole, np.ones((9, 9), np.uint8))
out = cv2.inpaint(out, hole, 12, cv2.INPAINT_TELEA)
cv2.imwrite(S + 'bold.png', out); print('frames', len(F))
