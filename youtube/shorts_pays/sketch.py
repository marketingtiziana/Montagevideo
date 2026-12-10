"""Scènes « collage » au style du short de référence : fond papier gris à grain fin (ou noir #121212),
objets monochromes découpés façon autocollant (contour blanc + ombre portée), apparition en pop (0,9 → 1,05 → 1),
textes en serif italique (Playfair) avec mots-clés en sans-serif gras en capitales, traits fins noirs.
Éléments (coordonnées page 1080x1920, temps en secondes de sortie relatives à la carte, convertis par engine) :
  ('icon', nom, x, y, taille, t)            objet découpé
  ('person', x, y, taille, t, humeur)      silhouette découpée ; 'sad' / 'tired' : nuage sur les yeux (comme la référence)
  ('text', texte, x, y, taille, t[, opts]) serif italique ; *mot* = CAPITALES grasses ; opts : {'font':'marker'} = titre en capitales grasses, {'align':'left'}
  ('arrow', x1, y1, x2, y2, t[, courbure]) flèche fine tracée
  ('cross'|'check', x, y, taille, t)       pastille noire ✕ / ✓
  ('circle', x, y, rx, ry, t)              ellipse fine tracée
  ('underline', x1, x2, y, t)  ('strike', x1, x2, y, t)
  ('box', x, y, l, h, t)                   carte blanche
  ('bubble', x, y, l, h, t)                bulle de dialogue blanche
"""
import html as H, re, math
from cards import ICONS

CSS = """
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes popr{0%{opacity:0;transform:translate(-50%,-50%) rotate(var(--r)) scale(.9)}60%{opacity:1;transform:translate(-50%,-50%) rotate(var(--r)) scale(1.05)}100%{opacity:1;transform:translate(-50%,-50%) rotate(var(--r)) scale(1)}}
@keyframes popl{0%{opacity:0;transform:translate(0,-50%) scale(.9)}60%{opacity:1;transform:translate(0,-50%) scale(1.05)}100%{opacity:1;transform:translate(0,-50%) scale(1)}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.sk{position:absolute;inset:0}
.sk svg.ln{position:absolute;left:0;top:0;overflow:visible}
.ob{position:absolute;left:0;top:0;transform:translate(-50%,-50%)}
.st{filter:drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 16px 18px rgba(0,0,0,.28))}
.dark .st{filter:drop-shadow(0 16px 22px rgba(0,0,0,.6))}
.tx{position:absolute;white-space:nowrap;font-family:PFI;font-weight:500;color:#1A1919;line-height:1.05;transform:translate(-50%,-50%)}
.tx.mk{font-family:PFI;font-style:italic;font-weight:500;letter-spacing:-.005em}
.tx .em{font-family:PFI;font-style:italic}
.dark .tx{color:#F3EDE4}
.bdg{position:absolute;border-radius:50%;background:#1A1919;color:#F3EDE4;display:flex;align-items:center;justify-content:center;font-family:Inter;font-weight:900;border:4px solid #F3EDE4;box-shadow:0 10px 18px rgba(0,0,0,.25)}
.dark .bdg{background:#E0A88C;color:#1A1919;border-color:#1A1919}
.card{position:absolute;background:#FBF8F3;border-radius:28px;box-shadow:0 22px 40px rgba(0,0,0,.18)}
.dark .card{background:#3C404C}
.hr{position:absolute;height:5px;background:#E0A88C;border-radius:3px;transform-origin:left center}
.dark .hr{background:#E0A88C}
.wd{display:inline-block;animation:wup .5s cubic-bezier(.16,1,.3,1) both}
@keyframes wup{from{opacity:0;filter:blur(8px);transform:translateY(.45em)}to{opacity:1;filter:blur(0);transform:none}}
@keyframes wipe{from{background-size:0% 100%}to{background-size:100% 100%}}
/* dessin progressif des pictos */
.stk svg *{stroke-dasharray:1 1;stroke-dashoffset:1;animation:draw .7s cubic-bezier(.65,0,.35,1) var(--dd) both}
/* décor : halos beige qui dérivent + cadre fin + repères d'angle */
.deco{position:absolute;inset:0;overflow:hidden}
.blob{position:absolute;border-radius:50%;filter:blur(70px);opacity:.55}
.b1{width:620px;height:620px;left:-160px;top:420px;background:#E0A88C;animation:drift1 var(--dur) ease-in-out both}
.b2{width:520px;height:520px;right:-170px;top:1180px;background:#E0A88C;opacity:.35;animation:drift2 var(--dur) ease-in-out both}
.dark .b1{background:#3C404C;opacity:.9}.dark .b2{background:#E0A88C;opacity:.16}
@keyframes drift1{from{transform:translate(0,0) scale(1)}to{transform:translate(90px,-60px) scale(1.12)}}
@keyframes drift2{from{transform:translate(0,0)}to{transform:translate(-80px,-90px) scale(1.1)}}
.frm{position:absolute;left:38px;right:38px;top:38px;bottom:38px;transform-origin:50% 50%;border:2px solid rgba(60,64,76,.22);border-radius:44px;
  animation:frmin .8s cubic-bezier(.16,1,.3,1) .05s both}
@keyframes frmin{from{opacity:0;transform:scale(1.08)}}
.dark .frm{border-color:rgba(243,237,228,.14)}
.cm{position:absolute;width:26px;height:26px;border-color:#E0A88C;border-style:solid;border-width:0;animation:fin .5s ease .2s both}
.cm.a{left:70px;bottom:70px;border-left-width:4px;border-bottom-width:4px}.cm.b{right:70px;bottom:70px;border-right-width:4px;border-bottom-width:4px}
.dots{position:absolute;left:0;right:0;top:0;bottom:0;background-image:radial-gradient(rgba(60,64,76,.16) 1.6px,transparent 1.8px);background-size:44px 44px;
  -webkit-mask-image:radial-gradient(ellipse 60% 42% at 50% 52%,#000,transparent 75%);mask-image:radial-gradient(ellipse 60% 42% at 50% 52%,#000,transparent 75%);animation:fin 1s ease both}
.dark .dots{background-image:radial-gradient(rgba(243,237,228,.1) 1.6px,transparent 1.8px)}
@keyframes fin{from{opacity:0}}
.cloud{position:absolute;left:50%;top:8%;width:78%;margin-left:-39%;height:26%}
/* scène remontée et resserrée (zone utile 600-1450, marges latérales) + lente poussée caméra */
.stage{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 860px;transform:translateY(-250px) scale(.9)}
.intro{position:absolute;inset:0;transform-origin:540px 1000px;animation:intro .9s cubic-bezier(.16,1,.3,1) 0s both}
@keyframes intro{from{transform:scale(1.18) rotate(-3deg) translateY(60px);filter:blur(6px)}to{transform:none;filter:blur(0)}}
.zoom{position:absolute;inset:0;transform-origin:540px 1000px;animation:zoomin var(--dur) linear 0s both}
@keyframes zoomin{from{transform:scale(1)}to{transform:scale(1.035)}}
/* pastille autocollant : disque blanc + ruban adhésif + flottement */
.stk{border-radius:50%;background:#FBF8F3;display:flex;align-items:center;justify-content:center;
  box-shadow:0 18px 30px rgba(0,0,0,.22),0 3px 0 rgba(0,0,0,.06)}
.dark .stk{background:#F3EDE4;box-shadow:0 18px 36px rgba(0,0,0,.65)}
.stk::after{content:'';position:absolute;inset:7%;border-radius:50%;border:2px dashed rgba(0,0,0,.12)}
.tape{position:absolute;left:50%;top:-4%;width:42%;height:15%;margin-left:-21%;background:rgba(224,168,140,.85);
  transform:rotate(-6deg);box-shadow:0 2px 4px rgba(0,0,0,.12);clip-path:polygon(0 8%,4% 0,9% 10%,14% 0,20% 9%,80% 6%,86% 0,91% 10%,96% 0,100% 8%,100% 92%,95% 100%,90% 90%,84% 100%,78% 91%,20% 94%,14% 100%,9% 90%,4% 100%,0 92%)}
.ph{filter:drop-shadow(0 22px 26px rgba(26,25,25,.32)) drop-shadow(0 4px 6px rgba(26,25,25,.18))}
.dark .ph{filter:drop-shadow(0 24px 30px rgba(0,0,0,.7)) brightness(1.08)}
.fl{animation:float 2.6s ease-in-out infinite alternate}
@keyframes float{from{transform:translateY(0) rotate(0)}to{transform:translateY(-9px) rotate(1deg)}}
@keyframes popt{0%{opacity:0;filter:blur(10px);transform:translate(-50%,-50%) scale(.9)}60%{opacity:1;filter:blur(0);transform:translate(-50%,-50%) scale(1.05)}100%{opacity:1;filter:blur(0);transform:translate(-50%,-50%) scale(1)}}
@keyframes poptl{0%{opacity:0;filter:blur(10px);transform:translate(-30px,-50%)}100%{opacity:1;filter:blur(0);transform:translate(0,-50%)}}
/* mots-clés : posés sur un bout de papier déchiré (ombre nette, légère inclinaison), qui se plaque d'un coup sec,
   puis lettres en italique qui se révèlent. Ni gras, ni surlignage. */
.tx .lab{display:inline-block;position:relative;margin:0 .08em;filter:drop-shadow(0 .06em .05em rgba(0,0,0,.28));
  animation:slap .38s cubic-bezier(.2,1.4,.4,1) both;transform-origin:50% 60%}
.tx .lab .pp{position:absolute;inset:-.1em -.28em -.14em -.28em;background:linear-gradient(176deg,#FFFFFD,#F7F2EA);
  clip-path:polygon(0% 6%,6% 0%,14% 5%,23% 1%,31% 6%,40% 2%,49% 6%,58% 1%,67% 5%,76% 0%,85% 5%,93% 1%,100% 7%,99% 50%,100% 94%,92% 100%,84% 95%,75% 99%,66% 94%,57% 100%,48% 95%,39% 99%,30% 94%,21% 100%,12% 95%,4% 99%,0% 93%,1% 50%)}
.dark .tx .lab .pp{background:linear-gradient(176deg,#F7F2EA,#E9E1D5)}
.tx .lab .tw{position:relative;font-family:PFI;font-style:italic;font-size:1.08em;color:#1A1919;white-space:nowrap}
.tx .lab .lt{display:inline-block;animation:ltin .45s cubic-bezier(.16,1,.3,1) both}
@keyframes slap{0%{opacity:0;transform:rotate(-9deg) scale(1.35)}100%{opacity:1;transform:rotate(var(--rt,-2deg)) scale(1)}}
@keyframes ltin{from{opacity:0;transform:translateY(.22em)}to{opacity:1;transform:none}}
"""
DARK = [False]
# ajuste chaque texte : ne déborde jamais du cadre, ne chevauche pas un texte voisin (réduction de taille puis décalage vertical)
FIT = r"""
Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0))]).then(()=>{
 const T=[...document.querySelectorAll('.sk .tx')];
 // boîtes des objets (photos détourées : partie visible selon le format de l'image ; pastilles : cercle)
 const OB=[...document.querySelectorAll('.sk .ob')].map(o=>{const x=parseFloat(o.style.left),y=parseFloat(o.style.top),d=parseFloat(o.style.width),h=parseFloat(o.style.height)||d;
   const im=o.querySelector('img.ph'); let w=d,hh=h; if(im&&im.naturalWidth){const r=im.naturalWidth/im.naturalHeight; if(r>1){hh=d/r}else{w=d*r}}
   w*=.9; hh*=.9; return [x-w/2,y-hh/2,x+w/2,y+hh/2,y]});
 T.forEach(e=>{e._x=parseFloat(e.style.left);e._y=parseFloat(e.style.top);e._fs=parseFloat(e.style.fontSize);e._l=e.classList.contains('al')});
 const box=e=>{const w=e.offsetWidth,h=e.offsetHeight*.8;return e._l?[e._x,e._y-h/2,e._x+w,e._y+h/2]:[e._x-w/2,e._y-h/2,e._x+w/2,e._y+h/2]};
 T.forEach(e=>{
   let maxw=e._l?(1020-e._x):2*Math.min(e._x-30,1050-e._x);
   T.forEach(o=>{ if(o===e||e._l||o._l) return;
     if(Math.abs(o._y-e._y)<(o._fs+e._fs)*.6){const dx=Math.abs(o._x-e._x); if(dx>60) maxw=Math.min(maxw,dx-36);} });
   const w=e.offsetWidth; if(w>maxw) e.style.fontSize=(e._fs*maxw/w).toFixed(1)+'px';
 });
 // un texte qui mord sur un objet glisse sous l'objet (ou au-dessus s'il était dans sa moitié haute)
 T.forEach(e=>{ for(let pass=0;pass<3;pass++){ let mv=false; const a=box(e);
   OB.forEach(b=>{ if(a[0]<b[2]-6&&a[2]>b[0]+6&&a[1]<b[3]-6&&a[3]>b[1]+6){
     const hh=a[3]-a[1]; e._y = (e._y>=b[4]) ? b[3]+hh/2+12 : b[1]-hh/2-12; e.style.top=e._y+'px'; mv=true; } });
   if(!mv) break; } });
 for(let i=0;i<T.length;i++){ for(let pass=0;pass<4;pass++){ let moved=false;
   for(let j=0;j<T.length;j++){ if(j===i) continue; const a=box(T[i]),b=box(T[j]);
     if(j>i) continue;
     if(a[0]<b[2]-4&&a[2]>b[0]+4&&a[1]<b[3]&&a[3]>b[1]){ const dy=b[3]-a[1]+14; T[i]._y+=dy; T[i].style.top=T[i]._y+'px'; moved=true; } }
   if(!moved) break; } }
 window.READY=true;
});
"""
def ink(): return '#F3EDE4' if DARK[0] else '#1A1919'

def _pop(t, rot=0, cls='ob', extra=''):
    return f'class="{cls}" style="--r:{rot}deg;animation:popr .42s cubic-bezier(.3,1.5,.5,1) {t:.3f}s both;{extra}"'

def _rot(x, y): return ((int(x) * 7 + int(y) * 3) % 9 - 4) * .8          # légère inclinaison « collée à la main », stable

import os
PHOTOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'photos')
def photo(name, x, y, s, t):
    """Objet photographié détouré, noir et blanc, ombre portée douce (comme la référence)."""
    f = os.path.join(PHOTOS, name + '.png'); d = int(s * 1.45)
    return (f'<div {_pop(t, _rot(x, y) * .5, "ob", f"left:{x}px;top:{y}px;width:{d}px;height:{d}px")}>'
            f'<div class="fl" style="position:absolute;inset:0;animation-delay:{-(int(x) % 7) * .3:.1f}s">'
            f'<img class="ph" src="file://{f}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain"></div></div>')

ALIAS = {'cal': 'clock', 'sand': 'clock', 'chart': 'coins', 'receipt': 'doc', 'walk': 'bag', 'family': 'house'}
def icon(name, x, y, s, t, color=None):
    name = ALIAS.get(name, name)
    if os.path.exists(os.path.join(PHOTOS, name + '.png')): return photo(name, x, y, s, t)
    c = '#1A1919'; d = int(s * 1.08); ic = int(s * .62)
    body = re.sub(r'<(path|rect|circle|line|polyline|polygon|ellipse)\b', r'<\1 pathLength="1"', ICONS[name])
    svg = (f'<svg width="{ic}" height="{ic}" viewBox="0 0 120 120" fill="none" stroke="{c}" stroke-width="7.5" stroke-linecap="round" '
           f'stroke-linejoin="round" style="--dd:{t + .12:.3f}s">{body}</svg>')
    tape = '<div class="tape"></div>' if (int(x) + int(y)) % 3 else ''
    return (f'<div {_pop(t, _rot(x, y), "ob", f"left:{x}px;top:{y}px;width:{d}px;height:{d}px")}>'
            f'<div class="fl" style="position:absolute;inset:0;animation-delay:{-(int(x) % 7) * .3:.1f}s"><div class="stk" style="position:absolute;inset:0">{svg}</div>{tape}</div></div>')

CLOUD = ('<svg class="cloud" viewBox="0 0 120 40"><path d="M14 34a12 12 0 0 1 4-23 16 16 0 0 1 30-5 14 14 0 0 1 26 2 13 13 0 0 1 24 6 11 11 0 0 1 8 20z" '
         'fill="#F3EDE4" stroke="#1A1919" stroke-width="2"/></svg>')

def person(x, y, s, t, mood='neutral'):
    c = '#3C404C' if not DARK[0] else '#E0A88C'
    w, h = s, s * 1.25
    body = (f'<svg width="{w}" height="{h}" viewBox="0 0 120 150"><circle cx="60" cy="42" r="30" fill="{c}"/>'
            f'<path d="M8 150c0-46 22-70 52-70s52 24 52 70z" fill="{c}"/></svg>')
    cloud = CLOUD if mood in ('sad', 'tired', 'think') else ''
    return f'<div {_pop(t, _rot(x, y), "ob st", f"left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px")}>{body}{cloud}</div>'

def text(txt, x, y, size, t, opts=None):
    """Texte révélé mot par mot (montée + flou -> net) ; *mot* = étiquette beige qui se déploie puis texte."""
    o = opts or {}
    parts = re.split(r'(\*.+?\*)', txt); units = []
    for p_ in parts:
        if p_.startswith('*') and p_.endswith('*'): units.append(('lab', p_[1:-1]))
        else: units += [('w', w) for w in p_.split()]
    out = []
    for i, (k, w) in enumerate(units):
        d = t + i * .07
        if k == 'lab':
            lts = ''.join(f'<span class="lt" style="animation-delay:{d + .14 + j * .03:.3f}s">{H.escape(ch)}</span>'
                          if ch != ' ' else ' ' for j, ch in enumerate(w))
            rt = ((len(w) * 7) % 5 - 2) * .8 - 1.2
            out.append(f'<span class="lab" style="--rt:{rt:.1f}deg;animation-delay:{d:.3f}s"><span class="pp"></span><span class="tw">{lts}</span></span>')
        else:
            out.append(f'<span class="wd" style="animation-delay:{d:.3f}s">{H.escape(w)}</span>')
    s = ' '.join(out)
    cls = 'tx mk' if o.get('font') == 'marker' else 'tx'
    tr = 'translate(0,-50%)' if o.get('align') == 'left' else 'translate(-50%,-50%)'
    if o.get('align') == 'left': cls += ' al'
    return f'<div class="{cls}" style="left:{x}px;top:{y}px;font-size:{size}px;transform:{tr}">{s}</div>', .4

def _line(d, t, dur=.45, sw=4):
    return (f'<svg class="ln" width="1080" height="1920" viewBox="0 0 1080 1920" fill="none" stroke="{ink()}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            + ''.join(f'<path d="{p}" pathLength="1" style="stroke-dasharray:1 1;stroke-dashoffset:1;animation:draw {dur:.2f}s cubic-bezier(.4,0,.2,1) {t + i * dur * .8:.3f}s both"/>' for i, p in enumerate(d)) + '</svg>')

def arrow(x1, y1, x2, y2, t, bend=.18):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; dx, dy = x2 - x1, y2 - y1
    cx, cy = mx - dy * bend, my + dx * bend
    a = math.atan2(y2 - cy, x2 - cx); L = 26
    h1 = (x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)); h2 = (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))
    return _line([f'M{x1} {y1} Q{cx:.0f} {cy:.0f} {x2} {y2}', f'M{h1[0]:.0f} {h1[1]:.0f} L{x2} {y2} L{h2[0]:.0f} {h2[1]:.0f}'], t, .4, 5)

def badge(x, y, s, t, ch):
    return f'<div {_pop(t, 0, "bdg", f"left:{x - s / 2:.0f}px;top:{y - s / 2:.0f}px;width:{s}px;height:{s}px;font-size:{s * .5:.0f}px;transform:none")}>{ch}</div>'.replace('class="bdg" style="--r:0deg;animation:popr', 'class="bdg" style="--r:0deg;animation:popb')

def circle(x, y, rx, ry, t):
    return _line([f'M{x - rx} {y} a{rx} {ry} 0 1 0 {2 * rx} 0 a{rx} {ry} 0 1 0 {-2 * rx} 0'], t, .5, 3)

def hr(x1, x2, y, t):
    return f'<div class="hr" style="left:{x1}px;top:{y}px;width:{x2 - x1}px;animation:grow .3s ease {t:.3f}s both"></div>'

def card(x, y, w, h, t):
    return f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;animation:popb .4s cubic-bezier(.3,1.5,.5,1) {t:.3f}s both"></div>'

def bubble(x, y, w, h, t):
    l, tp = x - w / 2, y - h / 2
    return (f'<div style="position:absolute;left:{l:.0f}px;top:{tp:.0f}px;width:{w}px;height:{h}px;animation:popb .4s cubic-bezier(.3,1.5,.5,1) {t:.3f}s both;transform-origin:15% 100%">'
            f'<div class="card" style="inset:0"></div><svg style="position:absolute;left:{w * .12:.0f}px;top:{h - 2}px" width="70" height="60"><path d="M0 0h60L8 56z" fill="{"#3C404C" if DARK[0] else "#FBF8F3"}"/></svg></div>')

def graph(x, y, w, h, t, kind='up'):
    """Petit graphe schématique tracé à la main (axes puis courbe, point final) — sans valeurs chiffrées."""
    l, b = x - w / 2, y + h / 2; r, tp = x + w / 2, y - h / 2
    axes = [f'M{l} {tp} L{l} {b} L{r} {b}']
    n = 7; pts = []
    for i in range(n):
        u = i / (n - 1); X = l + 20 + u * (w - 40)
        if kind == 'up': v = .12 + .76 * u ** 1.4 + (.06 if i % 2 else -.03)
        elif kind == 'down': v = .9 - .78 * u ** 1.2 + (.05 if i % 2 else -.02)
        else: v = .5 + (.32 if i % 2 else -.28) * (1 - .1 * i)
        pts.append((X, b - 14 - v * (h - 28)))
    d = f'M{pts[0][0]:.0f} {pts[0][1]:.0f} ' + ' '.join(f'L{px:.0f} {py:.0f}' for px, py in pts[1:])
    ex, ey = pts[-1]
    return (_line(axes, t, .35, 4) + _line([d], t + .3, .8, 6)
            + f'<div class="bdg" style="left:{ex - 13:.0f}px;top:{ey - 13:.0f}px;width:26px;height:26px;border-width:3px;animation:popb .3s cubic-bezier(.3,1.5,.5,1) {t + 1.05:.3f}s both"></div>')

def scene(c):
    DARK[0] = bool(c.get('dark')); out = []
    for e in c['els']:
        k = e[0]
        if k == 'icon': out.append(icon(*e[1:6]))
        elif k == 'person': out.append(person(*e[1:]))
        elif k == 'text': out.append(text(*e[1:])[0])
        elif k == 'arrow': out.append(arrow(*e[1:]))
        elif k == 'cross': out.append(badge(e[1], e[2], max(70, e[3] * .8), e[4], '✕'))
        elif k == 'check': out.append(badge(e[1], e[2], max(70, e[3] * .8), e[4], '✓'))
        elif k == 'circle': out.append(circle(*e[1:]))
        elif k == 'underline': out.append(hr(e[1], e[2], e[3], e[4]))
        elif k == 'strike': out.append(hr(e[1], e[2], e[3], e[4]))
        elif k == 'box': out.append(card(*e[1:]))
        elif k == 'bubble': out.append(bubble(*e[1:]))
        elif k == 'graph': out.append(graph(*e[1:]))
    # cartes / bulles derrière les objets et textes
    out.sort(key=lambda h: 0 if ('class="card"' in h[:60] or h.startswith('<div style="position:absolute;left') ) else 1)
    note = ''
    if c.get('note'):
        tag, txt, t = c['note']; col = '#A9A4A0' if DARK[0] else '#3C404C'
        note = (f'<div style="position:absolute;left:70px;right:70px;top:{c.get("note_y", 1740)}px;text-align:center;font:400 25px/1.35 Inter;color:{col};'
                f'animation:ch .01s linear {t:.3f}s both"><b style="font-weight:800;color:{ink()};letter-spacing:.12em;text-transform:uppercase;font-size:20px;margin-right:10px">{H.escape(tag)}</b>{H.escape(txt)}</div>')
    return ('<style>@keyframes popb{0%{opacity:0;transform:scale(.9)}60%{opacity:1;transform:scale(1.05)}100%{opacity:1;transform:scale(1)}}</style>'
            f'<div class="deco" style="--dur:{c.get("dur", 5):.2f}s"><div class="blob b1"></div><div class="blob b2"></div><div class="dots"></div>'
            '<div class="frm"></div><div class="cm a"></div><div class="cm b"></div></div>'
            f'<div class="sk"><div class="stage"><div class="zoom" style="--dur:{c.get("dur", 5):.2f}s"><div class="intro">' + ''.join(out) + note + '</div></div></div></div>'
            + '<i id="m"></i><script>' + FIT + '</script>')

def events(c, t0):
    """Instants des apparitions (pop UI) pour le bruitage."""
    ev = []
    for e in c['els']:
        k = e[0]; t = None
        if k in ('icon', 'text', 'arrow', 'circle', 'box', 'bubble'): t = e[5]
        elif k in ('person', 'cross', 'check'): t = e[4]
        elif k in ('underline', 'strike'): t = e[4]
        if t is not None: ev.append((t0 + t, 'pop'))
    ev.sort(); out = []
    for t, k in ev:
        if not out or t - out[-1][0] > .12: out.append((t, k))
    return out
