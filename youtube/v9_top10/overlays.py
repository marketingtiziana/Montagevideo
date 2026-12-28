"""Calques transparents 1920x1080 posés sur la caméra : accroche (feuille déchirée) et synthé Fynovates."""
import html as H, re
from sketch import FONTS, BRAND, INK, V, LAV

HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Lex;src:url('file://{FONTS}/b_45b4c66f2c.woff2') format('woff2');font-weight:100 900}}
@font-face{{font-family:Lex;src:url('file://{FONTS}/b_83ea954453.woff2') format('woff2');font-weight:100 900;unicode-range:U+0100-02BA,U+2020,U+20A0-20AB}}
html,body{{margin:0;width:1920px;height:1080px;background:transparent;overflow:hidden;font-family:Lex;-webkit-font-smoothing:antialiased}}
"""

def hook(lines, dur):
    l1, l2 = lines
    w1 = ''.join(f'<span class="w" style="animation-delay:{.30 + i * .07:.2f}s">{H.escape(w)}</span> ' for i, w in enumerate(l1.split()))
    t2 = .38 + len(l1.split()) * .07; out, k = [], 0
    for p_ in re.split(r'(\*.+?\*)', l2):
        em = p_.startswith('*') and p_.endswith('*'); p_ = p_.strip('*') if em else p_
        ws = ''.join(f'<span class="w" style="animation-delay:{t2 + (k + i) * .08:.2f}s">{H.escape(w)}</span>' + (' ' if i < len(p_.split()) - 1 else '')
                     for i, w in enumerate(p_.split()))
        k += len(p_.split())
        lead = ' ' if p_.startswith(' ') else ''; tail = ' ' if p_.endswith(' ') else ''
        out.append(lead + (f'<span class="em">{ws}<i class="u" style="animation-delay:{t2 + k * .08 + .1:.2f}s"></i></span>' if em else ws) + tail)
    return HEAD + f"""
.wrap{{position:absolute;left:50%;top:800px;transform:translate(-50%,-50%);animation:out .32s ease {dur - .32:.2f}s forwards}}
.sheet{{position:relative;display:inline-block;padding:34px 64px 40px;text-align:center;filter:drop-shadow(0 14px 22px rgba(13,8,46,.40));
  animation:inn .5s cubic-bezier(.16,1,.3,1) both;transform-origin:50% 60%}}
.sheet:before{{content:'';position:absolute;inset:0;background:linear-gradient(175deg,#FFFFFF,#F1F0F7);
  clip-path:polygon(0% 5%,5% 1%,11% 4%,18% 0%,26% 4%,33% 1%,41% 5%,49% 1%,57% 4%,64% 0%,72% 4%,80% 1%,88% 5%,95% 1%,100% 6%,99% 50%,100% 95%,94% 99%,87% 96%,79% 100%,71% 96%,63% 99%,55% 95%,47% 100%,39% 96%,31% 99%,23% 95%,15% 100%,8% 96%,1% 99%,0% 94%,1% 50%)}}
.ic{{position:absolute;left:26px;top:22px;width:34px;height:34px;border-radius:8px}}
.l{{position:relative;color:{INK};white-space:nowrap;line-height:1.15;letter-spacing:-.01em}}
.l1{{font-size:40px;font-weight:400;color:#4A4660}}
.l2{{font-size:66px;font-weight:650;margin-top:4px}}
.w{{display:inline-block;animation:wi .45s cubic-bezier(.16,1,.3,1) both}}
.em{{position:relative;display:inline-block;color:{V}}}
.u{{position:absolute;left:-2%;bottom:-.02em;height:.09em;width:0;background:{V};border-radius:.05em;animation:ul .5s cubic-bezier(.4,0,.2,1) both}}
@keyframes inn{{from{{opacity:0;transform:translateY(40px) rotate(-1.5deg) scale(.96)}}to{{opacity:1;transform:rotate(-1deg)}}}}
@keyframes wi{{from{{opacity:0;transform:translateY(.25em)}}to{{opacity:1;transform:none}}}}
@keyframes ul{{to{{width:104%}}}}
@keyframes out{{to{{opacity:0;transform:translate(-50%,-50%) translateY(-20px)}}}}
</style></head><body><div class="wrap"><div class="sheet"><img class="ic" src="file://{BRAND}/icon_navy.png">
<div class="l l1">{w1}</div><div class="l l2">{''.join(out)}</div></div></div><i id="m"></i>
<script>document.fonts.ready.then(()=>{{window.READY=true}});</script></body></html>"""

def lower_third(dur, name='Tiziana', role='Fondatrice, Fynovates'):
    return HEAD + f"""
.lt{{position:absolute;left:96px;top:720px;transform-origin:left center;zoom:1.3;display:flex;align-items:center;gap:22px;padding:20px 34px 20px 20px;border-radius:22px;background:rgba(255,255,255,.96);
  box-shadow:0 18px 40px rgba(13,8,46,.30);animation:inL .6s cubic-bezier(.16,1,.3,1) both, out .4s ease {dur - .45:.2f}s forwards}}
.lt img{{width:64px;height:64px;border-radius:14px}}
.bar{{width:5px;align-self:stretch;border-radius:3px;background:{V};transform-origin:top;animation:gr .5s cubic-bezier(.4,0,.2,1) .25s both}}
.n{{font-size:40px;font-weight:650;color:{INK};letter-spacing:-.01em;animation:wi .5s cubic-bezier(.16,1,.3,1) .3s both}}
.r{{font-size:24px;font-weight:400;color:#6B6880;margin-top:2px;animation:wi .5s cubic-bezier(.16,1,.3,1) .42s both}}
@keyframes inL{{from{{opacity:0;transform:translateX(-60px)}}to{{opacity:1;transform:none}}}}
@keyframes gr{{from{{transform:scaleY(0)}}}}
@keyframes wi{{from{{opacity:0;transform:translateY(12px)}}}}
@keyframes out{{to{{opacity:0;transform:translateX(-40px)}}}}
</style></head><body><div class="lt"><img src="file://{BRAND}/icon_navy.png"><div class="bar"></div>
<div><div class="n">{H.escape(name)}</div><div class="r">{H.escape(role)}</div></div></div><i id="m"></i>
<script>document.fonts.ready.then(()=>{{window.READY=true}});</script></body></html>"""
