"""Short 9:16 (1080x1920) tiré de « Les 10 meilleurs pays pour s'expatrier en 2027 » — style de la vidéo longue, en plus poussé :
- caméra plein cadre vertical, recadrages A / C / B alternés (punch-in) toutes les ~2,6-3,5 s, poussée lente ;
- motion design et B-roll en PLEIN ÉCRAN : aucune incrustation caméra (pas d'encart avec le visage) ;
- cartes Fynovates (ivoire / nuit navy, Lexend, papier déchiré) + compteur animé, camembert, schéma vertical ;
- accroche en ouverture, barre de progression, sous-titres Lexend avec mots-clés sur papier déchiré ;
- voix montée sur les mêmes coupes que la vidéo longue (silences ramenés à 0,18–0,24 s), fond musical discret ~17 dB sous la voix.
usage : python3 short.py <id> [--stage cam,cards,audio,subs,compose] [--preview]
"""
import json, os, re, sys, copy, subprocess, importlib.util, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); YT = os.path.dirname(HERE); V9 = os.path.join(YT, 'v9_top10')
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
sys.path.insert(0, V9)
E = _load('v9e', os.path.join(V9, 'engine.py'))          # découpage, son, sous-titres, B-roll : mêmes réglages que la vidéo longue
sys.path.insert(0, HERE)
import sk9 as SK
from shorts import SHORTS
from pays12 import PAYS
SHORTS = SHORTS + PAYS

BUILD, OUT = os.path.join(HERE, 'build'), os.path.join(HERE, 'output')
E.BUILD, E.OUT = BUILD, OUT
FPS, W, Hh = 25, 1080, 1920
MEZZ, RENDER, GRADE = E.MEZZ, E.RENDER, E.GRADE
FRAMES = {'A': (606, 680, 0), 'B': (520, 722, 22), 'C': (450, 758, 46)}   # largeur, x, y dans l'image 1920x1080 (hauteur = l·16/9)
ORDER = ['A', 'C', 'B', 'A', 'B', 'C']
MIN_SHOT = int(2.6 * FPS)
SUB_Y_CAM, SUB_Y_CARD = 1330, 1500
TF = 6                                                     # fondu d'entrée / sortie des habillages (images)
ease5 = E.ease5
class _Clip(E.Clip):                                               # B-roll : banque v9, sinon banque des shorts « pays 2027 »
    def __init__(self, name):
        p = os.path.join(E.BROLL_DIR, name + '.mp4')
        self.cap = cv2.VideoCapture(p if os.path.exists(p) else os.path.join(YT, 'shorts_pays', 'assets', 'broll', name + '.mp4'))
E.Clip = _Clip

# ------------------------------------------------------------------ caméra
def shot_starts(segs):
    out, acc = [0], 0
    for i, (s, e) in enumerate(segs):
        if i and acc >= MIN_SHOT: out.append(i); acc = 0
        acc += e - s
    if len(out) > 1 and sum(e - s for s, e in segs[out[-1]:]) < MIN_SHOT * .6: out.pop()
    return out

def stage_cam(ep, segs):
    d = os.path.join(BUILD, ep['id']); os.makedirs(d, exist_ok=True); parts = []; ss = set(shot_starts(segs)); n = -1; prev = None
    for i, (s, e) in enumerate(segs):
        if i in ss:
            n += 1; fr = ORDER[n % len(ORDER)]
            if fr == prev: n += 1; fr = ORDER[n % len(ORDER)]
            prev = fr
        w, x, y = FRAMES[prev]; h = round(w * 16 / 9)
        out = os.path.join(d, f'c{i:03d}.mp4'); parts.append(out)
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{s / FPS:.4f}', '-i', MEZZ, '-frames:v', str(e - s), '-an',
                        '-vf', f'crop={w}:{h}:{x}:{y},scale={W}:{Hh}:flags=lanczos,{GRADE},format=yuv420p',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-r', str(FPS), out], check=True)
    lst = os.path.join(d, 'cam_list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(d, 'cam.mp4')], check=True)
    for p in parts: os.remove(p)

# ------------------------------------------------------------------ habillages plein écran : cartes et B-roll sur une même piste
def items(ep, o):
    """[(a, b, 'card', k) | (a, b, 'broll', nom)] en images de sortie, triés ; deux habillages séparés de < 3 s s'enchaînent."""
    it = [(round(o(c['src'][0]) * FPS), round(o(c['src'][1]) * FPS), 'card', k) for k, c in enumerate(ep['cards'])]
    it += [(round(o(t0) * FPS), round(o(t1) * FPS), 'broll', n) for t0, t1, n in ep.get('broll', ())]
    nh = round(ep.get('hook_dur', 0) * FPS) + (4 if ep.get('hook_layer', {}).get('split') else 0)   # rien ne recouvre l'accroche
    it = sorted((max(a, nh), b, *r) for a, b, *r in it if b > nh)
    for k in range(len(it) - 1):
        if 0 < it[k + 1][0] - it[k][1] < 3 * FPS: it[k] = (it[k][0], it[k + 1][0]) + it[k][2:]
    return it

def html_jobs(jobs):
    env = dict(os.environ, VW=str(W), VH=str(Hh)); run = []
    for j in jobs:
        j = ['sh', '-c', subprocess.list2cmdline(j) + ' && python3 ' + os.path.join(V9, 'squash.py') + ' ' + j[3]]
        run.append(subprocess.Popen(j, env=env))
        while sum(p.poll() is None for p in run) >= 3: run[[p.poll() is None for p in run].index(True)].wait()
    for p in run: p.wait()

def to_local(x, o, t0):
    if isinstance(x, dict): return {k: (v if k in ('src',) else to_local(v, o, t0)) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return type(x)(to_local(v, o, t0) for v in x)
    if isinstance(x, float): return round(o(x) - t0, 3)
    return x

def clean(dd):
    os.makedirs(dd, exist_ok=True)
    for f in os.listdir(dd):
        if f.endswith(('.png', '.webp')): os.remove(os.path.join(dd, f))

def stage_cards(ep, o, total):
    d = os.path.join(BUILD, ep['id']); jobs = []
    for a, b, kind, k in items(ep, o):
        if kind != 'card' or b <= a: continue
        c = ep['cards'][k]; cd = os.path.join(d, f'card{k:02d}'); clean(cd)
        loc = to_local(copy.deepcopy(c), o, a / FPS); loc['dur'] = (b - a) / FPS
        open(os.path.join(cd, 'index.html'), 'w').write(SK.page(loc))
        jobs.append(['node', RENDER, os.path.join(cd, 'index.html'), cd, f'{(b - a) / FPS:.3f}', str(FPS)])
    for name, (t0, dur, html) in overlays(ep, o, total).items():
        od = os.path.join(d, name); clean(od); open(os.path.join(od, 'index.html'), 'w').write(html)
        jobs.append(['node', RENDER, os.path.join(od, 'index.html'), od, f'{dur:.3f}', str(FPS)])
    html_jobs(jobs)

# ------------------------------------------------------------------ calques transparents : accroche, renvoi vers la vidéo complète
HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Lex;src:url('file://{SK.FONTS}/b_45b4c66f2c.woff2') format('woff2');font-weight:100 900}}
@font-face{{font-family:Lex;src:url('file://{SK.FONTS}/b_83ea954453.woff2') format('woff2');font-weight:100 900;unicode-range:U+0100-02BA,U+2020,U+20A0-20AB}}
html,body{{margin:0;width:{W}px;height:{Hh}px;background:transparent;overflow:hidden;font-family:Lex;-webkit-font-smoothing:antialiased}}
.w{{display:inline-block;animation:wi .45s cubic-bezier(.16,1,.3,1) both}}
@keyframes wi{{from{{opacity:0;transform:translateY(.3em)}}to{{opacity:1;transform:none}}}}
.sheet{{position:relative;display:inline-block;filter:drop-shadow(0 14px 22px rgba(13,8,46,.45))}}
.sheet:before{{content:'';position:absolute;inset:0;background:linear-gradient(175deg,#FFFFFF,#F1F0F7);
  clip-path:polygon(0% 5%,5% 1%,11% 4%,18% 0%,26% 4%,33% 1%,41% 5%,49% 1%,57% 4%,64% 0%,72% 4%,80% 1%,88% 5%,95% 1%,100% 6%,99% 50%,100% 95%,94% 99%,87% 96%,79% 100%,71% 96%,63% 99%,55% 95%,47% 100%,39% 96%,31% 99%,23% 95%,15% 100%,8% 96%,1% 99%,0% 94%,1% 50%)}}
"""
TAIL = '<i id="m"></i><script>document.fonts.ready.then(()=>{window.READY=true});</script></body></html>'

def words(txt, t0, step=.08):
    return ' '.join(f'<span class="w" style="animation-delay:{t0 + i * step:.2f}s">{w}</span>' for i, w in enumerate(txt.split()))

def hook_html(h, dur):
    tag, big, sub = h
    return HEAD + f"""
.wrap{{position:absolute;left:50%;top:1040px;transform:translate(-50%,-50%);text-align:center;animation:out .3s ease {dur - .3:.2f}s forwards}}
.tag{{display:inline-block;padding:12px 26px;border-radius:40px;background:{SK.V};color:#fff;font-size:34px;font-weight:600;letter-spacing:.02em;
  box-shadow:0 10px 24px rgba(13,8,46,.35);animation:pop .45s cubic-bezier(.3,1.5,.5,1) .05s both}}
.sheet{{margin-top:22px;padding:18px 54px 26px;transform:rotate(-2deg);animation:slap .5s cubic-bezier(.16,1,.3,1) .2s both}}
.big{{position:relative;font-size:150px;font-weight:750;letter-spacing:-.03em;color:{SK.INK};line-height:1}}
.sub{{margin:26px auto 0;width:960px;font-size:60px;line-height:1.2;font-weight:650;color:#fff;text-shadow:0 4px 26px rgba(0,0,0,.6)}}
.sub b{{color:#C9C2FF}}
@keyframes pop{{from{{opacity:0;transform:scale(.8)}}}}
@keyframes slap{{from{{opacity:0;transform:rotate(-6deg) scale(1.25)}}}}
@keyframes out{{to{{opacity:0;transform:translate(-50%,-50%) scale(.96)}}}}
</style></head><body><div class="wrap"><div class="tag">{tag}</div><br><div class="sheet"><div class="big">{big}</div></div>
<div class="sub">{words(sub, .75, .12)}</div></div><i id="m"></i><script>document.fonts.ready.then(()=>{{const b=document.querySelector('.big'),s=document.querySelector('.sheet');
if(s.offsetWidth>980)b.style.fontSize=(150*870/(s.offsetWidth-108)).toFixed(0)+'px';window.READY=true}});</script></body></html>"""

def hook2_t(h):
    """Instants clés de l'accroche v2 : (claque du chiffre géant, relance)."""
    t2 = .1 + len(h['lines'][0].split()) * .1 + .1
    return t2, t2 + .75 + len(h['lines'][2].split()) * .06 + .2

def hook2_html(h, dur):
    """Accroche v2 « qui en jette » : typo XXL en capitales révélée ligne à ligne, chiffre géant en dégradé lumineux avec échos,
    onde de choc + étincelles + secousse à l'impact, reflet qui balaie, surligneur violet, relance en verre dépoli avec curseur."""
    l1, l2, l3 = h['lines']; kick = h.get('kicker', ''); t2, tk = hook2_t(h)
    w1 = ' '.join(f'<span class="m"><span class="r" style="animation-delay:{.1 + i * .1:.2f}s">{w}</span></span>' for i, w in enumerate(l1.split()))
    w3 = ' '.join(f'<span class="m"><span class="r" style="animation-delay:{t2 + .55 + i * .06:.2f}s">{w}</span></span>' for i, w in enumerate(l3.split()))
    sparks = ''.join(f'<i class="sp" style="--a:{k * 30 + 8}deg;--d:{230 + (k * 37) % 90}px"></i>' for k in range(12))
    return HEAD + f"""
.veil{{position:absolute;inset:0;background:radial-gradient(120% 60% at 50% 62%,rgba(13,8,46,.92) 0%,rgba(13,8,46,.78) 45%,rgba(13,8,46,.05) 85%);
  animation:fi .3s ease both, o2 .3s ease {dur - .3:.2f}s forwards}}
.glow{{position:absolute;left:50%;top:1080px;width:900px;height:900px;margin:-450px 0 0 -450px;border-radius:50%;
  background:radial-gradient(circle,rgba(91,75,255,.55),rgba(91,75,255,0) 65%);animation:gl .8s ease {t2:.2f}s both}}
.wrap{{position:absolute;left:50%;top:1090px;transform:translate(-50%,-50%);width:1040px;text-align:center;animation:out .3s ease {dur - .3:.2f}s forwards}}
.shk{{animation:shk .34s linear {t2 + .02:.2f}s both}}
.m{{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .04em .06em}}
.r{{display:inline-block;animation:rv .5s cubic-bezier(.16,1,.3,1) both}}
.l1{{font-size:80px;font-weight:800;color:#fff;letter-spacing:-.01em;text-transform:uppercase;line-height:1.02}}
.bw{{position:relative;height:390px;margin:10px 0 4px}}
.big{{position:absolute;left:0;right:0;top:0;font-size:400px;font-weight:900;letter-spacing:-.05em;line-height:1;white-space:nowrap}}
.big.f{{background:linear-gradient(100deg,#fff 0%,#fff 38%,#E6E1FF 45%,#ffffff 50%,#C9C2FF 56%,#fff 64%,#fff 100%);background-size:300% 100%;
  background-position:100% 0;-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 34px rgba(91,75,255,.95)) drop-shadow(0 12px 30px rgba(0,0,0,.5));
  animation:sm .55s cubic-bezier(.2,1.5,.35,1) {t2:.2f}s both, sh 1.1s ease {t2 + .55:.2f}s both}}
.big.e{{color:transparent;-webkit-text-stroke:3px rgba(169,159,255,.9);animation:ec .9s cubic-bezier(.16,1,.3,1) both}}
.ring{{position:absolute;left:50%;top:50%;width:300px;height:300px;margin:-150px 0 0 -150px;border-radius:50%;border:14px solid {SK.LAV};
  opacity:0;animation:rg .7s cubic-bezier(.16,1,.3,1) {t2 + .05:.2f}s both}}
.sp{{position:absolute;left:50%;top:50%;width:46px;height:8px;margin:-4px 0 0 -23px;border-radius:4px;background:#fff;opacity:0;
  transform:rotate(var(--a)) translateX(0);animation:spk .55s cubic-bezier(.16,1,.3,1) {t2 + .05:.2f}s both}}
.l3{{margin-top:10px;font-size:64px;font-weight:800;color:#fff;text-transform:uppercase;letter-spacing:-.005em}}
.hl{{position:relative;display:inline-block;padding:6px 22px 12px}}
.hl:before{{content:'';position:absolute;inset:0;background:{SK.V};border-radius:14px;transform:skew(-6deg) scaleX(0);transform-origin:left;
  box-shadow:0 14px 34px rgba(91,75,255,.55);animation:hl .45s cubic-bezier(.16,1,.3,1) {t2 + .45:.2f}s both}}
.hl span.m{{position:relative}}
.kick{{display:inline-flex;align-items:center;gap:6px;margin-top:40px;padding:18px 30px;border-radius:24px;background:rgba(255,255,255,.14);
  border:2px solid rgba(255,255,255,.35);backdrop-filter:blur(14px);font-size:52px;font-weight:650;color:#fff;
  box-shadow:0 18px 40px rgba(0,0,0,.35);animation:kin .5s cubic-bezier(.3,1.4,.5,1) {tk:.2f}s both}}
.kick b{{color:#C9C2FF;font-weight:800}}
.cur{{display:inline-block;width:5px;height:48px;background:#fff;margin-left:4px;animation:bl .8s steps(1) {tk:.2f}s infinite}}
@keyframes fi{{from{{opacity:0}}}} @keyframes o2{{to{{opacity:0}}}}
@keyframes rv{{from{{transform:translateY(110%)}}}}
@keyframes sm{{0%{{opacity:0;transform:scale(2.6)}}55%{{opacity:1}}100%{{transform:scale(1)}}}}
@keyframes sh{{to{{background-position:0% 0}}}}
@keyframes ec{{0%{{opacity:0;transform:scale(1)}}25%{{opacity:.9}}100%{{opacity:0;transform:scale(var(--s))}}}}
@keyframes rg{{0%{{opacity:0;transform:scale(.3)}}8%{{opacity:1;transform:scale(.4)}}100%{{opacity:0;transform:scale(3.4);border-width:2px}}}}
@keyframes spk{{0%{{opacity:0;transform:rotate(var(--a)) translateX(60px)}}8%{{opacity:1;transform:rotate(var(--a)) translateX(80px)}}100%{{opacity:0;transform:rotate(var(--a)) translateX(var(--d))}}}}
@keyframes gl{{from{{opacity:0;transform:scale(.4)}}}}
@keyframes shk{{0%,100%{{transform:none}}15%{{transform:translate(-14px,8px) rotate(-.8deg)}}35%{{transform:translate(12px,-6px) rotate(.6deg)}}
  55%{{transform:translate(-8px,4px)}}75%{{transform:translate(5px,-2px)}}}}
@keyframes hl{{to{{transform:skew(-6deg) scaleX(1)}}}}
@keyframes kin{{from{{opacity:0;transform:translateY(50px) scale(.9)}}}}
@keyframes bl{{50%{{opacity:0}}}}
@keyframes out{{to{{opacity:0;transform:translate(-50%,-50%) scale(1.06)}}}}
</style></head><body><div class="veil"></div><div class="glow"></div>
<div class="wrap"><div class="shk">
<div class="l1">{w1}</div>
<div class="bw"><div class="ring"></div>{sparks}
<div class="big e" style="--s:1.35;animation-delay:{t2 + .08:.2f}s">{l2}</div><div class="big e" style="--s:1.7;animation-delay:{t2 + .16:.2f}s">{l2}</div>
<div class="big f">{l2}</div></div>
<div class="l3"><span class="hl">{w3}</span></div>
{f'<div class="kick">{kick}<span class="cur"></span></div>' if kick else ''}
</div></div>
<i id="m"></i><script>document.fonts.ready.then(()=>{{const b=document.querySelector('.big.f');if(b.scrollWidth>1000)
document.querySelectorAll('.big').forEach(e=>e.style.fontSize=(400*1000/b.scrollWidth).toFixed(0)+'px');
const l=document.querySelector('.l3 .hl');if(l.offsetWidth>1020)document.querySelector('.l3').style.fontSize=(64*1000/l.offsetWidth).toFixed(0)+'px';
window.READY=true}});</script></body></html>"""

def hook3_t(h):
    n = h.get('n', 7); fly = h.get('fly', n - 1)
    return dict(coins=1.0, step=h.get('step', .24), kick=h.get('kick_t', 2.55), n=n, fly=fly)

def hook4_html(h, dur):
    """Accroche sobre : un seul encadré blanc, une phrase (*mot* surligné)."""
    import re
    txt = re.sub(r'\*(.+?)\*', r'<em>\1</em>', h['text'])
    return HEAD + f"""
.box{{position:absolute;left:50%;top:{h.get('y', 1060)}px;transform:translate(-50%,-50%);width:max-content;max-width:1010px;padding:40px 50px;border-radius:30px;
  background:rgba(255,255,255,.97);box-shadow:0 24px 60px rgba(13,8,46,.35);text-align:center;
  animation:inn .6s cubic-bezier(.16,1,.3,1) .1s both, out .3s ease {dur - .3:.2f}s forwards}}
.box p{{margin:0;white-space:nowrap;font-size:{h.get('size', 64)}px;font-weight:650;line-height:1.16;letter-spacing:-.015em;color:{SK.INK}}}
.box em{{font-style:normal;color:{SK.V}}}
@keyframes inn{{from{{opacity:0;transform:translate(-50%,-50%) translateY(40px) scale(.96)}}}}
@keyframes out{{to{{opacity:0}}}}
</style></head><body><div class="box"><p>{txt}</p></div>""" + TAIL

def hook3_html(h, dur):
    """Accroche « pays » : titre éditorial sobre + animation : l'impôt payé à Malte (7 pièces) — 6 pièces reviennent vers l'actionnaire."""
    T = hook3_t(h); title, kick = h['title'], h.get('kicker', '')
    stars = ''.join(f'<i class="st" style="transform:rotate({k * 30}deg) translateY(-124px) rotate({-k * 30}deg)">★</i>' for k in range(12))
    coins = ''
    for k in range(T['n']):
        x0, y0 = 392 + (k % 2) * 5, 1262 - k * 15                     # pile au pied du drapeau
        if k < T['fly']:
            t0 = T['coins'] + k * T['step']
            coins += (f'<div class="coin fly" style="left:{x0}px;top:{y0}px;--dx:{830 - x0}px;--ey:{1170 - y0}px;--my:{(1170 - y0) / 2 - 110:.0f}px;'
                      f'animation:cin .3s ease {.35 + k * .05:.2f}s both, arc .62s cubic-bezier(.45,0,.25,1) {t0:.2f}s both">€</div>')
        else:
            coins += f'<div class="coin" style="left:{x0}px;top:{y0}px;animation:cin .3s ease {.35 + k * .05:.2f}s both">€</div>'
    labs = h.get('counts') or [f'+{k + 1}/7' for k in range(T['fly'])]
    cnt = ''.join(f'<span class="cn" style="animation-delay:{T["coins"] + k * T["step"] + .6:.2f}s">{labs[k]}</span>' for k in range(T['fly']))
    FLAGS = dict(fr='linear-gradient(90deg,#002395 0 33.4%,#F7F7F7 33.4% 66.6%,#ED2939 66.6%)',
                 th='linear-gradient(180deg,#A51931 0 16.7%,#F4F5F8 16.7% 33.3%,#2D2A4A 33.3% 66.7%,#F4F5F8 66.7% 83.3%,#A51931 83.3%)')
    lf = h.get('lflag', 'mt'); rf = h.get('rflag')
    lnode = ('<div class="node flag vid"></div>' if h.get('disc') else
             '<div class="node flag"><b></b></div>' if lf == 'mt' else f'<div class="node flag" style="background:{FLAGS[lf]}"></div>')
    rin = '' if rf == 'vid' else f'<i class="rf" style="background:{FLAGS[rf]}"></i>' if rf else f'<img src="file://{SK.PHOTOS}/{h.get("icon", "brief")}.png">'
    return HEAD + f"""
.veil{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,8,46,0) 36%,rgba(13,8,46,.38) 50%,rgba(13,8,46,.55) 100%);
  animation:fi .4s ease both, o2 .3s ease {dur - .3:.2f}s forwards}}
.all{{position:absolute;inset:0;animation:o2 .3s ease {dur - .3:.2f}s forwards}}
.pnl{{position:absolute;inset:0;transform-origin:540px 1170px;transform:scale(1.22)}}
.ttl{{position:absolute;left:0;right:0;top:730px;text-align:center;color:#fff}}
.ey{{font-size:30px;font-weight:500;letter-spacing:.42em;text-transform:uppercase;color:#E6E1FF;animation:up .6s cubic-bezier(.16,1,.3,1) .05s both}}
.ey:after{{content:'';display:block;width:120px;height:2px;margin:16px auto 0;background:#C9C2FF;transform-origin:center;animation:ln .6s ease .3s both}}
.h1{{margin-top:18px;font-size:74px;font-weight:600;letter-spacing:-.015em;line-height:1.12;text-shadow:0 4px 24px rgba(0,0,0,.45);
  animation:up .7s cubic-bezier(.16,1,.3,1) .2s both}}
.h1 em{{font-style:normal;color:#C9C2FF}}
.node{{position:absolute;top:1060px;width:220px;height:220px;margin-left:-110px;border-radius:50%;animation:pop .5s cubic-bezier(.3,1.4,.5,1) .3s both}}
.flag{{left:250px;overflow:hidden;box-shadow:0 0 0 6px rgba(255,255,255,.9),0 20px 40px rgba(0,0,0,.4);
  background:linear-gradient(90deg,#F7F7F7 0 50%,#CF142B 50% 100%)}}
.flag b{{position:absolute;left:30px;top:38px;width:46px;height:46px;background:
  linear-gradient(#9A9A9A,#9A9A9A) center/14px 46px no-repeat,linear-gradient(#9A9A9A,#9A9A9A) center/46px 14px no-repeat;outline:3px solid #CF142B;outline-offset:-1px}}
.flag.vid{{background:transparent}}
.ring{{position:absolute;left:250px;top:1170px;width:0;height:0;animation:spin 12s linear infinite}}
.st{{position:absolute;left:-14px;top:-16px;font-size:28px;color:#FFCC00;text-shadow:0 0 10px rgba(255,204,0,.6);opacity:0;animation:fi .3s ease both}}
.me{{left:830px;background:#fff;box-shadow:0 20px 40px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center}}
.me img{{width:150px;height:150px;object-fit:contain}}
.me .rf{{position:absolute;inset:0;border-radius:50%;overflow:hidden}}
.lab{{position:absolute;top:1300px;width:340px;margin-left:-170px;text-align:center;color:#fff;font-size:34px;font-weight:500;animation:up .5s ease .5s both}}
.lab small{{display:block;font-size:26px;color:#C9C2FF;margin-top:4px}}
.coin{{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFF3B0,#F2C230 55%,#B8860B);
  box-shadow:inset 0 -4px 0 rgba(0,0,0,.18),0 6px 14px rgba(0,0,0,.35);color:#7A5A00;font-size:34px;font-weight:700;line-height:64px;text-align:center}}
.path{{position:absolute;left:250px;top:1000px;width:580px;height:120px;border-top:4px dashed rgba(201,194,255,.55);border-radius:50% 50% 0 0;
  clip-path:inset(0 100% 0 0);animation:draw .8s ease .7s both}}
.cnt{{position:absolute;left:830px;top:985px;width:240px;margin-left:-120px;height:60px;text-align:center}}
.cn{{position:absolute;left:0;right:0;font-size:46px;font-weight:700;color:#FFE27A;opacity:0;animation:cnt .32s ease both}}
.cn:last-child{{animation:cntl .4s ease both}}
.kick{{position:absolute;left:0;right:0;top:1475px;text-align:center;font-size:54px;font-weight:500;color:#fff;animation:up .6s cubic-bezier(.16,1,.3,1) {T['kick']:.2f}s both}}
.kick b{{font-weight:700;color:#fff;border-bottom:5px solid {SK.V};padding-bottom:2px}}
@keyframes fi{{from{{opacity:0}}to{{opacity:1}}}} @keyframes o2{{to{{opacity:0}}}}
@keyframes up{{from{{opacity:0;transform:translateY(34px)}}}}
@keyframes ln{{from{{transform:scaleX(0)}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.6)}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes cin{{from{{opacity:0;transform:translateY(-30px)}}}}
@keyframes arc{{0%{{transform:translate(0,0)}}50%{{transform:translate(calc(var(--dx)*.5),var(--my)) scale(1.25)}}100%{{transform:translate(var(--dx),var(--ey)) scale(.6);opacity:0}}}}
@keyframes draw{{to{{clip-path:inset(0 0 0 0)}}}}
@keyframes cnt{{0%{{opacity:0;transform:translateY(16px)}}30%{{opacity:1;transform:none}}80%{{opacity:1}}100%{{opacity:0;transform:translateY(-14px)}}}}
@keyframes cntl{{from{{opacity:0;transform:scale(1.4)}}to{{opacity:1;transform:none}}}}
@keyframes bump{{0%,100%{{transform:scale(1)}}40%{{transform:scale(1.08)}}}}
</style></head><body><div class="veil"></div><div class="all">
<div class="ttl"><div class="ey">{h.get('eyebrow', 'Malte')}</div><div class="h1">{title}</div></div>
<div class="pnl"><div class="path"></div>
{lnode}{'<div class="ring">' + stars + '</div>' if h.get('ring', True) else ''}
<div class="node me" style="{'background:transparent;' if rf == 'vid' else ''}animation:pop .5s cubic-bezier(.3,1.4,.5,1) .45s both{''.join(f', bump .25s ease {T["coins"] + k * T["step"] + .55:.2f}s' for k in range(T['fly']))}">{rin}</div>
<div class="lab" style="left:250px">{h['left']}</div><div class="lab" style="left:830px">{h['right']}</div>
{coins}<div class="cnt">{cnt}</div></div>
{f'<div class="kick">{kick}</div>' if kick else ''}
</div>""" + TAIL.replace('<i id="m"></i>', '<i id="m"></i><style>.st{animation-delay:.5s}</style>')

def pop_html(p, dur):
    """Habillage caméra : 'slam' (mots qui claquent, *mot* sur papier déchiré) ou 'chips' (pastilles icône + légende en cascade)."""
    y = p.get('y', 1020); css = f"""
.wrap{{position:absolute;left:50%;top:{y}px;transform:translate(-50%,-50%);width:1000px;text-align:center;animation:out .25s ease {dur - .25:.2f}s forwards}}
.sl{{display:inline-block;animation:sl .38s cubic-bezier(.2,1.6,.4,1) both}}
.t{{font-size:{p.get('size', 110)}px;font-weight:800;color:#fff;letter-spacing:-.03em;line-height:1.05;text-shadow:0 8px 34px rgba(0,0,0,.6)}}
.sheet{{padding:4px 34px 14px;margin:0 6px;transform:rotate(-2.5deg)}} .sheet .in{{position:relative;color:{SK.INK}}}
.sub{{margin-top:18px;font-size:50px;font-weight:650;color:#fff;text-shadow:0 6px 26px rgba(0,0,0,.6)}} .sub b{{color:#C9C2FF}}
.chips{{display:flex;justify-content:center;gap:26px}}
.chip{{width:280px;padding:24px 10px 20px;border-radius:30px;background:rgba(255,255,255,.97);box-shadow:0 18px 40px rgba(13,8,46,.4);
  animation:cin .5s cubic-bezier(.3,1.5,.5,1) both}}
.chip img{{width:130px;height:130px;object-fit:contain}} .chip div{{margin-top:8px;font-size:36px;font-weight:700;color:{SK.INK};line-height:1.1}}
.chip.no{{background:{SK.INK}}} .chip.no div{{color:#fff}}
@keyframes sl{{from{{opacity:0;transform:scale(1.9) rotate(-4deg)}}to{{opacity:1;transform:none}}}}
@keyframes cin{{from{{opacity:0;transform:translateY(80px) scale(.6) rotate(-6deg)}}}}
@keyframes out{{to{{opacity:0;transform:translate(-50%,-50%) scale(.92)}}}}
"""
    if p['kind'] == 'slam':
        parts = re.split(r'(\*.+?\*)', p['text']); out, i = [], 0
        for q in parts:
            if not q.strip(): continue
            if q.startswith('*'):
                out.append(f'<span class="sl" style="animation-delay:{.05 + i * .1:.2f}s"><span class="sheet"><span class="in">{q[1:-1]}</span></span></span>'); i += 1
            else:
                for w in q.split(): out.append(f'<span class="sl" style="animation-delay:{.05 + i * .1:.2f}s">{w}</span>'); i += 1
        sub = f'<div class="sub">{words(p["sub"], .1 + i * .1 + .2, .08)}</div>' if p.get('sub') else ''
        body = f'<div class="t">{" ".join(out)}</div>{sub}'
    else:
        body = '<div class="chips">' + ''.join(
            f'<div class="chip{" no" if c[0].startswith("!") else ""}" style="animation-delay:{c[2]:.2f}s"><img src="file://{SK.PHOTOS}/{c[0].lstrip("!")}.png"><div>{c[1]}</div></div>'
            for c in p['chips']) + '</div>'
    return HEAD + css + f'</style></head><body><div class="wrap">{body}</div>' + TAIL

def end_html(txt, dur):
    return HEAD + f"""
.pill{{position:absolute;left:50%;top:1040px;transform:translate(-50%,-50%);display:flex;align-items:center;gap:20px;padding:20px 34px 20px 22px;border-radius:28px;
  background:rgba(255,255,255,.97);box-shadow:0 18px 40px rgba(13,8,46,.35);white-space:nowrap;animation:inn .55s cubic-bezier(.16,1,.3,1) both}}
.pill img{{width:58px;height:58px;border-radius:14px}}
.t{{font-size:40px;font-weight:650;color:{SK.INK}}} .t b{{color:{SK.V}}}
@keyframes inn{{from{{opacity:0;transform:translate(-50%,-30%) scale(.94)}}}}
</style></head><body><div class="pill"><img src="file://{SK.BRAND}/icon_navy.png"><div class="t">{txt}</div></div>""" + TAIL

def overlays(ep, o, total):
    out = {}
    if ep.get('hook4'): out['hook'] = (0.0, ep['hook_dur'], hook4_html(ep['hook4'], ep['hook_dur']))
    elif ep.get('hook3'): out['hook'] = (0.0, ep['hook_dur'], hook3_html(ep['hook3'], ep['hook_dur']))
    elif ep.get('hook2'): out['hook'] = (0.0, ep['hook_dur'], hook2_html(ep['hook2'], ep['hook_dur']))
    elif ep.get('hook'): out['hook'] = (0.0, ep['hook_dur'], hook_html(ep['hook'], ep['hook_dur']))
    for i, p in enumerate(ep.get('pops', ())):
        t0 = o(p['t']); t1 = o(p['t1'])
        if p['kind'] == 'chips': p = dict(p, chips=[(c[0], c[1], round(o(c[2]) - t0, 3)) for c in p['chips']])
        out[f'pop{i:02d}'] = (t0, t1 - t0, pop_html(p, t1 - t0))
    last_end = max((b for a, b, *_ in items(ep, o)), default=0)
    if ep.get('end') and last_end < total - FPS:
        t0 = o(ep['end'][0]); out['end'] = (t0, total / FPS - t0, end_html(ep['end'][1], total / FPS - t0))
    return out

# ------------------------------------------------------------------ sous-titres (même typographie que la vidéo longue, gabarit vertical)
def stage_subs(ep, o, kept, total, its):
    SB = E.SB if hasattr(E, 'SB') else __import__('subs')
    if ep.get('fix') != 'v8': SB.FIX = ep.get('fix', [])         # 'v8' : corrections propres à la vidéo « pays 2027 »
    W_ = [w for w in (long_words() if ep.get('longwords', True) else E.load_words()) if not any(x <= (w['s'] + w['e']) / 2 < y for x, y in ep.get('skip', ()))]
    ws = SB.words_of(SB.apply_fixes(SB.stream(W_, ep['src'][0], ep['src'][1], kept)))
    if ws: ws[0]['t'] = ws[0]['t'][:1].upper() + ws[0]['t'][1:]
    for p_, w_ in zip(ws, ws[1:]):
        if w_['s'] < p_['e']: w_['s'] = p_['e']; w_['e'] = max(w_['e'], w_['s'] + .05)
    cs = E.chunks(ws, ep.get('kw', []), maxw=4, maxc=22)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {Hh}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Lexend SemiBold,98,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90100820,0,0,0,0,100,100,0,0,1,0,3,5,60,60,0,1
Style: P,Lexend SemiBold,92,&H002E080D,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: KP,Lexend SemiBold,96,&H002E080D,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    cov = [(a, b, ep['cards'][k] if kind == 'card' else None) for a, b, kind, k in its]
    def at(t):
        for a, b, c in cov:
            if (a + TF) / FPS - .02 <= t < (b - TF) / FPS: return True, c
        return False, None
    bounds = sorted({(a + TF) / FPS for a, b, _ in cov} | {(b - TF) / FPS for a, b, _ in cov})
    h0 = ep['hook_dur'] if (ep.get('hook') or ep.get('hook2') or ep.get('hook3') or ep.get('hook4')) else 0.0
    lines, srt = [], []
    for c in cs:
        e = min(c['e'], total / FPS - .02)
        if e <= c['s']: continue
        srt.append((max(0, c['s']), e, ' '.join(x['t'] for x in c['ws'])))
        if c['s'] < h0 - .15: continue                         # pas de bout de phrase orphelin juste après l'accroche
        s0 = max(c['s'], h0)
        if e - s0 < .12: continue
        cutp = [s0] + [x for x in bounds if s0 < x < e] + [e]
        for k in range(len(cutp) - 1):
            a_, b_ = cutp[k], cutp[k + 1]
            if b_ - a_ < .12: continue
            cov_, cd = at(a_ + .01)
            on_paper = cd is not None and not cd.get('dark')
            y = SUB_Y_CARD if cov_ else SUB_Y_CAM
            if c['kw']:
                lines.extend(scrap(SB, a_, b_, W // 2, y, c['txt'], k == 0, len(lines))); continue
            st = 'P' if on_paper else 'C'
            pop = r'\fscx90\fscy90\t(0,120,\fscx100\fscy100)' if k == 0 else ''
            lines.append(f"Dialogue: 1,{SB.ts_ass(a_)},{SB.ts_ass(b_)},{st},,0,0,0,,{{\\an5\\pos({W // 2},{y}){pop}}}{c['txt']}")
    d = os.path.join(BUILD, ep['id'])
    open(os.path.join(d, 'subs.ass'), 'w').write(head + '\n'.join(lines) + '\n')
    os.makedirs(os.path.join(OUT, 'subtitles'), exist_ok=True)
    with open(os.path.join(OUT, 'subtitles', ep['id'] + '.srt'), 'w') as f:
        for k, (a, b, t) in enumerate(srt, 1): f.write(f"{k}\n{SB.ts_srt(a)} --> {SB.ts_srt(b)}\n{t}\n\n")

def long_words():
    """Mots de la vidéo longue (transcrits sur la voix montée, reprises insérées à la main) ramenés en temps source."""
    tl = json.load(open(os.path.join(V9, 'build', 'top10_full', 'timeline.json')))
    starts, acc = [], 0
    for a, b in tl['segs']: starts.append(acc); acc += b - a
    def src(t):
        f = t * FPS
        for (a, b), st in zip(tl['segs'], starts):
            if f < st + (b - a): return (a + f - st) / FPS
        return None
    out = []
    for w in json.load(open(os.path.join(V9, 'build', 'words_full_out.json'))):
        s_, e_ = src(w['s']), src(w['e'])
        if s_ is None: continue
        if e_ is None or e_ < s_ or e_ - s_ > 2: e_ = s_ + (w['e'] - w['s'])
        out.append(dict(w=w['w'], s=s_, e=e_))
    return out

def scrap(SB, a_, b_, x, y, txt, first, seed):
    """Mot-clé sur bout de papier déchiré (repris de la vidéo longue, largeur limitée au format vertical)."""
    from PIL import ImageFont
    fs = 96; K = .66                                              # libass rend Lexend ≈ 0,66 × la taille PIL
    tw = ImageFont.truetype('/root/.fonts/LexendSemiBold.ttf', round(fs * K)).getlength(txt)
    if tw > 860: fs = int(fs * 860 / tw); tw = 860
    w, h = tw + 56, fs * K * 1.5
    rng = np.random.default_rng(seed * 7 + len(txt))
    top = [(x_, rng.uniform(0, 6)) for x_ in np.arange(0, w + 1, 22)]
    bot = [(x_, h - rng.uniform(0, 6)) for x_ in np.arange(w, -1, -22)]
    path = 'm ' + ' l '.join(f'{p:.0f} {q:.0f}' for p, q in top + [(w, h * .5)] + bot + [(0, h * .5)])
    rt = float(rng.uniform(-2.2, 1.2))
    an = (r'\fscx112\fscy112\frz%.1f\alpha&HFF&\t(0,120,\alpha&H00&)\t(0,260,0.6,\fscx100\fscy100\frz%.1f)' % (rt - 3, rt)) if first else r'\frz%.1f' % rt
    T0, T1 = SB.ts_ass(a_), SB.ts_ass(b_)
    ul_w = tw * .96; ul = f'm 0 0 l {ul_w:.0f} 0 l {ul_w:.0f} 7 l 0 7'
    ul_an = (r'\clip(%d,%d,%d,%d)\t(250,600,\clip(%d,%d,%d,%d))' % (x - ul_w / 2, y - 200, x - ul_w / 2, y + 200, x - ul_w / 2, y - 200, x + ul_w / 2, y + 200)) if first else ''
    body = ''.join((ch if ch == ' ' else (r'{\alpha&HFF&\t(%d,%d,\alpha&H00&)}' % (90 + i * 14, 210 + i * 14) if first else '') + ch) for i, ch in enumerate(txt))
    return [f"Dialogue: 2,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x + 6},{y + 9}){an}\\bord0\\shad0\\1c&H2E080D&\\1a&HA8&\\blur5\\p1}}{path}",
            f"Dialogue: 3,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x},{y}){an}\\bord0\\shad0\\1c&HFFFFFF&\\p1}}{path}",
            f"Dialogue: 4,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({x},{y + fs * K * .55:.0f}){ul_an}\\frz{rt:.1f}\\bord0\\shad0\\1c&HFF4B5B&\\p1}}{ul}",
            f"Dialogue: 5,{T0},{T1},KP,,0,0,0,,{{\\an5\\pos({x},{y + 2}){an}\\fs{fs}}}{body}"]

# ------------------------------------------------------------------ assemblage
MOTION = True                                                       # transitions poussées + zooms + respiration des cartes

def push(a, b, t, way):
    """Transition « poussée » avec flou de bougé : b entre et chasse a (up : b monte du bas ; down : b descend ; left : b arrive de droite)."""
    blur = int(70 * (1 - abs(2 * t - 1))) | 1
    if way in ('up', 'down'):
        off = int(round(t * Hh)); out = np.empty_like(a)
        if way == 'up': out[:Hh - off] = a[off:]; out[Hh - off:] = b[:off]
        else: out[off:] = a[:Hh - off]; out[:off] = b[Hh - off:]
        return cv2.blur(out, (1, blur)) if blur > 1 else out
    off = int(round(t * W)); out = np.empty_like(a)
    out[:, :W - off] = a[:, off:]; out[:, W - off:] = b[:, :off]
    return cv2.blur(out, (blur, 1)) if blur > 1 else out
def broll_frame(cap, n, length):
    img = E.grade(cap.read()); h, w = img.shape[:2]
    cw = round(h * 9 / 16); x0 = (w - cw) // 2                      # recadrage vertical au centre
    z = 1.0 + .07 * n / max(1, length)                               # poussée lente
    img = cv2.resize(img[:, x0:x0 + cw], (W, Hh), interpolation=cv2.INTER_CUBIC)
    return cv2.warpAffine(img, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, Hh / 2 * (1 - z)]]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def stage_compose(ep, o, segs, total, its, preview=False):
    d = os.path.join(BUILD, ep['id'])
    st, acc = [], 0
    for s, e in segs: st.append(acc); acc += e - s
    starts = [st[i] for i in shot_starts(segs)]
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(d, 'cam.mp4'), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    os.makedirs(OUT, exist_ok=True); outf = os.path.join(OUT, f"{ep['id']}.mp4")
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-',
                            '-i', os.path.join(d, 'mix.wav'), '-vf', f"ass='{os.path.join(d, 'subs.ass')}'", '-map', '0:v', '-map', '1:a',
                            '-c:v', 'libx264', '-preset', 'faster' if preview else 'slow', '-crf', '22' if preview else '17', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', outf], stdin=subprocess.PIPE)
    caps = {}; ovs = {k: (round(v[0] * FPS), round((v[0] + v[1]) * FPS)) for k, v in overlays(ep, o, total).items()}
    fsz = W * Hh * 3; prev_layer = None
    for f in range(total):
        cam = np.frombuffer(dec.stdout.read(fsz), np.uint8).reshape(Hh, W, 3)
        k = max(i for i, s_ in enumerate(starts) if s_ <= f)
        L = (starts[k + 1] if k + 1 < len(starts) else total) - starts[k]
        z = 1.0 + 0.035 * (f - starts[k]) / max(12, L)
        if MOTION:                                                    # coup de zoom à chaque changement de plan (plus fort à l'ouverture)
            q = f - starts[k]; amp = .16 if k == 0 else .07; n_ = 10 if k == 0 else 5
            if q < n_: z += amp * (1 - ease5((q + 1) / (n_ + 1)))
            if ep.get('hook2'):
                qi = f - round((hook2_t(ep['hook2'])[0] + .02) * FPS)
                if 0 <= qi < 6: z += .06 * (1 - qi / 6)
        frame = cv2.warpAffine(cam, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, 700 * (1 - z)]]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        hl = ep.get('hook_layer'); n_h = round(ep.get('hook_dur', 0) * FPS)
        if MOTION and hl and hl.get('split') and f < n_h:            # écran partagé : visage en haut, destination en bas
            if 'hl' not in caps: caps['hl'] = E.Clip(hl['clip'])
            sp = hl['split']; ph = Hh - sp
            img = E.grade(caps['hl'].read()); h_, w_ = img.shape[:2]
            if w_ * ph >= h_ * W: cw = round(h_ * W / ph); x0 = (w_ - cw) // 2; img = img[:, x0:x0 + cw]
            else: ch = round(w_ * ph / W); y0_ = (h_ - ch) // 2; img = img[y0_:y0_ + ch]
            zz = 1.0 + .06 * f / max(1, n_h)
            pan = cv2.resize(img, (W, ph), interpolation=cv2.INTER_CUBIC)
            pan = cv2.warpAffine(pan, np.float32([[zz, 0, W / 2 * (1 - zz)], [0, zz, ph / 2 * (1 - zz)]]), (W, ph), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            k_out = n_h - 1 - f; t_ = ease5(min(1, (f + 1) / 7)) if f < 7 else (ease5((k_out + 1) / 10) if k_out < 9 else 1)
            off = int(round((1 - t_) * ph)); frame = frame.copy()
            if off < ph:
                frame[sp + off:] = pan[:ph - off]
                sh = np.linspace(.45, 0, 40, dtype=np.float32)[:, None, None]      # ombre douce sur le visage au-dessus du panneau
                y_ = sp + off - 40; frame[y_:y_ + 40] = (frame[y_:y_ + 40].astype(np.float32) * (1 - sh[::-1])).astype(np.uint8)
                frame[sp + off:sp + off + 6] = (255, 75, 91)                  # filet de couleur à la jointure
        elif MOTION and hl and f < n_h:
            if 'hl' not in caps: caps['hl'] = E.Clip(hl['clip']); y0 = hl.get('y0', 0); caps['hl_a'] = np.interp(np.arange(Hh), [0, y0, y0 + 220 if y0 else 0, Hh], [0 if y0 else hl['top'], 0 if y0 else hl['top'], hl['top'], hl['bottom']]).astype(np.float32)[:, None, None]
            env = min(1, (f + 1) / 4, (n_h - f) / 8)
            fl = broll_frame(caps['hl'], f, n_h).astype(np.float32); al = caps['hl_a'] * env
            frame = (frame.astype(np.float32) * (1 - al) + fl * al).astype(np.uint8)
        hd = ep.get('hook_disc')
        if MOTION and hd and f < n_h:                                   # vraie vidéo (drapeau) dans le médaillon de l'animation
            if 'hd' not in caps:
                caps['hd'] = E.Clip(hd['clip']); r = hd['r']; yy, xx = np.mgrid[-r:r, -r:r]
                caps['hd_m'] = np.clip(r - np.sqrt(xx ** 2 + yy ** 2) + .5, 0, 1).astype(np.float32)[:, :, None]
            r = hd['r']; img = E.grade(caps['hd'].read()); h_, w_ = img.shape[:2]
            img = cv2.resize(img[:, (w_ - h_) // 2:(w_ + h_) // 2], (2 * r, 2 * r), interpolation=cv2.INTER_AREA).astype(np.float32)
            t = f / FPS; env = min(1, max(0, (t - hd['t0']) / .35), (n_h - f) / 8)
            m = caps['hd_m'] * env; y0, x0 = hd['cy'] - r, hd['cx'] - r
            reg = frame[y0:y0 + 2 * r, x0:x0 + 2 * r].astype(np.float32)
            frame = frame.copy(); frame[y0:y0 + 2 * r, x0:x0 + 2 * r] = (img * m + reg * (1 - m)).astype(np.uint8)
        ii = next((i for i, (a, b, _, _) in enumerate(its) if a <= f < b), None)
        if ii is not None:
            a, b, kind, key = its[ii]
            if kind == 'card':
                card = E.read_frame(os.path.join(d, f'card{key:02d}', f'f{min(f - a, b - a - 1):04d}.png'))
                layer = card[:, :, :3]
                if MOTION:                                            # la carte respire : lente poussée
                    zz = 1.0 + .03 * (f - a) / max(1, b - a)
                    layer = cv2.warpAffine(layer, np.float32([[zz, 0, W / 2 * (1 - zz)], [0, zz, Hh / 2 * (1 - zz)]]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
                layer = layer.astype(np.float32)
            else:
                if ii not in caps: caps[ii] = E.Clip(key)
                layer = broll_frame(caps[ii], f - a, b - a).astype(np.float32)
            adj_prev = ii > 0 and its[ii - 1][1] == a
            adj_next = ii + 1 < len(its) and its[ii + 1][0] == b
            k_in, k_out = f - a, b - 1 - f; comp = layer
            if k_in < TF and a > 0:
                t_ = ease5((k_in + 1) / (TF + 1)); src = prev_layer if (adj_prev and prev_layer is not None) else frame.astype(np.float32)
                comp = push(src, layer, t_, 'left' if adj_prev else 'up') if MOTION else layer * t_ + src * (1 - t_)
            elif k_out < TF and b < total and not adj_next:
                t_ = ease5((k_out + 1) / (TF + 1))
                comp = push(layer, frame.astype(np.float32), 1 - t_, 'down') if MOTION else layer * t_ + frame.astype(np.float32) * (1 - t_)
            prev_layer = layer
            frame = comp.clip(0, 255).astype(np.uint8)
        for name, (oa, ob) in ovs.items():
            if oa <= f < ob: frame = E.over(frame, E.read_frame(os.path.join(d, name, f'f{f - oa:04d}.png')))
        # barre de progression (haut de l'écran)
        frame = frame.copy(); px = int(W * (f + 1) / total)
        frame[0:9] = (frame[0:9].astype(np.float32) * .55 + 255 * .45).astype(np.uint8); frame[0:9, :px] = (255, 75, 91)
        enc.stdin.write(np.ascontiguousarray(frame).tobytes())
    enc.stdin.close(); enc.wait(); dec.kill()
    return outf

# ------------------------------------------------------------------ bruitages (whoosh sur les transitions, « pop » sur les apparitions)
SFX_DEF = {'whoosh': ('anoisesrc=c=brown:a=0.65:d=0.62', 'highpass=f=140,lowpass=f=1700,afade=t=in:d=0.12:curve=qsin,afade=t=out:st=0.28:d=0.32:curve=qsin,aecho=0.8:0.85:70:0.35'),
           'pop': ("aevalsrc='0.6*sin(2*PI*(560-170*t/0.15)*t)*exp(-t*15)':d=0.18", 'lowpass=f=3500'),
           'boom': ("aevalsrc='0.9*sin(2*PI*(95-45*t/0.6)*t)*exp(-t*5)':d=0.7", 'lowpass=f=900,aecho=0.6:0.5:40:0.25'),
           'coin': ("aevalsrc='0.5*sin(2*PI*2400*t)*exp(-t*28)+0.35*sin(2*PI*3600*t)*exp(-t*35)':d=0.22", 'highpass=f=900'),
           'slap': ("aevalsrc='0.7*sin(2*PI*(180-60*t/0.2)*t)*exp(-t*12)':d=0.3", 'lowpass=f=1800')}

def sfx_events(ep, o, total, its):
    ev = []
    for a, b, *_ in its:
        if a > 0: ev.append((a / FPS - .12, 'whoosh'))
        if b < total and not any(x == b for x, *_ in its): ev.append(((b - TF) / FPS - .05, 'whoosh'))
    if ep.get('hook2'):
        h = ep['hook2']; t2, tk = hook2_t(h)
        ev += [(0.0, 'whoosh'), (t2 + .03, 'boom'), (t2 + .45, 'whoosh')]
        if h.get('kicker'): ev.append((tk, 'pop'))
    if ep.get('hook4'): ev += [(0.0, 'whoosh'), (.12, 'pop')]
    elif ep.get('hook3'):
        T = hook3_t(ep['hook3']); ev += [(0.0, 'whoosh')] + [(T['coins'] + k * T['step'] + .55, 'coin') for k in range(T['fly'])] + [(T['kick'], 'pop')]
    for p in ep.get('pops', ()):
        if p['kind'] == 'chips': ev += [(o(c[2]), 'pop') for c in p['chips']]
        else: ev.append((o(p['t']) + .05, 'slap'))
    return sorted(ev)

def stage_sfx(ep, o, total, its):
    d = os.path.join(BUILD, ep['id']); sd = os.path.join(BUILD, 'sfx'); os.makedirs(sd, exist_ok=True); SR = E.SR
    def rd(p_):
        raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p_, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32).copy()
    lib = {}
    for k, (src, af) in SFX_DEF.items():
        f_ = os.path.join(sd, k + '.wav')
        if not os.path.exists(f_): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'lavfi', '-i', src, '-af', af, '-ar', str(SR), '-ac', '1', f_], check=True)
        x = rd(f_); lib[k] = x / max(1e-6, np.abs(x).max())
    v = rd(os.path.join(d, 'voice.wav')); n = len(v)
    vb = v[:n // 4800 * 4800].reshape(-1, 4800); vr = np.sqrt((vb ** 2).mean(1)); vs = vr[vr > np.percentile(vr, 40)].mean() * 1.41
    gain = {'coin': 10 ** (-14 / 20), 'boom': 10 ** (-6 / 20), 'whoosh': 10 ** (-9 / 20), 'pop': 10 ** (-8 / 20), 'slap': 10 ** (-9 / 20)}
    out = np.zeros(n + SR, np.float32)
    for t, k in sfx_events(ep, o, total, its):
        i = max(0, int(t * SR)); x = lib[k] * vs * gain[k]; out[i:i + len(x)] += x[:len(out) - i]
    E.SPE.write_wav(os.path.join(d, 'sfx.wav'), out[:n])
    fc = ("[0:a]asplit=2[v][vk];[1:a][vk]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=600[md];"
          "[v][md][2:a]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.0:LRA=9")
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', os.path.join(d, 'voice.wav'), '-i', os.path.join(d, 'music.wav'),
                    '-i', os.path.join(d, 'sfx.wav'), '-filter_complex', fc, '-ar', str(SR), os.path.join(d, 'mix.wav')], check=True)

def check(ep, segs, total, its):
    bad = 0
    for a, b, kind, k in its:
        if (b - a) / FPS < 2.5: print(f'  ! {kind} {k} trop court : {(b - a) / FPS:.1f}s à {a / FPS:.1f}s'); bad += 1
    for (a1, b1, *_), (a2, b2, *_) in zip(its, its[1:]):
        g = (a2 - b1) / FPS
        if 0 < g < 3: print(f'  ! caméra seulement {g:.1f}s à {b1 / FPS:.1f}s'); bad += 1
    ss = shot_starts(segs); st = [sum(e - s for s, e in segs[:i]) for i in ss]
    cam = total - sum(b - a for a, b, *_ in its)
    print(f'  {len(ss)} plans caméra (plus court {min(b - a for a, b in zip(st, st[1:] + [total])) / FPS:.1f}s), '
          f'habillages plein écran {100 - 100 * cam / total:.0f} %, {bad} alerte(s)', flush=True)

def run(sid, stages, preview=False):
    ep = next(s for s in SHORTS if s['id'] == sid)
    if ep.get('words'): E.WORDS_A = ep['words']                  # transcription de la vidéo source (ex. « pays 2027 »)
    segs = E.segments(*ep['src'], ep.get('skip', ())); o, kept, total = E.mapper(segs)
    os.makedirs(os.path.join(BUILD, sid), exist_ok=True)
    its = items(ep, o)
    print(sid, f'{total / FPS:.1f}s', len(segs), 'segments', len(its), 'habillages', flush=True)
    json.dump(dict(segs=segs, items=its, total=total), open(os.path.join(BUILD, sid, 'timeline.json'), 'w'))
    check(ep, segs, total, its)
    if 'cam' in stages: stage_cam(ep, segs)
    if 'cards' in stages: stage_cards(ep, o, total)
    if 'audio' in stages:
        E.stage_audio(ep, segs, total)
        if MOTION: stage_sfx(ep, o, total, its)
    if 'subs' in stages: stage_subs(ep, o, kept, total, its)
    if 'compose' in stages: print('OK', stage_compose(ep, o, segs, total, its, preview), flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    st = a[a.index('--stage') + 1].split(',') if '--stage' in a else ['cam', 'cards', 'audio', 'subs', 'compose']
    run(a[0], st, '--preview' in a)
