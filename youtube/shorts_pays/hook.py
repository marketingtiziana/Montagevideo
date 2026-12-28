"""Accroche textuelle d'ouverture (calque transparent posé sur la caméra pendant HOOK secondes).
Deux lignes en Playfair italique anthracite posées sur une feuille de papier déchirée (bords irréguliers, ombre douce),
qui annonce clairement le sujet du short. *mot* = trait beige dessiné dessous. Taille contenue : la feuille ne dépasse
jamais 900 px de large et le texte se réduit s'il le faut (aucun débordement)."""
import html as H, re
HOOK = 3.4

def page(lines, dur=HOOK):
    l1, l2 = lines
    w1 = ''.join(f'<span class="w" style="animation-delay:{.30 + i * .07:.2f}s">{H.escape(w)}</span> ' for i, w in enumerate(l1.split()))
    t2 = .38 + len(l1.split()) * .07
    out, k = [], 0
    for p_ in re.split(r'(\*.+?\*)', l2):
        em = p_.startswith('*') and p_.endswith('*'); p_ = p_.strip('*') if em else p_
        ws = ''.join(f'<span class="w" style="animation-delay:{t2 + (k + i) * .08:.2f}s">{H.escape(w)}</span>' + (' ' if i < len(p_.split()) - 1 else '')
                     for i, w in enumerate(p_.split()))
        k += len(p_.split())
        lead = ' ' if p_.startswith(' ') else ''; tail = ' ' if p_.endswith(' ') else ''
        out.append(lead + (f'<span class="em">{ws}<i class="u" style="animation-delay:{t2 + k * .08 + .1:.2f}s"></i></span>' if em else ws) + tail)
    s2 = ''.join(out)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:PFI;src:url(file:///root/.fonts/PlayfairI.ttf)}}
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.wrap{{position:absolute;left:50%;top:1150px;transform:translate(-50%,-50%);animation:out .32s ease {dur - .32:.2f}s forwards}}
.sheet{{position:relative;display:inline-block;max-width:900px;padding:46px 64px 52px;box-sizing:border-box;text-align:center;
  filter:drop-shadow(0 14px 22px rgba(0,0,0,.35));animation:inn .5s cubic-bezier(.16,1,.3,1) both;transform-origin:50% 60%}}
.sheet:before{{content:'';position:absolute;inset:0;background:linear-gradient(175deg,#FFFFFD,#F3EDE4);
  clip-path:polygon(0% 5%,5% 1%,11% 4%,18% 0%,26% 4%,33% 1%,41% 5%,49% 1%,57% 4%,64% 0%,72% 4%,80% 1%,88% 5%,95% 1%,100% 6%,99% 50%,100% 95%,94% 99%,87% 96%,79% 100%,71% 96%,63% 99%,55% 95%,47% 100%,39% 96%,31% 99%,23% 95%,15% 100%,8% 96%,1% 99%,0% 94%,1% 50%)}}
.l{{position:relative;font-family:PFI;font-style:italic;color:#1A1919;white-space:nowrap;line-height:1.15}}
.l1{{font-size:54px;color:#3C404C}}
.l2{{font-size:78px;margin-top:6px}}
.w{{display:inline-block;animation:wi .45s cubic-bezier(.16,1,.3,1) both}}
.em{{position:relative;display:inline-block}}
.u{{position:absolute;left:-2%;bottom:-.02em;height:.09em;width:0;background:#E0A88C;border-radius:.05em;animation:ul .5s cubic-bezier(.4,0,.2,1) both}}
@keyframes inn{{from{{opacity:0;transform:translateY(40px) rotate(-1.5deg) scale(.96)}}to{{opacity:1;transform:rotate(-1deg)}}}}
@keyframes wi{{from{{opacity:0;transform:translateY(.25em)}}to{{opacity:1;transform:none}}}}
@keyframes ul{{to{{width:104%}}}}
@keyframes out{{to{{opacity:0;transform:translate(-50%,-50%) translateY(-20px)}}}}
</style></head><body><div class="wrap"><div class="sheet"><div class="l l1">{w1}</div><div class="l l2">{s2}</div></div></div><i id="m"></i>
<script>document.fonts.ready.then(()=>{{document.querySelectorAll('.l').forEach(e=>{{const w=e.scrollWidth,fs=parseFloat(getComputedStyle(e).fontSize);
if(w>772)e.style.fontSize=(fs*772/w).toFixed(1)+'px'}});window.READY=true}});</script></body></html>"""
