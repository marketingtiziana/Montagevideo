"""Génère les graphismes (HTML/CSS animés) puis les rend en séquences PNG (Playwright).

usage : python3 gfx.py [id ...]   (sans argument : tous)
Les pages HTML sont dans build/gfx/<id>/index.html, les images dans build/gfx/<id>/f0000.png ...
"""
import json, os, sys, html, subprocess, shutil
from timeline import G, FPS, TITLE_DUR, END_DUR, HERE, CHAP_WORD, HUD_LABELS
from plan import build_clips, src2out_near

ASSETS = os.environ.get('V6_ASSETS', os.path.join(HERE, 'assets'))   # polices, libs carto, captures
OUT = os.path.join(HERE, 'build', 'gfx')
VIDEO_BOX = (72, 150, 1152, 648)      # x, y, w, h de la vignette vidéo en mode SPLIT
E = html.escape

def esc(t):  # échappe + insécables typographiques françaises
    t = E(t).replace('&#x27;', '’')
    for p in [' :', ' ;', ' ?', ' !', ' %', ' €', '« ', ' »']:
        t = t.replace(p, p.replace(' ', ' '))
    return t

# ----------------------------------------------------------------------------- timing
CLIPS, TOTAL_F = build_clips()

SNAP_FULL = 1.2   # deux plein écran à moins de 1,2 s : on les colle (pas de flash caméra muet entre les deux)

def span(g):
    """Fenêtre de sortie [début, fin] (s) d'un graphisme, plein écran voisins collés."""
    a, b = span_raw(g)
    if g['kind'] == 'FULL':
        for h in G:
            if h is g or h['kind'] != 'FULL': continue
            ha, _ = span_raw(h)
            if b - 0.05 < ha <= b + SNAP_FULL: b = ha
    return a, b

def span_raw(g):
    """Fenêtre de sortie brute [début, fin] (s) d'un graphisme."""
    if g['id'] == 'title':
        c = [c for c in CLIPS if c['kind'] == 'title'][0]; return c['o_f'] / FPS, (c['o_f'] + c['n_f']) / FPS
    if g['id'] == 'endcard':
        c = [c for c in CLIPS if c['kind'] == 'end'][0]
        return c['o_f'] / FPS - 0.2, (c['o_f'] + c['n_f']) / FPS
    a = src2out_near(g['src'][0], CLIPS, True); b = src2out_near(g['src'][1], CLIPS, False)
    return round(a * FPS) / FPS, round(b * FPS) / FPS

def rel(g, t):
    a, _ = span(g)
    return max(0.0, src2out_near(t, CLIPS, True) - a)

def chapter_of(g):
    a = g['src'][0] if 'src' in g else 0
    lab = "Introduction"
    for h in G:
        if h['tpl'] == 'chapter' and h['src'][0] <= a: lab = f"{CHAP_WORD} {h['n']} · {h['title']}"
    return lab

def adjacent_split(g):
    """(précédent collé, suivant collé) : pas d'animation d'entrée/sortie entre deux SPLIT contigus."""
    a, b = span(g); prev = nxt = False
    for h in G:
        if h is g or h['kind'] not in ('SPLIT', 'FULL') or (h['kind'] == 'FULL') != (g['kind'] == 'FULL'): continue
        ha, hb = span(h)
        if abs(hb - a) < 0.12: prev = True
        if abs(ha - b) < 0.12: nxt = True
    return prev, nxt

# ----------------------------------------------------------------------------- page skeleton
def page(body, css="", dur=5.0, js=""):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="{ASSETS}/base.css">
<style>{css}</style></head><body>{body}
<script>window.DUR={dur};{js}</script></body></html>"""

def A(name, d, dur=0.7, ease="var(--ease)"):
    return f"animation:{name} {dur}s {ease} {d:.2f}s both;"

def A2(*anims):
    """Plusieurs animations sur un même élément : A2((nom, délai, durée[, easing]), ...)."""
    parts = [f"{a[0]} {a[2]}s {a[3] if len(a) > 3 else 'var(--ease)'} {a[1]:.2f}s both" for a in anims]
    return "animation:" + ", ".join(parts) + ";"

def ROW(d):  # entrée d'une ligne d'info : glissé rebondi + surbrillance qui s'estompe
    return A2(("slideR", d, .5, "var(--spring)"), ("flash", d, 1.8))

BRAND = os.path.join(ASSETS, 'brand')

def out_anim(dur, length=0.4):
    return f"animation:fadeAll {length}s var(--easeIn) {max(0, dur-length):.2f}s forwards;"

PAPER_CSS = """
.paper{position:absolute;inset:0;background:var(--ivory)}
.paper:after{content:"";position:absolute;inset:0;opacity:.35;mix-blend-mode:multiply;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0.2  0 0 0 0 0.18  0 0 0 0 0.15  0 0 0 .09 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}
.ink{position:absolute;inset:0;background:radial-gradient(120% 90% at 30% 35%,#1B1550 0%,#0D082E 55%,#07041A 100%)}
@keyframes fadeAll{to{opacity:0}}
@keyframes flash{0%{background-color:rgba(91,75,255,.16)}100%{background-color:rgba(91,75,255,0)}}
.bug{position:absolute;right:70px;top:70px;width:44px;height:44px}
"""

# ----------------------------------------------------------------------------- SPLIT frame
def split_frame(g, inner, inner_css=""):
    a, b = span(g); dur = b - a
    prev, nxt = adjacent_split(g)
    x, y, w, h = VIDEO_BOX
    d0 = 0.0 if prev else 0.35
    outst = "" if nxt else out_anim(dur, 0.4)
    css = PAPER_CSS + f"""
.vbox{{position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px;
  box-shadow:0 30px 60px -28px rgba(13,8,46,.45),0 0 0 1px rgba(13,8,46,.08);background:#0D082E;{'' if prev else A('fade', 0.25, 0.35)}}}
.chap{{position:absolute;left:{x}px;top:88px;font:600 19px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--slate);{A('fade', d0, .6)}}}
.chap b{{color:var(--gold);font-weight:700}}
.panel{{position:absolute;left:1290px;top:{y}px;width:560px;height:{h}px;display:flex;flex-direction:column;{outst}}}
.ptitle{{font:600 40px/1.12 var(--serif);color:var(--ink);margin:0 0 26px;letter-spacing:-.01em}}
.prule{{height:2px;width:72px;background:var(--gold);transform-origin:left;margin:0 0 26px}}
.note{{margin-top:auto;font:400 17px/1.35 var(--sans);color:var(--slate)}}
{inner_css}"""
    lab = chapter_of(g)
    parts = lab.split(' · ', 1)
    chap = f"<b>{esc(parts[0])}</b>{(' · ' + esc(parts[1])) if len(parts) > 1 else ''}"
    body = f"""<div class="paper"></div><div class="chap">{chap}</div><div class="vbox"></div>
<div class="panel">{inner}</div><img class="bug" src="{BRAND}/icon_navy.png" style="{A('fade', d0, .6)}">"""
    return page(body, css, dur)

def ptitle(g, text, d):
    return (f'<div class="ptitle" style="{A("fadeUp", d, .8)}">{esc(text)}</div>'
            f'<div class="prule" style="{A("grow", d + .15, .7)}"></div>')

LIST_CSS = """
.row{display:flex;gap:18px;align-items:flex-start;padding:15px 0;border-top:1px solid var(--rule)}
.row:last-of-type{border-bottom:1px solid var(--rule)}
.rn{font:500 30px/1 var(--serif);color:var(--gold);min-width:44px;font-feature-settings:"lnum"}
.rt{font:500 27px/1.28 var(--sans);color:var(--ink)}
.rdot{width:10px;height:10px;border-radius:50%;background:var(--gold);margin-top:11px;flex:none}
.hot{position:relative}
.hot:before{content:"";position:absolute;left:-22px;top:12px;bottom:12px;width:4px;background:var(--gold)}
.tag{display:inline-block;margin-top:8px;font:700 15px/1 var(--sans);letter-spacing:.16em;text-transform:uppercase;color:#fff;background:var(--gold);padding:7px 10px;border-radius:3px}
.punch{margin-top:22px;padding:20px 22px;background:var(--ink);color:var(--ivory);border-radius:8px;font:400 28px/1.3 var(--serif)}
.punch b{color:var(--gold2);font-weight:500}
.foot{margin-top:20px;font:500 24px/1.3 var(--serif);color:var(--ink)}
.ref{display:inline-block;font:600 15px/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--slate);border:1px solid var(--rule);padding:7px 9px;border-radius:3px;margin-bottom:14px}
"""

def t_steps(g):
    d = lambda t: max(0.45, rel(g, t))
    items = ""
    for i, (txt, t) in enumerate(g['items']):
        lead = f'<div class="rn">{i+1:02d}</div>' if g.get('numbered', True) else '<div class="rdot"></div>'
        items += f'<div class="row" style="{ROW(d(t))}">{lead}<div class="rt">{esc(txt)}</div></div>'
    extra = ""
    if g.get('ref'): extra = f'<div><span class="ref" style="{A("fade", .9, .6)}">{esc(g["ref"])}</span></div>'
    if g.get('punch'):
        txt, t = g['punch']
        extra2 = f'<div class="punch" style="{A("fadeUp", d(t), .7)}">{esc(txt)}</div>'
    else: extra2 = ""
    foot = f'<div class="foot" style="{A("fadeUp", d(g["foot"][1]), .7)}">{esc(g["foot"][0])}</div>' if g.get('foot') else ""
    note = f'<div class="note" style="{A("fade", 1.2, .8)}">{esc(g["note"])}</div>' if g.get('note') else ""
    return split_frame(g, ptitle(g, g['title'], .45) + extra + items + extra2 + foot + note, LIST_CSS)

def t_roadmap(g):
    d = lambda t: max(0.45, rel(g, t))
    rows = ""
    for i, s in enumerate(g['steps']):
        hot = i == g.get('hot')
        tag = f'<div><span class="tag" style="{A("fade", d(g["at"][i]) + .5, .5)}">{esc(g["hot_label"])}</span></div>' if hot else ""
        rows += (f'<div class="row{" hot" if hot else ""}" style="{ROW(d(g["at"][i]))}">'
                 f'<div class="rn">{i+1:02d}</div><div><div class="rt">{esc(s)}</div>{tag}</div></div>')
    sub = f'<div style="font:500 22px/1 var(--sans);color:var(--slate);margin:-10px 0 22px;{A("fade", .9, .6)}">{esc(g["sub"])}</div>'
    return split_frame(g, ptitle(g, g['title'], .45) + sub + rows, LIST_CSS)

COL_CSS = LIST_CSS + """
.blk{padding:18px 0 14px;border-top:1px solid var(--rule)}
.bh{font:700 17px/1 var(--sans);letter-spacing:.18em;text-transform:uppercase;color:var(--gold);margin-bottom:12px}
.bi{font:500 25px/1.3 var(--sans);color:var(--ink);padding:5px 0 5px 22px;position:relative}
.bi:before{content:"";position:absolute;left:0;top:16px;width:9px;height:2px;background:var(--gold)}
.verdict{font:500 30px/1.15 var(--serif);margin:2px 0 8px}
.warn .verdict{color:var(--warn)} .ok .verdict{color:var(--ok)} .gold .verdict{color:var(--ink)}
.warn .bh{color:var(--warn)} .ok .bh{color:var(--ok)}
"""

def t_twocol(g):
    d = lambda t: max(0.45, rel(g, t))
    out = ptitle(g, g['title'], .45)
    for c in g['cols']:
        out += f'<div class="blk" style="{A("fadeUp", d(c["at"]), .6)}"><div class="bh">{esc(c["h"])}</div>'
        for txt, t in c['items']: out += f'<div class="bi" style="{ROW(d(t))}">{esc(txt)}</div>'
        out += '</div>'
    return split_frame(g, out, COL_CSS)

def t_verdict(g):
    d = lambda t: max(0.45, rel(g, t))
    out = ptitle(g, g['title'], .45)
    for side in ('left', 'right'):
        c = g[side]
        out += (f'<div class="blk {c["tone"]}" style="{A("fadeUp", d(c["at"]), .6)}"><div class="bh">{esc(c["h"])}</div>'
                f'<div class="verdict" style="{A("fadeUp", d(c["vat"]), .6)}">{esc(c["verdict"])}</div>')
        for txt, t in c['items']: out += f'<div class="bi" style="{ROW(d(t))}">{esc(txt)}</div>'
        out += '</div>'
    out += f'<div class="foot" style="{A("fadeUp", d(g["foot_at"]), .7)}">{esc(g["foot"])}</div>'
    if g.get('note'): out += f'<div class="note" style="{A("fade", 1.4, .8)}">{esc(g["note"])}</div>'
    return split_frame(g, out, COL_CSS)

def t_compare(g):
    d = lambda t: max(0.45, rel(g, t))
    out = ptitle(g, g['title'], .45)
    for side in ('left', 'right'):
        c = g[side]
        out += f'<div class="blk {c["tone"]}" style="{A("fadeUp", d(c["at"]), .6)}"><div class="bh">{esc(c["h"])}</div>'
        for txt, t in c['rows']: out += f'<div class="bi" style="{ROW(d(t))}">{esc(txt)}</div>'
        out += '</div>'
    for txt, t in g.get('foot', []):
        out += f'<div class="foot" style="font-size:22px;margin-top:14px;{A("fadeUp", d(t), .7)}">{esc(txt)}</div>'
    if g.get('note'): out += f'<div class="note" style="{A("fade", 1.4, .8)}">{esc(g["note"])}</div>'
    return split_frame(g, out, COL_CSS.replace('font:500 30px/1.15', 'font:500 27px/1.15').replace('.bi{font:500 25px', '.bi{font:500 23px'))

def t_rule(g):
    d = lambda t: max(0.45, rel(g, t))
    css = LIST_CSS + """
.rr{display:flex;gap:26px;align-items:center;padding:20px 0;border-top:1px solid var(--rule)}
.rr:last-of-type{border-bottom:1px solid var(--rule)}
.big{font:600 100px/0.9 var(--serif);color:var(--gold);min-width:120px;text-align:center}
.rh{font:600 28px/1.2 var(--sans);color:var(--ink)} .rs{font:400 21px/1.35 var(--sans);color:var(--slate);margin-top:6px}
"""
    out = ptitle(g, g['title'], .45)
    for n, h, s, t in g['rows']:
        out += (f'<div class="rr" style="{ROW(d(t))}"><div class="big">{n}</div>'
                f'<div><div class="rh">{esc(h)}</div><div class="rs">{esc(s)}</div></div></div>')
    return split_frame(g, out, css)

def t_statement(g):
    a, b = span(g); dur = b - a
    d = lambda t: max(0.45, rel(g, t))
    css = """.st1{font:400 54px/1.1 var(--serif);color:var(--ink);letter-spacing:-.015em}
.st2{font:600 54px/1.1 var(--serif);color:var(--warn);letter-spacing:-.015em;margin-top:10px}
.neq{font:300 120px/1 var(--serif);color:var(--gold);margin:6px 0 4px}"""
    out = (f'<div class="kicker" style="margin-bottom:26px;{A("fade", .4, .6)}">{esc(g["kicker"].split(" · ")[0])}</div>'
           f'<div class="st1" style="{A("fadeUp", d(g["tat"]), .8)}">{esc(g["title"])}</div>'
           f'<div class="neq" style="{A("fade", d(g["t2at"]) - .1, .5)}">≠</div>'
           f'<div class="st2" style="{A("fadeUp", d(g["t2at"]), .8)}">{esc(g["title2"])}</div>')
    return split_frame(g, '<div style="margin-top:60px">' + out + '</div>', css)

# ----------------------------------------------------------------------------- FULL
def t_title(g):
    a, b = span(g); dur = b - a
    css = PAPER_CSS + f"""
.wrap{{position:absolute;left:200px;top:340px;width:1400px;{out_anim(dur, .45)}}}
.t{{font:500 92px/1.04 var(--serif);color:var(--ivory);letter-spacing:-.02em;{A("fadeUp", .35, 1.1)}}}
.k{{{A("fade", .15, .8)};margin-bottom:34px}}
.r{{height:2px;width:120px;background:var(--gold);transform-origin:left;margin-top:42px;{A("grow", .8, .9)}}}
.sig{{position:absolute;left:200px;bottom:120px;font:500 20px/1 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:rgba(245,240,232,.55);{A("fade", 1.0, .8)}{out_anim(dur, .45)}}}"""
    body = f'<div class="ink"></div><div class="wrap"><div class="kicker k">{esc(g["kicker"])}</div><div class="t">{esc(g["title"]).replace("t'expatrier ", "t'expatrier<br>").replace("t&#x27;expatrier ", "t&#x27;expatrier<br>")}</div><div class="r"></div></div><div class="sig">Tiziana</div>'
    return page(body, css, dur)

def t_chapter(g):
    a, b = span(g); dur = b - a
    dots = "".join(f'<div class="dot{" on" if i+1 == g["n"] else (" done" if i+1 < g["n"] else "")}"></div>' for i in range(5))
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .3)}}}
.all.o{{{out_anim(dur, .35)}}}
.num{{position:absolute;left:180px;top:250px;font:600 340px/0.8 var(--serif);color:var(--gold);{A("fadeUp", .1, 1.0)}}}
.txt{{position:absolute;left:720px;top:300px;width:1050px}}
.k{{{A("fade", .25, .7)}margin-bottom:30px}}
.t{{font:500 80px/1.06 var(--serif);color:var(--ink);letter-spacing:-.02em;{A("fadeUp", .35, .9)}}}
.r{{height:2px;width:100px;background:var(--gold);transform-origin:left;margin-top:40px;{A("grow", .7, .8)}}}
.prog{{position:absolute;left:720px;top:820px;display:flex;gap:14px;{A("fade", .6, .7)}}}
.dot{{width:64px;height:4px;background:var(--rule)}} .dot.done{{background:rgba(91,75,255,.45)}} .dot.on{{background:var(--gold)}}"""
    body = f"""<div class="all o"><div class="all"><div class="paper"></div><div class="num">0{g['n']}</div>
<div class="txt"><div class="kicker k">Étape {g['n']} sur 5</div><div class="t">{esc(g['title'])}</div><div class="r"></div></div>
<div class="prog">{dots}</div></div></div>"""
    return page(body, css, dur)

def t_recap(g):
    a, b = span(g); dur = b - a
    d = lambda t: max(0.5, rel(g, t))
    rows = ""
    for i, s in enumerate(g['steps']):
        hot = i == g.get('hot')
        tag = f'<span class="tag" style="margin-left:18px;vertical-align:middle;{A("fade", d(g["at"][i]) + .5, .5)}">{esc(g["hot_label"])}</span>' if hot else ""
        rows += (f'<div class="row{" hot" if hot else ""}" style="{ROW(d(g["at"][i]))}"><div class="rn">{i+1:02d}</div>'
                 f'<div class="rt" style="font-size:36px">{esc(s)}{tag}</div></div>')
    css = PAPER_CSS + LIST_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .35)}}} .o{{{out_anim(dur, .4)}}}
.wrap{{position:absolute;left:240px;top:150px;width:1440px}}
.row{{padding:22px 0}} .rn{{font-size:40px;min-width:80px}}
.h{{font:600 66px/1 var(--serif);color:var(--ink);margin-bottom:22px;{A("fadeUp", .2, .8)}}}"""
    body = f'<div class="all o"><div class="all"><div class="paper"></div><div class="wrap"><div class="kicker" style="margin-bottom:22px;{A("fade", .1, .6)}">En résumé</div><div class="h">{esc(g["title"])}</div>{rows}</div></div></div>'
    return page(body, css, dur)

CITIES = {"Paris": (2.35, 48.86), "Bali": (115.19, -8.41), "Bangkok": (100.5, 13.75), "Dubaï": (55.27, 25.2),
          "Singapour": (103.82, 1.35), "Suisse": (7.45, 46.95)}

def t_map(g):
    a, b = span(g); dur = b - a
    fams = []
    for i, (name, cities, t) in enumerate(g['families']):
        on = g['focus'] is None or g['focus'] == i
        at = rel(g, t) if t is not None else (0.6 + 0.35 * i if g['focus'] is None else 0.3)
        if g['focus'] is None and t is None: at = rel(g, g.get('intro_at', g['src'][0])) + 0.4 * i + 0.3
        fams.append(dict(name=name, cities=cities, at=at, on=on))
    js = f"""
const FAMS={json.dumps(fams, ensure_ascii=False)}; const C={json.dumps(CITIES)};
(async()=>{{
 const topo=window.TOPO;
 const land=topojson.feature(topo,topo.objects.countries);
 const pts={{type:'MultiPoint',coordinates:Object.values(C).concat([[-8,58],[128,-14]])}};
 const proj=d3.geoNaturalEarth1().rotate([-58,0]).fitExtent([[640,290],[1840,1010]],pts);
 const path=d3.geoPath(proj); const svg=document.getElementById('m');
 let s='';
 for(const f of land.features){{ const fr=f.id==='250'; const ch=f.id==='756';
   s+=`<path d="${{path(f)}}" class="${{fr?'fr':(ch?'ch':'c')}}"/>`; }}
 const P=n=>proj(C[n]);
 const [px,py]=P('Paris');
 FAMS.forEach((fm,i)=>{{ fm.cities.forEach((cn,j)=>{{ const [x,y]=P(cn);
   const mx=(px+x)/2, my=Math.min(py,y)-120-40*j;
   const dd=`M${{px}},${{py}} Q${{mx}},${{my}} ${{x}},${{y}}`;
   const len=Math.hypot(x-px,y-py)*1.25;
   const op=fm.on?1:.22, del=fm.at+0.12*j;
   s+=`<path d="${{dd}}" class="arc" style="opacity:${{op}};stroke-dasharray:${{len}};stroke-dashoffset:${{len}};animation:draw 1.1s var(--ease) ${{del}}s forwards"/>`;
   s+=`<circle cx="${{x}}" cy="${{y}}" r="9" class="pin" style="opacity:0;animation:pin .5s var(--ease) ${{del+0.8}}s forwards;--o:${{op}}"/>`;
   s+=`<text x="${{x+16}}" y="${{y+8}}" class="lab" style="opacity:0;animation:pin .5s var(--ease) ${{del+0.9}}s forwards;--o:${{op}}">${{cn}}</text>`;
 }}); }});
 s+=`<circle cx="${{px}}" cy="${{py}}" r="10" class="home"/><text x="${{px-18}}" y="${{py-20}}" text-anchor="end" class="lab home-l">Paris</text>`;
 svg.innerHTML=s;
 const leg=document.getElementById('leg');
 leg.innerHTML=FAMS.map((fm,i)=>`<div class="lg ${{fm.on?'on':''}}" style="animation:fadeUp .6s var(--ease) ${{fm.at}}s both"><span>0${{i+1}}</span>${{fm.name}}</div>`).join('');
 window.READY=true;
}})();"""
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .4)}}} .o{{{out_anim(dur, .4)}}}
svg{{position:absolute;inset:0}}
.c{{fill:rgba(245,240,232,.09);stroke:rgba(245,240,232,.16);stroke-width:.6}}
.fr{{fill:rgba(91,75,255,.75);stroke:none}} .ch{{fill:rgba(245,240,232,.22)}}
.arc{{fill:none;stroke:var(--gold2);stroke-width:2.2}}
.pin{{fill:var(--gold2);stroke:#0D082E;stroke-width:3}} .home{{fill:var(--ivory);stroke:var(--gold);stroke-width:4}}
.lab{{font:600 24px var(--sans);fill:var(--ivory);letter-spacing:.02em}} .home-l{{fill:var(--gold2)}}
@keyframes draw{{to{{stroke-dashoffset:0}}}} @keyframes pin{{to{{opacity:var(--o,1)}}}}
.hd{{position:absolute;left:110px;top:96px}}
.hd .t{{font:500 58px/1.05 var(--serif);color:var(--ivory);margin-top:18px;{A("fadeUp", .25, .8)}}}
#leg{{position:absolute;left:110px;top:260px;display:flex;flex-direction:column;gap:14px}}
.lg{{font:500 26px/1 var(--sans);color:rgba(245,240,232,.38)}} .lg.on{{color:var(--ivory)}}
.lg span{{font:500 22px var(--serif);color:var(--gold);margin-right:14px}}"""
    head = "Les grandes familles de destination" if g['focus'] is None else f"Famille {g['focus']+1} · {g['families'][g['focus']][0]}"
    body = f'<div class="all o"><div class="all"><div class="ink"></div><svg id="m" viewBox="0 0 1920 1080"></svg><div class="hd"><div class="kicker" style="{A("fade", .1, .6)}">Étape 2</div><div class="t">{esc(head)}</div></div><div id="leg"></div></div></div>'
    scripts = "".join(f'<script src="{ASSETS}/lib/{f}"></script>' for f in ["d3-array.min.js", "d3-geo.min.js", "d3-geo-projection.min.js", "topojson-client.min.js", "countries-50m.js"])
    return page(body + scripts, css, dur, js)

SHOTS = {"domicile": dict(img="dom_full.png", crop=(420, 640, 2460, 1910),
                          boxes={"intro": (639, 1060, 2238, 1170), "foyer": (639, 1221, 2238, 1353),
                                 "travail": (639, 1557, 2238, 1689), "centre": (639, 1725, 2238, 1857)})}

def t_broll(g):
    a, b = span(g); dur = b - a
    sh = SHOTS[g['shot']]; x0, y0, x1, y1 = sh['crop']
    W = 1400; sc = W / (x1 - x0); H = (y1 - y0) * sc
    marks = ""
    for key, t in g['marks']:
        bx0, by0, bx1, by1 = sh['boxes'][key]
        l, tp, w, h = (bx0 - x0) * sc, (by0 - y0) * sc, (bx1 - bx0) * sc, (by1 - by0) * sc
        style = "border-bottom:5px solid var(--gold);" if key == 'intro' else "border:4px solid var(--gold);background:rgba(169,159,255,.16);border-radius:4px;"
        marks += f'<div class="mk" style="left:{l-8:.0f}px;top:{tp-6:.0f}px;width:{w+16:.0f}px;height:{h+12:.0f}px;{style}{A("wipeIn", rel(g, t), .55)}"></div>'
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .35)}}} .o{{{out_anim(dur, .35)}}}
.win{{position:absolute;left:{(1920-W)/2:.0f}px;top:96px;width:{W}px;height:{min(H, 880):.0f}px;overflow:hidden;border-radius:12px;
  box-shadow:0 40px 90px -30px rgba(0,0,0,.6);background:#fff;transform-origin:50% 30%;animation:push {dur:.2f}s linear both}}
.bar{{height:42px;background:#EDEAE4;display:flex;align-items:center;gap:9px;padding:0 18px}}
.bar i{{width:12px;height:12px;border-radius:50%;background:#CFC9BF;display:block}}
.bar span{{margin-left:16px;font:500 17px var(--sans);color:#6A7789;background:#fff;padding:6px 14px;border-radius:6px}}
.shot{{position:relative;width:{W}px;height:{H:.0f}px;background:url('{ASSETS}/{sh['img']}') no-repeat;background-size:{2880*sc:.0f}px auto;background-position:{-x0*sc:.0f}px {-y0*sc:.0f}px}}
.mk{{position:absolute}}
@keyframes push{{from{{transform:scale(1)}}to{{transform:scale(1.045)}}}}
.src{{position:absolute;left:{(1920-W)/2:.0f}px;bottom:44px;font:500 17px var(--sans);color:rgba(245,240,232,.7);{A("fade", .5, .6)}}}"""
    body = f'<div class="all o"><div class="all"><div class="ink"></div><div class="win"><div class="bar"><i></i><i></i><i></i><span>service-public.gouv.fr</span></div><div class="shot">{marks}</div></div><div class="src">{esc(g["source"])}</div></div></div>'
    return page(body, css, dur)

def t_coin(g):
    a, b = span(g); dur = b - a
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .35)}}} .o{{{out_anim(dur, .4)}}}
.coin{{position:absolute;left:660px;top:150px;width:600px;height:600px;border-radius:50%;
 background:radial-gradient(circle at 35% 30%,#8F84FF,#5B4BFF 55%,#2A1F8F);box-shadow:0 40px 80px -30px rgba(0,0,0,.6),inset 0 0 0 14px rgba(255,255,255,.12);{A("fadeUp", .1, .9)}}}
.half{{position:absolute;top:0;bottom:0;width:50%;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 46px;
 font:500 34px/1.15 var(--serif);color:#0D082E}}
.l{{left:0}} .r{{right:0}} .sep{{position:absolute;left:299px;top:70px;bottom:70px;width:2px;background:rgba(13,8,46,.35);transform-origin:top;{A("growY", .6, .7)}}}
.half{{{A("fade", .8, .6)}}}
.lines{{position:absolute;left:0;right:0;top:810px;text-align:center}}
.l1{{font:500 50px/1.1 var(--serif);color:var(--ivory)}}
.l2{{font:500 40px/1.1 var(--serif);color:var(--gold2);margin-top:18px}}"""
    body = (f'<div class="all o"><div class="all"><div class="ink"></div><div class="coin"><div class="half l">{esc(g["a"])}</div><div class="sep"></div><div class="half r">{esc(g["b"])}</div></div>'
            f'<div class="lines"><div class="l1" style="{A("fadeUp", rel(g, g["l1"][1]) + .2, .8)}">{esc(g["l1"][0])}</div>'
            f'<div class="l2" style="{A("fadeUp", rel(g, g["l2"][1]), .8)}">{esc(g["l2"][0])}</div></div></div></div>')
    return page(body, css, dur)

def t_endcard(g):
    a, b = span(g); dur = b - a
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .8)}}}
.l{{position:absolute;left:0;right:0;top:120px;text-align:center;font:500 54px/1.1 var(--serif);color:var(--ivory);{A("fadeUp", .6, 1)}}}
.r{{position:absolute;left:910px;top:236px;width:100px;height:2px;background:var(--gold);transform-origin:center;{A("grow", 1.1, .8)}}}
.box{{position:absolute;top:380px;width:640px;height:360px;border:1px solid rgba(245,240,232,.18);border-radius:10px;{A("fade", 1.6, .8)}}}
.circ{{position:absolute;left:870px;top:800px;width:180px;height:180px;border-radius:50%;border:1px solid rgba(245,240,232,.18);{A("fade", 1.8, .8)}}}
.sig{{position:absolute;left:0;right:0;bottom:42px;text-align:center;font:500 18px/1 var(--sans);letter-spacing:.26em;text-transform:uppercase;color:rgba(245,240,232,.45);{A("fade", 2.0, .8)}}}"""
    body = f'<div class="all"><div class="ink"></div><div class="l">{esc(g["line"])}</div><div class="r"></div><div class="box" style="left:250px"></div><div class="box" style="left:1030px"></div><div class="circ"></div><div class="sig">Tiziana</div></div>'
    return page(body, css, dur)

# ----------------------------------------------------------------------------- CARD / LT
CARD_CSS = PAPER_CSS + """
.card{position:absolute;left:1340px;top:200px;width:500px;padding:34px 36px 32px;background:rgba(13,8,46,.93);color:var(--ivory);
  border-radius:10px;box-shadow:0 30px 60px -25px rgba(0,0,0,.55)}
.card .kicker{margin-bottom:16px}
.ct{font:600 34px/1.15 var(--serif);color:var(--ivory)}
.cs{font:400 23px/1.35 var(--sans);color:rgba(245,240,232,.78);margin-top:14px}
.ci{display:flex;gap:14px;align-items:center;padding:12px 0;border-top:1px solid rgba(245,240,232,.12);font:500 25px/1.25 var(--sans)}
.ck{width:26px;height:26px;border-radius:50%;border:2px solid var(--gold2);flex:none;position:relative}
.ck:after{content:"";position:absolute;left:7px;top:3px;width:7px;height:12px;border:solid var(--gold2);border-width:0 2.5px 2.5px 0;transform:rotate(45deg)}
.chip{display:inline-block;margin:8px 8px 0 0;padding:10px 14px;border:1px solid rgba(169,159,255,.6);border-radius:30px;font:500 21px/1 var(--sans);color:var(--gold2)}
.qm{font:300 120px/0.6 var(--serif);color:var(--gold);height:52px}
.qt{font:400 34px/1.25 var(--serif);color:var(--ivory)}
.bigs{font:600 88px/1 var(--serif);color:var(--gold2);margin-top:4px}
.wbar{position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--warn);border-radius:10px 0 0 10px}
.btn{display:inline-flex;align-items:center;gap:10px;margin-top:22px;padding:14px 20px;background:var(--gold);color:#0D082E;border-radius:6px;font:700 20px/1 var(--sans);letter-spacing:.06em;text-transform:uppercase}
"""

def card_page(g, inner, top=200):
    a, b = span(g); dur = b - a
    css = CARD_CSS + f".card{{top:{top}px;{A('slideR', 0.05, .7)}}} .o{{{out_anim(dur, .4)}}}"
    return page(f'<div class="o"><div class="card">{inner}</div></div>', css, dur)

def t_quote(g):
    return card_page(g, f'<div class="qm" style="{A("fade", .2, .6)}">“</div><div class="qt" style="{A("fadeUp", .3, .8)}">{esc(g["text"])}</div>', 240)

def t_checklist(g):
    d = lambda t: max(0.5, rel(g, t))
    items = "".join(f'<div class="ci" style="{ROW(d(t))}"><div class="ck"></div>{esc(x)}</div>' for x, t in g['items'])
    return card_page(g, f'<div class="kicker">Sur place, vérifie</div><div class="ct" style="margin-bottom:16px">{esc(g["title"])}</div>{items}')

def t_stat(g):
    return card_page(g, f'<div class="kicker">{esc(g["kicker"])}</div><div class="bigs" style="{A("fadeUp", .4, .8)}">{esc(g["big"])}</div>'
                        f'<div class="cs" style="{A("fade", .7, .6)}">{esc(g["sub"])}</div>'
                        f'<div class="cs" style="color:var(--ivory);font-family:var(--serif);font-size:27px;border-top:1px solid rgba(245,240,232,.14);padding-top:16px;margin-top:20px;{A("fadeUp", rel(g, g["at2"]), .7)}">{esc(g["line2"])}</div>')

def t_chips(g):
    d = lambda t: max(0.5, rel(g, t))
    chips = "".join(f'<span class="chip" style="{A("fadeUp", d(t), .5)}">{esc(x)}</span>' for x, t in g['chips'])
    return card_page(g, f'<div class="kicker">{esc(g["kicker"])}</div><div class="ct">{esc(g["title"])}</div><div style="margin-top:14px">{chips}</div>'
                        f'<div class="cs" style="{A("fadeUp", d(g["foot"][1]), .6)}">{esc(g["foot"][0])}</div>')

def t_warn(g):
    return card_page(g, f'<div class="wbar"></div><div class="kicker" style="color:#FF8A8E">{esc(g["kicker"])}</div><div class="ct">{esc(g["title"])}</div>'
                        f'<div class="cs" style="{A("fade", .6, .6)}">{esc(g["sub"])}</div>'
                        f'<div class="cs" style="color:var(--ivory);font-family:var(--serif);font-size:27px;border-top:1px solid rgba(245,240,232,.14);padding-top:16px;margin-top:20px;{A("fadeUp", rel(g, g["at2"]), .7)}">{esc(g["line2"])}</div>')

def t_cta(g):
    d = lambda t: max(0.5, rel(g, t))
    items = "".join(f'<div class="ci" style="{ROW(d(t))}"><div class="ck"></div>{esc(x)}</div>' for x, t in g['items'])
    return card_page(g, f'<div class="kicker">{esc(g["kicker"])}</div><div class="ct">{esc(g["title"])}</div>'
                        f'<div style="margin-top:16px">{items}</div><div class="btn" style="{A("fadeUp", .8, .6)}">Réserver un appel ↓</div>', 180)

def t_lowerthird(g):
    a, b = span(g); dur = b - a
    css = PAPER_CSS + f"""
.lt{{position:absolute;left:96px;top:760px;display:flex;align-items:stretch;{out_anim(dur, .45)}}}
.bar{{width:5px;background:var(--gold);transform-origin:bottom;{A("growY", .1, .5)}}}
.bx{{background:rgba(13,8,46,.92);padding:20px 30px 20px 24px;{A("wipeIn", .3, .7)}}}
.n{{font:600 40px/1 var(--serif);color:var(--ivory)}}
.r{{font:600 18px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--gold2);margin-top:12px}}"""
    return page(f'<div class="lt"><div class="bar"></div><div class="bx"><div class="n">{esc(g["name"])}</div><div class="r">{esc(g["role"])}</div></div></div>', css, dur)

# ============================================================================= V2 : identité Fynovates + dynamisme
def t_title(g):
    a, b = span(g); dur = b - a
    css = PAPER_CSS + f"""
.bg{{position:absolute;inset:0;background:var(--ink);{A("wipeIn", 0, .45, "cubic-bezier(.7,0,.2,1)")}}}
.grid{{position:absolute;inset:0;opacity:.14;background-image:linear-gradient(rgba(169,159,255,.5) 1px,transparent 1px),linear-gradient(90deg,rgba(169,159,255,.5) 1px,transparent 1px);background-size:96px 96px;{A("fade", .3, 1.2)}}}
.icon{{position:absolute;left:200px;top:250px;width:84px;{A("popIn", .35, .6, "var(--spring)")}}}
.wrap{{position:absolute;left:200px;top:380px;width:1500px}}
.t{{font:600 88px/1.02 var(--serif);color:#fff;letter-spacing:-.025em}}
.t span{{display:inline-block;{''}}}
.k{{margin-bottom:30px;color:var(--gold2);{A("slideL", .45, .5)}}}
.r{{height:6px;width:140px;background:var(--gold);transform-origin:left;margin-top:44px;{A("grow", 1.0, .5)}}}
.wm{{position:absolute;left:200px;bottom:110px;height:30px;{A("fade", 1.1, .6)}}}
.all{{position:absolute;inset:0;{out_anim(dur, .35)}}}"""
    toks = esc(g["title"]).replace("t&#x27;expatrier ", "t&#x27;expatrier <br> ").split(' ')
    tw, d = [], .55
    for w in toks:
        if w == '<br>': tw.append('<br>'); continue
        tw.append(f'<span style="{A("fadeUp", d, .55, "var(--spring)")}">{w}</span> '); d += .07
    body = (f'<div class="all"><div class="bg"></div><div class="grid"></div><img class="icon" src="{BRAND}/icon_white_knockout.png">'
            f'<div class="wrap"><div class="kicker k">{esc(g["kicker"])}</div><div class="t">{"".join(tw)}</div><div class="r"></div></div>'
            f'<img class="wm" src="{BRAND}/wordmark_white.png"></div>')
    return page(body, css, dur)

def t_chapter(g):
    a, b = span(g); dur = b - a
    dots = "".join(f'<div class="dot{" on" if i+1 == g["n"] else (" done" if i+1 < g["n"] else "")}"></div>' for i in range(5))
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;animation:wipeOut .4s cubic-bezier(.7,0,.2,1) {dur-.4:.2f}s forwards}}
@keyframes wipeOut{{to{{clip-path:inset(0 0 0 100%)}}}}
.bg{{position:absolute;inset:0;background:var(--ink);{A("wipeIn", 0, .42, "cubic-bezier(.7,0,.2,1)")}}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:22px;background:var(--gold);{A("wipeIn", 0, .3, "cubic-bezier(.7,0,.2,1)")}}}
.num{{position:absolute;left:170px;top:250px;font:700 380px/0.8 var(--serif);color:var(--gold);letter-spacing:-.04em;{A("slideL", .2, .6, "var(--spring)")}}}
.txt{{position:absolute;left:780px;top:330px;width:1000px}}
.k{{color:var(--gold2);margin-bottom:26px;{A("fade", .35, .4)}}}
.t{{font:600 78px/1.04 var(--serif);color:#fff;letter-spacing:-.025em;{A("fadeUp", .4, .6, "var(--spring)")}}}
.prog{{position:absolute;left:780px;top:800px;display:flex;gap:14px;{A("fade", .6, .5)}}}
.dot{{width:70px;height:6px;background:rgba(255,255,255,.16);border-radius:3px}} .dot.done{{background:rgba(169,159,255,.55)}} .dot.on{{background:var(--gold2);{A("grow", .8, .5)};transform-origin:left}}
.icon{{position:absolute;right:120px;top:110px;width:52px;{A("fade", .5, .5)}}}"""
    body = f"""<div class="all"><div class="bg"></div><div class="bar"></div><div class="num">0{g['n']}</div>
<div class="txt"><div class="kicker k">{esc(CHAP_WORD)} {g['n']} sur 5</div><div class="t">{esc(g['title'])}</div></div>
<div class="prog">{dots}</div><img class="icon" src="{BRAND}/icon_white_knockout.png"></div>"""
    return page(body, css, dur)

def t_lowerthird(g):
    a, b = span(g); dur = b - a
    css = PAPER_CSS + f"""
.lt{{position:absolute;left:96px;top:742px;display:flex;align-items:center;gap:0;{out_anim(dur, .4)}}}
.ic{{width:118px;height:118px;background:#fff;display:flex;align-items:center;justify-content:center;{A("popIn", .05, .5, "var(--spring)")}}}
.ic img{{width:118px}}
.bx{{background:var(--ink);height:118px;padding:0 40px 0 30px;display:flex;flex-direction:column;justify-content:center;{A("wipeIn", .3, .55, "cubic-bezier(.7,0,.2,1)")}}}
.n{{font:600 46px/1 var(--serif);color:#fff;letter-spacing:-.01em;{A("slideL", .45, .5)}}}
.r{{font:600 17px/1 var(--wide);letter-spacing:.14em;text-transform:uppercase;color:var(--gold2);margin-top:14px;{A("slideL", .55, .5)}}}"""
    return page(f'<div class="lt"><div class="ic"><img src="{BRAND}/icon_navy.png"></div><div class="bx"><div class="n">{esc(g["name"])}</div><div class="r">{esc(g["role"])}</div></div></div>', css, dur)

def t_endcard(g):
    a, b = span(g); dur = b - a
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .8)}}}
.bg{{position:absolute;inset:0;background:var(--ink)}}
.l{{position:absolute;left:0;right:0;top:110px;text-align:center;font:500 54px/1.1 var(--serif);color:#fff;letter-spacing:-.015em;{A("fadeUp", .6, .8, "var(--spring)")}}}
.r{{position:absolute;left:900px;top:220px;width:120px;height:5px;background:var(--gold);transform-origin:center;{A("grow", 1.1, .6)}}}
.box{{position:absolute;top:340px;width:640px;height:360px;border:1px solid rgba(255,255,255,.16);border-radius:10px;{A("fade", 1.6, .8)}}}
.circ{{position:absolute;left:870px;top:770px;width:180px;height:180px;border-radius:50%;border:1px solid rgba(255,255,255,.16);{A("fade", 1.8, .8)}}}
.wm{{position:absolute;left:50%;bottom:40px;height:22px;transform:translateX(-50%);opacity:.8;{A("fade", 2.0, .8)}}}"""
    body = f'<div class="all"><div class="bg"></div><div class="l">{esc(g["line"])}</div><div class="r"></div><div class="box" style="left:250px"></div><div class="box" style="left:1030px"></div><div class="circ"></div><img class="wm" src="{BRAND}/wordmark_white.png"></div>'
    return page(body, css, dur)

def t_pop(g):
    """Mot-clé cinétique à côté de l'intervenante (zone droite libre du plan large)."""
    a, b = span(g); dur = b - a
    big = esc(g['big']); sub = esc(g.get('sub', ''))
    count = g.get('count')
    if count:
        big = f'<span class="cnt" data-to="{count[0]}" data-dec="{count[1]}" data-d="{.25:.2f}">{esc(g["big"])}</span>'
    side = g.get('side', 'R')
    x = 1300 if side == 'R' else 90
    css = PAPER_CSS + f"""
.p{{position:absolute;left:{x}px;top:{g.get('y', 300)}px;width:560px;{out_anim(dur, .3)}}}
.k{{color:#fff;background:var(--gold);display:inline-block;padding:9px 14px;font-size:17px;{A("wipeIn", .05, .35, "cubic-bezier(.7,0,.2,1)")}}}
.big{{font:700 {g.get('size', 112)}px/0.95 var(--serif);color:#fff;letter-spacing:-.03em;margin-top:14px;white-space:nowrap;
  text-shadow:0 6px 30px rgba(13,8,46,.55);{A("popIn", .12, .55, "var(--spring)")};transform-origin:{'left' if side == 'R' else 'left'} center}}
.sub{{font:600 30px/1.2 var(--serif);color:#fff;margin-top:14px;text-shadow:0 4px 18px rgba(13,8,46,.6);{A("fadeUp", .35, .45, "var(--spring)")}}}
.ul{{height:7px;width:150px;background:var(--gold2);margin-top:18px;transform-origin:left;{A("grow", .4, .4)}}}"""
    body = f'<div class="p">{"<div class=k_ class=kicker>" if False else ""}<div class="kicker k">{esc(g.get("kicker", ""))}</div><div class="big">{big}</div>{f"<div class=sub>{sub}</div>" if sub else ""}<div class="ul"></div></div>'
    if not g.get('kicker'): body = body.replace('<div class="kicker k"></div>', '')
    js = """window.onT=function(t){document.querySelectorAll('.cnt').forEach(e=>{const to=+e.dataset.to,dec=+e.dataset.dec,d=+e.dataset.d;
 const k=Math.min(1,Math.max(0,(t-d)/0.9)); const v=to*(1-Math.pow(1-k,3));
 e.textContent=v.toLocaleString('fr-FR',{minimumFractionDigits:dec,maximumFractionDigits:dec}).replace(/\\u202f/g,'\\u00a0')+(e.dataset.suf||'');});};"""
    if count and len(count) > 2: body = body.replace('data-d=', f'data-suf="{esc(count[2])}" data-d=')
    return page(body, css, dur, js)

def t_hud(g):
    """Repère permanent discret : étape en cours + logo (rendu en une seule image fixe)."""
    n = g['n']
    segs = "".join(f'<i class="{"on" if i+1 == n else ("done" if i+1 < n else "")}"></i>' for i in range(5))
    css = """
.h{position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:16px;padding:12px 18px 12px 12px;background:rgba(13,8,46,.78);border-radius:8px}
.h img{width:34px}
.h .tx{font:600 15px/1 var(--wide);letter-spacing:.14em;text-transform:uppercase;color:#fff}
.h .sg{display:flex;gap:5px;margin-top:8px} .h i{display:block;width:26px;height:4px;border-radius:2px;background:rgba(255,255,255,.22)}
.h i.done{background:rgba(169,159,255,.6)} .h i.on{background:#A99FFF}"""
    body = f'<div class="h"><img src="{BRAND}/icon_white_knockout.png"><div><div class="tx">{esc(CHAP_WORD)} {n} · {esc(g["label"])}</div><div class="sg">{segs}</div></div></div>'
    return page(body, css, 1.0)

def t_lines(g):
    """Mots-clés cinétiques empilés en étiquettes navy, synchronisés sur la parole (alignés à droite du cadre)."""
    a, b = span(g); dur = b - a
    d = lambda t: max(0.08, rel(g, t))
    size = g.get('size', 52)
    css = PAPER_CSS + f"""
.p{{position:absolute;right:84px;top:{g.get('y', 230)}px;width:900px;display:flex;flex-direction:column;align-items:flex-end;{out_anim(dur, .3)}}}
.k{{color:#fff;background:var(--gold);display:inline-block;padding:10px 15px;font-size:17px;margin-bottom:10px;{A("wipeIn", .03, .35, "cubic-bezier(.7,0,.2,1)")}}}
.ln{{font:700 {size}px/1 var(--serif);color:#fff;letter-spacing:-.02em;white-space:nowrap;background:rgba(13,8,46,.92);
  padding:14px 22px 16px;margin:5px 0;position:relative;transform-origin:right center;box-shadow:0 16px 40px -18px rgba(0,0,0,.6)}}
.ln.accent{{background:var(--gold);color:#fff}} .ln.warn{{background:#E5484D;color:#fff}} .ln.small{{font-size:{int(size*.62)}px;font-weight:600;padding:11px 18px 12px}}
.ln .st{{position:absolute;left:12px;right:12px;top:50%;height:6px;background:#FF8A8E;transform-origin:left}}"""
    body = '<div class="p">'
    if g.get('kicker'): body += f'<div class="kicker k">{esc(g["kicker"])}</div>'
    for ln in g['lines']:
        txt, t = ln[0], ln[1]; st = ln[2] if len(ln) > 2 else ''
        strike = f'<span class="st" style="{A("grow", d(ln[3]), .3)}"></span>' if 'strike' in st else ''
        body += f'<div class="ln {st}" style="{A("popIn", d(t), .5, "var(--spring)")}">{esc(txt)}{strike}</div>'
    body += '</div>'
    return page(body, css, dur)

# ============================================================================= V3 : motion design poussé
PIP_BOX = (1288, 72, 560, 315)          # incrustation vidéo en haut à droite (cartes, frises)
LIBS = "".join(f'<script src="{ASSETS}/lib/{f}"></script>' for f in ["d3-array.min.js", "d3-geo.min.js", "d3-geo-projection.min.js", "topojson-client.min.js", "countries-50m.js"])

def pip_frame(g, body_html, css_extra="", js="", bg='ink'):
    """Fond plein écran (carte, frise…) + emplacement de la vidéo en incrustation (rendue par le compositeur)."""
    a, b = span(g); dur = b - a
    prev, nxt = adjacent_split(g)
    x, y, w, h = PIP_BOX
    css = PAPER_CSS + f"""
.pipbox{{position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px;box-shadow:0 30px 70px -20px rgba(0,0,0,.7),0 0 0 3px rgba(169,159,255,.55)}}
.hd{{position:absolute;left:96px;top:84px;width:1100px}}
.hd .t{{font:600 54px/1.05 var(--serif);color:#fff;letter-spacing:-.02em;margin-top:16px;{A("fadeUp", .3, .6, "var(--spring)")}}}
.hd .kicker{{color:var(--gold2);{A("slideL", .2, .5)}}}
.cards{{position:absolute;left:96px;top:300px;width:560px;display:flex;flex-direction:column;gap:14px}}
.cd{{background:rgba(255,255,255,.97);border-radius:12px;padding:20px 24px;box-shadow:0 24px 50px -24px rgba(0,0,0,.6);border-left:7px solid var(--gold)}}
.cd.warn{{border-left-color:#E5484D}} .cd.ok{{border-left-color:#2F9E6B}}
.cd .h{{font:600 15px/1 var(--wide);letter-spacing:.12em;text-transform:uppercase;color:var(--gold)}}
.cd.warn .h{{color:#E5484D}} .cd.ok .h{{color:#2F9E6B}}
.cd .v{{font:600 30px/1.15 var(--serif);color:var(--ink);margin-top:8px;letter-spacing:-.01em}}
.cd .s{{font:500 21px/1.3 var(--sans);color:var(--slate);margin-top:6px}}
.all{{position:absolute;inset:0;{'' if nxt else out_anim(dur, .4)}}}
{css_extra}"""
    bgdiv = '<div class="ink"></div>' if bg == 'ink' else '<div class="paper"></div>'
    return page(f'<div class="all">{bgdiv}{body_html}<div class="pipbox"></div></div>', css, dur, js)

def cards_html(g, cards):
    out = '<div class="cards">'
    for c in cards:
        out += (f'<div class="cd {c.get("tone", "")}" style="{A("slideL", max(.4, rel(g, c["t"])), .55, "var(--spring)")}">'
                f'<div class="h">{esc(c["h"])}</div><div class="v">{esc(c["v"])}</div>' + (f'<div class="s">{esc(c["s"])}</div>' if c.get("s") else '') + '</div>')
    return out + '</div>'

def t_mapfly(g):
    """Carte « interactive » : la caméra vole d'un point à l'autre, épingles et fiches synchronisées sur la parole."""
    cam = [(rel(g, t) if t is not None else 0, lon, lat, sc) for t, lon, lat, sc in g['cam']]
    pins = [dict(n=n, lon=lon, lat=lat, t=max(.3, rel(g, t)), hot=h) for n, lon, lat, t, h in g['pins']]
    js = f"""
const CAM={json.dumps(cam)}, PINS={json.dumps(pins, ensure_ascii=False)}, HL={json.dumps(g.get('hl', []))};
const land=topojson.feature(window.TOPO, window.TOPO.objects.countries);
const svg=document.getElementById('m'); const proj=d3.geoMercator(); const path=d3.geoPath(proj);
const ez=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
function camAt(t){{ let i=0; while(i<CAM.length-1 && t>=CAM[i+1][0]) i++;
  if(i===0) return CAM[0];
  const a=CAM[i-1], b=CAM[i], k=Math.min(1,Math.max(0,(t-b[0])/1.6)), e=ez(k);   // vol vers le point b dès qu'on en parle
  return [t, a[1]+(b[1]-a[1])*e, a[2]+(b[2]-a[2])*e, a[3]*Math.pow(b[3]/a[3],e)]; }}
window.onT=function(t){{ const c=camAt(t); proj.scale(c[3]).center([c[1],c[2]]).translate([880,560]);
  let s='';
  for(const f of land.features){{ const id=f.id; const hot=HL.includes(id);
    s+=`<path d="${{path(f)}}" class="${{hot?'hl':(id==='250'?'fr':'c')}}"/>`; }}
  for(const p of PINS){{ const [x,y]=proj([p.lon,p.lat]); const k=Math.min(1,Math.max(0,(t-p.t)/.45)); if(k<=0) continue;
    const r=10*(k<1?1+.6*Math.sin(k*Math.PI):1);
    const pulse=((t-p.t)%1.6)/1.6;
    s+=`<circle cx="${{x}}" cy="${{y}}" r="${{14+pulse*46}}" fill="none" stroke="#A99FFF" stroke-width="3" opacity="${{(1-pulse)*.8*k}}"/>`;
    s+=`<circle cx="${{x}}" cy="${{y}}" r="${{r}}" class="pin${{p.hot?' hot':''}}" opacity="${{k}}"/>`;
    s+=`<g opacity="${{k}}" transform="translate(${{x+22}},${{y-16}})"><rect x="-6" y="-26" rx="6" width="${{p.n.length*17+26}}" height="44" fill="#0D082E" stroke="rgba(169,159,255,.6)"/><text x="7" y="5" class="lab">${{p.n}}</text></g>`; }}
  svg.innerHTML=s; }};
window.READY=true; window.onT(0);"""
    css = """svg{position:absolute;inset:0}
.c{fill:rgba(255,255,255,.075);stroke:rgba(169,159,255,.28);stroke-width:.8}
.fr{fill:rgba(91,75,255,.35);stroke:rgba(169,159,255,.6)} .hl{fill:rgba(91,75,255,.75);stroke:#A99FFF;stroke-width:1.5}
.pin{fill:#A99FFF;stroke:#fff;stroke-width:3} .pin.hot{fill:#5B4BFF}
.lab{font:600 24px var(--sans);fill:#fff}
.vign{position:absolute;inset:0;background:radial-gradient(70% 70% at 55% 50%,transparent 40%,rgba(7,4,26,.85) 100%)}"""
    body = (f'<svg id="m" viewBox="0 0 1920 1080"></svg><div class="vign"></div>'
            f'<div class="hd"><div class="kicker">{esc(g["kicker"])}</div><div class="t">{esc(g["title"])}</div></div>' + cards_html(g, g['cards']))
    for w in g.get('windows', []):
        x0, y0, x1, y1 = w['crop']; WW = 800; sc = WW / (x1 - x0); HH = (y1 - y0) * sc
        ti, to = rel(g, w['t_in']), rel(g, w['t_out'])
        mk = "".join(f'<div class="wmk" style="left:{(bx0-x0)*sc-6:.0f}px;top:{(by0-y0)*sc-4:.0f}px;width:{(bx1-bx0)*sc+12:.0f}px;height:{(by1-by0)*sc+8:.0f}px;{A("wipeIn", rel(g, t), .45)}"></div>' for (bx0, by0, bx1, by1), t in w['marks'])
        body += (f'<div class="sw" style="animation:winIn .6s var(--spring) {ti:.2f}s both, winOut .35s var(--easeIn) {to:.2f}s forwards">'
                 f'<div class="swbar"><i></i><i></i><i></i><span>{esc(w["url"])}</span></div>'
                 f'<div class="swshot" style="height:{HH:.0f}px;background-image:url(\'{ASSETS}/{w["img"]}\');background-size:{2880*sc:.0f}px auto;background-position:{-x0*sc:.0f}px {-y0*sc:.0f}px">{mk}</div></div>')
    css += """
.sw{position:absolute;left:1060px;top:420px;width:800px;border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 40px 90px -20px rgba(0,0,0,.75),0 0 0 1px rgba(255,255,255,.1)}
@keyframes winIn{from{opacity:0;transform:translateY(60px) scale(.9)}to{opacity:1;transform:none}}
@keyframes winOut{to{opacity:0;transform:translateY(30px) scale(.96)}}
.swbar{height:40px;background:#ECEBF0;display:flex;align-items:center;gap:8px;padding:0 14px}
.swbar i{width:11px;height:11px;border-radius:50%;display:block;background:#FF5F57} .swbar i:nth-child(2){background:#FEBC2E} .swbar i:nth-child(3){background:#28C840}
.swbar span{margin:0 auto;background:#fff;border-radius:6px;padding:5px 16px;font:500 14px var(--sans);color:#3c3a44}
.swshot{position:relative;background-repeat:no-repeat}
.wmk{position:absolute;border:3px solid #5B4BFF;background:rgba(91,75,255,.10);border-radius:5px}"""
    return pip_frame(g, LIBS + body, css, js)

def t_phones(g):
    """Deux smartphones façon réseau social : même carte postale… fiscalité opposée."""
    a, b = span(g); dur = b - a
    d = lambda t: max(.2, rel(g, t))
    def phone(x, tag, rot, night_t, label, tone):
        return f"""<div class="ph" style="left:{x}px;--r:{rot}deg;{A("phoneIn", .1 if x < 900 else .3, .8, "var(--spring)")}">
 <div class="scr"><div class="top"><div class="av"></div><b>{tag}</b></div>
  <div class="pic"><div class="sun"></div><svg viewBox="0 0 300 300" class="palm"><path d="M150 300 C150 220 160 160 175 110" stroke="#1d1238" stroke-width="10" fill="none"/>
   <path d="M175 110 C140 90 100 95 70 120 M175 110 C150 70 120 55 90 55 M175 110 C200 70 235 60 260 75 M175 110 C215 100 245 115 265 140" stroke="#1d1238" stroke-width="9" fill="none" stroke-linecap="round"/></svg>
   <div class="sea"></div><div class="night" style="{A("fade", d(night_t), .5)}"></div>
   <div class="verdict {tone}" style="{A("popIn", d(night_t) + .1, .5, "var(--spring)")}">{esc(label)}</div></div>
  <div class="acts"><span class="hrt" style="{A("popIn", 1.2 if x < 900 else 1.5, .5, "var(--spring)")}">♥</span>&nbsp;&nbsp;💬&nbsp;&nbsp;↗</div>
  <div class="cap"><b>{tag}</b> Le rêve d'expat 🌴 #freedom #digitalnomad</div></div></div>"""
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{out_anim(dur, .35)}}}
.ph{{position:absolute;top:150px;width:380px;height:780px;border-radius:56px;background:#0F0A13;padding:16px;box-shadow:0 50px 100px -30px rgba(0,0,0,.8),inset 0 0 0 3px #2b2440;transform:rotate(var(--r))}}
@keyframes phoneIn{{from{{opacity:0;transform:translateY(120px) rotate(var(--r)) scale(.9)}}to{{opacity:1;transform:rotate(var(--r))}}}}
.scr{{width:100%;height:100%;border-radius:42px;background:#fff;overflow:hidden;font-family:var(--sans)}}
.top{{display:flex;align-items:center;gap:10px;padding:56px 18px 12px;font-size:17px;color:#111}} .top span{{color:#999}}
.av{{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#FFB86C,#FF5E8A)}}
.pic{{position:relative;height:440px;background:linear-gradient(180deg,#FFB46B 0%,#FF7A8A 45%,#7A5CFF 100%);overflow:hidden}}
.sun{{position:absolute;left:50%;top:150px;width:150px;height:150px;margin-left:-75px;border-radius:50%;background:#FFE7A3;box-shadow:0 0 80px #FFD27A}}
.palm{{position:absolute;right:-10px;bottom:40px;width:300px}}
.sea{{position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(180deg,#3b2a8f,#1b1550)}}
.night{{position:absolute;inset:0;background:rgba(13,8,46,.55)}}
.verdict{{position:absolute;left:20px;right:20px;bottom:24px;padding:16px;border-radius:12px;font:700 26px/1.1 var(--serif);color:#fff;text-align:center}}
.verdict.warn{{background:#E5484D}} .verdict.ok{{background:#2F9E6B}}
.acts{{padding:16px 18px 6px;font:600 19px var(--sans);color:#111}} .hrt{{color:#FF3B5C;font-size:26px;display:inline-block}}
.cap{{padding:4px 18px;font:400 17px/1.35 var(--sans);color:#333}}
.mid{{position:absolute;left:0;right:0;top:420px;text-align:center;font:700 64px/1 var(--serif);color:#fff;letter-spacing:-.02em;{A("popIn", d(g['vs_t']), .5, "var(--spring)")}}}
.hd{{position:absolute;left:0;right:0;top:60px;text-align:center}} .hd .kicker{{color:var(--gold2)}}"""
    body = (f'<div class="all"><div class="ink"></div><div class="hd"><div class="kicker" style="{A("fade", .1, .4)}">{esc(g["kicker"])}</div></div>'
            + phone(420, '#bali', -6, g['night_t'][0], g['verdicts'][0], 'warn') + phone(1120, '#thailande', 6, g['night_t'][1], g['verdicts'][1], 'ok')
            + f'<div class="mid">≠</div></div>')
    return page(body, css, dur)

def t_macbook(g):
    """B-roll : MacBook avec Safari (captures réelles de sites officiels), plusieurs onglets possibles, surlignages synchronisés."""
    a, b = span(g); dur = b - a
    pages = g.get('pages') or [dict(img=g['img'], crop=g['crop'], marks=g['marks'], tab=g['tab'], url=g.get('url', 'service-public.gouv.fr'), t=g['src'][0], source=g.get('source', ''))]
    W = 1180
    layers, tabs, srcs, urls = "", "", "", ""
    for i, pg in enumerate(pages):
        img, (x0, y0, x1, y1) = pg['img'], pg['crop']
        sc = W / (x1 - x0); H = (y1 - y0) * sc
        t_in = rel(g, pg['t']) if i else 0
        t_out = rel(g, pages[i + 1]['t']) if i + 1 < len(pages) else dur + 1
        mk = "".join(f'<div class="mk" style="left:{(bx0-x0)*sc-10:.0f}px;top:{(by0-y0)*sc-6:.0f}px;width:{(bx1-bx0)*sc+20:.0f}px;height:{(by1-by0)*sc+12:.0f}px;{A("wipeIn", max(.5, rel(g, t)), .5)}"></div>'
                     for (bx0, by0, bx1, by1), t in pg['marks'])
        enter = A("pageIn", t_in, .55, "var(--spring)") if i else ""
        layers += (f'<div class="pg" style="z-index:{i+1};{enter}"><div class="shot" style="height:{H:.0f}px;background-image:url(\'{ASSETS}/{img}\');background-size:{2880*sc:.0f}px auto;'
                   f'background-position:{-x0*sc:.0f}px {-y0*sc:.0f}px">{mk}</div></div>')
        tabs += (f'<div class="tab"><span class="on" style="animation:tabOn .2s linear {t_in:.2f}s both, tabOff .2s linear {t_out:.2f}s forwards"></span>{esc(pg["tab"])}</div>')
        urls += f'<span class="u" style="animation:tabOn .15s linear {t_in:.2f}s both, tabOff .15s linear {t_out:.2f}s forwards">{esc(pg.get("url", "service-public.gouv.fr"))}</span>'
        srcs += f'<span class="sr" style="animation:tabOn .2s linear {t_in:.2f}s both, tabOff .2s linear {t_out:.2f}s forwards">{esc(pg.get("source", ""))}</span>'
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .3)}}} .o{{{out_anim(dur, .35)}}}
.mac{{position:absolute;left:{(1920-1320)/2:.0f}px;top:96px;width:1320px;transform-origin:50% 70%;animation:macIn .9s var(--spring) .05s both, push {dur:.2f}s linear both}}
@keyframes macIn{{from{{opacity:0;transform:translateY(80px) scale(.92)}}to{{opacity:1;transform:none}}}}
@keyframes push{{from{{scale:1}}to{{scale:1.05}}}}
@keyframes pageIn{{from{{opacity:0;transform:translateX(90px)}}to{{opacity:1;transform:none}}}}
@keyframes tabOn{{from{{opacity:0}}to{{opacity:1}}}} @keyframes tabOff{{to{{opacity:0}}}}
.lid{{background:#16131c;border-radius:30px 30px 10px 10px;padding:22px 22px 26px;box-shadow:0 0 0 2px #3a3546}}
.notch{{width:150px;height:22px;background:#16131c;border-radius:0 0 12px 12px;margin:-22px auto 0;position:relative;z-index:2}}
.win{{border-radius:12px;overflow:hidden;background:#fff;height:700px;position:relative}}
.bar{{height:52px;background:#ECEBF0;display:flex;align-items:center;gap:10px;padding:0 20px;border-bottom:1px solid #d9d7df}}
.bar i{{width:13px;height:13px;border-radius:50%;display:block}} .bar i:nth-child(1){{background:#FF5F57}} .bar i:nth-child(2){{background:#FEBC2E}} .bar i:nth-child(3){{background:#28C840}}
.url{{margin:0 auto;width:600px;height:32px;border-radius:8px;background:#fff;position:relative;font:500 16px var(--sans);color:#3c3a44}}
.url .u{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.tabs{{height:40px;background:#F5F4F8;display:flex;align-items:flex-end;padding:0 16px;gap:6px}}
.tab{{position:relative;background:#E6E4EC;border-radius:8px 8px 0 0;padding:9px 16px;font:500 14px var(--sans);color:#555;max-width:440px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.tab .on{{position:absolute;inset:0;background:#fff;z-index:-0;border-top:3px solid var(--gold)}}
.tab{{isolation:isolate}} .tab .on{{z-index:-1}}
.pg{{position:absolute;left:0;right:0;top:92px;bottom:0;background:#fff;overflow:hidden}}
.shot{{position:relative;width:{W}px;margin:0 auto;background-repeat:no-repeat;animation:scroll {dur:.2f}s cubic-bezier(.4,0,.2,1) both}}
@keyframes scroll{{from{{transform:translateY(30px)}}to{{transform:translateY(-10px)}}}}
.mk{{position:absolute;border:4px solid var(--gold);background:rgba(91,75,255,.10);border-radius:6px;box-shadow:0 0 0 6px rgba(91,75,255,.12)}}
.base{{width:1500px;height:28px;margin:0 -90px;background:linear-gradient(180deg,#cfcdd6,#8f8c99);border-radius:0 0 26px 26px;position:relative}}
.base:before{{content:"";position:absolute;left:50%;top:0;width:220px;height:10px;margin-left:-110px;background:#a9a6b3;border-radius:0 0 10px 10px}}
.src{{position:absolute;left:0;right:0;bottom:22px;height:24px;text-align:center;font:500 17px var(--sans);color:rgba(255,255,255,.65)}}
.src .sr{{position:absolute;left:0;right:0}}"""
    body = (f'<div class="all o"><div class="all"><div class="ink"></div><div class="mac"><div class="lid"><div class="notch"></div><div class="win">'
            f'<div class="bar"><i></i><i></i><i></i><div class="url">{urls}</div></div><div class="tabs">{tabs}</div>{layers}</div></div><div class="base"></div></div>'
            f'<div class="src">{srcs}</div></div></div>')
    return page(body, css, dur)

def t_globe(g):
    """Globe : Paris au centre, un cercle de 10 000 km se déploie."""
    a, b = span(g); dur = b - a
    js = f"""
const land=topojson.feature(window.TOPO, window.TOPO.objects.countries);
const svg=document.getElementById('m'); const T0={rel(g, g['ring_t']):.2f};
const ez=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
window.onT=function(t){{
  const rot=-2.35+ -18*ez((t)/{dur:.2f}); const proj=d3.geoOrthographic().rotate([rot,-38]).scale(430).translate([1010,600]).clipAngle(90);
  const path=d3.geoPath(proj); let s=`<circle cx="1010" cy="600" r="430" fill="#120C3A" stroke="rgba(169,159,255,.35)" stroke-width="2"/>`;
  s+=`<path d="${{path(d3.geoGraticule10())}}" fill="none" stroke="rgba(169,159,255,.12)"/>`;
  for(const f of land.features) s+=`<path d="${{path(f)}}" class="${{f.id==='250'?'fr':'c'}}"/>`;
  const k=ez((t-T0)/1.6); if(k>0){{ const circ=d3.geoCircle().center([2.35,48.86]).radius(89.9*k)();
    s+=`<path d="${{path(circ)}}" fill="rgba(91,75,255,.10)" stroke="#A99FFF" stroke-width="4" stroke-dasharray="14 10"/>`; }}
  const [px,py]=proj([2.35,48.86]); s+=`<circle cx="${{px}}" cy="${{py}}" r="11" fill="#fff" stroke="#5B4BFF" stroke-width="5"/>`;
  svg.innerHTML=s; }};
window.READY=true; window.onT(0);"""
    d = lambda t: max(.3, rel(g, t))
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .35)}}} .o{{{out_anim(dur, .4)}}}
svg{{position:absolute;inset:0}} .c{{fill:rgba(255,255,255,.12);stroke:rgba(169,159,255,.3);stroke-width:.6}} .fr{{fill:#5B4BFF}}
.big{{position:absolute;left:96px;top:300px;font:700 150px/0.9 var(--serif);color:#fff;letter-spacing:-.04em;{A("popIn", d(g['ring_t']) + .3, .6, "var(--spring)")}}}
.l1{{position:absolute;left:100px;top:470px;width:520px;font:600 34px/1.2 var(--serif);color:var(--gold2);{A("fadeUp", d(g['l1_t']), .5, "var(--spring)")}}}
.l2{{position:absolute;left:100px;top:620px;padding:16px 20px;background:#E5484D;color:#fff;font:700 28px/1.2 var(--serif);border-radius:8px;{A("popIn", d(g['l2_t']), .5, "var(--spring)")}}}
.k{{position:absolute;left:100px;top:230px;color:var(--gold2);{A("slideL", .2, .5)}}}"""
    body = (f'<div class="all o"><div class="all"><div class="ink"></div><svg id="m" viewBox="0 0 1920 1080"></svg><div class="kicker k">Résidence fiscale</div>'
            f'<div class="big">10 000 km</div><div class="l1">… et toujours imposable comme résident français</div><div class="l2">À la clé : des années de redressement</div></div></div>')
    return page(body + LIBS, css, dur, js)

def t_yeartrack(g):
    """Frise : arrivée → année 1 (louer, observer, apprendre) → années 2-3 (la pierre locale)."""
    d = lambda t: max(.4, rel(g, t))
    css = f"""
.trk{{position:absolute;left:120px;right:120px;top:560px;height:8px;background:rgba(255,255,255,.12);border-radius:4px}}
.fill{{position:absolute;left:0;top:0;bottom:0;width:100%;background:linear-gradient(90deg,#5B4BFF,#A99FFF);border-radius:4px;transform-origin:left;animation:grow 6s cubic-bezier(.3,0,.2,1) {d(g['t_arrive']):.2f}s both}}
.st{{position:absolute;top:500px;margin-left:-210px;text-align:center;width:420px}}
.dot{{width:40px;height:40px;border-radius:50%;background:#0D082E;border:6px solid #A99FFF;margin:42px auto 0}}
.yl{{font:600 18px/1 var(--wide);letter-spacing:.14em;text-transform:uppercase;color:var(--gold2)}}
.box{{margin-top:26px;background:#fff;border-radius:12px;padding:20px 22px;box-shadow:0 24px 50px -24px rgba(0,0,0,.6)}}
.box .v{{font:600 28px/1.2 var(--serif);color:var(--ink)}} .box .s{{font:500 20px/1.3 var(--sans);color:var(--slate);margin-top:6px}}
.no{{display:inline-block;margin-top:10px;background:#E5484D;color:#fff;font:700 18px/1 var(--sans);padding:9px 12px;border-radius:6px}}
.yes{{display:inline-block;margin-top:10px;background:#2F9E6B;color:#fff;font:700 18px/1 var(--sans);padding:9px 12px;border-radius:6px}}"""
    st = lambda x, t, yl, v, s, tag='': (f'<div class="st" style="left:{x}px;{A("fadeUp", d(t), .55, "var(--spring)")}"><div class="yl">{esc(yl)}</div><div class="dot"></div>'
                                       f'<div class="box"><div class="v">{esc(v)}</div><div class="s">{esc(s)}</div>{tag}</div></div>')
    body = (f'<div class="hd"><div class="kicker">La règle d\'or</div><div class="t">{esc(g["title"])}</div></div>'
            f'<div class="trk"><div class="fill"></div></div>'
            + st(330, g['t_arrive'], "Arrivée", "Tu poses tes valises", "Capital fraîchement libéré", f'<span class="no" style="{A("popIn", d(g["t_no"]), .5, "var(--spring)")}">✕ Pas d\'achat immobilier</span>')
            + st(960, g['t_y1'], "Année 1", "Loue · observe · apprends", "Micro-marchés, quartiers qui montent, pièges à étrangers")
            + st(1590, g['t_y23'], "Années 2 ou 3", "La pierre locale", "Quand tu n'es plus en touriste avec un budget", f'<span class="yes" style="{A("popIn", d(g["t_y23"]) + .5, .5, "var(--spring)")}">✓ Le bon moment</span>'))
    return pip_frame(g, body, css)

def t_outro(g):
    """Outro : le logo Fynovates se construit, le nom apparaît, puis l'écran de fin."""
    a, b = span(g); dur = b - a
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .5)}}}
.bg{{position:absolute;inset:0;background:var(--ink)}}
.grid{{position:absolute;inset:0;opacity:.12;background-image:linear-gradient(rgba(169,159,255,.6) 1px,transparent 1px),linear-gradient(90deg,rgba(169,159,255,.6) 1px,transparent 1px);background-size:80px 80px;animation:gridmove {dur:.1f}s linear both}}
@keyframes gridmove{{from{{background-position:0 0}}to{{background-position:0 160px}}}}
.grp{{position:absolute;left:0;right:0;top:300px;height:420px;transform-origin:50% 0;animation:grpUp .9s cubic-bezier(.7,0,.2,1) 2.8s both}}
@keyframes grpUp{{to{{transform:translateY(-230px) scale(.55)}}}}
.logo{{position:absolute;left:50%;top:0;width:220px;height:220px;margin-left:-110px}}
.sq{{position:absolute;inset:0;background:#fff;{A("popIn", .2, .6, "var(--spring)")}}}
.b1,.b2,.b3,.dt{{position:absolute;background:var(--ink)}}
.b1{{left:28%;top:16%;width:17%;height:68%;transform-origin:top;{A("growY", .7, .45)}}}
.b2{{left:28%;top:16%;width:56%;height:16%;transform-origin:left;{A("grow", .95, .4)}}}
.b3{{left:28%;top:45%;width:44%;height:16%;transform-origin:left;{A("grow", 1.15, .4)}}}
.dt{{left:66%;top:66%;width:18%;height:18%;{A("popIn", 1.45, .45, "var(--spring)")}}}
.wmw{{position:absolute;left:50%;top:290px;width:820px;margin-left:-410px;text-align:center;{A("wipeIn", 1.7, .8, "cubic-bezier(.7,0,.2,1)")}}}
.wmw img{{height:50px}}
.tag{{position:absolute;left:0;right:0;top:380px;text-align:center;font:500 22px/1 var(--wide);letter-spacing:.3em;text-transform:uppercase;color:var(--gold2);animation:fade .6s ease 2.1s both, tagOut .4s ease 2.7s forwards}}
@keyframes tagOut{{to{{opacity:0}}}}
.l{{position:absolute;left:0;right:0;top:420px;text-align:center;font:500 46px/1.1 var(--serif);color:#fff;{A("fadeUp", 3.4, .7, "var(--spring)")}}}
.box{{position:absolute;top:520px;width:600px;height:338px;border:1px solid rgba(255,255,255,.18);border-radius:12px;{A("fadeUp", 3.7, .7, "var(--spring)")}}}
.circ{{position:absolute;left:885px;top:880px;width:150px;height:150px;border-radius:50%;border:1px solid rgba(255,255,255,.18);{A("popIn", 4.0, .6, "var(--spring)")}}}"""
    body = (f'<div class="all"><div class="bg"></div><div class="grid"></div><div class="grp"><div class="logo"><div class="sq"></div><div class="b1"></div><div class="b2"></div><div class="b3"></div><div class="dt"></div></div>'
            f'<div class="wmw"><img src="{BRAND}/wordmark_white.png"></div><div class="tag">Réserve ton appel · lien en description</div></div>'
            f'<div class="l">{esc(g["line"])}</div><div class="box" style="left:300px"></div><div class="box" style="left:1020px"></div><div class="circ"></div></div>')
    return page(body, css, dur)


# ============================================================================= V6 : convention fiscale (appareils, cascade, taux)
from gfx_tpls import PIP_TPLS

PHONE_CSS = """
.iph{position:absolute;width:400px;height:820px;border-radius:62px;background:#0F0A13;padding:14px;
  box-shadow:0 60px 120px -40px rgba(0,0,0,.85),inset 0 0 0 3px #2d2742,0 0 0 1px rgba(255,255,255,.06)}
.iph .scr{position:relative;width:100%;height:100%;border-radius:48px;background:#F4F3F8;overflow:hidden;font-family:var(--sans);color:#14102a}
.iph .isl{position:absolute;top:12px;left:50%;width:118px;height:34px;margin-left:-59px;background:#000;border-radius:20px;z-index:5}
.iph .sb{display:flex;justify-content:space-between;padding:18px 34px 0 40px;font:600 17px var(--sans);color:#14102a;height:52px}
.iph .sb i{display:inline-block;width:24px;height:12px;border:2px solid #14102a;border-radius:4px;margin-left:6px;position:relative;top:1px}
@keyframes phIn{from{opacity:0;transform:translateY(110px) scale(.92)}to{opacity:1;transform:none}}
"""

def phone_shell(inner, x, y, d=.1, extra=""):
    return (f'<div class="iph" style="left:{x}px;top:{y}px;{A("phIn", d, .8, "var(--spring)")}{extra}"><div class="scr"><div class="isl"></div>'
            f'<div class="sb"><span>9:41</span><span>5G<i></i></span></div>{inner}</div></div>')

def t_comments(g):
    """iPhone : fil de commentaires d'un groupe d'expatriés (application générique)."""
    a, b = span(g); dur = b - a
    d = lambda t: max(.3, rel(g, t))
    cm = ""
    for i, (nm, txt, t) in enumerate(g['comments']):
        cm += (f'<div class="cm" style="{A("cmIn", d(t), .5, "var(--spring)")}"><div class="av" style="background:{["#FFB86C","#7AD3B2","#A99FFF","#FF8A8E","#8EC5FF"][i % 5]}">{esc(nm[0])}</div>'
               f'<div class="bub"><b>{esc(nm)}</b><span>{esc(txt)}</span><em>J\'aime · Répondre · {2 + i * 3} min</em></div></div>')
    post = ('<div class="post"><div class="gh"><div class="gi"></div><div><b>Expatriés entrepreneurs</b><small>Groupe public · 48 k membres</small></div></div>'
            f'<div class="pt">{esc(g["post"])}</div></div><div class="cms">{cm}</div>')
    css = PAPER_CSS + PHONE_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .3)}}} .o{{{out_anim(dur, .4)}}}
.post{{background:#fff;padding:18px 22px 20px;border-bottom:1px solid #e4e2ec}}
.gh{{display:flex;gap:12px;align-items:center}} .gh b{{display:block;font:700 18px var(--sans)}} .gh small{{font:500 14px var(--sans);color:#7a7590}}
.gi{{width:44px;height:44px;border-radius:12px;background:linear-gradient(135deg,#5B4BFF,#A99FFF)}}
.pt{{font:500 19px/1.35 var(--sans);margin-top:14px}}
.cms{{padding:12px 16px}}
.cm{{display:flex;gap:10px;margin:12px 0}}
.av{{width:40px;height:40px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;font:700 17px var(--sans);color:#14102a}}
.bub{{background:#fff;border-radius:18px;padding:11px 15px;box-shadow:0 2px 6px rgba(20,16,42,.06)}}
.bub b{{display:block;font:700 15px var(--sans)}} .bub span{{display:block;font:500 17px/1.3 var(--sans);margin-top:3px}}
.bub em{{display:block;font:500 13px var(--sans);color:#8b86a0;font-style:normal;margin-top:6px}}
@keyframes cmIn{{from{{opacity:0;transform:translateY(40px) scale(.96)}}to{{opacity:1;transform:none}}}}
.rt{{position:absolute;left:820px;top:250px;width:1000px}}
.rt .kicker{{color:var(--gold2);{A("slideL", .3, .5)}}}
.q{{font:600 66px/1.08 var(--serif);color:#fff;letter-spacing:-.02em;margin-top:24px;{A("fadeUp", .5, .7, "var(--spring)")}}}
.cnt{{display:inline-block;margin-top:40px;padding:16px 22px;background:var(--gold);color:#fff;font:700 30px/1 var(--serif);border-radius:8px;{A("popIn", d(g['t_count']), .5, "var(--spring)")}}}
.w{{margin-top:26px;font:600 34px/1.25 var(--serif);color:#FF8A8E;max-width:900px;{A("fadeUp", d(g['t_warn']), .6, "var(--spring)")}}}"""
    body = (f'<div class="all o"><div class="all"><div class="ink"></div>' + phone_shell(post, 250, 130) +
            f'<div class="rt"><div class="kicker">{esc(g["kicker"])}</div><div class="q">{esc(g["quote"])}</div>'
            f'<div class="cnt">{esc(g["count"])}</div><div class="w">{esc(g["warn"])}</div></div></div></div>')
    return page(body, css, dur)

ICONS = {
 'home': '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 11 12 4l9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>',
 'chart': '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
 'plane': '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 16l20-8-9 12-2-5z"/></svg>',
 'flag': '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 21V4h11l-2 4 2 4H5"/></svg>',
}

def t_profile(g):
    """Fiche du fil rouge (Julien) dans un iPhone + fiches à droite. Vidéo en incrustation en haut à droite."""
    d = lambda t: max(.4, rel(g, t))
    rows = "".join(f'<div class="pr" style="{A("slideR", d(t), .5, "var(--spring)")}"><span class="pic">{ICONS[ic]}</span><div><b>{esc(h)}</b><small>{esc(s)}</small></div></div>'
                   for ic, h, s, t in g['rows'])
    inner = (f'<div class="ph-h"><div class="big-av">{esc(g["name"][0])}</div><div class="nm">{esc(g["name"])}</div>'
             f'<div class="role">{esc(g["role"])}</div></div><div class="prs">{rows}</div>'
             f'<div class="tagline" style="{A("fadeUp", d(g["t_end"]), .5, "var(--spring)")}">{esc(g["end"])}</div>')
    css = PHONE_CSS + """
.ph-h{text-align:center;padding:30px 20px 18px}
.big-av{width:130px;height:130px;margin:0 auto;border-radius:50%;background:linear-gradient(135deg,#5B4BFF,#A99FFF);color:#fff;display:flex;align-items:center;justify-content:center;font:700 64px var(--serif)}
.nm{font:700 38px var(--serif);margin-top:16px} .role{font:500 18px/1.3 var(--sans);color:#6b6880;margin-top:6px;padding:0 20px}
.prs{padding:6px 18px}
.pr{display:flex;gap:14px;align-items:center;background:#fff;border-radius:18px;padding:16px 16px;margin:12px 0;box-shadow:0 2px 8px rgba(20,16,42,.06)}
.pr .pic{width:52px;height:52px;border-radius:14px;background:rgba(91,75,255,.12);color:#5B4BFF;display:flex;align-items:center;justify-content:center;flex:none}
.pr b{display:block;font:700 19px/1.2 var(--sans)} .pr small{display:block;font:500 15px/1.3 var(--sans);color:#6b6880;margin-top:3px}
.tagline{margin:18px 18px 0;padding:16px;border-radius:16px;background:#0D082E;color:#fff;font:600 19px/1.3 var(--serif);text-align:center}
.cards{left:640px;top:420px;width:600px}"""
    body = (f'<div class="hd"><div class="kicker">{esc(g["kicker"])}</div><div class="t">{esc(g["title"])}</div></div>'
            + phone_shell(inner, 150, 225, .15) + cards_html(g, g.get('cards', [])))
    return pip_frame(g, body, css)

def t_double(g):
    """Le même euro taxé deux fois : deux pays, une pièce, deux flèches, tampon « double imposition »."""
    d = lambda t: max(.4, rel(g, t))
    css = """
.cty{position:absolute;top:470px;width:470px;padding:28px 30px;border-radius:18px;background:rgba(255,255,255,.06);border:2px solid rgba(169,159,255,.35)}
.cty .kicker{color:var(--gold2)} .cty .n{font:700 46px/1.05 var(--serif);color:#fff;margin-top:14px} .cty .s{font:500 22px/1.35 var(--sans);color:rgba(255,255,255,.72);margin-top:10px}
.coin{position:absolute;left:885px;top:520px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE8A3,#F2C14E 55%,#B8861B);
  box-shadow:0 30px 60px -20px rgba(0,0,0,.7),inset 0 0 0 9px rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center;font:800 64px var(--serif);color:#6b4a00}
.ar{position:absolute;top:585px;height:8px;background:#E5484D;border-radius:4px}
.ar:after{content:"";position:absolute;top:-11px;border:15px solid transparent}
.ar.l{left:600px;width:270px;transform-origin:left} .ar.l:after{right:-22px;border-left:22px solid #E5484D}
.ar.r{left:1050px;width:270px;transform-origin:right} .ar.r:after{left:-22px;border-right:22px solid #E5484D}
.tx{position:absolute;top:540px;font:700 20px/1 var(--wide);letter-spacing:.1em;color:#FF8A8E;text-transform:uppercase}
.stamp{position:absolute;left:560px;top:760px;width:800px;text-align:center;padding:22px;border:6px solid #E5484D;color:#FF8A8E;border-radius:14px;
  font:800 52px/1 var(--serif);letter-spacing:.02em;text-transform:uppercase;transform:rotate(-3deg)}
@keyframes stampIn{0%{opacity:0;transform:rotate(-3deg) scale(1.6)}70%{opacity:1;transform:rotate(-3deg) scale(.96)}100%{opacity:1;transform:rotate(-3deg) scale(1)}}
.shield{position:absolute;left:560px;top:900px;width:800px;text-align:center;padding:16px;border-radius:12px;background:#2F9E6B;color:#fff;font:700 30px/1.2 var(--serif)}"""
    L, R = g['left'], g['right']
    body = (f'<div class="hd"><div class="kicker">{esc(g["kicker"])}</div><div class="t">{esc(g["title"])}</div></div>'
            f'<div class="cty" style="left:96px;{A("slideL", d(L["t"]), .6, "var(--spring)")}"><div class="kicker">{esc(L["k"])}</div><div class="n">{esc(L["n"])}</div><div class="s">{esc(L["s"])}</div></div>'
            f'<div class="cty" style="left:1354px;{A("slideR", d(R["t"]), .6, "var(--spring)")}"><div class="kicker">{esc(R["k"])}</div><div class="n">{esc(R["n"])}</div><div class="s">{esc(R["s"])}</div></div>'
            f'<div class="coin" style="{A("popIn", d(g["t_coin"]), .6, "var(--spring)")}">€</div>'
            f'<div class="ar l" style="{A("grow", d(L["t"]) + .3, .5)}"></div><div class="tx" style="left:640px;{A("fade", d(L["t"]) + .6, .4)}">Impôt</div>'
            f'<div class="ar r" style="{A("grow", d(R["t"]) + .3, .5)}"></div><div class="tx" style="left:1160px;{A("fade", d(R["t"]) + .6, .4)}">Impôt</div>'
            f'<div class="stamp" style="animation:stampIn .55s var(--ease) {d(g["t_stamp"]):.2f}s both">{esc(g["stamp"])}</div>'
            + (f'<div class="shield" style="{A("fadeUp", d(g["t_shield"]), .6, "var(--spring)")}">{esc(g["shield"])}</div>' if g.get('shield') else ''))
    return pip_frame(g, body, css)

def t_cascade(g):
    """Règles de départage : cascade de critères jusqu'à une seule résidence."""
    d = lambda t: max(.4, rel(g, t))
    rows = ""
    for i, (h, s, t) in enumerate(g['steps']):
        rows += (f'<div class="cs" style="{A("slideL", d(t), .55, "var(--spring)")}"><div class="cn">{i+1}</div><div><div class="ch">{esc(h)}</div>'
                 + (f'<div class="csub">{esc(s)}</div>' if s else '') + '</div></div>')
        if i + 1 < len(g['steps']):
            rows += f'<div class="cq" style="{A("fade", d(g["steps"][i+1][2]) - .35, .4)}">↓ {esc(g.get("q", "Toujours pas départagé ?"))}</div>'
    css = """
.casc{position:absolute;left:96px;top:250px;width:1080px}
.cs{display:flex;gap:24px;align-items:center;background:#fff;border-radius:14px;padding:16px 24px;box-shadow:0 24px 50px -26px rgba(0,0,0,.6)}
.cn{width:54px;height:54px;border-radius:50%;background:var(--gold);color:#fff;font:700 28px var(--serif);display:flex;align-items:center;justify-content:center;flex:none}
.ch{font:600 32px/1.1 var(--serif);color:var(--ink)} .csub{font:500 20px/1.3 var(--sans);color:var(--slate);margin-top:5px}
.cq{font:600 18px/1 var(--wide);letter-spacing:.08em;text-transform:uppercase;color:var(--gold2);margin:12px 0 12px 40px}
.fin{position:absolute;left:1240px;top:600px;width:600px;padding:30px 32px;border-radius:16px;background:var(--gold);color:#fff;box-shadow:0 30px 70px -20px rgba(91,75,255,.6)}
.fin .k2{font:600 17px/1 var(--wide);letter-spacing:.14em;text-transform:uppercase;opacity:.8} .fin .v{font:700 48px/1.05 var(--serif);margin-top:12px}
.fin .s{font:500 22px/1.3 var(--sans);margin-top:12px;opacity:.9}"""
    body = (f'<div class="hd"><div class="kicker">{esc(g["kicker"])}</div><div class="t">{esc(g["title"])}</div></div><div class="casc">{rows}</div>'
            f'<div class="fin" style="{A("popIn", d(g["t_fin"]), .6, "var(--spring)")}"><div class="k2">{esc(g["fin_k"])}</div><div class="v">{esc(g["fin"])}</div><div class="s">{esc(g["fin_s"])}</div></div>')
    return pip_frame(g, body, css)

def t_families(g):
    """Trois familles de revenus, en colonnes, contenus synchronisés."""
    d = lambda t: max(.4, rel(g, t))
    cols = ""
    for i, c in enumerate(g['cols']):
        its = "".join(f'<div class="fi" style="{A("fadeUp", d(t), .45, "var(--spring)")}">{esc(x)}</div>' for x, t in c['items'])
        cols += (f'<div class="fc {c.get("tone", "")}" style="left:{96 + i * 586}px;{A("fadeUp", d(c["t"]), .6, "var(--spring)")}"><div class="fn">0{i+1}</div>'
                 f'<div class="fh">{esc(c["h"])}</div><div class="fs">{esc(c["s"])}</div>{its}</div>')
    css = """
.fc{position:absolute;top:430px;width:556px;min-height:560px;background:#fff;border-radius:16px;padding:26px 28px;box-shadow:0 30px 60px -30px rgba(0,0,0,.7);border-top:8px solid var(--gold)}
.fc.ok{border-top-color:#2F9E6B} .fc.warn{border-top-color:#E5484D}
.fn{font:700 22px var(--serif);color:var(--gold)} .fc.ok .fn{color:#2F9E6B} .fc.warn .fn{color:#E5484D}
.fh{font:700 32px/1.1 var(--serif);color:var(--ink);margin-top:10px} .fs{font:600 16px/1.3 var(--wide);letter-spacing:.08em;text-transform:uppercase;color:var(--slate);margin:10px 0 14px}
.fi{font:500 22px/1.3 var(--sans);color:var(--ink);padding:10px 0 10px 22px;border-top:1px solid var(--rule);position:relative}
.fi:before{content:"";position:absolute;left:0;top:21px;width:10px;height:10px;border-radius:50%;background:var(--gold2)}
.cards{left:96px;top:300px}"""
    body = f'<div class="hd"><div class="kicker">{esc(g["kicker"])}</div><div class="t">{esc(g["title"])}</div></div>{cols}'
    return pip_frame(g, body, css)

def t_rates(g):
    """Retenue à la source : barre du droit interne vs barre plafonnée par la convention (valeurs animées)."""
    d = lambda t: max(.4, rel(g, t))
    steps = [(d(t), v) for v, t in g['conv']]
    PX = 15     # pixels par point de pourcentage
    js = f"""
const ST={json.dumps(steps)}, BASE={g['base']}, T0={d(g['t_base']):.2f}, PX={PX};
const ez=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
function set(bar,lab,v,op){{ const h=Math.max(6,v*PX); bar.style.height=h+'px'; lab.style.bottom=(h+16)+'px'; lab.textContent=Math.round(v)+' %'; lab.style.opacity=op; bar.style.opacity=op; }}
window.onT=function(t){{
  const k0=ez((t-T0)/.9); set(document.getElementById('b0'),document.getElementById('l0'),BASE*k0,k0>0?1:0);
  let v=null, prev=BASE, ts=0; for(const [s,x] of ST){{ if(t>=s){{ prev=(v===null?BASE:v); v=x; ts=s; }} }}
  if(v===null){{ set(document.getElementById('b1'),document.getElementById('l1'),0,0); return; }}
  const k=ez((t-ts)/.7); set(document.getElementById('b1'),document.getElementById('l1'),prev+(v-prev)*k,1);
}};
window.READY=true; window.onT(0);"""
    css = """
.chart{position:absolute;left:180px;top:430px;width:1000px;height:440px;border-bottom:3px solid rgba(255,255,255,.35)}
.bar{position:absolute;bottom:0;width:260px;border-radius:12px 12px 0 0}
#b0{left:110px;background:linear-gradient(180deg,#FF8A8E,#E5484D)} #b1{left:600px;background:linear-gradient(180deg,#7BE0B1,#2F9E6B)}
.val{position:absolute;width:260px;text-align:center;font:700 64px/1 var(--serif);color:#fff}
#l0{left:110px} #l1{left:600px}
.cap{position:absolute;bottom:-50px;width:260px;text-align:center;font:600 19px/1.2 var(--wide);letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.8)}
.big2{position:absolute;left:1290px;top:470px;width:540px;font:700 44px/1.1 var(--serif);color:#fff}
.note2{position:absolute;left:1290px;top:640px;width:520px;font:500 22px/1.4 var(--sans);color:rgba(255,255,255,.68)}"""
    body = (f'<div class="hd"><div class="kicker">{esc(g["kicker"])}</div><div class="t">{esc(g["title"])}</div></div>'
            f'<div class="chart"><div class="bar" id="b0"></div><div class="bar" id="b1"></div><div class="val" id="l0"></div><div class="val" id="l1"></div>'
            f'<div class="cap" style="left:110px;{A("fade", d(g["t_base"]), .4)}">{esc(g["lab0"])}</div>'
            f'<div class="cap" style="left:600px;{A("fade", steps[0][0], .4)}">{esc(g["lab1"])}</div></div>'
            f'<div class="big2" style="{A("fadeUp", d(g["t_line"]), .6, "var(--spring)")}">{esc(g["line"])}</div>'
            f'<div class="note2" style="{A("fade", d(g["t_line"]) + .4, .6)}">{esc(g["note"])}</div>')
    return pip_frame(g, body, css, js)

def t_ipad(g):
    """iPad (paysage) : lecteur PDF de la convention, sommaire des articles qui s'allume au fil de la parole."""
    a, b = span(g); dur = b - a
    d = lambda t: max(.4, rel(g, t))
    side = "".join(f'<div class="ar" style="--t:{d(t):.2f}s"><span>Art. {esc(n)}</span>{esc(x)}</div>' for n, x, t in g['arts'])
    pages = "".join(f'<div class="pgx" style="animation:pg .35s var(--ease) {d(t):.2f}s both"><div class="art">Article {esc(n)}</div><div class="ttl">{esc(x)}</div>'
                    + ''.join(f'<div class="ln" style="width:{w}%"></div>' for w in (96, 92, 98, 88, 94, 60, 97, 90, 85, 93, 70)) + '</div>'
                    for n, x, t in g['arts'])
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .3)}}} .o{{{out_anim(dur, .35)}}}
.ipad{{position:absolute;left:290px;top:80px;width:1340px;height:790px;border-radius:44px;background:#0F0A13;padding:26px;
  box-shadow:0 60px 120px -40px rgba(0,0,0,.85),inset 0 0 0 3px #2d2742;animation:phIn .9s var(--spring) .05s both}}
@keyframes phIn{{from{{opacity:0;transform:translateY(100px) scale(.93)}}to{{opacity:1;transform:none}}}}
.scr{{position:relative;width:100%;height:100%;border-radius:22px;background:#F4F3F8;overflow:hidden;display:flex;flex-direction:column}}
.top{{height:64px;background:#fff;border-bottom:1px solid #e2e0ea;display:flex;align-items:center;padding:0 28px;gap:18px;font:600 20px var(--sans);color:#14102a}}
.top .doc{{flex:1;text-align:center}} .top small{{color:#7a7590;font-weight:500}}
.bd{{flex:1;display:flex}}
.sd{{width:430px;background:#ECEBF2;padding:22px 18px;border-right:1px solid #e2e0ea}}
.sd .kk{{font:600 14px/1 var(--wide);letter-spacing:.12em;text-transform:uppercase;color:#7a7590;margin:0 0 14px 10px}}
.ar{{font:500 21px/1.2 var(--sans);color:#3c3852;padding:13px 14px;border-radius:12px;margin:4px 0;animation:hi .4s var(--ease) var(--t) both}}
.ar span{{display:inline-block;min-width:78px;font:700 17px var(--sans);color:#5B4BFF}}
@keyframes hi{{to{{background:#5B4BFF;color:#fff}}}}
.ar{{animation:hi .4s var(--ease) var(--t) both, un .3s ease calc(var(--t) + {g.get('hold', 1.6)}s) forwards}}
@keyframes un{{to{{background:rgba(91,75,255,.14);color:#3c3852}}}}
.mn{{flex:1;position:relative;padding:30px}}
.pgx{{position:absolute;left:40px;right:40px;top:30px;bottom:30px;background:#fff;border-radius:6px;box-shadow:0 10px 30px -12px rgba(20,16,42,.25);padding:46px 60px}}
@keyframes pg{{from{{opacity:0;transform:translateY(40px)}}to{{opacity:1;transform:none}}}}
.art{{font:700 30px var(--serif);text-align:center;color:#14102a}} .ttl{{font:600 26px var(--serif);text-align:center;color:#5B4BFF;margin:10px 0 30px}}
.ln{{height:12px;border-radius:6px;background:#E6E4EE;margin:16px 0}}
.rule{{position:absolute;left:430px;right:0;bottom:250px;text-align:center}}
.rule span{{display:inline-block;padding:18px 30px;border-radius:12px;background:var(--ink);color:#fff;font:700 40px/1 var(--serif);box-shadow:0 30px 60px -20px rgba(0,0,0,.7);{A("popIn", d(g['t_rule']), .55, "var(--spring)")}}}
.rule b{{color:var(--gold2)}}"""
    body = (f'<div class="all o"><div class="all"><div class="ink"></div><div class="ipad"><div class="scr">'
            f'<div class="top"><span>‹ Fichiers</span><div class="doc">{esc(g["doc"])} <small>· PDF</small></div><span>⌕</span></div>'
            f'<div class="bd"><div class="sd"><div class="kk">Sommaire</div>{side}</div><div class="mn">{pages}</div></div></div></div>'
            f'<div class="rule"><span>{g["rule"]}</span></div></div></div>')
    return page(body, css, dur)

def t_mapterrain(g):
    """« Le modèle, c'est la carte. La convention, c'est le terrain. »"""
    a, b = span(g); dur = b - a
    d = lambda t: max(.3, rel(g, t))
    topo = "".join(f'<ellipse cx="300" cy="230" rx="{40 + 34*i}" ry="{24 + 22*i}" transform="rotate({-12 + 3*i} 300 230)" fill="none" stroke="rgba(47,158,107,{.9 - .08*i:.2f})" stroke-width="3"/>' for i in range(8))
    css = PAPER_CSS + f"""
.all{{position:absolute;inset:0;{A("fade", 0, .3)}}} .o{{{out_anim(dur, .35)}}}
.pane{{position:absolute;top:200px;width:700px;height:560px;border-radius:22px;overflow:hidden;box-shadow:0 40px 90px -30px rgba(0,0,0,.8)}}
.map{{left:150px;background:#F4F1E6}} .ter{{left:1070px;background:#0F2A22}}
.map svg,.ter svg{{position:absolute;inset:0}}
.lab{{position:absolute;top:800px;width:700px;text-align:center}}
.lab .k{{font:600 18px/1 var(--wide);letter-spacing:.14em;text-transform:uppercase;color:var(--gold2)}}
.lab .v{{font:700 52px/1.05 var(--serif);color:#fff;margin-top:14px}}
.eq{{position:absolute;left:880px;top:430px;width:160px;text-align:center;font:300 110px/1 var(--serif);color:var(--gold2)}}"""
    folds = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="560" stroke="rgba(0,0,0,.08)" stroke-width="3"/>' for x in (233, 466))
    roads = ('<path d="M40 470 C200 380 260 420 380 300 S560 160 680 120" stroke="#E5484D" stroke-width="7" fill="none" stroke-dasharray="1 0"/>'
             '<path d="M60 120 C200 200 300 160 420 260 S600 420 660 500" stroke="#5B4BFF" stroke-width="6" fill="none"/>'
             '<circle cx="380" cy="300" r="14" fill="#0D082E"/>')
    body = (f'<div class="all o"><div class="all"><div class="ink"></div>'
            f'<div class="pane map" style="{A("fadeUp", d(g["t1"]), .6, "var(--spring)")}"><svg viewBox="0 0 700 560">{folds}{roads}'
            f'<rect x="20" y="20" width="200" height="54" rx="8" fill="#0D082E"/><text x="40" y="56" font-family="Lexend" font-weight="700" font-size="24" fill="#fff">Modèle OCDE</text></svg></div>'
            f'<div class="pane ter" style="{A("fadeUp", d(g["t2"]), .6, "var(--spring)")}"><svg viewBox="0 0 700 560"><g transform="translate(50,40)">{topo}</g>'
            f'<g transform="translate(320,140) scale(.9)" opacity=".8">{topo}</g><path d="M0 520 C200 440 420 500 700 420" stroke="rgba(255,255,255,.25)" stroke-width="4" fill="none"/>'
            f'<rect x="20" y="20" width="300" height="54" rx="8" fill="#2F9E6B"/><text x="40" y="56" font-family="Lexend" font-weight="700" font-size="24" fill="#fff">{esc(g.get("terrain_tag", "Convention signée"))}</text></svg></div>'
            f'<div class="eq" style="{A("fade", d(g["t2"]) - .2, .4)}">≠</div>'
            f'<div class="lab" style="left:150px;{A("fadeUp", d(g["t1"]) + .2, .6, "var(--spring)")}"><div class="k">{esc(g["k1"])}</div><div class="v">{esc(g["v1"])}</div></div>'
            f'<div class="lab" style="left:1070px;{A("fadeUp", d(g["t2"]) + .2, .6, "var(--spring)")}"><div class="k">{esc(g["k2"])}</div><div class="v">{esc(g["v2"])}</div></div></div></div>')
    return page(body, css, dur)

# ============================================================================= V6.2 : incrustations d'appareils sur le plan large
DEV_X = 1380            # bord gauche de l'iPhone incrusté (zone libre à droite de l'intervenante)

def dev_page(g, inner, css=""):
    a, b = span(g); dur = b - a
    base = PAPER_CSS + PHONE_CSS + f"""
.o{{position:absolute;inset:0;{out_anim(dur, .35)}}}
.app{{padding:6px 22px 0}} .apph{{display:flex;align-items:center;justify-content:space-between;margin:6px 0 14px}}
.apph b{{font:700 30px var(--serif);color:#14102a}} .apph span{{font:600 15px var(--sans);color:#5B4BFF}}
.tagk{{font:600 13px/1 var(--wide);letter-spacing:.12em;text-transform:uppercase;color:#7a7590;margin:0 0 10px}}
{css}"""
    return page(f'<div class="o">{inner}</div>', base, dur)

def t_phonechat(g):
    """iPhone Messages : échange entre deux « pays », puis alerte système."""
    d = lambda t: max(.35, rel(g, t))
    msgs = ""
    for who, side, txt, t in g['msgs']:
        if side == 'sys':
            msgs += f'<div class="sys" style="{A("popIn", d(t), .5, "var(--spring)")}">{esc(txt)}</div>'
        else:
            msgs += (f'<div class="row {side}" style="{A("bubIn", d(t), .45, "var(--spring)")}"><div class="who">{esc(who)}</div>'
                     f'<div class="bub">{esc(txt)}</div></div>')
    css = """
.chat{padding:4px 16px} .chd{text-align:center;padding:6px 0 14px;border-bottom:1px solid #e4e2ec;margin-bottom:12px}
.chd .av{width:56px;height:56px;margin:0 auto;border-radius:50%;background:linear-gradient(135deg,#5B4BFF,#A99FFF);color:#fff;display:flex;align-items:center;justify-content:center;font:700 26px var(--serif)}
.chd b{display:block;font:700 18px var(--sans);margin-top:8px} .chd small{font:500 13px var(--sans);color:#7a7590}
.row{display:flex;flex-direction:column;margin:10px 0;max-width:82%} .row.l{align-items:flex-start} .row.r{align-items:flex-end;margin-left:auto}
.who{font:600 12px/1 var(--wide);letter-spacing:.08em;text-transform:uppercase;color:#7a7590;margin:0 8px 5px}
.bub{padding:12px 16px;border-radius:20px;font:500 19px/1.3 var(--sans)}
.l .bub{background:#E9E7F0;color:#14102a;border-bottom-left-radius:6px} .r .bub{background:#5B4BFF;color:#fff;border-bottom-right-radius:6px}
@keyframes bubIn{from{opacity:0;transform:translateY(24px) scale(.9)}to{opacity:1;transform:none}}
.sys{margin:18px 6px 0;padding:14px;border-radius:14px;background:#FDECEC;border:2px solid #E5484D;color:#B4262B;font:700 18px/1.25 var(--sans);text-align:center}"""
    inner = (f'<div class="chat"><div class="chd"><div class="av">{esc(g["avatar"])}</div><b>{esc(g["title"])}</b><small>{esc(g["sub"])}</small></div>{msgs}</div>')
    return dev_page(g, phone_shell(inner, DEV_X, 120, .05), css)

def t_phonelist(g):
    """iPhone : liste / note qui se coche au fil de la parole (✓ vert, ! rouge, • neutre)."""
    d = lambda t: max(.35, rel(g, t))
    rows = ""
    for it in g['items']:
        txt, t = it[0], it[1]; tone = it[2] if len(it) > 2 else 'ok'
        ic = {'ok': '✓', 'warn': '!', 'info': '•'}[tone]
        rows += (f'<div class="li {tone}" style="{A("liIn", d(t), .45, "var(--spring)")}"><span class="ck">{ic}</span>'
                 f'<div>{esc(txt)}</div></div>')
    css = """
.li{display:flex;gap:14px;align-items:flex-start;background:#fff;border-radius:16px;padding:15px 16px;margin:10px 0;font:600 19px/1.3 var(--sans);color:#14102a;box-shadow:0 2px 8px rgba(20,16,42,.06)}
.ck{width:32px;height:32px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;font:800 17px var(--sans);color:#fff;background:#2F9E6B}
.warn .ck{background:#E5484D} .info .ck{background:#5B4BFF}
@keyframes liIn{from{opacity:0;transform:translateX(40px)}to{opacity:1;transform:none}}
.foot3{margin:16px 4px 0;padding:14px 16px;border-radius:14px;background:#0D082E;color:#fff;font:600 18px/1.3 var(--serif)}"""
    foot = f'<div class="foot3" style="{A("fadeUp", d(g["foot"][1]), .5, "var(--spring)")}">{esc(g["foot"][0])}</div>' if g.get('foot') else ''
    inner = (f'<div class="app"><div class="apph"><b>{esc(g["title"])}</b><span>{esc(g.get("app", "Notes"))}</span></div>'
             + (f'<div class="tagk">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + rows + foot + '</div>')
    return dev_page(g, phone_shell(inner, DEV_X, 120, .05), css)

def t_phonebank(g):
    """iPhone : appli bancaire générique, opération décomposée ligne à ligne (montants seulement si fournis)."""
    d = lambda t: max(.35, rel(g, t))
    rows = "".join(f'<div class="op {tone}" style="{A("liIn", d(t), .45, "var(--spring)")}"><div><b>{esc(h)}</b><small>{esc(s_)}</small></div><em>{esc(v)}</em></div>'
                   for h, s_, v, t, tone in g['rows'])
    css = """
.card2{margin:4px 0 16px;border-radius:22px;padding:22px;background:linear-gradient(135deg,#1B1550,#5B4BFF);color:#fff}
.card2 small{font:600 13px/1 var(--wide);letter-spacing:.12em;text-transform:uppercase;opacity:.8} .card2 b{display:block;font:700 30px var(--serif);margin-top:10px}
.op{display:flex;justify-content:space-between;align-items:center;gap:12px;background:#fff;border-radius:16px;padding:14px 16px;margin:10px 0;box-shadow:0 2px 8px rgba(20,16,42,.06)}
.op b{display:block;font:700 17px/1.25 var(--sans);color:#14102a} .op small{display:block;font:500 14px/1.3 var(--sans);color:#7a7590;margin-top:3px}
.op em{font:800 18px var(--serif);font-style:normal;color:#14102a;white-space:nowrap} .op.ok em{color:#2F9E6B} .op.warn em{color:#E5484D}
@keyframes liIn{from{opacity:0;transform:translateX(40px)}to{opacity:1;transform:none}}
.nt{margin:12px 4px 0;font:500 13px/1.35 var(--sans);color:#7a7590}"""
    inner = (f'<div class="app"><div class="apph"><b>{esc(g["title"])}</b><span>{esc(g.get("app", "Banque"))}</span></div>'
             f'<div class="card2" style="{A("fadeUp", .3, .5, "var(--spring)")}"><small>{esc(g["card_k"])}</small><b>{esc(g["card_v"])}</b></div>{rows}'
             + (f'<div class="nt">{esc(g["note"])}</div>' if g.get('note') else '') + '</div>')
    return dev_page(g, phone_shell(inner, DEV_X, 120, .05), css)

def t_phonebook(g):
    """iPhone : réservation d'un appel (créneaux génériques, aucun horaire réel)."""
    d = lambda t: max(.35, rel(g, t))
    days = "".join(f'<div class="dy{" on" if i == 2 else ""}"><small>{x}</small><b>{i + 8}</b></div>' for i, x in enumerate(["LUN", "MAR", "MER", "JEU", "VEN"]))
    items = "".join(f'<div class="li" style="{A("liIn", d(t), .45, "var(--spring)")}"><span class="ck">✓</span><div>{esc(x)}</div></div>' for x, t in g['items'])
    css = """
.days{display:flex;gap:8px;margin:4px 0 14px} .dy{flex:1;text-align:center;padding:10px 0;border-radius:14px;background:#fff}
.dy small{display:block;font:600 11px var(--wide);color:#7a7590} .dy b{display:block;font:700 22px var(--serif);color:#14102a;margin-top:4px}
.dy.on{background:#5B4BFF} .dy.on small,.dy.on b{color:#fff}
.slot{display:inline-block;margin:0 8px 8px 0;padding:10px 14px;border-radius:12px;border:2px solid #5B4BFF;font:700 16px var(--sans);color:#5B4BFF}
.li{display:flex;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px 14px;margin:8px 0;font:600 17px/1.25 var(--sans);color:#14102a}
.ck{width:28px;height:28px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;font:800 15px var(--sans);color:#fff;background:#2F9E6B}
@keyframes liIn{from{opacity:0;transform:translateX(40px)}to{opacity:1;transform:none}}
.cta2{margin-top:14px;padding:16px;border-radius:16px;background:#0D082E;color:#fff;text-align:center;font:700 20px var(--serif)}"""
    inner = (f'<div class="app"><div class="apph"><b>{esc(g["title"])}</b><span>Fynovates</span></div><div class="tagk">{esc(g["kicker"])}</div>'
             f'<div class="days" style="{A("fadeUp", .3, .5, "var(--spring)")}">{days}</div>'
             f'<div style="{A("fade", .6, .4)}"><span class="slot">Créneau 1</span><span class="slot">Créneau 2</span><span class="slot">Créneau 3</span></div>'
             f'{items}<div class="cta2" style="{A("popIn", d(g["t_btn"]), .5, "var(--spring)")}">Réserver l\'appel · lien en description</div></div>')
    return dev_page(g, phone_shell(inner, DEV_X, 120, .05), css)

def t_safaricard(g):
    """Fenêtre Safari flottante (capture réelle) incrustée à droite de l'intervenante, surlignages synchronisés."""
    a, b = span(g); dur = b - a
    x0, y0, x1, y1 = g['crop']; WW = g.get('w', 820); sc = WW / (x1 - x0); HH = (y1 - y0) * sc
    mk = "".join(f'<div class="wmk" style="left:{(bx0-x0)*sc-6:.0f}px;top:{(by0-y0)*sc-4:.0f}px;width:{(bx1-bx0)*sc+12:.0f}px;height:{(by1-by0)*sc+8:.0f}px;{A("wipeIn", max(.5, rel(g, t)), .45)}"></div>'
                 for (bx0, by0, bx1, by1), t in g['marks'])
    css = PAPER_CSS + f"""
.o{{position:absolute;inset:0;{out_anim(dur, .35)}}}
.sw{{position:absolute;right:56px;top:{g.get('top', 150)}px;width:{WW}px;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 40px 90px -20px rgba(0,0,0,.75),0 0 0 1px rgba(255,255,255,.1);animation:winIn .6s var(--spring) .05s both, drift {dur:.2f}s linear both}}
@keyframes winIn{{from{{opacity:0;transform:translateY(60px) scale(.9)}}to{{opacity:1;transform:none}}}}
@keyframes drift{{from{{translate:0 0}}to{{translate:0 -14px}}}}
.swbar{{height:44px;background:#ECEBF0;display:flex;align-items:center;gap:8px;padding:0 14px;border-bottom:1px solid #d9d7df}}
.swbar i{{width:12px;height:12px;border-radius:50%;display:block;background:#FF5F57}} .swbar i:nth-child(2){{background:#FEBC2E}} .swbar i:nth-child(3){{background:#28C840}}
.swbar span{{margin:0 auto;background:#fff;border-radius:7px;padding:6px 18px;font:500 15px var(--sans);color:#3c3a44}}
.shot{{position:relative;height:{HH:.0f}px;background-image:url('{ASSETS}/{g["img"]}');background-repeat:no-repeat;background-size:{g.get('img_w', 2880)*sc:.0f}px auto;background-position:{-x0*sc:.0f}px {-y0*sc:.0f}px}}
.wmk{{position:absolute;border:3px solid #5B4BFF;background:rgba(91,75,255,.12);border-radius:5px}}
.cap{{position:absolute;right:56px;top:{g.get('top', 150) + HH + 64:.0f}px;width:{WW}px;font:500 15px var(--sans);color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.7);{A("fade", .6, .5)}}}"""
    body = (f'<div class="o"><div class="sw"><div class="swbar"><i></i><i></i><i></i><span>{esc(g["url"])}</span></div><div class="shot">{mk}</div></div>'
            f'<div class="cap">{esc(g.get("source", ""))}</div></div>')
    return page(body, css, dur)

def t_tabcard(g):
    """iPad (portrait réduit) incrusté : document générique dont les lignes-clés s'allument."""
    a, b = span(g); dur = b - a
    d = lambda t: max(.35, rel(g, t))
    rows = "".join(f'<div class="tl" style="animation:tlOn .4s var(--ease) {d(t):.2f}s both"><span>{esc(n)}</span>{esc(x)}</div>' for n, x, t in g['rows'])
    css = PAPER_CSS + f"""
.o{{position:absolute;inset:0;{out_anim(dur, .35)}}}
.tab{{position:absolute;left:1300px;top:110px;width:560px;height:780px;border-radius:40px;background:#0F0A13;padding:20px;box-shadow:0 60px 120px -40px rgba(0,0,0,.85),inset 0 0 0 3px #2d2742;animation:phIn .8s var(--spring) .05s both}}
@keyframes phIn{{from{{opacity:0;transform:translateY(100px) scale(.93)}}to{{opacity:1;transform:none}}}}
.ts{{width:100%;height:100%;border-radius:24px;background:#fff;overflow:hidden;padding:34px 34px}}
.tk{{font:600 13px/1 var(--wide);letter-spacing:.12em;text-transform:uppercase;color:#7a7590}}
.tt{{font:700 30px/1.15 var(--serif);color:#14102a;margin:12px 0 22px}}
.tl{{display:flex;gap:14px;padding:14px 12px;border-radius:12px;font:600 20px/1.25 var(--sans);color:#3c3852;margin:4px 0}}
.tl span{{min-width:58px;font:700 15px var(--sans);color:#5B4BFF;padding-top:3px}}
@keyframes tlOn{{from{{background:rgba(91,75,255,0)}}to{{background:rgba(91,75,255,.12);color:#14102a}}}}
.ln2{{height:10px;border-radius:5px;background:#ECEAF2;margin:14px 12px}}"""
    filler = "".join(f'<div class="ln2" style="width:{w}%"></div>' for w in (88, 94, 70, 90, 60))
    body = (f'<div class="o"><div class="tab"><div class="ts"><div class="tk">{esc(g["kicker"])}</div><div class="tt">{esc(g["title"])}</div>{rows}{filler}</div></div></div>')
    return page(body, css, dur)

exec(open(os.path.join(HERE, 'gfx_ref.py')).read())   # gabarits éditoriaux (style référence, couleurs Fynovates)
TPL = {k[2:]: v for k, v in globals().items() if k.startswith('t_')}

def build(ids=None):
    os.makedirs(OUT, exist_ok=True)
    manifest = []
    for g in G:
        a, b = span(g)
        import re as _re
        beats = sorted({round(float(x), 2) for x in _re.findall(r'(?:slideR|popIn|fadeUp|slideL|kpop) [.0-9]+s [^;,]*? ([0-9.]+)s both', TPL[g['tpl']](g)) if float(x) >= 0.3})
        manifest.append(dict(id=g['id'], kind=g['kind'], tpl=g['tpl'], box=(list(PIP_BOX) if g['tpl'] in PIP_TPLS else list(VIDEO_BOX)), start=a, end=b, prev_split=adjacent_split(g)[0], next_split=adjacent_split(g)[1], beats=beats))
        if ids and g['id'] not in ids: continue
        d = os.path.join(OUT, g['id']); os.makedirs(d, exist_ok=True)   # n'efface jamais les images déjà rendues
        html_ = TPL[g['tpl']](g)
        open(os.path.join(d, 'index.html'), 'w').write(html_)
    json.dump(manifest, open(os.path.join(HERE, 'build', 'gfx_manifest.json'), 'w'), indent=1)
    for h in [g for g in G if g['tpl'] == 'chapter']:      # repères d'étape (image fixe)
        d = os.path.join(OUT, f"hud_{h['n']}"); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(t_hud(dict(n=h['n'], label=HUD_LABELS[h['n']])))
    return manifest

if __name__ == '__main__':
    ids = sys.argv[1:] or None
    m = build(ids)
    tot = sum(x['end'] - x['start'] for x in m)
    print(len(m), 'graphismes,', f'{tot:.0f}s au total')
    for x in m: print(f"{x['id']:14s} {x['kind']:5s} {x['start']:7.2f} -> {x['end']:7.2f} ({x['end']-x['start']:5.1f}s)")
