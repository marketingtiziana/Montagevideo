# Génère edit.jsx (Higgsedit) pour le short DAC8. Mesure les textes avec Inter pour des cadres explicites.
import json,sys
from PIL import ImageFont
D=sys.argv[1]
FONTS={w:D+f'/proj/fonts/inter-{w}.woff2' for w in (600,700,800,900)}
_fc={}
def tw(s,fs,w=900,ls=0):
    k=(fs,w)
    if k not in _fc: _fc[k]=ImageFont.truetype(FONTS[w],fs)
    return _fc[k].getlength(s)+ls*len(s)
W,H=1080,1920; BEIGE='#A99FFF'  # accent lavande (branding Fynovates bleu/violet) ; VIOLET='#5B4BFF'
VIOLET='#5B4BFF'; WHITE='#FFFFFF'; OFF='#F1F1F3'; NAVY='#0D082E'; INK='#0F0A13'
GREEN='#3DDC97'; RED='#FF5A5F'
def J(v): return json.dumps(v,ensure_ascii=False)
def txt(s,x,y,fs,w=900,color=WHITE,ls=0,align='left',width=None,extra=''):
    wd=width or int(tw(s,fs,w,ls)+12)
    return f'<text x={{{x:.1f}}} y={{{y:.1f}}} width={{{wd}}} fontSize={{{fs}}} lineHeight={{1}} fontWeight={{{w}}} letterSpacing={{{ls}}} color="{color}" align="{align}" fontFamily="Inter" {extra}>{s}</text>'
def capy(cy,fs): return cy-0.505*fs
def fade(at,d=0.3,lead=None):
    return f'animate={{[{{property:"opacity",from:0,to:1,at:{at:.3f},duration:{d}}}]}}'
# ---------- éléments communs ----------
GRID=' '.join([f'M{x} 0 L{x} {H}' for x in range(0,W+1,90)]+[f'M0 {y} L{W} {y}' for y in range(0,H+1,90)])
def bg():
    return (f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill={{{{kind:"linear",angle:180,stops:[{{offset:0,color:"{NAVY}"}},{{offset:1,color:"{INK}"}}]}}}} />'
            f'<path d="{GRID}" width={{{W}}} height={{{H}}} stroke={{{{width:1,color:"rgba(241,241,243,0.05)"}}}} />'
            f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill={{{{kind:"radial",stops:[{{offset:0,color:"rgba(169,159,255,0.07)"}},{{offset:1,color:"rgba(13,8,46,0)"}}]}}}} />')
def tag(kind):
    s='IMAGE RÉELLE' if kind=='real' else 'ILLUSTRATION'
    fs=24; t=tw(s,fs,800,3); w=int(16+12+12+t+20); h=44
    return (f'<frame x={{64}} y={{280}} width={{{w}}} height={{{h}}} layout="none">'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{10}} fill="rgba(15,10,19,0.88)" />'
            f'<rect x={{16}} y={{16}} width={{12}} height={{12}} radius={{6}} fill="{BEIGE}" />'
            + txt(s,40,capy(h/2,fs),fs,800,OFF,3) + '</frame>')
def chapter(s):
    fs=24; t=tw(s,fs,800,3); w=int(28+t+20); h=44
    return (f'<frame x={{64}} y={{336}} width={{{w}}} height={{{h}}} layout="none">'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{10}} fill="{VIOLET}" />'
            + txt(s,16,capy(h/2,fs),fs,800,WHITE,3) + '</frame>')
def banner(s,line,at,y=None,anim=True):
    color=WHITE if line==1 else BEIGE
    fs=54
    while tw(s,fs,900)>880: fs-=1
    t=tw(s,fs,900); w=int(14+6+18+t+26); h=int(fs+34)
    y=y if y is not None else (340 if line==1 else 340+h+12)
    if line==1: y=340
    else: y=340+BH1+12
    mo=f'motion={{{{enter:{{from:{{x:-34,opacity:0}},duration:0.32,easing:"house"}}}}}}' if anim else ''
    return (f'<frame x={{64}} y={{{y}}} width={{{w}}} height={{{h}}} layout="none" at={{{at:.3f}}} {mo}>'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{10}} fill="rgba(15,10,19,0.9)" />'
            f'<rect x={{14}} y={{{(h-fs*0.78)/2:.1f}}} width={{6}} height={{{fs*0.78:.1f}}} radius={{3}} fill="{VIOLET}" />'
            + txt(s,38,capy(h/2,fs),fs,900,color) + '</frame>')
BH1=54+34
def banners(l1,l2,a1,a2,anim1=True,anim2=True):
    global BH1
    fs=54
    while tw(l1,fs,900)>880: fs-=1
    BH1=int(fs+34)
    return banner(l1,1,a1,anim=anim1)+(banner(l2,2,a2,anim=anim2) if l2 else '')
def legend(s,at):
    fs=24
    while tw(s,fs,800,3)>900: fs-=1
    return (f'<frame x={{64}} y={{1448}} width={{952}} height={{40}} layout="none" at={{{at:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:8}},duration:0.3}}}}}}>'
            f'<rect x={{0}} y={{18}} width={{28}} height={{4}} radius={{2}} fill="{BEIGE}" />'
            + txt(s,40,capy(20,fs),fs,800,'rgba(241,241,243,0.9)',3) + '</frame>')
def credit(s):
    fs=22
    return txt(s,64,1512,fs,600,'rgba(241,241,243,0.72)',0,'right',952)
def wipe(x,y,w,h,fill,at,d=0.35,r=6):
    return (f'<frame x={{{x}}} y={{{y}}} width={{{w}}} height={{{h}}} layout="none" clip={{true}} radius={{{r}}}>'
            f'<frame x={{0}} y={{0}} width={{{w}}} height={{{h}}} layout="none" at={{{at:.3f}}} motion={{{{enter:{{from:{{x:{-w}}},duration:{d},easing:"house"}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{{r}}} fill="{fill}" /></frame></frame>')
# ---------- types de plans ----------
def real_band(img,hl,dur,hl_at):
    """Bande centrale 1000x880 + même image floutée en fond ; surlignages beige (coordonnées de bande)."""
    s=(f'<media file={{{img}}} x={{0}} y={{0}} width={{1080}} height={{1920}} fit="cover" effects={{[{{kind:"layer-blur",params:{{value:90}}}},{{kind:"brightness",params:{{value:0.32}}}}]}} />'
       f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill="rgba(13,8,46,0.8)" />'
       f'<frame x={{40}} y={{560}} width={{1000}} height={{880}} layout="none" clip={{true}} radius={{16}} motion={{{{enter:{{from:{{opacity:0}},duration:0.4}}}}}}>'
       f'<frame x={{0}} y={{0}} width={{1000}} height={{880}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1}},to:{{scale:1.03}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
       f'<media file={{{img}}} x={{0}} y={{0}} width={{1000}} height={{880}} fit="fill" effects={{[{{kind:"saturate",params:{{value:0}}}}]}} />')
    for (x0,y0,x1,y1) in hl:
        w=x1-x0; h=y1-y0
        s+=wipe(x0-4,y0-2,w+8,h+4,'rgba(169,159,255,0.5)',hl_at,0.45,4)
        hl_at+=0.25
    s+='</frame></frame>'
    return s
def gen_video(vid,dur):
    return (f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1}},to:{{scale:1.05}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
            f'<media file={{{vid}}} x={{0}} y={{0}} width={{{W}}} height={{{H}}} fit="cover" trimStart={{0.1}} /></frame>'
            f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill={{{{kind:"linear",angle:180,stops:[{{offset:0,color:"rgba(13,8,46,0.55)"}},{{offset:0.35,color:"rgba(13,8,46,0.05)"}},{{offset:0.7,color:"rgba(13,8,46,0.1)"}},{{offset:1,color:"rgba(13,8,46,0.75)"}}]}}}} />')
def bigfig(over,fig,at,y=1170,fs=104):
    while tw(fig,fs,900)>950: fs-=2
    return (f'<frame x={{64}} y={{{y}}} width={{952}} height={{{fs+60}}} layout="none" at={{{at:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:24,scale:0.96}},duration:0.4,easing:"house"}}}}}}>'
            + txt(over,0,0,30,800,BEIGE,4) + txt(fig,0,48,fs,900,WHITE) + '</frame>')
def shade_bottom():
    return f'<rect x={{0}} y={{900}} width={{{W}}} height={{1020}} fill={{{{kind:"linear",angle:180,stops:[{{offset:0,color:"rgba(13,8,46,0)"}},{{offset:0.5,color:"rgba(13,8,46,0.75)"}},{{offset:1,color:"rgba(13,8,46,0.9)"}}]}}}} />'
def shade_top():
    return f'<rect x={{0}} y={{0}} width={{{W}}} height={{700}} fill={{{{kind:"linear",angle:180,stops:[{{offset:0,color:"rgba(13,8,46,0.85)"}},{{offset:1,color:"rgba(13,8,46,0)"}}]}}}} />'
def pop(at,d=0.35):
    return f'motion={{{{enter:{{from:{{opacity:0,scale:0.85}},duration:{d},easing:{{kind:"overshoot",amount:1.4}}}},at:{at:.3f}}}}}'
def stamp(s,cx,cy,at,color=RED,rot=-8,fs=50):
    t=tw(s,fs,900,2); w=int(t+56); h=fs+40
    return (f'<frame x={{{cx-w/2:.0f}}} y={{{cy-h/2:.0f}}} width={{{w}}} height={{{h}}} layout="none" origin="center" at={{{at:.3f}}} '
            f'motion={{{{enter:{{from:{{opacity:0,scale:1.5,rotation:{rot}}},to:{{opacity:1,scale:1,rotation:{rot}}},duration:0.22,easing:"ease-in"}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{12}} fill="rgba(255,90,95,0.12)" strokeColor="{color}" strokeWidth={{6}} />'
            + txt(s,28,capy(h/2,fs),fs,900,color,2) + '</frame>')
def pill(s,x,y,fs=40,fill=INK,color=WHITE,extra=''):
    t=tw(s,fs,900); w=int(t+48); h=fs+36
    return (f'<frame x={{{x:.0f}}} y={{{y:.0f}}} width={{{w}}} height={{{h}}} layout="none" origin="center" {extra}>'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{{h//2}}} fill="{fill}" strokeColor="rgba(169,159,255,0.35)" strokeWidth={{2}} />'
            + txt(s,24,capy(h/2,fs),fs,900,color) + '</frame>'), w, h
# ---------- briques communes aux shorts cerveau ----------
P=[]
def fit(s,fs,w,maxw):
    while tw(s,fs,w)>maxw: fs-=2
    return fs
def rows(items,y0=640,gap=150,h=120,fs=40):
    """items: [(num, texte, at)] lignes numérotées qui apparaissent une à une"""
    out=''
    for i,(n,s,a) in enumerate(items):
        y=y0+i*gap; f=fit(s,fs,900,780)
        out+=(f'<frame x={{64}} y={{{y}}} width={{952}} height={{{h}}} layout="none" at={{{a:.3f}}} motion={{{{enter:{{from:{{opacity:0,x:-30}},duration:0.32,easing:"house"}}}}}}>'
              f'<rect x={{0}} y={{0}} width={{952}} height={{{h}}} radius={{24}} fill="rgba(15,10,19,0.9)" strokeColor="rgba(169,159,255,0.3)" strokeWidth={{2}} />'
              f'<rect x={{24}} y={{{(h-76)/2:.0f}}} width={{76}} height={{76}} radius={{38}} fill="{VIOLET}" />'
              + txt(n,24,capy(h/2,40),40,900,WHITE,0,'center',76) + txt(s,128,capy(h/2,f),f,900,WHITE) + '</frame>')
    return out
def big_center(lines,at,y=820,fs=96,color=WHITE,gap=1.08):
    out=''
    for i,s in enumerate(lines):
        f=fit(s,fs,900,950)
        out+=(f'<frame x={{40}} y={{{y+i*fs*gap:.0f}}} width={{1000}} height={{{fs+20}}} layout="none" at={{{at+i*0.12:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:24}},duration:0.4,easing:"house"}}}}}}>'
              + txt(s,0,0,f,900,color if i==0 else (BEIGE if len(lines)>1 and i==len(lines)-1 else WHITE),0,'center',1000) + '</frame>')
    return out
def chip(s,cx,y,at,fs=44,fill=None,color=WHITE):
    fill=fill or VIOLET
    t=tw(s,fs,900); w=int(t+64); h=fs+44
    return (f'<frame x={{{cx-w/2:.0f}}} y={{{y}}} width={{{w}}} height={{{h}}} layout="none" origin="center" at={{{at:.3f}}} motion={{{{enter:{{from:{{scale:0.7}},duration:0.32,easing:{{kind:"overshoot",amount:1.5}}}}}}}} animate={{[{{property:"opacity",from:0,to:1,duration:0.15}}]}}>'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{{h//2}}} fill="{fill}" />'
            + txt(s,32,capy(h/2,fs),fs,900,color) + '</frame>')
def card(x,y,w,h,inner,at=0.0):
    return (f'<frame x={{{x}}} y={{{y}}} width={{{w}}} height={{{h}}} layout="none" at={{{at:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:30}},duration:0.4,easing:"house"}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{28}} fill="rgba(15,10,19,0.92)" strokeColor="rgba(169,159,255,0.3)" strokeWidth={{2}} />{inner}</frame>')
def strike(x,y,w,at,color=None):
    return wipe(x,y,w,12,color or RED,at,0.35,6)
def endcard():
    return (bg()+f'<frame x={{160}} y={{820}} width={{760}} height={{57}} layout="none" origin="center" motion={{{{enter:{{from:{{opacity:0,scale:0.92}},duration:0.6,easing:"house"}}}}}}>'
      f'<media file={{LOGO}} x={{0}} y={{0}} width={{760}} height={{57}} fit="fill" /></frame>'
      +wipe(340,930,400,5,VIOLET,0.4,0.6,3)+
      f'<frame x={{90}} y={{990}} width={{900}} height={{70}} layout="none" at={{0.7}} motion={{{{enter:{{from:{{opacity:0,y:12}},duration:0.4}}}}}}>'
      + txt('AUDIT OFFERT, LIEN EN BIO',0,capy(35,46),46,900,WHITE,1,'center',900) + '</frame>')
def write(name,media):
    out=['export default async ({ project }) => {',
     '  const p = await project({ dir: ".", size: "1080x1920", fps: 30, background: "#0D082E" });']
    for k,f in media.items(): out.append(f'  const {k} = await p.add("../media/{f}");')
    for (t0,t1,body,kind,n) in P:
        out.append(f'  p.compose(<frame width={{{W}}} height={{{H}}} layout="none">{body}</frame>, {{ at: {t0:.3f}, dur: {t1-t0:.3f}, name: "{n}" }});')
    out.append('  const T = (globalThis.process && process.env.FRAMES) ? process.env.FRAMES.split(",").map(Number) : [];')
    out.append('  for (const t of T) await p.frame(t, `renders/f_${t.toFixed(2)}.png`);')
    out.append('};')
    s='\n'.join(out)
    import re
    pat=re.compile(r'motion=\{\{enter:\{from:\{opacity:0,([^}]*)\},duration:([0-9.]+),easing:\{kind:"overshoot",amount:([0-9.]+)\}\}\}\}')
    s=pat.sub(lambda m: f'motion={{{{enter:{{from:{{{m.group(1)}}},duration:{m.group(2)},easing:{{kind:"overshoot",amount:{m.group(3)}}}}}}}}} animate={{[{{property:"opacity",from:0,to:1,duration:0.15}}]}}',s)
    open(D+f'/{name}.jsx','w').write(s)
    json.dump([dict(name=n,t0=round(a,3),t1=round(b,3),kind=k) for a,b,_,k,n in P],open(D+f'/{name}_plans.json','w'))
    print(name,len(P),'plans, fin',P[-1][1])
