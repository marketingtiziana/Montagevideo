# Gabarits « éditoriaux » (style de la vidéo de référence) aux couleurs Fynovates.
# Exécuté dans l'espace de noms de gfx.py (exec) : remplace title / chapter / lowerthird / hud et ajoute les gabarits r*.
# Typo : Fraunces (serif éditoriale) pour les titres, Inter Tight pour les petites capitales. Palette : navy #0D082E,
# violet #5B4BFF, lavande #A99FFF, ivoire #F4F3F8. Lignes vectorielles fines, pas d'ombres portées, contraste fort.

REF_CSS = """
:root{--fr:"Fraunces",Georgia,serif;--lav:#A99FFF;--vio:#5B4BFF;--nv:#0D082E;--iv:#F4F3F8}
.navy{position:absolute;inset:0;background:radial-gradient(110% 95% at 45% 38%,#18124D 0%,#0D082E 56%,#060316 100%)}
.navy:after{display:none;content:"";position:absolute;inset:0;opacity:.5;mix-blend-mode:screen;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0.6  0 0 0 0 0.58  0 0 0 0 1  0 0 0 .05 0'/></filter><rect width='260' height='260' filter='url(%23n)'/></svg>")}
.cap{font:600 18px/1 var(--sans);letter-spacing:.26em;text-transform:uppercase;color:var(--lav)}
.capd{font:600 17px/1 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:var(--vio)}
.hair{height:1.5px;background:rgba(169,159,255,.5);transform-origin:left}
.haird{height:2px;background:var(--vio);transform-origin:left}
.src{font:400 16px/1.35 var(--sans);color:rgba(244,243,248,.55);letter-spacing:.01em}
.srcd{font:500 19px/1.35 var(--sans);color:#2E2A48}
.nt{display:inline-block;font:600 13px/1 var(--sans);letter-spacing:.18em;text-transform:uppercase;padding:6px 8px;border:1px solid currentColor;border-radius:3px;margin-right:10px;vertical-align:2px}
.wordmark{position:absolute;right:80px;bottom:62px;height:24px;opacity:.75}
@keyframes rise{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
@keyframes blurIn{from{opacity:0;filter:blur(14px);transform:scale(1.12)}to{opacity:1;filter:none;transform:none}}
@keyframes kpop{0%{opacity:0;transform:scale(.86)}55%{opacity:1;transform:scale(1.07)}100%{opacity:1;transform:scale(1)}}
@keyframes settle{from{transform:scale(1.06)}to{transform:scale(1)}}
@keyframes dim{to{opacity:.38}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes stamp{0%{opacity:0;transform:rotate(-9deg) scale(1.9)}70%{opacity:1;transform:rotate(-9deg) scale(.96)}100%{opacity:1;transform:rotate(-9deg) scale(1)}}
@keyframes strike{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes cutIn{from{opacity:0}to{opacity:1}}
@keyframes cutOut{to{opacity:0}}
"""

def D(g, t):
    """Délai d'animation (s) d'un repère source t, relatif au début du graphisme."""
    return max(0.06, rel(g, t))

def _full_anim(g, dur):
    """Plein écran collé à un autre plein écran : pas de fondu de ce côté (cut franc carte à carte, la caméra ne flashe pas)."""
    pv, nx = adjacent_split(g); an = []
    if not pv: an.append(("cutIn", 0, .14, "linear"))
    if not nx: an.append(("cutOut", max(0, dur - .16), .16, "linear"))
    if len(an) == 2: return A2(*an)
    return A(*an[0]) if an else ""

def full_page(g, body, css, js=""):
    """Plein écran navy : entrée et sortie franches (cut + fondu très court), comme dans la référence."""
    a, b = span(g); dur = b - a
    css = PAPER_CSS + REF_CSS + f"""
.all{{position:absolute;inset:0;{_full_anim(g, dur)}}}""" + css
    return page(f'<div class="all"><div class="navy"></div>{body}</div>', css, dur, js)

def side_geom(g):
    """Zone de texte libre à côté de l'intervenante : 'right' -> elle est cadrée à gauche (plan L), et inversement."""
    side = g.get('side', 'right')
    return (side, 1060, 780) if side == 'right' else (side, 90, 780)

def card_page_ref(g, inner, css=""):
    """Texte posé directement sur la vidéo, sur un voile ivoire très doux côté texte (lisibilité sur les stores blancs)."""
    a, b = span(g); dur = b - a
    side, x, w = side_geom(g)
    veil = ("linear-gradient(to left,rgba(244,243,248,.80) 0%,rgba(244,243,248,.62) 52%,rgba(244,243,248,0) 100%)" if side == 'right'
            else "linear-gradient(to right,rgba(244,243,248,.80) 0%,rgba(244,243,248,.62) 52%,rgba(244,243,248,0) 100%)")
    vx = "left:880px;right:0" if side == 'right' else "left:0;right:880px"
    css = PAPER_CSS + REF_CSS + f"""
.veil{{position:absolute;{vx};top:0;bottom:0;background:{veil};{A2(("cutIn", 0, .25), ("cutOut", max(0, dur - .3), .3))}}}
.p{{position:absolute;left:{x}px;top:{g.get('y', 250)}px;width:{w}px;{A("cutOut", max(0, dur - .3), .3)}}}""" + css
    return page(f'<div class="veil"></div><div class="p">{inner}</div>', css, dur)

def emph(t):
    """*mot* -> mot en lavande (plein écran) / violet (sur vidéo)."""
    import re as _r
    return _r.sub(r'\*(.+?)\*', r'<b class="em">\1</b>', esc(t))

# ----------------------------------------------------------------------------- titre, chapitres, synthé, repère
def t_title(g):
    a, b = span(g); dur = b - a
    css = f"""
.fr{{position:absolute;left:150px;right:150px;top:150px;bottom:150px;border:1.5px solid rgba(169,159,255,.32);{A("fade", .1, .6)}}}
.k{{position:absolute;left:230px;top:300px;{A("slideL", .2, .5)}}}
.t{{position:absolute;left:226px;top:356px;width:1460px;font:500 104px/1.02 var(--fr);color:var(--iv);letter-spacing:-.008em}}
.t span{{display:inline-block}}
.y{{position:absolute;left:230px;top:700px;display:flex;align-items:center;gap:34px}}
.y .l{{width:120px;height:2px;background:var(--lav);transform-origin:left;{A("grow", 1.05, .5)}}}
.y .n{{font:600 30px/1 var(--sans);letter-spacing:.5em;color:var(--lav);{A("blurIn", 1.15, .7)}}}
.ic{{position:absolute;right:230px;top:286px;width:58px;{A("fade", .4, .6)}}}"""
    toks = esc(g['title']).split(' ')
    tw, d = [], .32
    for w in toks:
        tw.append(f'<span style="{A("rise", d, .6, "var(--ease)")}">{w}</span> '); d += .06
    body = (f'<div class="fr"></div><div class="cap k">{esc(g["kicker"])}</div><div class="t">{"".join(tw)}</div>'
            f'<div class="y"><div class="l"></div><div class="n">{esc(g["year"])}</div></div>'
            f'<img class="ic" src="{BRAND}/icon_white_knockout.png"><img class="wordmark" src="{BRAND}/wordmark_white.png" style="{A("fade", 1.3, .6)}">')
    return full_page(g, body, css)

def t_chapter(g):
    a, b = span(g); dur = b - a
    n = g.get('n')
    big = g.get('big', f"0{n}")
    kick = g.get('kick', f"Critère {n} sur 5")
    segs = "".join(f'<i class="{"on" if n and i+1 == n else ("done" if n and i+1 < n else "")}"></i>' for i in range(5)) if n else ""
    css = f"""
.num{{position:absolute;left:190px;top:258px;font:300 400px/.8 var(--fr);color:transparent;-webkit-text-stroke:2px var(--lav);letter-spacing:-.04em;{A("blurIn", .05, .6)}}}
.k{{position:absolute;left:820px;top:356px;{A("slideL", .2, .45)}}}
.t{{position:absolute;left:816px;top:400px;width:960px;font:500 86px/1.02 var(--fr);color:var(--iv);letter-spacing:-.008em;{A("rise", .28, .55)}}}
.s{{position:absolute;left:820px;top:{g.get('sub_y', 640)}px;width:900px;font:400 34px/1.25 var(--fr);color:rgba(244,243,248,.72);{A("rise", .5, .55)}}}
.hl{{position:absolute;left:820px;top:330px;width:900px}}
.pg{{position:absolute;left:820px;top:820px;display:flex;gap:12px;{A("fade", .5, .4)}}}
.pg i{{display:block;width:74px;height:3px;background:rgba(244,243,248,.16)}} .pg i.done{{background:rgba(169,159,255,.5)}} .pg i.on{{background:var(--lav);transform-origin:left;{A("grow", .7, .5)}}}"""
    body = (f'<div class="num">{esc(big)}</div><div class="cap k">{esc(kick)}</div><div class="t">{esc(g["title"])}</div>'
            + (f'<div class="s">{esc(g["sub"])}</div>' if g.get('sub') else '') + (f'<div class="pg">{segs}</div>' if segs else '')
            + f'<img class="wordmark" src="{BRAND}/wordmark_white.png" style="{A("fade", .4, .5)}">')
    return full_page(g, body, css)

def t_section(g):
    return t_chapter(g)

def t_lowerthird(g):
    a, b = span(g); dur = b - a
    css = PAPER_CSS + REF_CSS + f"""
.lt{{position:absolute;left:110px;top:806px;padding:26px 40px 26px 34px;background:rgba(244,243,248,.94);border-left:5px solid var(--vio);{A2(("slideL", .05, .5), ("cutOut", max(0, dur - .3), .3))}}}
.n{{font:500 58px/1 var(--fr);color:var(--nv);letter-spacing:-.006em;{A("rise", .25, .5)}}}
.r{{margin-top:14px;{A("rise", .4, .5)}}}"""
    return page(f'<div class="lt"><div class="n">{esc(g["name"])}</div><div class="capd r">{esc(g["role"])}</div></div>', css, dur)

def t_hud(g):
    n = g['n']
    segs = "".join(f'<i class="{"on" if i+1 == n else ("done" if i+1 < n else "")}"></i>' for i in range(5))
    css = REF_CSS + """
.h{position:absolute;left:64px;top:56px;padding:14px 18px 13px;background:rgba(244,243,248,.93);border-left:4px solid #5B4BFF}
.h .tx{font:600 14px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:#0D082E}
.h .tx b{color:#5B4BFF}
.h .sg{display:flex;gap:5px;margin-top:9px} .h i{display:block;width:30px;height:3px;background:rgba(13,8,46,.14)}
.h i.done{background:rgba(91,75,255,.45)} .h i.on{background:#5B4BFF}"""
    body = f'<div class="h"><div class="tx"><b>Critère {n}</b> · {esc(g["label"])}</div><div class="sg">{segs}</div></div>'
    return page(body, css, 1.0)

# ----------------------------------------------------------------------------- sur la vidéo
def t_kw(g):
    """Mot-clé en majuscules serif qui « pop » puis se pose (référence : ~1,5 s d'emphase)."""
    d0 = D(g, g.get('t', g['src'][0]))
    size = g.get('size', 100)
    css = f"""
.k{{margin-bottom:22px;{A("slideL", d0, .45)}}}
.big{{font:600 {size}px/.98 var(--fr);color:var(--nv);text-transform:uppercase;letter-spacing:-.01em;transform-origin:left center;
  {A2(("kpop", d0 + .05, .5, "var(--spring)"), ("settle", d0 + .55, 1.4, "var(--ease)"))}}}
.big .em{{color:var(--vio);font-weight:600}}
.ul{{height:5px;width:130px;background:var(--vio);margin-top:24px;transform-origin:left;{A("grow", d0 + .35, .45)}}}
.sub{{margin-top:26px;font:400 38px/1.22 var(--fr);color:var(--nv);{A("rise", D(g, g.get('t_sub', g['src'][0])) + .2, .55)}}}
.nb{{margin-top:26px;color:#4E4A66;{A("rise", D(g, g.get('t_note', g['src'][0])) + .3, .5)}}}"""
    inner = (f'<div class="capd k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + f'<div class="big">{emph(g["big"])}</div><div class="ul"></div>'
    if g.get('sub'): inner += f'<div class="sub">{emph(g["sub"])}</div>'
    if g.get('note'): inner += f'<div class="srcd nb"><span class="nt">{esc(g.get("note_tag", "Source"))}</span>{esc(g["note"])}</div>'
    return card_page_ref(g, inner, css)

def t_kstack(g):
    """Lignes serif qui s'empilent au rythme de la parole (✓ / ✗ / barré / accent)."""
    size = g.get('size', 50)
    css = f"""
.k{{margin-bottom:24px;{A("slideL", D(g, g['src'][0]), .45)}}}
.ln{{font:500 {size}px/1.12 var(--fr);color:var(--nv);letter-spacing:-.015em;margin:0 0 20px;position:relative;display:flex;gap:20px;align-items:baseline}}
.ln .em{{color:var(--vio);font-weight:600}}
.ln.accent{{color:var(--vio);font-weight:600}} .ln.small{{font-size:{int(size*.72)}px}} .ln.big{{font-size:{int(size*1.3)}px;font-weight:600;text-transform:uppercase}}
.ln .mk{{font:600 {int(size*.8)}px/1 var(--sans);width:{int(size*.9)}px;flex:none}} .ln .mk.ok{{color:#2F9E6B}} .ln .mk.no{{color:#E5484D}} .ln .mk.eq{{color:var(--vio)}}
.ln .st{{position:absolute;left:0;right:0;top:54%;height:4px;background:#E5484D;transform-origin:left}}
.hr{{width:120px;margin:6px 0 28px}}
.nb{{margin-top:18px}}"""
    inner = f'<div class="capd k">{esc(g["kicker"])}</div>' if g.get('kicker') else ''
    for ln in g['lines']:
        txt, t = ln[0], ln[1]; st = ln[2] if len(ln) > 2 else ''
        mk = ''
        for m, ch in (('ok', '✓'), ('no', '✗'), ('eq', '≠')):
            if m in st.split(): mk = f'<span class="mk {m}">{ch}</span>'
        strike = f'<span class="st" style="{A("strike", D(g, ln[3]), .35)}"></span>' if 'strike' in st else ''
        inner += f'<div class="ln {st}" style="{A("slideR", D(g, t), .5, "var(--ease)")}">{mk}<span style="position:relative">{emph(txt)}{strike}</span></div>'
    if g.get('note'):
        inner += f'<div class="srcd nb" style="{A("rise", D(g, g.get("t_note", g["src"][0])), .5)}"><span class="nt">{esc(g.get("note_tag", "Nuance"))}</span>{esc(g["note"])}</div>'
    return card_page_ref(g, inner, css)

def t_rlist(g):
    """Liste numérotée 01/02/03 : l'élément en cours est net, les précédents s'estompent."""
    items = g['items']; n0 = g.get('n0', 1)
    css = f"""
.k{{margin-bottom:16px;{A("slideL", D(g, g['src'][0]), .45)}}}
.tt{{font:500 54px/1.06 var(--fr);color:var(--nv);letter-spacing:-.006em;{A("rise", D(g, g['src'][0]) + .1, .55)}}}
.hr{{width:100%;margin:26px 0 8px;{A("grow", D(g, g['src'][0]) + .25, .6)}}}
.it{{display:flex;gap:28px;padding:22px 0;border-bottom:1px solid rgba(13,8,46,.14)}}
.it .n{{font:300 64px/.9 var(--fr);color:var(--vio);min-width:92px;font-feature-settings:"lnum"}}
.it .h{{font:500 40px/1.12 var(--fr);color:var(--nv);letter-spacing:-.015em}}
.it .s{{font:400 25px/1.3 var(--sans);color:#3E3A58;margin-top:10px}}
.nb{{margin-top:22px}}"""
    inner = (f'<div class="capd k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + (f'<div class="tt">{emph(g["title"])}</div><div class="haird hr"></div>' if g.get('title') else '')
    for i, it in enumerate(items):
        h, s, t = it[0], it[1], it[2]
        nxt = items[i + 1][2] if i + 1 < len(items) else None
        anim = A2(("slideR", D(g, t), .5, "var(--ease)"), ("dim", D(g, nxt), .4)) if (nxt and g.get('dim', True)) else A("slideR", D(g, t), .5, "var(--ease)")
        inner += f'<div class="it" style="{anim}"><div class="n">{n0 + i:02d}</div><div><div class="h">{emph(h)}</div>{f"<div class=s>{emph(s)}</div>" if s else ""}</div></div>'
    if g.get('note'):
        inner += f'<div class="srcd nb" style="{A("rise", D(g, g.get("t_note", g["src"][0])), .5)}"><span class="nt">{esc(g.get("note_tag", "Nuance"))}</span>{esc(g["note"])}</div>'
    return card_page_ref(g, inner, css)

def t_receipt(g):
    """Ticket de caisse qui s'imprime ligne à ligne (le panier type)."""
    css = f"""
.k{{margin-bottom:18px;{A("slideL", D(g, g['src'][0]), .45)}}}
.tk{{position:relative;width:560px;background:#fff;padding:38px 44px 50px;transform:rotate(1.5deg);{A("rise", D(g, g['src'][0]) + .1, .6)};
  -webkit-mask:linear-gradient(#000 0 0) top/100% calc(100% - 18px) no-repeat,conic-gradient(from -45deg at bottom,#0000,#000 1deg 90deg,#0000 91deg) bottom/36px 18px repeat-x}}
.tk .hd{{text-align:center;font:600 30px/1 var(--fr);color:var(--nv);letter-spacing:.02em}}
.tk .sb{{text-align:center;font:500 15px/1 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:#6B6880;margin:12px 0 22px}}
.tk .dl{{border-top:2px dashed rgba(13,8,46,.25);margin:14px 0}}
.tk .r{{display:flex;justify-content:space-between;font:500 27px/1.5 "Inter Tight",monospace;color:var(--nv)}}
.tk .r i{{font-style:normal;color:var(--vio);font-weight:600}}
.tk .tot{{display:flex;justify-content:space-between;font:600 28px/1.4 var(--fr);color:var(--nv);margin-top:6px}}
.ft{{margin-top:34px;font:500 38px/1.2 var(--fr);color:var(--nv);width:700px}} .ft .em{{color:var(--vio)}}"""
    rows = "".join(f'<div class="r" style="{A("cutIn", D(g, t), .12, "linear")}"><span>{esc(lab)}</span><i>{esc(v)}</i></div>' for lab, v, t in g['rows'])
    inner = (f'<div class="capd k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + (
        f'<div class="tk"><div class="hd">{esc(g["title"])}</div><div class="sb">{esc(g["sub"])}</div><div class="dl"></div>{rows}<div class="dl"></div>'
        f'<div class="tot" style="{A("cutIn", D(g, g["t_tot"]), .12, "linear")}"><span>{esc(g["tot"][0])}</span><span>{esc(g["tot"][1])}</span></div></div>')
    if g.get('foot'): inner += f'<div class="ft" style="{A("rise", D(g, g["foot"][1]), .55)}">{emph(g["foot"][0])}</div>'
    return card_page_ref(g, inner, css)

def t_rcta(g):
    css = f"""
.cd{{background:rgba(255,255,255,.96);padding:40px 46px 44px;border-top:6px solid var(--vio);width:760px;{A("rise", D(g, g['src'][0]), .6)}}}
.cd .t{{font:500 50px/1.08 var(--fr);color:var(--nv);letter-spacing:-.006em;margin:16px 0 22px}}
.cd .it{{display:flex;gap:18px;align-items:baseline;font:500 29px/1.3 var(--fr);color:var(--nv);padding:12px 0;border-top:1px solid rgba(13,8,46,.12)}}
.cd .it b{{font:300 34px/1 var(--fr);color:var(--vio);min-width:46px}}
.bt{{display:inline-flex;align-items:center;gap:16px;margin-top:28px;background:var(--vio);color:#fff;font:600 21px/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;padding:20px 28px;{A("kpop", D(g, g['t_btn']), .5, "var(--spring)")}}}"""
    its = "".join(f'<div class="it" style="{A("slideR", D(g, t), .5)}"><b>{i+1:02d}</b><span>{emph(x)}</span></div>' for i, (x, t) in enumerate(g['items']))
    inner = f'<div class="cd"><div class="capd">{esc(g["kicker"])}</div><div class="t">{emph(g["title"])}</div>{its}<div class="bt">{esc(g["btn"])} ↓</div></div>'
    return card_page_ref(g, inner, css)

# ----------------------------------------------------------------------------- plein écran
def t_rquote(g):
    """Affirmation plein écran, mot à mot (cinétique), mots forts en lavande."""
    css = f"""
.k{{position:absolute;left:220px;top:{g.get('y', 330) - 70}px;{A("slideL", .15, .45)}}}
.q{{position:absolute;left:214px;top:{g.get('y', 330)}px;width:1480px;font:500 {g.get('size', 92)}px/1.06 var(--fr);color:var(--iv);letter-spacing:-.008em}}
.q span{{display:inline-block}} .q .em{{color:var(--lav);font-weight:500}}
.s{{position:absolute;left:220px;top:{g.get('sub_y', 700)}px;width:1400px;font:400 40px/1.25 var(--fr);color:rgba(244,243,248,.74)}}
.s .em{{color:var(--lav)}}
.hr{{position:absolute;left:220px;top:{g.get('sub_y', 700) - 34}px;width:140px}}
.nb{{position:absolute;left:220px;bottom:110px;width:1300px}}
.ic{{position:absolute;right:230px;top:300px;width:300px;height:300px}}"""
    import re as _r
    html_words = []
    for part in g['lines']:
        txt, t = part[0], part[1]
        d = D(g, t)
        for w in txt.split(' '):
            em = w.startswith('*') or w.endswith('*') or g.get('_em')
            if w.startswith('*') and not w.endswith('*'): g['_em'] = True
            if w.endswith('*'): g['_em'] = False
            ww = esc(w.strip('*'))
            html_words.append(f'<span class="{"em" if em else ""}" style="{A("blurIn", d, .5)}">{ww}</span> ')
            d += .09
        html_words.append('<br>' if part is not g['lines'][-1] and len(part) > 2 and part[2] == 'br' else '')
    body = (f'<div class="cap k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + f'<div class="q">{"".join(html_words)}</div>'
    if g.get('sub'):
        body += f'<div class="hair hr" style="{A("grow", D(g, g["sub"][1]) - .1, .5)}"></div><div class="s" style="{A("rise", D(g, g["sub"][1]), .55)}">{emph(g["sub"][0])}</div>'
    if g.get('note'):
        body += f'<div class="src nb" style="{A("fade", D(g, g.get("t_note", g["src"][0])), .5)}"><span class="nt">{esc(g.get("note_tag", "Source"))}</span>{esc(g["note"])}</div>'
    if g.get('icon') == 'vault':
        d = D(g, g['src'][0]) + .2
        body += (f'<svg class="ic" viewBox="0 0 300 300" style="{A("fade", d, .5)}"><g fill="none" stroke="#A99FFF" stroke-width="3">'
                 f'<rect x="20" y="20" width="260" height="260" rx="10" stroke-dasharray="1040" stroke-dashoffset="1040" style="{A("draw", d, 1.0)}"/>'
                 f'<circle cx="150" cy="150" r="88" stroke-dasharray="553" stroke-dashoffset="553" style="{A("draw", d + .3, .9)}"/>'
                 f'<g style="transform-origin:150px 150px;animation:spin 2.4s var(--ease) {d + .6:.2f}s both">'
                 + "".join(f'<line x1="150" y1="150" x2="{150 + 70 * __import__("math").cos(k * 1.0472):.1f}" y2="{150 + 70 * __import__("math").sin(k * 1.0472):.1f}"/>' for k in range(6))
                 + '<circle cx="150" cy="150" r="16" fill="#0D082E"/></g><rect x="268" y="110" width="16" height="80" fill="#A99FFF"/></g></svg>')
        css += "@keyframes spin{from{transform:rotate(-120deg)}to{transform:rotate(0)}}"
    return full_page(g, body, css)

def t_rcompare(g):
    """Comparaison en deux colonnes séparées par un filet vertical."""
    L, R = g['left'], g['right']
    css = f"""
.k{{position:absolute;left:180px;top:170px;{A("slideL", .1, .45)}}}
.tt{{position:absolute;left:176px;top:210px;width:1500px;font:500 64px/1.05 var(--fr);color:var(--iv);letter-spacing:-.006em;{A("rise", .18, .55)}}}
.vl{{position:absolute;left:959px;top:{g.get('col_y', 380)}px;width:1.5px;height:{g.get('vl_h', 440)}px;background:rgba(169,159,255,.5);transform-origin:top;{A("growY", .3, .7)}}}
.col{{position:absolute;top:{g.get('col_y', 380)}px;width:660px}}
.col .c{{margin-bottom:16px}}
.col .h{{font:500 60px/1.04 var(--fr);color:var(--iv);letter-spacing:-.006em;margin-bottom:30px}}
.col .r{{display:flex;gap:18px;align-items:baseline;font:400 38px/1.22 var(--fr);color:rgba(244,243,248,.88);padding:14px 0;border-top:1px solid rgba(169,159,255,.22)}}
.col .r .m{{font:600 30px/1 var(--sans);width:34px;flex:none;color:var(--lav)}} .col .r .m.ok{{color:#5BD39A}} .col .r .m.no{{color:#FF7A7F}}
.col .r .em{{color:var(--lav)}}
.ft{{position:absolute;left:180px;right:180px;top:{g.get('foot_y', 890)}px;text-align:center;font:500 46px/1.15 var(--fr);color:var(--lav);letter-spacing:-.015em}}
.nb{{position:absolute;left:180px;right:180px;bottom:44px;text-align:center}}"""
    def col(c, x, side):
        d = D(g, c['t'])
        rows = ""
        for r in c['rows']:
            txt, t = r[0], r[1]; m = r[2] if len(r) > 2 else ''
            mk = {'ok': '✓', 'no': '✗'}.get(m, '—')
            rows += f'<div class="r" style="{A("slideR" if side == "R" else "slideL", D(g, t), .5)}"><span class="m {m}">{mk}</span><span>{emph(txt)}</span></div>'
        return (f'<div class="col" style="left:{x}px"><div class="cap c" style="{A("fade", d, .4)}">{esc(c["k"])}</div>'
                f'<div class="h" style="{A("rise", d + .05, .55)}">{emph(c["h"])}</div>{rows}</div>')
    body = (f'<div class="cap k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + (f'<div class="tt">{emph(g["title"])}</div>' if g.get('title') else '')
    body += '<div class="vl"></div>' + col(L, 180, 'L') + col(R, 1080, 'R')
    if g.get('foot'): body += f'<div class="ft" style="{A("blurIn", D(g, g["foot"][1]), .6)}">{emph(g["foot"][0])}</div>'
    if g.get('note'): body += f'<div class="src nb" style="{A("fade", D(g, g.get("t_note", g["src"][0])), .5)}"><span class="nt">{esc(g.get("note_tag", "Nuance"))}</span>{esc(g["note"])}</div>'
    return full_page(g, body, css)

def t_rtimeline(g):
    """Frise : le trait se dessine, les dates tombent une à une (calendrier)."""
    ev = g['events']; n = len(ev)
    x0, x1, y = 200, 1720, 600
    css = f"""
.k{{position:absolute;left:200px;top:140px;{A("slideL", .1, .45)}}}
.tt{{position:absolute;left:196px;top:180px;width:1500px;font:500 66px/1.05 var(--fr);color:var(--iv);letter-spacing:-.006em;{A("rise", .18, .55)}}}
.ax{{position:absolute;left:{x0}px;top:{y}px;width:{x1 - x0}px;height:1.5px;background:rgba(169,159,255,.55);transform-origin:left;{A("grow", .3, 1.1)}}}
.ev{{position:absolute;width:{(x1 - x0) / n - 30:.0f}px}}
.ev .dt{{position:absolute;left:-7px;top:-7px;width:14px;height:14px;border-radius:50%;background:var(--lav)}}
.ev .d{{font:600 21px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--lav)}}
.ev .x{{font:400 38px/1.2 var(--fr);color:var(--iv);margin-top:14px}}
.ev .x .em{{color:var(--lav)}}
.nb{{position:absolute;left:200px;bottom:70px;width:1500px}}"""
    body = (f'<div class="cap k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + f'<div class="tt">{emph(g["title"])}</div><div class="ax"></div>'
    for i, (dte, txt, t) in enumerate(ev):
        x = x0 + i * (x1 - x0) / n
        up = i % 2 == 0
        d = D(g, t)
        body += (f'<div class="ev" style="left:{x:.0f}px;top:{y}px"><div class="dt" style="{A("kpop", d, .4, "var(--spring)")}"></div>'
                 f'<div style="position:absolute;left:0;{"bottom:34px" if up else "top:34px"};width:100%;{A("rise", d + .05, .5)}">'
                 f'<div class="d">{esc(dte)}</div><div class="x">{emph(txt)}</div></div></div>')
    if g.get('note'): body += f'<div class="src nb" style="{A("fade", D(g, g.get("t_note", g["src"][0])), .5)}"><span class="nt">Sources</span>{esc(g["note"])}</div>'
    return full_page(g, body, css)

def t_rchart(g):
    """Courbe minimaliste (SVG) : chaque série se trace au rythme de la parole ; étiquettes au bout de la ligne."""
    W_, H_, X0, Y0 = g.get('cw', 1060), 470, 270, 330
    css = f"""
.k{{position:absolute;left:270px;top:130px;{A("slideL", .1, .45)}}}
.tt{{position:absolute;left:266px;top:170px;width:1400px;font:500 62px/1.05 var(--fr);color:var(--iv);letter-spacing:-.006em;{A("rise", .18, .55)}}}
svg.ch{{position:absolute;left:{X0}px;top:{Y0}px;overflow:visible}}
.lab{{position:absolute;font:400 31px/1.2 var(--fr);color:var(--iv);width:440px}}
.lab .em{{color:var(--lav)}} .lab .lk{{display:block;font:600 17px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;margin-bottom:10px}}
.yl{{position:absolute;font:600 17px/1 var(--sans);letter-spacing:.16em;color:rgba(244,243,248,.5)}}
.ft{{position:absolute;left:270px;width:1400px;top:880px;font:500 44px/1.15 var(--fr);color:var(--lav)}}
.nb{{position:absolute;left:270px;bottom:44px;width:1400px}}"""
    svg = f'<svg class="ch" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}">'
    svg += f'<line x1="0" y1="{H_}" x2="{W_}" y2="{H_}" stroke="rgba(169,159,255,.45)" stroke-width="1.5" stroke-dasharray="{W_}" stroke-dashoffset="{W_}" style="{A("draw", .25, .8)}"/>'
    svg += f'<line x1="0" y1="0" x2="0" y2="{H_}" stroke="rgba(169,159,255,.25)" stroke-width="1.5"/>'
    labs = ""
    for s in g['series']:
        pts = [(x * W_, (1 - y) * H_) for x, y in s['pts']]
        dpath = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        L_ = sum(((pts[i+1][0]-pts[i][0])**2 + (pts[i+1][1]-pts[i][1])**2) ** .5 for i in range(len(pts) - 1)) + 2
        d = D(g, s['t'])
        col = s.get('color', '#A99FFF')
        dash = f'stroke-dasharray="{L_:.0f}" stroke-dashoffset="{L_:.0f}"'
        svg += f'<path d="{dpath}" fill="none" stroke="{col}" stroke-width="{s.get("w", 5)}" stroke-linecap="round" stroke-linejoin="round" {dash} style="{A("draw", d, s.get("dur", 1.6), "cubic-bezier(.45,0,.2,1)")}"/>'
        ex, ey = pts[-1]
        svg += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="9" fill="{col}" style="{A("kpop", d + s.get("dur", 1.6) - .1, .4, "var(--spring)")}"/>'
        lx, ly = s.get('lab_at', (ex + 30, ey - 30))
        labs += f'<div class="lab" style="left:{X0 + lx:.0f}px;top:{Y0 + ly:.0f}px;{A("rise", d + s.get("dur", 1.6) - .2, .5)}"><span class="lk" style="color:{col}">{esc(s["k"])}</span>{emph(s["label"])}</div>'
        for m in s.get('marks', []):          # repère ponctuel sur la courbe (ex. « −20 % »)
            mx, my = m['x'] * W_, (1 - m['y']) * H_
            svg += (f'<g style="{A("kpop", D(g, m["t"]), .45, "var(--spring)")}"><line x1="{mx:.0f}" y1="{(1 - m["y0"]) * H_:.0f}" x2="{mx:.0f}" y2="{my:.0f}" stroke="#FF7A7F" stroke-width="2" stroke-dasharray="6 6"/>'
                    f'<text x="{mx + 18:.0f}" y="{(my + (1 - m["y0"]) * H_) / 2 + 14:.0f}" fill="#FF7A7F" font-family="Fraunces" font-size="46" font-weight="600">{esc(m["txt"])}</text></g>')
    svg += '</svg>'
    yl = "".join(f'<div class="yl" style="left:{X0 - 40 - 8 * len(t)}px;top:{Y0 + (1 - v) * H_ - 9:.0f}px;{A("fade", .4, .4)}">{esc(t)}</div>' for v, t in g.get('yticks', []))
    body = (f'<div class="cap k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + f'<div class="tt">{emph(g["title"])}</div>' + svg + labs + yl
    if g.get('foot'): body += f'<div class="ft" style="{A("blurIn", D(g, g["foot"][1]), .6)}">{emph(g["foot"][0])}</div>'
    if g.get('note'): body += f'<div class="src nb" style="{A("fade", D(g, g.get("t_note", g["src"][0])), .5)}"><span class="nt">{esc(g.get("note_tag", "Illustration"))}</span>{esc(g["note"])}</div>'
    return full_page(g, body, css)

def t_rdoc(g):
    """Document posé sur le fond navy + loupe qui passe sur les lignes vérifiées + tampon final."""
    rows = g['rows']
    css = f"""
.k{{position:absolute;left:1120px;top:300px;{A("slideL", .1, .45)}}}
.tt{{position:absolute;left:1116px;top:342px;width:640px;font:500 62px/1.05 var(--fr);color:var(--iv);letter-spacing:-.006em;{A("rise", .18, .55)}}}
.sb{{position:absolute;left:1120px;top:560px;width:620px;font:400 32px/1.3 var(--fr);color:rgba(244,243,248,.72);{A("rise", .35, .55)}}}
.doc{{position:absolute;left:230px;top:150px;width:720px;height:800px;background:#FBFAFD;transform:rotate(-2.2deg);padding:64px 66px;{A("rise", .1, .7)}}}
.doc .dh{{font:600 34px/1.1 var(--fr);color:var(--nv)}}
.doc .ds{{font:600 15px/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:#6B6880;margin:14px 0 30px}}
.doc .ln{{height:12px;background:rgba(13,8,46,.10);margin:0 0 16px;border-radius:2px}}
.doc .r{{display:flex;gap:18px;align-items:center;font:500 30px/1.2 var(--fr);color:var(--nv);padding:20px 0;border-top:1px solid rgba(13,8,46,.13)}}
.doc .r .bx{{width:34px;height:34px;border:2.5px solid var(--nv);flex:none;position:relative}}
.doc .r .bx i{{position:absolute;inset:4px;background:var(--vio)}}
.stp{{position:absolute;left:{g.get('stamp_x', 470)}px;top:{g.get('stamp_y', 760)}px;padding:16px 30px;border:5px solid #E5484D;color:#E5484D;font:700 52px/1 var(--fr);letter-spacing:.06em;text-transform:uppercase}}
.lens{{position:absolute;width:230px;height:230px;left:0;top:0}}"""
    doc = f'<div class="doc"><div class="dh">{esc(g["doc"])}</div><div class="ds">{esc(g["doc_sub"])}</div>'
    doc += "".join(f'<div class="ln" style="width:{w}%"></div>' for w in (96, 88, 92, 64))
    path = []
    for i, (txt, t) in enumerate(rows):
        d = D(g, t)
        doc += f'<div class="r" style="{A("cutIn", d, .2)}"><div class="bx"><i style="{A("kpop", d + .4, .35, "var(--spring)")}"></i></div><span>{emph(txt)}</span></div>'
        path.append((d, i))
    doc += "".join(f'<div class="ln" style="width:{w}%;margin-top:22px"></div>' for w in (90, 70))
    doc += '</div>'
    # loupe : glisse d'une ligne à l'autre (keyframes calculées)
    dur = span(g)[1] - span(g)[0]
    y_of = lambda i: 150 + 64 + 34 + 45 + 4 * 28 + i * 77
    kf = [f"0%{{transform:translate(560px,{y_of(0) - 150}px);opacity:0}}"]
    for d, i in path:
        p = min(99, max(1, d / dur * 100))
        kf.append(f"{p:.2f}%{{transform:translate({640 + 20 * (i % 2)}px,{y_of(i) - 120}px);opacity:1}}")
    kf.append(f"100%{{transform:translate({660}px,{y_of(path[-1][1]) - 120}px);opacity:1}}")
    css += "@keyframes lensmv{" + "".join(kf) + "}" + f".lens{{animation:lensmv {dur:.2f}s cubic-bezier(.5,0,.3,1) 0s both}}"
    lens = ('<svg class="lens" viewBox="0 0 230 230"><circle cx="95" cy="95" r="70" fill="rgba(169,159,255,.14)" stroke="#5B4BFF" stroke-width="9"/>'
            '<line x1="146" y1="146" x2="214" y2="214" stroke="#5B4BFF" stroke-width="18" stroke-linecap="round"/></svg>')
    body = doc + lens + (f'<div class="cap k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + f'<div class="tt">{emph(g["title"])}</div>'
    if g.get('sub'): body += f'<div class="sb">{emph(g["sub"])}</div>'
    if g.get('stamp'): body += f'<div class="stp" style="{A("stamp", D(g, g["stamp"][1]), .45, "cubic-bezier(.3,1.4,.6,1)")}">{esc(g["stamp"][0])}</div>'
    return full_page(g, body, css)

def t_recap(g):
    """Synthèse : les 5 critères numérotés s'alignent un à un."""
    css = f"""
.k{{position:absolute;left:180px;top:170px;{A("slideL", .1, .45)}}}
.tt{{position:absolute;left:176px;top:212px;width:1560px;font:500 70px/1.05 var(--fr);color:var(--iv);letter-spacing:-.006em;{A("rise", .18, .55)}}}
.row{{position:absolute;left:180px;right:180px;top:470px;display:flex;gap:26px}}
.c{{flex:1;border-top:1.5px solid rgba(169,159,255,.55);padding-top:26px}}
.c .n{{font:300 88px/.9 var(--fr);color:var(--lav)}}
.c .h{{font:500 36px/1.15 var(--fr);color:var(--iv);margin-top:22px}}
.ft{{position:absolute;left:180px;top:820px;font:500 46px/1.1 var(--fr);color:var(--lav)}}"""
    cells = "".join(f'<div class="c" style="{A("rise", D(g, t), .5)}"><div class="n">{i+1:02d}</div><div class="h">{emph(h)}</div></div>' for i, (h, t) in enumerate(g['steps']))
    body = (f'<div class="cap k">{esc(g["kicker"])}</div>' if g.get('kicker') else '') + f'<div class="tt">{emph(g["title"])}</div><div class="row">{cells}</div>'
    if g.get('foot'): body += f'<div class="ft" style="{A("blurIn", D(g, g["foot"][1]), .6)}">{emph(g["foot"][0])}</div>'
    return full_page(g, body, css)

EMPH_CSS_FIX = ".em{font-weight:inherit}"
