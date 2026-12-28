import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
exec(open('fixbooks.py').read().split("# row 2: wrong titles")[0].replace("cv2.imread('bg4k.png')", "cv2.imread('bg4k_v1.png')"))
# row 1  (x0, x1, top of the spine)
clean(335, 402, 100, 412, 205, 405, thr=18)
clean(406, 469, 112, 412, 135, 405, thr=18)
clean(471, 535, 118, 412, 125, 405, thr=18)
for (x0, x1, t) in [(537, 587, 125), (590, 647, 141), (650, 702, 147), (705, 755, 160), (757, 790, 168), (790, 822, 190), (822, 852, 192)]:
    clean(x0, x1, t, 412, t, 405, thr=14, shade=False)
# row 2
for (x0, x1, t) in [(340, 388, 590), (390, 419, 595), (421, 451, 595), (585, 641, 618), (644, 701, 622), (702, 773, 635), (775, 826, 665)]:
    clean(x0, x1, t, 890, t, 885, thr=14, shade=False)
clean(454, 581, 600, 890, 600, 885, thr=18)
# row 3
for (x0, x1, t) in [(344, 407, 1025), (409, 488, 1025), (577, 647, 1037), (647, 722, 1060)]:
    clean(x0, x1, t, 1331, t, 1325, thr=14, shade=False)
clean(490, 577, 1040, 1331, 1135, 1325, thr=18)
clean(722, 818, 1047, 1331, 1150, 1325, thr=18)
sp = bg[150:200, 345:400]; l = sp.mean(-1); col = sp[l > np.percentile(l, 96)].mean(0); print('title colour', col)
im = Image.fromarray(cv2.cvtColor(np.clip(bg, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)); dr = ImageDraw.Draw(im)
c = tuple(int(v) for v in col[::-1])
def lines(cx, ytop, txts, size):
    f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', size); y = ytop
    for t in txts:
        w = dr.textlength(t, font=f); dr.text((cx - w / 2, y), t, font=f, fill=c); y += size * 1.12
lines(437, 150, ['Livre', 'des', 'procédures', 'fiscales'], 14)
lines(517, 640, ['Modèle de', 'convention', 'fiscale', 'OCDE'], 21)
out = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
for (y0, y1, x0, x1) in [(140, 230, 400, 475), (630, 740, 450, 590)]:
    out[y0:y1, x0:x1] = cv2.GaussianBlur(out[y0:y1, x0:x1], (0, 0), .7)
cv2.imwrite('bg4k_v1_books.png', out)
cv2.imwrite('chk_v1.jpg', cv2.resize(out[80:1340, 320:880], (448, 1008)))
