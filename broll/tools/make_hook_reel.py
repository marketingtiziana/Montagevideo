"""Reel B-roll de 10 s avec un hook texte, façon reels Instagram "editorial".

Exemple :
  python3 make_hook_reel.py SRC.mp4 --start 4 --dur 9 \
      --hook "Une femme qui garde son calme…" --cta "(la suite en description)" \
      --style serif_yellow --pos bottom --music musique.mp3 --out reel.mp4

Styles : serif_yellow, serif_white, italic_white, sans_white, sans_pink, box
Positions : top, middle, bottom.  "|" dans le hook force un retour à la ligne.
"""
import argparse, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SERIF = f"{HERE}/fonts/InstrumentSerif-Regular.ttf"
SERIF_I = f"{HERE}/fonts/InstrumentSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SANS_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
SANS_I = "/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf"

# font, taille, interligne, couleur, compression horizontale, ombre, police CTA
STYLES = {
    "minimal":      dict(font=SANS_B, size=54, lh=70, color=(255, 255, 255), squeeze=1.0, shadow=0.55, cta_font=SANS_I),
    "serif_yellow": dict(font=SERIF, size=128, lh=112, color=(246, 238, 186), squeeze=0.86, shadow=0.75, cta_font=SERIF_I),
    "serif_white":  dict(font=SERIF, size=118, lh=106, color=(255, 255, 255), squeeze=0.88, shadow=0.7, cta_font=SERIF_I),
    "italic_white": dict(font=SERIF_I, size=92, lh=96, color=(255, 255, 255), squeeze=1.0, shadow=0.6, cta_font=SERIF_I),
    "sans_white":   dict(font=SANS_SB, size=62, lh=78, color=(255, 255, 255), squeeze=1.0, shadow=0.8, cta_font=SANS_I),
    "sans_pink":    dict(font=SANS_B, size=64, lh=78, color=(250, 205, 235), squeeze=1.0, shadow=0.8, cta_font=SANS_I),
    "box":          dict(font=SANS_B, size=58, lh=84, color=(20, 20, 20), squeeze=1.0, shadow=0.0, cta_font=SANS_I),
}
W, H = 1080, 1920
FONT_URL = "https://cdn.jsdelivr.net/gh/google/fonts@main/ofl/instrumentserif/{}"


def ensure_fonts():
    """Les polices ne sont pas versionnées (.gitignore) : on les télécharge au besoin."""
    import urllib.request
    os.makedirs(f"{HERE}/fonts", exist_ok=True)
    for path in (SERIF, SERIF_I):
        if not os.path.exists(path):
            urllib.request.urlretrieve(FONT_URL.format(os.path.basename(path)), path)


def wrap(hook, font, maxw, squeeze, d):
    lines = []
    for part in hook.split("|"):
        cur = ""
        for w in part.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) * squeeze > maxw and cur:
                lines.append(cur); cur = w
            else:
                cur = t
        lines.append(cur)
    return lines


def render_overlay(hook, cta, style, pos):
    s = STYLES[style]
    F = ImageFont.truetype(s["font"], s["size"])
    FC = ImageFont.truetype(s["cta_font"], int(s["size"] * (0.46 if style.startswith("serif") else 0.62)))
    d = ImageDraw.Draw(Image.new("RGBA", (W, H)))
    lines = wrap(hook, F, 900 if style != "box" else 860, s["squeeze"], d)
    block = len(lines) * s["lh"] + (s["lh"] if cta else 0)
    y0 = {"top": 240, "bottom": H - block - 360}.get(pos, (H - block) // 2 - 60)
    txt = Image.new("RGBA", (W, H))
    y = y0
    for l in lines:
        w = int(d.textlength(l, font=F)) + 24
        L = Image.new("RGBA", (w, int(s["size"] * 1.3)))
        ImageDraw.Draw(L).text((12, 0), l, font=F, fill=s["color"] + (255,))
        if s["squeeze"] != 1.0:
            L = L.resize((int(w * s["squeeze"]), L.height), Image.LANCZOS)
        x = (W - L.width) // 2
        if style == "box":
            pad = 22
            ImageDraw.Draw(txt).rounded_rectangle(
                [x - pad + 12, y - 8, x + L.width + pad - 12, y + s["lh"] - 12], radius=18, fill=(255, 255, 255, 245))
        txt.alpha_composite(L, (x, y + (6 if style == "box" else 0)))
        y += s["lh"]
    if cta:
        y += 18
        w = d.textlength(cta, font=FC)
        ImageDraw.Draw(txt).text(((W - w) / 2, y), cta, font=FC, fill=(255, 255, 255, 230))
    out = txt
    if s["shadow"]:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sh.putalpha(txt.split()[3].point(lambda a: a * s["shadow"]))
        out = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)), txt)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("--start", type=float, default=0)
    ap.add_argument("--dur", type=float, default=9); ap.add_argument("--hook", required=True)
    ap.add_argument("--cta", default="")
    ap.add_argument("--style", default="minimal", choices=STYLES)
    ap.add_argument("--pos", default="middle", choices=["top", "middle", "bottom"])
    ap.add_argument("--music"); ap.add_argument("--music-start", type=float, default=0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ensure_fonts()
    png = tempfile.mktemp(suffix=".png")
    render_overlay(a.hook, a.cta, a.style, a.pos).save(png)
    d = a.dur
    fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,"
          "eq=brightness=-0.04:saturation=0.9:contrast=1.04[b];"
          "[1:v]format=rgba,fade=t=in:st=0.15:d=0.35:alpha=1[o];"
          f"[b][o]overlay=0:0,fade=t=out:st={d-0.3}:d=0.3,format=yuv420p[v]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", str(a.start), "-t", str(d), "-i", a.src,
           "-loop", "1", "-t", str(d), "-i", png]
    maps = ["-map", "[v]"]
    if a.music:
        cmd += ["-ss", str(a.music_start), "-i", a.music]
        fc += f";[2:a]atrim=0:{d},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st={d-0.8}:d=0.8,volume=0.9[a]"
        maps += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    else:
        maps += ["-an"]
    subprocess.run(cmd + ["-filter_complex", fc] + maps +
                   ["-t", str(d), "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-movflags", "+faststart", a.out],
                   check=True)
    print(a.out)


if __name__ == "__main__":
    main()
