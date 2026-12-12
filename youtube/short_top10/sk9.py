"""Scènes « collage » 9:16 plein écran (1080x1920, aucune incrustation caméra), habillage Fynovates (dérivé de v9_top10/sketch.py) :
papier ivoire #F4F3F8 (ou nuit navy #0D082E), encre navy, accents violet #5B4BFF / lavande #A99FFF, Lexend.
Zone utile : x 80-1000, y 300-1400 (logo et source en haut, sous-titres y≈1500, interface Shorts sous 1620).
  ('pie', x, y, r, t, tfill, n, k)  camembert n parts, k se remplissent à partir de tfill
  ('count', a, b, x, y, taille, t0, t1, suffixe[, opts])  compteur animé de a à b
Éléments (temps en secondes de sortie relatifs à la carte, convertis par engine) :
  ('icon', nom, x, y, taille, t)            objet découpé (photo N&B) ou pastille au trait
  ('text', texte, x, y, taille, t[, opts]) Lexend ; *mot* = bout de papier déchiré ; opts : M (gras), {'color':'v'}, {'align':'left'}
  ('arrow', x1, y1, x2, y2, t[, courbure])  ('circle', x, y, rx, ry, t)  ('underline'|'strike', x1, x2, y, t)
  ('check'|'cross', x, y, taille, t)        ('box', x, y, l, h, t)      ('graph', x, y, l, h, t, 'up'|'down'|'zig')
  ('num', texte, x, y, taille, t)           grand numéro de chapitre (violet)
"""
import html as H, re, math, os
import importlib.util
_spec = importlib.util.spec_from_file_location('sp_cards', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'shorts_pays', 'cards.py'))
_cards = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_cards); ICONS = _cards.ICONS

INK, V, LAV, IVORY = '#0D082E', '#5B4BFF', '#A99FFF', '#F4F3F8'
FONTS = '/home/user/Montagevideo/youtube/v8_pays/assets/fonts'
BRAND = '/home/user/Montagevideo/youtube/v8_pays/assets/brand'
PHOTOS = '/home/user/Montagevideo/youtube/shorts_pays/assets/photos'
DARK = [False]

CSS = f"""
@font-face{{font-family:Lex;src:url('file://{FONTS}/b_45b4c66f2c.woff2') format('woff2');font-weight:100 900}}
@font-face{{font-family:Lex;src:url('file://{FONTS}/b_83ea954453.woff2') format('woff2');font-weight:100 900;unicode-range:U+0100-02BA,U+2020,U+20A0-20AB}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;overflow:hidden;-webkit-font-smoothing:antialiased;font-family:Lex,sans-serif;color:{INK}}}
body{{background:{IVORY}}}
body.dark{{background:radial-gradient(120% 90% at 40% 40%,#1B1550 0%,#0D082E 65%,#08051E 100%)}}
body.bg{{background:transparent!important}}
.grain{{position:absolute;inset:0;opacity:.07;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='600' height='600'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .05  0 0 0 0 .03  0 0 0 0 .18  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
.dark .grain{{mix-blend-mode:screen;opacity:.18}} .bg .grain{{display:none}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(rgba(91,75,255,.20) 1.6px,transparent 1.8px);background-size:40px 40px;
  -webkit-mask-image:radial-gradient(ellipse 60% 40% at 50% 45%,#000,transparent 75%);animation:fin 1s ease both}}
.dark .dots{{background-image:radial-gradient(rgba(169,159,255,.14) 1.6px,transparent 1.8px)}} .bg .dots{{display:none}}
.blob{{position:absolute;border-radius:50%;filter:blur(90px)}}
.b1{{width:720px;height:720px;left:-220px;top:-200px;background:{LAV};opacity:.30;animation:drift1 var(--dur) ease-in-out both}}
.b2{{width:640px;height:640px;left:520px;top:1250px;background:{V};opacity:.12;animation:drift2 var(--dur) ease-in-out both}}
.dark .b1{{background:{V};opacity:.25}} .dark .b2{{background:{LAV};opacity:.10}} .bg .blob{{display:none}}
@keyframes drift1{{to{{transform:translate(110px,60px) scale(1.12)}}}}
@keyframes drift2{{to{{transform:translate(-90px,-70px) scale(1.1)}}}}
.frm{{position:absolute;left:34px;right:34px;top:34px;bottom:34px;border:2px solid rgba(13,8,46,.12);border-radius:36px;animation:frmin .8s cubic-bezier(.16,1,.3,1) .05s both}}
.dark .frm,.bg .frm{{border-color:rgba(244,243,248,.16)}}
@keyframes frmin{{from{{opacity:0;transform:scale(1.04)}}}}
@keyframes fin{{from{{opacity:0}}}}
@keyframes fon{{to{{opacity:1}}}}
.logo{{position:absolute;left:50%;top:92px;margin-left:-90px;width:180px;opacity:.9;animation:fin .6s ease .2s both}}
.sk{{position:absolute;inset:0}}
.zoom{{position:absolute;inset:0;transform-origin:540px 850px;animation:zoomin var(--dur) linear both}}
@keyframes zoomin{{to{{transform:scale(1.03)}}}}
.intro{{position:absolute;inset:0;transform-origin:540px 850px;animation:intro .9s cubic-bezier(.16,1,.3,1) both}}
@keyframes intro{{from{{transform:scale(1.12) rotate(-2deg);filter:blur(6px)}}to{{transform:none;filter:blur(0)}}}}
svg.ln{{position:absolute;left:0;top:0;overflow:visible}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.ob{{position:absolute;left:0;top:0;transform:translate(-50%,-50%)}}
@keyframes popr{{0%{{opacity:0;transform:translate(-50%,-50%) rotate(var(--r)) scale(.9)}}60%{{opacity:1;transform:translate(-50%,-50%) rotate(var(--r)) scale(1.05)}}100%{{opacity:1;transform:translate(-50%,-50%) rotate(var(--r)) scale(1)}}}}
@keyframes popb{{0%{{opacity:0;transform:scale(.9)}}60%{{opacity:1;transform:scale(1.05)}}100%{{opacity:1;transform:scale(1)}}}}
.fl{{animation:float 2.6s ease-in-out infinite alternate}}
@keyframes float{{to{{transform:translateY(-8px) rotate(1deg)}}}}
.ph{{filter:drop-shadow(0 20px 24px rgba(13,8,46,.30)) drop-shadow(0 4px 6px rgba(13,8,46,.16))}}
.dark .ph,.bg .ph{{filter:drop-shadow(0 22px 30px rgba(0,0,0,.7)) brightness(1.08)}}
.stk{{border-radius:50%;background:#FFFFFF;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 30px rgba(13,8,46,.20),0 3px 0 rgba(13,8,46,.05)}}
.stk::after{{content:'';position:absolute;inset:7%;border-radius:50%;border:2px dashed rgba(91,75,255,.25)}}
.tape{{position:absolute;left:50%;top:-4%;width:42%;height:15%;margin-left:-21%;background:rgba(169,159,255,.85);transform:rotate(-6deg);
  clip-path:polygon(0 8%,4% 0,9% 10%,14% 0,20% 9%,80% 6%,86% 0,91% 10%,96% 0,100% 8%,100% 92%,95% 100%,90% 90%,84% 100%,78% 91%,20% 94%,14% 100%,9% 90%,4% 100%,0 92%)}}
.stk svg *{{stroke-dasharray:1 1;stroke-dashoffset:1;animation:draw .7s cubic-bezier(.65,0,.35,1) var(--dd) both}}
.tx{{position:absolute;white-space:nowrap;font-weight:500;color:{INK};line-height:1.08;letter-spacing:-.01em}}
.tx.mk{{font-weight:650;letter-spacing:-.02em}}
.tx.v{{color:{V}}} .dark .tx.v,.bg .tx.v{{color:{LAV}}}
.dark .tx,.bg .tx{{color:#FFFFFF}}
.bg .tx{{text-shadow:0 4px 24px rgba(0,0,0,.45)}}
.wd{{display:inline-block;animation:wup .5s cubic-bezier(.16,1,.3,1) both}}
@keyframes wup{{from{{opacity:0;filter:blur(8px);transform:translateY(.45em)}}to{{opacity:1;filter:blur(0);transform:none}}}}
.lab{{display:inline-block;position:relative;margin:0 .1em;filter:drop-shadow(0 .06em .06em rgba(13,8,46,.28));animation:slap .45s cubic-bezier(.16,1,.3,1) both;transform-origin:50% 60%}}
.lab .pp{{position:absolute;inset:-.1em -.3em -.16em -.3em;background:linear-gradient(176deg,#FFFFFF,#F1F0F7);
  clip-path:polygon(0% 6%,6% 0%,14% 5%,23% 1%,31% 6%,40% 2%,49% 6%,58% 1%,67% 5%,76% 0%,85% 5%,93% 1%,100% 7%,99% 50%,100% 94%,92% 100%,84% 95%,75% 99%,66% 94%,57% 100%,48% 95%,39% 99%,30% 94%,21% 100%,12% 95%,4% 99%,0% 93%,1% 50%)}}
.lab .tw{{position:relative;font-weight:650;color:{INK};white-space:nowrap}}
.lab .ul{{position:absolute;left:0;right:0;bottom:-.06em;height:.09em;background:{V};border-radius:.05em;transform-origin:left;animation:grow .4s cubic-bezier(.4,0,.2,1) both}}
.lab .lt{{display:inline-block;animation:ltin .45s cubic-bezier(.16,1,.3,1) both}}
.dark .lab .tw,.bg .lab .tw{{color:{INK}}}
@keyframes slap{{0%{{opacity:0;transform:rotate(-4deg) scale(1.08)}}100%{{opacity:1;transform:rotate(var(--rt,-2deg)) scale(1)}}}}
@keyframes ltin{{from{{opacity:0;transform:translateY(.22em)}}to{{opacity:1;transform:none}}}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.bdg{{position:absolute;border-radius:50%;background:{V};color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;border:4px solid #fff;box-shadow:0 10px 18px rgba(13,8,46,.25)}}
.bdg.no{{background:{INK}}} .dark .bdg.no,.bg .bdg.no{{background:#E5484D}}
.hr{{position:absolute;height:6px;background:{V};border-radius:3px;transform-origin:left center}}
.dark .hr,.bg .hr{{background:{LAV}}}
.card{{position:absolute;background:#FFFFFF;border-radius:26px;box-shadow:0 22px 40px rgba(13,8,46,.16)}}
.dark .card,.bg .card{{background:rgba(27,21,80,.85);box-shadow:0 22px 40px rgba(0,0,0,.4)}}
.num{{position:absolute;transform:translate(-50%,-50%);font-weight:700;letter-spacing:-.04em;color:{V};line-height:1}}
.dark .num,.bg .num{{color:{LAV}}}
.num.cv{{color:#E5484D}}
.num small{{font-size:.42em;font-weight:500;letter-spacing:0;vertical-align:.95em;margin-right:.06em}}
.note{{position:absolute;left:90px;right:90px;top:150px;text-align:center;font:400 23px/1.35 Lex;color:#4A4660}}
.dark .note,.bg .note{{color:#C9C6DA}}
.note b{{font-weight:700;color:{V};letter-spacing:.12em;text-transform:uppercase;font-size:19px;margin-right:10px}}
.dark .note b,.bg .note b{{color:{LAV}}}
"""

FIT = r"""
Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0))]).then(()=>{
 const T=[...document.querySelectorAll('.sk .tx')];
 T.forEach(e=>{e._x=parseFloat(e.style.left);e._fs=parseFloat(e.style.fontSize);e._l=e.classList.contains('al');
   const maxw=e._l?(1000-e._x):2*Math.min(e._x-70,1010-e._x); const w=e.offsetWidth; if(w>maxw) e.style.fontSize=(e._fs*maxw/w).toFixed(1)+'px';});
 window.READY=true;});
"""

def ink(): return LAV if DARK[0] else V
def _pop(t, rot=0, cls='ob', extra=''):
    return f'class="{cls}" style="--r:{rot}deg;animation:popr .42s cubic-bezier(.3,1.5,.5,1) {t:.3f}s both;{extra}"'
def _rot(x, y): return ((int(x) * 7 + int(y) * 3) % 9 - 4) * .7

def photo(name, x, y, s, t):
    f = os.path.join(PHOTOS, name + '.png'); d = int(s * 1.45)
    return (f'<div {_pop(t, _rot(x, y) * .5, "ob", f"left:{x}px;top:{y}px;width:{d}px;height:{d}px")}>'
            f'<div class="fl" style="position:absolute;inset:0;animation-delay:{-(int(x) % 7) * .3:.1f}s">'
            f'<img class="ph" src="file://{f}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain"></div></div>')

ALIAS = {'cal': 'clock', 'sand': 'clock', 'chart': 'coins', 'receipt': 'doc', 'walk': 'bag', 'family': 'house'}
def icon(name, x, y, s, t):
    name = ALIAS.get(name, name) if not os.path.exists(os.path.join(PHOTOS, name + '.png')) and name not in ICONS else name
    if os.path.exists(os.path.join(PHOTOS, name + '.png')): return photo(name, x, y, s, t)
    d = int(s * 1.08); ic = int(s * .62)
    body = re.sub(r'<(path|rect|circle|line|polyline|polygon|ellipse)\b', r'<\1 pathLength="1"', ICONS[name])
    svg = (f'<svg width="{ic}" height="{ic}" viewBox="0 0 120 120" fill="none" stroke="{INK}" stroke-width="7.5" stroke-linecap="round" '
           f'stroke-linejoin="round" style="--dd:{t + .12:.3f}s">{body}</svg>')
    tape = '<div class="tape"></div>' if (int(x) + int(y)) % 3 else ''
    return (f'<div {_pop(t, _rot(x, y), "ob", f"left:{x}px;top:{y}px;width:{d}px;height:{d}px")}>'
            f'<div class="fl" style="position:absolute;inset:0;animation-delay:{-(int(x) % 7) * .3:.1f}s"><div class="stk" style="position:absolute;inset:0">{svg}</div>{tape}</div></div>')

def text(txt, x, y, size, t, opts=None):
    o = opts or {}
    parts = re.split(r'(\*.+?\*)', txt); units = []
    for p_ in parts:
        if p_.startswith('*') and p_.endswith('*'): units.append(('lab', p_[1:-1]))
        else: units += [('w', w) for w in p_.split()]
    out = []
    for i, (k, w) in enumerate(units):
        d = t + i * .07
        if k == 'lab':
            lts = ''.join(f'<span class="lt" style="animation-delay:{d + .14 + j * .03:.3f}s">{H.escape(ch)}</span>' if ch != ' ' else ' ' for j, ch in enumerate(w))
            rt = ((len(w) * 7) % 5 - 2) * .6 - 1.0
            out.append(f'<span class="lab" style="--rt:{rt:.1f}deg;animation-delay:{d:.3f}s"><span class="pp"></span><span class="tw">{lts}'
                       f'<span class="ul" style="animation-delay:{d + .25 + len(w) * .03:.3f}s"></span></span></span>')
        else:
            out.append(f'<span class="wd" style="animation-delay:{d:.3f}s">{H.escape(w)}</span>')
    cls = 'tx' + (' mk' if o.get('font') == 'marker' else '') + (' v' if o.get('color') == 'v' else '')
    left = o.get('align') == 'left'
    if left: cls += ' al'
    tr = 'translate(0,-50%)' if left else 'translate(-50%,-50%)'
    return f'<div class="{cls}" style="left:{x}px;top:{y}px;font-size:{size}px;transform:{tr}">{" ".join(out)}</div>'

def _line(d, t, dur=.45, sw=5):
    return (f'<svg class="ln" width="1080" height="1920" viewBox="0 0 1080 1920" fill="none" stroke="{ink()}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            + ''.join(f'<path d="{p}" pathLength="1" style="stroke-dasharray:1 1;stroke-dashoffset:1;animation:draw {dur:.2f}s cubic-bezier(.4,0,.2,1) {t + i * dur * .8:.3f}s both"/>' for i, p in enumerate(d)) + '</svg>')

def arrow(x1, y1, x2, y2, t, bend=.18):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; dx, dy = x2 - x1, y2 - y1
    cx, cy = mx - dy * bend, my + dx * bend
    a = math.atan2(y2 - cy, x2 - cx); L = 24
    h1 = (x2 - L * math.cos(a - .5), y2 - L * math.sin(a - .5)); h2 = (x2 - L * math.cos(a + .5), y2 - L * math.sin(a + .5))
    return _line([f'M{x1} {y1} Q{cx:.0f} {cy:.0f} {x2} {y2}', f'M{h1[0]:.0f} {h1[1]:.0f} L{x2} {y2} L{h2[0]:.0f} {h2[1]:.0f}'], t, .4, 5)

def circle(x, y, rx, ry, t):
    return _line([f'M{x - rx} {y} a{rx} {ry} 0 1 0 {2 * rx} 0 a{rx} {ry} 0 1 0 {-2 * rx} 0'], t, .5, 4)

def badge(x, y, s, t, ch, cls=''):
    return (f'<div class="bdg {cls}" style="left:{x - s / 2:.0f}px;top:{y - s / 2:.0f}px;width:{s}px;height:{s}px;font-size:{s * .5:.0f}px;'
            f'animation:popb .4s cubic-bezier(.3,1.5,.5,1) {t:.3f}s both">{ch}</div>')

def hr(x1, x2, y, t):
    return f'<div class="hr" style="left:{x1}px;top:{y}px;width:{x2 - x1}px;animation:grow .3s ease {t:.3f}s both"></div>'

def card(x, y, w, h, t):
    return f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;animation:popb .4s cubic-bezier(.3,1.5,.5,1) {t:.3f}s both"></div>'

def num(txt, x, y, s, t):
    m = re.match(r'(N°|n°)?(.*)', txt)
    pre = f'<small>{m.group(1)}</small>' if m.group(1) else ''
    return f'<div class="num" style="left:{x}px;top:{y}px;font-size:{s}px;animation:popb .5s cubic-bezier(.3,1.5,.5,1) {t:.3f}s both">{pre}{H.escape(m.group(2))}</div>'

def graph(x, y, w, h, t, kind='up'):
    l, b = x - w / 2, y + h / 2; r, tp = x + w / 2, y - h / 2
    axes = [f'M{l} {tp} L{l} {b} L{r} {b}']; n = 7; pts = []
    for i in range(n):
        u = i / (n - 1); X = l + 20 + u * (w - 40)
        if kind == 'up': v = .12 + .76 * u ** 1.4 + (.06 if i % 2 else -.03)
        elif kind == 'down': v = .9 - .78 * u ** 1.2 + (.05 if i % 2 else -.02)
        else: v = .5 + (.32 if i % 2 else -.28) * (1 - .1 * i)
        pts.append((X, b - 14 - v * (h - 28)))
    d = f'M{pts[0][0]:.0f} {pts[0][1]:.0f} ' + ' '.join(f'L{px:.0f} {py:.0f}' for px, py in pts[1:])
    return _line(axes, t, .35, 4) + _line([d], t + .3, .8, 6)

def pie(x, y, r, t, tf, n=7, k=6):
    """Camembert : n parts dessinées en pop, k se remplissent en violet une à une à partir de tf."""
    segs = []
    for i in range(n):
        a0, a1 = -math.pi / 2 + i * 2 * math.pi / n, -math.pi / 2 + (i + 1) * 2 * math.pi / n
        p0 = (x + r * math.cos(a0), y + r * math.sin(a0)); p1 = (x + r * math.cos(a1), y + r * math.sin(a1))
        d = f'M{x} {y} L{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 0 1 {p1[0]:.1f} {p1[1]:.1f} Z'
        fill = (f'<path d="{d}" fill="{V}" style="opacity:0;animation:fon .3s ease {tf + i * .16:.3f}s forwards"/>' if i < k else '')
        segs.append(f'<path d="{d}" fill="#FFFFFF" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + fill)
    return (f'<svg class="ln" width="1080" height="1920" viewBox="0 0 1080 1920" style="transform-origin:{x}px {y}px;'
            f'animation:popb .5s cubic-bezier(.3,1.5,.5,1) {t:.3f}s both;filter:drop-shadow(0 18px 24px rgba(13,8,46,.22))">{"".join(segs)}</svg>')

CNT = []
def count(a, b, x, y, size, t0, t1, suf='', opts=None):
    """Compteur : affiche a, puis défile jusqu'à b entre t0 et t1 (piloté par window.onT)."""
    o = opts or {}; i = len(CNT); CNT.append((a, b, t0, t1))
    cls = 'num' + (' cv' if o.get('color') == 'v' else '')
    return (f'<div class="{cls}" style="left:{x}px;top:{y}px;font-size:{size}px;white-space:nowrap">'
            f'<div style="animation:popb .5s cubic-bezier(.3,1.5,.5,1) {max(0, t0 - .6):.3f}s both"><span id="cnt{i}">{a}</span>{H.escape(suf.replace(' ', '\u202f'))}</div></div>')

def scene(c):
    DARK[0] = bool(c.get('dark')) or bool(c.get('bg')); out = []; CNT.clear()
    for e in c['els']:
        k = e[0]
        if k == 'icon': out.append(icon(*e[1:6]))
        elif k == 'text': out.append(text(*e[1:]))
        elif k == 'arrow': out.append(arrow(*e[1:]))
        elif k == 'cross': out.append(badge(e[1], e[2], max(64, e[3] * .8), e[4], '✕', 'no'))
        elif k == 'check': out.append(badge(e[1], e[2], max(64, e[3] * .8), e[4], '✓'))
        elif k == 'circle': out.append(circle(*e[1:]))
        elif k in ('underline', 'strike'): out.append(hr(e[1], e[2], e[3], e[4]))
        elif k == 'box': out.append(card(*e[1:]))
        elif k == 'graph': out.append(graph(*e[1:]))
        elif k == 'num': out.append(num(*e[1:]))
        elif k == 'pie': out.append(pie(*e[1:]))
        elif k == 'count': out.append(count(*e[1:]))
    out.sort(key=lambda h: 0 if 'class="card"' in h[:40] else 1)
    note = ''
    if c.get('note'):
        tag, txt, t = c['note']
        note = f'<div class="note" style="animation:fin .4s linear {t:.3f}s both"><b>{H.escape(tag)}</b>{H.escape(txt)}</div>'
    dur = c.get('dur', 5)
    return ''.join(out), note, dur

def page(c):
    body, note, dur = scene(c)
    cls = 'bg' if c.get('bg') else ('dark' if c.get('dark') else '')
    logo = f'{BRAND}/wordmark_white.png' if cls else f'{BRAND}/wordmark_navy.png'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">'
            f'<div style="--dur:{dur:.2f}s;position:absolute;inset:0"><div class="blob b1"></div><div class="blob b2"></div><div class="dots"></div></div>'
            f'<div class="grain"></div><div class="frm"></div><img class="logo" src="file://{logo}">'
            f'<div class="sk"><div class="zoom" style="--dur:{dur:.2f}s"><div class="intro">{body}</div></div></div>{note}'
            f'<i id="m"></i><script>{FIT}{cnt_js()}</script></body></html>')

def cnt_js():
    if not CNT: return ''
    js = ','.join(f'[{a},{b},{t0},{t1}]' for a, b, t0, t1 in CNT)
    return ('const CN=[' + js + '];window.onT=t=>{CN.forEach((c,i)=>{let u=Math.min(1,Math.max(0,(t-c[2])/(c[3]-c[2])));'
            'u=1-Math.pow(1-u,3);document.getElementById("cnt"+i).textContent=Math.round(c[0]+(c[1]-c[0])*u);});};')

def events(c, t0): return []
