import os
from PIL import Image
S='/tmp/claude-0/s/098873126789/scratchpad'
FONTS=S+'/fonts/fonts.css'
BG={
 'peach':'linear-gradient(180deg,#e1a88b 0%,#e9c8b3 48%,#f2ede3 100%)',
 'peachup':'linear-gradient(0deg,#e1a88b 0%,#e9c8b3 45%,#f2ede3 100%)',
 'cream':'radial-gradient(ellipse 80% 60% at 50% 85%,#e9c8b3 0%,#f2ede3 60%,#f2eadf 100%)',
 'creamtop':'radial-gradient(ellipse 90% 55% at 50% 10%,#ecc9b4 0%,#f2ede3 62%,#f2eadf 100%)',
 'nude':'linear-gradient(165deg,#f2ede3 0%,#e9c8b3 60%,#e1a88b 100%)',
 'vig':'radial-gradient(ellipse 62% 52% at 50% 48%,#f2ede3 0%,#efdfd2 45%,#e9c8b3 70%,#e1a88b 100%)',
 'vigc':'radial-gradient(ellipse 75% 60% at 50% 60%,#e9c8b3 0%,#efdccd 40%,#f2ede3 75%,#f2eadf 100%)',
 'glow':'radial-gradient(ellipse 70% 55% at 55% 55%,#e1a88b 0%,#e9c8b3 40%,#f2ede3 85%)',
}
CSS=f'''<link rel="stylesheet" href="file://{FONTS}"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#1a1a1a;-webkit-font-smoothing:antialiased}}
.L{{position:absolute}}
.t{{font-family:Archivo;font-stretch:82%;font-weight:900;text-transform:uppercase;line-height:.9;letter-spacing:-.03em;color:#1a1a1a}}
.c{{left:0;right:0;text-align:center}}
.grade{{filter:saturate(.9) sepia(.07) brightness(1.03) drop-shadow(0 24px 40px rgba(150,95,65,.10))}}
.dev{{filter:drop-shadow(0 34px 44px rgba(130,80,55,.20)) drop-shadow(0 8px 14px rgba(130,80,55,.10))}}
.pe{{color:#e1a88b}}.an{{color:#393e48}}
.sc{{font-family:Inter;font-weight:600;font-size:16px;letter-spacing:.26em;text-transform:uppercase;color:#393e48}}
.body{{font-family:Inter;font-weight:400;font-size:27px;line-height:1.42;color:#393e48}}
.br{{font-family:'Caveat Brush';font-size:44px;line-height:1.02;color:#1a1a1a;text-transform:lowercase}}
.q{{font-family:Inter;font-weight:300;font-size:40px;line-height:1.3;color:#1a1a1a;letter-spacing:-.01em}}
.rule{{height:1.5px;background:#393e48;opacity:.35}}
.foot{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-family:Inter;font-weight:600;font-size:13px;letter-spacing:.28em;text-transform:uppercase;color:#393e48;z-index:50}}
.foot .n{{letter-spacing:.18em;font-weight:500}}
.foot span{{text-shadow:0 0 8px rgba(242,237,227,.95),0 0 3px rgba(242,237,227,.9)}}
.foot.light{{color:#fff}}.foot.light span{{text-shadow:0 1px 6px rgba(0,0,0,.35)}}
.shadow{{filter:drop-shadow(0 30px 40px rgba(110,70,50,.22)) drop-shadow(0 6px 12px rgba(110,70,50,.12))}}
</style>'''
def prep(name,src_dir='clean',maxh=2600):
    out=f'{S}/prep/{name}.png'
    if not os.path.exists(out):
        os.makedirs(f'{S}/prep',exist_ok=True)
        im=Image.open(f'{S}/{src_dir}/{name}.png'); bb=im.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox(); im=im.crop(bb)
        if im.height>maxh: im=im.resize((int(im.width*maxh/im.height),maxh),Image.LANCZOS)
        im.save(out)
    im=Image.open(out); return out,im.size
def womanc(name,cx,top,height,**k):
    p,(w,h)=prep(name); return woman(name,cx-height*w/h/2,top,height,**k)
def woman(name,left,top,height,z=10,fade=None,extra='',cls='grade'):
    p,(w,h)=prep(name); width=height*w/h
    m=f'-webkit-mask-image:linear-gradient(180deg,#000 {fade}%,transparent 100%);' if fade else ''
    return f'<img class="L {cls}" src="file://{p}" style="left:{left:.1f}px;top:{top}px;height:{height}px;width:{width:.1f}px;z-index:{z};{m}{extra}">'
def img(path,left,top,width=None,height=None,z=5,cls='',style=''):
    sz=(f'width:{width}px;' if width else '')+(f'height:{height}px;' if height else '')
    return f'<img class="L {cls}" src="file://{path}" style="left:{left}px;top:{top}px;{sz}z-index:{z};{style}">'
def panel(path,left,top,w,h,ox=50,oy=50,z=4,radius=0,style=''):
    return f'<div class="L" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;z-index:{z};background:url(file://{path}) {ox}% {oy}%/cover no-repeat;border-radius:{radius}px;{style}"></div>'
ARROWS={
 'curve':'M12 18 C 70 6, 118 40, 128 104',
 'swoop':'M10 90 C 40 20, 100 10, 140 40',
 'down':'M30 10 C 10 50, 30 90, 70 118',
 'hook':'M140 20 C 60 10, 20 60, 40 120',
 'left':'M140 80 C 110 30, 60 20, 14 48',
}
def arrow(kind,left,top,w=150,rot=0,flip=False,color='#1a1a1a',z=40,sw=4.2):
    d=ARROWS[kind]
    import re
    nums=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
    ex,ey=nums[-2],nums[-1]; px,py=nums[-4],nums[-3]
    import math
    a=math.atan2(ey-py,ex-px); L=16
    h1=(ex-L*math.cos(a-0.5),ey-L*math.sin(a-0.5)); h2=(ex-L*math.cos(a+0.5),ey-L*math.sin(a+0.5))
    tr=f'rotate({rot}deg)'+(' scaleX(-1)' if flip else '')
    return f'''<svg class="L" viewBox="0 0 150 130" style="left:{left}px;top:{top}px;width:{w}px;z-index:{z};transform:{tr};overflow:visible" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/><path d="M{h1[0]:.1f} {h1[1]:.1f} L{ex} {ey} L{h2[0]:.1f} {h2[1]:.1f}"/></svg>'''
def foot(n,total=8,light=False):
    return f'<div class="foot{" light" if light else ""}"><span>Madame Caci</span><span class="n">{n:02d}/{total:02d}</span></div>'
def page(bg,layers,n=None,light=False):
    b=BG.get(bg,bg)
    return f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">{CSS}</head><body style="background:{b}">{layers}{foot(n,light=light) if n else ""}</body></html>'
