"""Accroche textuelle d'ouverture (calque transparent posé sur la caméra pendant HOOK secondes).
Ligne 1 : serif italique blanc, mots qui apparaissent un à un ; ligne 2 : CAPITALES grasses sur étiquette blanche,
*mot* = étiquette noire inversée. Fond : dégradé sombre discret pour la lisibilité."""
import html as H, re
HOOK = 2.6

def page(lines, dur=HOOK):
    l1, l2 = lines
    w1 = ''.join(f'<span class="w" style="animation-delay:{.05 + i * .09:.2f}s">{H.escape(w)}</span> ' for i, w in enumerate(l1.split()))
    t2 = .12 + len(l1.split()) * .09
    parts, s2, k = re.split(r'(\*.+?\*)', l2), [], 0
    for p_ in parts:                      # ligne 2 lettre par lettre ; *mot* en beige
        em = p_.startswith('*') and p_.endswith('*'); p_ = p_.strip('*') if em else p_
        for ch in p_:
            if ch == ' ': s2.append(' '); continue
            s2.append(f'<span class="lt{" em" if em else ""}" style="animation-delay:{t2 + k * .035:.3f}s">{H.escape(ch)}</span>'); k += 1
    s2 = ''.join(s2)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PFI;src:url(file:///root/.fonts/PlayfairI.ttf)}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.bg{{position:absolute;left:0;right:0;top:700px;height:900px;background:radial-gradient(ellipse 75% 50% at 50% 50%,rgba(26,25,25,.6),rgba(26,25,25,0) 72%);animation:fi .3s ease both, fo .3s ease {dur - .3:.2f}s forwards}}
.g{{position:absolute;left:0;right:0;top:960px;text-align:center;animation:out .3s cubic-bezier(.5,0,.8,.4) {dur - .3:.2f}s forwards}}
.l1{{font-family:'Playfair Italic',PFI;font-style:italic;font-weight:500;font-size:96px;color:#F3EDE4;line-height:1.05;text-shadow:0 4px 18px rgba(0,0,0,.55);white-space:nowrap;display:inline-block}}
.w{{display:inline-block;animation:wi .38s cubic-bezier(.2,.9,.3,1) both}}
.l2w{{margin-top:6px}}
.l2{{display:inline-block;font-family:PFI;font-style:italic;font-weight:500;font-size:124px;line-height:1.05;color:#F3EDE4;white-space:nowrap;text-shadow:0 4px 22px rgba(0,0,0,.55)}}
.lt{{display:inline-block;animation:li .6s cubic-bezier(.16,1,.3,1) both}}
.lt.em{{color:#E0A88C}}
.ul{{height:2px;width:0;background:#E0A88C;margin:30px auto 0;opacity:.85;animation:ul .7s cubic-bezier(.4,0,.2,1) {t2 + .3:.2f}s forwards}}
@keyframes li{{from{{opacity:0;filter:blur(9px);transform:translateY(.3em) scale(.96)}}to{{opacity:1;filter:blur(0);transform:none}}}}
@keyframes wi{{from{{opacity:0;filter:blur(12px);transform:translateY(28px)}}to{{opacity:1;filter:blur(0);transform:none}}}}
@keyframes pop{{0%{{opacity:0;transform:rotate(-2deg) scale(.6)}}60%{{opacity:1;transform:rotate(-2deg) scale(1.08)}}100%{{opacity:1;transform:rotate(-2deg) scale(1)}}}}
@keyframes ul{{to{{width:160px}}}}
@keyframes fi{{from{{opacity:0}}}} @keyframes fo{{to{{opacity:0}}}}
@keyframes out{{to{{opacity:0;transform:scale(1.06);filter:blur(6px)}}}}
</style></head><body><div class="bg"></div><div class="g"><div><span class="l1">{w1}</span></div>
<div class="l2w"><span class="l2">{s2}</span></div><div class="ul"></div></div><i id="m"></i>
<script>document.fonts.ready.then(()=>{{document.querySelectorAll('.l1,.l2').forEach(e=>{{const w=e.offsetWidth,fs=parseFloat(getComputedStyle(e).fontSize);
if(w>960)e.style.fontSize=(fs*960/w).toFixed(1)+'px'}});window.READY=true}});</script></body></html>"""
