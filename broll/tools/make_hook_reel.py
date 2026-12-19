"""Reel B-roll avec hook texte, format "Instagram editorial".
Usage: python3 make_hook_reel.py SRC.mp4 START DUREE "HOOK" "CTA" OUT.mp4 [top|middle|bottom]
Le hook est découpé automatiquement ; "|" force un retour à la ligne.
"""
import sys, subprocess, tempfile, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, start, dur, hook, cta, out = sys.argv[1:7]
pos = sys.argv[7] if len(sys.argv) > 7 else "middle"
here = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
F = ImageFont.truetype(f"{here}/fonts/InstrumentSerif-Regular.ttf", 128)
FI = ImageFont.truetype(f"{here}/fonts/InstrumentSerif-Italic.ttf", 58)
YELLOW, CREAM = (246, 238, 186, 255), (242, 237, 227, 235)
tmp = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(tmp)
lines = []
for part in hook.split("|"):
    cur = ""
    for w in part.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=F) > 1110 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
lh = 112
block = len(lines) * lh + (90 if cta else 0)
y0 = 230 if pos == "top" else (H - block - 330 if pos == "bottom" else (H - block) // 2 - 60)
txt = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(txt)
y = y0
SQ = 0.86
for l in lines:
    w = int(td.textlength(l, font=F)) + 20
    L = Image.new("RGBA", (w, 160)); ImageDraw.Draw(L).text((10, 0), l, font=F, fill=YELLOW)
    L = L.resize((int(w * SQ), 160), Image.LANCZOS)
    txt.alpha_composite(L, (int((W - L.width) / 2), y)); y += lh
if cta:
    y += 30; w = td.textlength(cta, font=FI); td.text(((W - w) / 2, y), cta, font=FI, fill=CREAM)
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shadow.putalpha(txt.split()[3].point(lambda a: a * 0.75))
shadow = shadow.filter(ImageFilter.GaussianBlur(14))
over = Image.alpha_composite(shadow, txt)
png = tempfile.mktemp(suffix=".png"); over.save(png)
dur = float(dur)
vf = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,"
      "eq=brightness=-0.04:saturation=0.9:contrast=1.04[b];"
      f"[1:v]format=rgba,fade=t=in:st=0.15:d=0.35:alpha=1[o];[b][o]overlay=0:0,"
      f"fade=t=out:st={dur-0.3}:d=0.3,format=yuv420p[v]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", src,
                "-loop", "1", "-t", str(dur), "-i", png, "-filter_complex", vf, "-map", "[v]", "-an",
                "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-movflags", "+faststart", out], check=True)
print(out)
