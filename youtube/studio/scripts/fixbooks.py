import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
bg = cv2.imread('bg4k.png').astype(np.float32)
def clean(x0, x1, y0, y1, ty0, ty1, thr=22, shade=True):
    """remove text in [ty0:ty1] of spine box using per-column median of the whole spine height"""
    box = bg[y0:y1, x0:x1]
    prof = np.median(box, axis=0)                       # (w,3) spine colour per column
    reg = bg[ty0:ty1, x0:x1]
    # vertical shading: per-row median ratio of luminance (keeps the lighting gradient)
    rowl = np.median(reg.mean(-1), axis=1, keepdims=True) / max(prof.mean(), 1)
    fill = prof[None] * (np.clip(rowl, .85, 1.15)[..., None] if shade else 1)
    d = np.abs(reg.mean(-1) - fill.mean(-1)) > thr
    m = cv2.dilate(d.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    bg[ty0:ty1, x0:x1] = reg * (1 - m) + fill * m
# row 2: wrong titles
clean(403, 463, 562, 858, 600, 830)      # "Modele fiscale" -> blank spine
clean(467, 551, 562, 858, 600, 830)      # "convention fiscale OCDE" -> redraw
clean(656, 799, 566, 858, 600, 760)      # "Companies Act Companies 2006" -> redraw
# row 3: gibberish vertical text
for (x0, x1) in [(400, 440), (440, 475), (475, 512), (512, 548), (548, 585), (585, 625), (625, 660), (660, 700), (700, 762)]:
    clean(x0, x1, 990, 1290, 1010, 1270, thr=20)
# row 1: sub-text, publisher marks and labels of the untitled spines
for (x0, x1, t0) in [(399, 481, 240), (484, 566, 268), (568, 662, 245)]:
    clean(x0, x1, 110, 432, t0, 425, thr=18)
for (x0, x1) in [(665, 731), (734, 799), (802, 880)]:
    clean(x0, x1, 120, 425, 140, 420, thr=12, shade=False)
# row 2: sub-text / publisher marks under the titles
clean(553, 652, 562, 858, 700, 850, thr=18)
clean(656, 799, 566, 858, 760, 852, thr=18)
for (x0, x1) in [(403, 463), (467, 551)]:
    clean(x0, x1, 562, 858, 780, 852, thr=18)
# title colour = bright pixels of the correct "Droit fiscal international" spine
sp = bg[600:700, 560:650]; l = sp.mean(-1); col = sp[l > np.percentile(l, 97)].mean(0)
print('title colour BGR', col)
im = Image.fromarray(cv2.cvtColor(np.clip(bg, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB))
dr = ImageDraw.Draw(im)
c = tuple(int(v) for v in col[::-1])
def lines(cx, ytop, txts, size):
    f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', size)
    y = ytop
    for t in txts:
        w = dr.textlength(t, font=f); dr.text((cx - w / 2, y), t, font=f, fill=c); y += size * 1.12
lines(509, 618, ['Modèle de', 'convention', 'fiscale', 'OCDE'], 17)
lines(727, 610, ['Companies', 'Act 2006'], 20)
out = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
# text was drawn sharp; match the generator's softness
reg = out[600:720, 460:800].astype(np.float32); out[600:720, 460:800] = cv2.GaussianBlur(reg, (0, 0), .7).astype(np.uint8)
cv2.imwrite('bg4k_books.png', out)
cv2.imwrite('chk_books.jpg', out[450:1320, 380:880])
