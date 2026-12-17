# Génère edit.jsx (Higgsedit) pour le short DAC8. Mesure les textes avec Inter pour des cadres explicites.
import json,sys
from PIL import ImageFont
D=sys.argv[1]  # dossier contenant fonts/ et media/
C=json.load(open(D+'/media/cues.json')); GEO=json.load(open(D+'/media/geo_data.json'))
FONTS={w:D+f'/t/fonts/inter-{w}.woff2' for w in (600,700,800,900)}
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
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{10}} fill="{BEIGE}" />'
            + txt(s,16,capy(h/2,fs),fs,800,INK,3) + '</frame>')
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
            f'<rect x={{14}} y={{{(h-fs*0.78)/2:.1f}}} width={{6}} height={{{fs*0.78:.1f}}} radius={{3}} fill="{BEIGE}" />'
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
# ---------- types de plans ----------
def real_band(img,hl,dur,hl_at):
    """Bande centrale 1000x880 + même image floutée en fond ; surlignages beige (coordonnées de bande)."""
    s=(f'<media file={{{img}}} x={{0}} y={{0}} width={{1080}} height={{1920}} fit="cover" effects={{[{{kind:"layer-blur",params:{{value:90}}}},{{kind:"brightness",params:{{value:0.32}}}}]}} />'
       f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill="rgba(13,8,46,0.8)" />'
       f'<frame x={{40}} y={{560}} width={{1000}} height={{880}} layout="none" clip={{true}} radius={{16}} motion={{{{enter:{{from:{{opacity:0}},duration:0.4}}}}}}>'
       f'<frame x={{0}} y={{0}} width={{1000}} height={{880}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1}},to:{{scale:1.03}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
       f'<media file={{{img}}} x={{0}} y={{0}} width={{1000}} height={{880}} fit="fill" />')
    for (x0,y0,x1,y1) in hl:
        w=x1-x0; h=y1-y0
        s+=(f'<rect x={{{x0-4}}} y={{{y0-2}}} width={{{w+8}}} height={{{h+4}}} radius={{4}} fill="rgba(169,159,255,0.75)" blendMode="multiply" '
            f'mask={{{{x:0,y:0,width:1,height:{h+4}}}}} animate={{[{{property:"maskWidth",from:1,to:{w+8},at:{hl_at:.3f},duration:0.45,easing:"house"}}]}} />')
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
# ---------- plans ----------
P=[]  # (start, end, jsx, kind)
def plan(t0,t1,body,kind,name):
    P.append((t0,t1,body,kind,name))
T_END=68.0
# P1 0 -> s2
t0,t1=0.0,C['s2']
P.append((t0,t1, gen_video('VPH',t1-t0)+tag('ill')+banners('VOTRE PLATEFORME CRYPTO','RENSEIGNE LE FISC',C['s1']-t0,C['p1b']-t0),'ill','P1'))
# P2 carte UE
t0,t1=C['s2'],C['s3']; d=t1-t0
eu=''
n=len(GEO['eu'])
for i,c in enumerate(GEO['eu']):
    if not c['d']: continue
    a=C['p2eu']-t0+i*(1.4/n)
    eu+=(f'<path d="{c["d"]}" width={{{W}}} height={{{H}}} fill="rgba(169,159,255,0.22)" stroke={{{{width:2.5,color:"{BEIGE}"}}}} '
         f'animate={{[{{property:"opacity",from:0,to:1,at:{a:.3f},duration:0.35}}]}} />')
body=(f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1}},to:{{scale:1.12}},duration:{d-0.05:.2f},easing:"linear"}}}}}}>'
      f'<media file={{MEU}} x={{0}} y={{0}} width={{{W}}} height={{{H}}} fit="fill" effects={{[{{kind:"brightness",params:{{value:0.8}}}},{{kind:"saturate",params:{{value:0.75}}}}]}} />'
      f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill="rgba(13,8,46,0.35)" />{eu}</frame>'
      + shade_top()+shade_bottom()+tag('real')+chapter('DAC8 · DIRECTIVE (UE) 2023/2226')
      + bigfig('DEPUIS LE','1ER JANVIER 2026',C['p2fig']-t0) + legend('27 ÉTATS MEMBRES',C['p2leg']-t0) + credit('Imagerie : NASA Blue Marble · Contours : Natural Earth'))
P.append((t0,t1,body,'map','P2'))
# P3 EUR-Lex
t0=C['s3']; t1=t0+2.30
EURHL=[(225,207,990,232),(225,232,530,257)]
P.append((t0,t1, real_band('EUR',EURHL,t1-t0,C['p3hl']-t0)+tag('real')+banners('LE PRINCIPE','LA PLATEFORME COLLECTE',0.02,C['p3b']-t0)
          +legend('DIRECTIVE (UE) 2023/2226 · ANNEXE VI',0.2)+credit('Image : EUR-Lex, Journal officiel de l\'UE'),'real','P3'))
# P4 fiche identité
t0,t1=t1,C['s4']
rows=[('NOM · ADRESSE',C['p4r2']-0.55-t0 if C['p4r2']-0.55>t0 else 0.05),('NUMÉRO FISCAL (NIF)',C['p4r2']-t0),('DATE ET LIEU DE NAISSANCE',C['p4r3']-t0)]
card=(f'<frame x={{90}} y={{640}} width={{900}} height={{620}} layout="none" motion={{{{enter:{{from:{{opacity:0,y:30}},duration:0.4,easing:"house"}}}}}}>'
      f'<rect x={{0}} y={{0}} width={{900}} height={{620}} radius={{28}} fill="rgba(15,10,19,0.92)" strokeColor="rgba(169,159,255,0.25)" strokeWidth={{2}} />'
      + txt('FICHE TRANSMISE PAR LA PLATEFORME',48,48,26,800,BEIGE,3)
      + f'<rect x={{48}} y={{100}} width={{804}} height={{2}} fill="rgba(241,241,243,0.15)" />'
      + f'<rect x={{48}} y={{150}} width={{200}} height={{240}} radius={{20}} fill="rgba(169,159,255,0.12)" />'
      + f'<rect x={{108}} y={{185}} width={{80}} height={{80}} radius={{40}} fill="{BEIGE}" />'
      + f'<rect x={{78}} y={{285}} width={{140}} height={{80}} radius={{40}} fill="{BEIGE}" />')
for i,(s,a) in enumerate(rows):
    y=150+i*95
    card+=(f'<frame x={{290}} y={{{y}}} width={{560}} height={{70}} layout="none" at={{{a:.3f}}} motion={{{{enter:{{from:{{opacity:0,x:-20}},duration:0.3,easing:"house"}}}}}}>'
           f'<rect x={{0}} y={{0}} width={{560}} height={{70}} radius={{14}} fill="rgba(241,241,243,0.06)" />'
           f'<rect x={{18}} y={{27}} width={{16}} height={{16}} radius={{8}} fill="{BEIGE}" />'
           + txt(s,50,capy(35,30),30 if tw(s,30,900)<490 else 26,900,WHITE) + '</frame>')
card+='</frame>'
P.append((t0,t1,bg()+card+tag('ill')+banners('LE PRINCIPE','LA PLATEFORME COLLECTE',0,0,False,False)+legend('IDENTITÉ · RÉSIDENCE FISCALE · NIF',0.1),'ill','P4'))
# P5 jetons + barres
t0,t1=C['s4'],C['s5']
coins=''
for i,cx in enumerate((300,540,780)):
    a=C['p5a']-t0+i*0.12
    coins+=(f'<frame x={{{cx-75}}} y={{{640}}} width={{150}} height={{150}} layout="none" origin="center" at={{{a:.3f}}} motion={{{{enter:{{from:{{opacity:0,scale:0.6}},duration:0.35,easing:{{kind:"overshoot",amount:1.6}}}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{150}} height={{150}} radius={{75}} fill="rgba(169,159,255,0.14)" strokeColor="{BEIGE}" strokeWidth={{5}} />'
            f'<rect x={{40}} y={{40}} width={{70}} height={{70}} radius={{35}} fill="rgba(0,0,0,0)" strokeColor="{BEIGE}" strokeWidth={{4}} />'
            + txt(['A','B','C'][i],0,capy(75,44),44,900,BEIGE,0,'center',150) + '</frame>')
bars=''
for i,(lab,k) in enumerate((('ACHATS','bar1'),('VENTES','bar2'),('ÉCHANGES','bar3'),('TRANSFERTS','bar4'))):
    y=880+i*125; a=C[k]-t0; fill=[0.82,0.64,0.47,0.72][i]
    bars+=(f'<frame x={{90}} y={{{y}}} width={{900}} height={{96}} layout="none" at={{{a:.3f}}} motion={{{{enter:{{from:{{opacity:0,x:-20}},duration:0.25}}}}}}>'
           + txt(lab,0,capy(22,32),32,900,WHITE)
           + f'<rect x={{0}} y={{58}} width={{900}} height={{26}} radius={{13}} fill="rgba(241,241,243,0.12)" />'
           + f'<rect x={{0}} y={{58}} width={{{int(900*fill)}}} height={{26}} radius={{13}} fill="{BEIGE}" mask={{{{x:0,y:0,width:1,height:26}}}} animate={{[{{property:"maskWidth",from:1,to:{int(900*fill)},at:0.05,duration:0.5,easing:"house"}}]}} />'
           + '</frame>')
P.append((t0,t1,bg()+coins+bars+tag('ill')+banners('CRYPTO PAR CRYPTO','LE TOTAL DE VOS OPÉRATIONS',C['p5a']-t0,C['p5b']-t0)
          +legend('MONTANTS · UNITÉS · NOMBRE DE TRANSACTIONS',C['bar1']-t0)+txt('Barres illustratives, sans valeur chiffrée',64,1512,22,600,'rgba(241,241,243,0.6)',0,'right',952),'ill','P5'))
# P6 DGFiP
t0,t1=C['s5'],C['s6']
P.append((t0,t1, real_band('CDC',[(130,418,957,453)],t1-t0,C['p6b']-t0)+tag('real')+banners('EN FRANCE','DÉCLARATION AU 15 JUIN 2027',C['p6a']-t0,C['p6b']-t0)
          +legend('ART. 1649 AC BIS CGI',C['p6b']-t0+0.4)+credit('Image : DGFiP, cahier des charges CARF-DAC8 v1.1, impots.gouv.fr'),'real','P6'))
# P7a échange entre pays
t0,t1=C['s6'],C['s7']
fr,fw,fh=pill('FR',540-60,700,56,BEIGE,INK,f'motion={{{{enter:{{from:{{opacity:0,scale:0.7}},duration:0.3,easing:{{kind:"overshoot",amount:1.5}}}}}}}}')
fr=fr.replace(f'x={{{540-60}}}',f'x={{{540-fw/2:.0f}}}')
ring=''; dots=''
import math
codes=['DE','IT','ES','BE','NL','PT']
for i,c in enumerate(codes):
    ang=math.radians(200+i*28); R=330
    cx=540+R*math.cos(ang)*-1; cy=1040+abs(R*math.sin(ang))*0.55+i%2*40
    cx=150+i*156
    cy=1130 if i%2==0 else 1230
    a=C['p7a1']-t0+i*0.08
    pj,pw,ph=pill(c,0,0,36,INK,WHITE,f'at={{{a:.3f}}} motion={{{{enter:{{from:{{opacity:0,scale:0.7}},duration:0.3,easing:{{kind:"overshoot",amount:1.5}}}}}}}}')
    pj=pj.replace('x={0} y={0}',f'x={{{cx-pw/2:.0f}}} y={{{cy-ph/2:.0f}}}',1)
    ring+=pj
    for k in range(2):
        a2=C['p7a2']-t0-0.25+k*0.35+i*0.05
        dx=cx-540; dy=cy-(700+fh/2)
        dots+=(f'<rect x={{{540-9}}} y={{{700+fh/2-9:.0f}}} width={{18}} height={{18}} radius={{9}} fill="{BEIGE}" '
               f'animate={{[{{property:"offsetX",from:0,to:{dx:.0f},at:{a2:.3f},duration:0.6,easing:"ease-in-out"}},{{property:"offsetY",from:0,to:{dy:.0f},at:{a2:.3f},duration:0.6,easing:"ease-in-out"}},{{property:"opacity",keyframes:[{{at:0,value:0}},{{at:{a2:.3f},value:0}},{{at:{a2+0.08:.3f},value:1}},{{at:{a2+0.52:.3f},value:1}},{{at:{a2+0.6:.3f},value:0}}]}}]}} />')
P.append((t0,t1,bg()+dots+fr+ring+tag('ill')+banners("PUIS ENTRE PAYS DE L'UNION",'ÉCHANGE AVANT LE 30/09/2027',C['p7a1']-t0-0.25,C['p7a2']-t0)
          +legend('ÉCHANGE AUTOMATIQUE · 27 ÉTATS MEMBRES',0.4),'ill','P7a'))
# P7 carte monde
t0,t1=C['s7'],C['s8']; d=t1-t0
WW=5016
x_start=540-(95/350*WW); x_end=540-GEO['uae'][0]
pan_at=0.0; pan_d=C['p7uae']-t0-0.1
dd=''
for dt in sorted(GEO['dots'],key=lambda q:q['lon']):
    # apparition progressive pendant que la carte défile (ouest -> est)
    frac=(dt['lon']+170)/350
    a=min(C['p7fig']-t0+frac*1.6, d-0.6)
    big = dt['n']=='United Arab Emirates'
    r=12 if not big else 16
    dd+=(f'<rect x={{{dt["x"]-r:.1f}}} y={{{dt["py"]-r:.1f}}} width={{{2*r}}} height={{{2*r}}} radius={{{r}}} fill="{BEIGE}" '
         f'animate={{[{{property:"opacity",from:0,to:1,at:{a:.3f},duration:0.2}}]}} />')
ux,uy=GEO['uae']
uae_at=C['p7uae']-t0
pin=(f'<rect x={{{ux-34:.0f}}} y={{{uy-34:.0f}}} width={{68}} height={{68}} radius={{34}} fill="rgba(0,0,0,0)" strokeColor="{BEIGE}" strokeWidth={{4}} '
     f'animate={{[{{property:"opacity",from:0,to:1,at:{uae_at:.3f},duration:0.25}}]}} />')
world=(f'<frame x={{{x_start:.0f}}} y={{0}} width={{{WW}}} height={{{H}}} layout="none" '
       f'motion={{{{timeline:{{from:{{x:0}},to:{{x:{x_end-x_start:.0f}}},duration:{pan_d:.2f},easing:"ease-in-out"}}}}}}>'
       f'<media file={{MWD}} x={{0}} y={{0}} width={{{WW}}} height={{{H}}} fit="fill" effects={{[{{kind:"brightness",params:{{value:0.8}}}},{{kind:"saturate",params:{{value:0.75}}}}]}} />'
       f'<rect x={{0}} y={{0}} width={{{WW}}} height={{{H}}} fill="rgba(13,8,46,0.35)" />{dd}{pin}</frame>')
lab_s='ÉMIRATS ARABES UNIS · 2028'
lw=int(tw(lab_s,30,900)+40)
label=(f'<frame x={{{540-lw/2:.0f}}} y={{{uy+56:.0f}}} width={{{lw}}} height={{64}} layout="none" at={{{uae_at+0.1:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:12}},duration:0.3,easing:"house"}}}}}}>'
       f'<rect x={{0}} y={{0}} width={{{lw}}} height={{64}} radius={{12}} fill="rgba(15,10,19,0.92)" />'+txt(lab_s,20,capy(32,30),30,900,BEIGE)+'</frame>')
# tiers bas : capture OCDE avec ouverture en bandes verticales
oa=C['p7oecd']-t0-0.35
PW,PH=952,380; sc=PW/1000
strips=''.join(f'<rect x={{{i*PW/8:.1f}}} y={{0}} width={{{PW/8+1:.1f}}} height={{{PH}}} fill="{INK}" mask={{{{x:0,y:0,width:{PW/8+1:.1f},height:{PH}}}}} animate={{[{{property:"maskHeight",from:{PH},to:1,at:{0.05+i*0.04:.3f},duration:0.3,easing:"house"}}]}} />' for i in range(8))
oy0=300
panel=(f'<frame x={{64}} y={{1040}} width={{{PW}}} height={{{PH}}} layout="none" clip={{true}} radius={{16}} at={{{oa:.3f}}}>'
       f'<media file={{CRF}} x={{0}} y={{{-oy0*sc:.1f}}} width={{{PW}}} height={{{880*sc:.1f}}} fit="fill" />'
       f'<rect x={{{63*sc:.1f}}} y={{{(463-oy0)*sc:.1f}}} width={{{185*sc:.1f}}} height={{{42*sc:.1f}}} radius={{4}} fill="rgba(169,159,255,0.75)" blendMode="multiply" />'
       f'{strips}</frame>')
fig79=(f'<frame x={{64}} y={{1150}} width={{952}} height={{190}} layout="none" at={{{C["p7fig"]-t0:.3f}}} '
       f'animate={{[{{property:"opacity",keyframes:[{{at:0,value:0}},{{at:0.3,value:1}},{{at:{oa-(C["p7fig"]-t0)-0.05:.3f},value:1}},{{at:{oa-(C["p7fig"]-t0)+0.15:.3f},value:0}}]}}]}} motion={{{{timeline:{{duration:0.9,easing:"ease-out",targets:[{{target:"N",counter:{{from:0,to:79,decimals:0}}}}]}}}}}}>'
       + txt('JURIDICTIONS ENGAGÉES',0,0,30,800,BEIGE,4)
       + f'<frame name="N" x={{0}} y={{44}} width={{400}} height={{140}} layout="none">'
       + txt('0',0,0,130,900,WHITE,0,'left',400) + '</frame></frame>')
body=(world+shade_top()+shade_bottom()+tag('real')+chapter('CARF · OCDE')+fig79+label+panel
      +legend('46 EN 2027 · 28 EN 2028 · 5 EN 2029',C['p7fig']-t0+0.9)+credit('Imagerie : NASA Blue Marble · Liste : OCDE, mise à jour du 14.12.2026'))
P.append((t0,t1,body,'map','P7'))
# P8 condition + rappels
t0=C['s8']; t1=C['p8c1']-0.25
phone=(f'<frame x={{330}} y={{660}} width={{420}} height={{740}} layout="none" motion={{{{enter:{{from:{{opacity:0,y:40}},duration:0.4,easing:"house"}}}}}}>'
       f'<rect x={{0}} y={{0}} width={{420}} height={{740}} radius={{56}} fill="rgba(15,10,19,0.95)" strokeColor="rgba(169,159,255,0.45)" strokeWidth={{4}} />'
       f'<rect x={{160}} y={{24}} width={{100}} height={{14}} radius={{7}} fill="rgba(241,241,243,0.2)" />'
       + txt('VOTRE PLATEFORME',0,90,24,800,'rgba(241,241,243,0.6)',3,'center',420) + '</frame>')
notes=''
for i,(s,k) in enumerate((('RAPPEL 1','rap1'),('RAPPEL 2','rap2'))):
    a=C[k]-t0
    notes+=(f'<frame x={{{250}}} y={{{860+i*150}}} width={{580}} height={{120}} layout="none" origin="center" at={{{a:.3f}}} motion={{{{enter:{{from:{{opacity:0,scale:0.8,y:-20}},duration:0.32,easing:{{kind:"overshoot",amount:1.4}}}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{580}} height={{120}} radius={{22}} fill="{OFF}" />'
            f'<rect x={{24}} y={{30}} width={{60}} height={{60}} radius={{16}} fill="{NAVY}" />'
            + txt(s,108,22,34,900,INK) + txt('Transmettez vos informations fiscales',108,70,22,600,'#4a4458') + '</frame>')
P.append((t0,t1,bg()+phone+notes+tag('ill')+banners('IL Y A UNE CONDITION','SANS VOS INFORMATIONS FISCALES',0.02,C['p8b']-t0)
          +legend('AUTO-CERTIFICATION · NIF',C['p8b']-t0+0.3),'ill','P8'))
# P8b blocage + 60 jours
t0,t1=t1,C['s10']
clock=(f'<frame x={{340}} y={{700}} width={{400}} height={{400}} layout="none" motion={{{{enter:{{from:{{opacity:0,scale:0.9}},duration:0.35}}}}}}>'
       f'<rect x={{0}} y={{0}} width={{400}} height={{400}} radius={{200}} fill="rgba(15,10,19,0.92)" strokeColor="{BEIGE}" strokeWidth={{8}} />'
       f'<frame x={{196}} y={{60}} width={{8}} height={{280}} layout="none" origin="center" motion={{{{timeline:{{from:{{rotation:0}},to:{{rotation:720}},duration:{max(0.6,C["p8d"]-t0):.2f},easing:"ease-in-out"}}}}}}>'
       f'<rect x={{0}} y={{0}} width={{8}} height={{140}} radius={{4}} fill="{BEIGE}" /></frame>'
       f'<rect x={{186}} y={{186}} width={{28}} height={{28}} radius={{14}} fill="{BEIGE}" /></frame>')
d60=(f'<frame x={{240}} y={{1150}} width={{600}} height={{130}} layout="none" origin="center" at={{{C["p8d"]-t0:.3f}}} motion={{{{enter:{{from:{{opacity:0,scale:0.8}},duration:0.3,easing:{{kind:"overshoot",amount:1.5}}}}}}}}>'
     + txt('60 JOURS',0,0,110,900,WHITE,0,'center',600) + '</frame>')
P.append((t0,t1,bg()+clock+d60+stamp('TRANSACTIONS BLOQUÉES',540,1345,C['p8c1']-t0,RED,-8,46)+tag('ill')
          +banners('BLOCAGE DES TRANSACTIONS','AU PLUS TÔT APRÈS 60 JOURS',0.25,C['p8c2']-t0)+legend('APRÈS DEUX RAPPELS SANS RÉPONSE',0.4),'ill','P8b'))
# P9 entrepreneur
t0,t1=C['s10'],C['s11']
P.append((t0,t1,gen_video('VEN',t1-t0)+tag('ill')+banners('ENTREPRENEUR DU DIGITAL','VOS MONTANTS REMONTENT',C['p9a']-t0,C['p9b']-t0),'ill','P9'))
# P10 impots.gouv
t0,t1=C['s11'],C['s12']
P.append((t0,t1,real_band('IMP',[(250,453,643,482)],t1-t0,C['p10b']-t0)+tag('real')+banners("PLUS-VALUE D'UN PARTICULIER",'31,4 % AU PFU',C['p10a']-t0,C['p10b']-t0)
          +legend('12,8 % IMPÔT · 18,6 % PRÉLÈVEMENTS SOCIAUX',C['p10b']-t0+0.5)+credit('Image : impots.gouv.fr, page actifs numériques'),'real','P10'))
# P11 compte non déclaré
t0,t1=C['s12'],C['s13']
cardb=(f'<frame x={{170}} y={{720}} width={{740}} height={{460}} layout="none" origin="center" motion={{{{enter:{{from:{{opacity:0,y:30,rotation:-3}},to:{{opacity:1,y:0,rotation:-3}},duration:0.45,easing:"house"}}}}}}>'
       f'<rect x={{0}} y={{0}} width={{740}} height={{460}} radius={{34}} fill={{{{kind:"linear",angle:135,stops:[{{offset:0,color:"#1d1650"}},{{offset:1,color:"{INK}"}}]}}}} strokeColor="rgba(169,159,255,0.35)" strokeWidth={{2}} />'
       f'<rect x={{56}} y={{70}} width={{110}} height={{84}} radius={{14}} fill="{BEIGE}" />'
       + txt('COMPTE CRYPTO',56,250,40,900,WHITE) + txt('PLATEFORME À L\'ÉTRANGER',56,310,28,800,'rgba(241,241,243,0.7)',2) + '</frame>')
tagr=(f'<frame x={{690}} y={{640}} width={{260}} height={{100}} layout="none" origin="center" at={{{C["p11b"]-t0:.3f}}} motion={{{{enter:{{from:{{opacity:0,scale:0.6}},duration:0.32,easing:{{kind:"overshoot",amount:1.6}}}}}}}}>'
      f'<rect x={{0}} y={{0}} width={{260}} height={{100}} radius={{50}} fill="{RED}" />' + txt('−750 €',0,capy(50,52),52,900,WHITE,0,'center',260) + '</frame>')
P.append((t0,t1,bg()+cardb+stamp('NON DÉCLARÉ',540,1290,C['p11s']-t0,RED,-6,52)+tagr+tag('ill')
          +banners("COMPTE À L'ÉTRANGER NON DÉCLARÉ","750 € D'AMENDE PAR COMPTE",C['p11a']-t0,C['p11b']-t0)
          +legend('1 500 € SI LA VALEUR DÉPASSE 50 000 €',C['p11b']-t0+0.6),'ill','P11'))
# P12 Berlaymont
t0,t1=C['s13'],65.0
berl=(f'<media file={{BER}} x={{0}} y={{0}} width={{1080}} height={{1920}} fit="cover" effects={{[{{kind:"layer-blur",params:{{value:90}}}},{{kind:"brightness",params:{{value:0.4}}}}]}} />'
      f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill="rgba(13,8,46,0.5)" />'
      f'<frame x={{40}} y={{620}} width={{1000}} height={{760}} layout="none" clip={{true}} radius={{16}} motion={{{{enter:{{from:{{opacity:0}},duration:0.5}}}}}}>'
      f'<frame x={{0}} y={{0}} width={{1000}} height={{760}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1.18,x:40}},to:{{scale:1.04,x:-30}},duration:{t1-t0-0.05:.2f},easing:"linear"}}}}}}>'
      f'<media file={{BER}} x={{0}} y={{0}} width={{1000}} height={{760}} fit="cover" /></frame></frame>')
P.append((t0,t1,berl+tag('real')+banners('VOS CHIFFRES ET LES SIENS','LA MÊME HISTOIRE ?',C['p12a']-t0,C['p12b']-t0)
          +legend('BERLAYMONT, COMMISSION EUROPÉENNE, BRUXELLES',0.5)+credit('Photo : KenSwe72, CC BY 4.0, Wikimedia Commons'),'real','P12'))
# P13 carte de fin
t0,t1=65.0,T_END
endc=(bg()+f'<frame x={{160}} y={{820}} width={{760}} height={{57}} layout="none" origin="center" motion={{{{enter:{{from:{{opacity:0,scale:0.92}},duration:0.6,easing:"house"}}}}}}>'
      f'<media file={{LOGO}} x={{0}} y={{0}} width={{760}} height={{57}} fit="fill" /></frame>'
      f'<rect x={{340}} y={{930}} width={{400}} height={{5}} radius={{3}} fill="{BEIGE}" mask={{{{x:0,y:0,width:1,height:5}}}} animate={{[{{property:"maskWidth",from:1,to:400,at:0.4,duration:0.6,easing:"house"}}]}} />'
      f'<frame x={{90}} y={{990}} width={{900}} height={{70}} layout="none" at={{0.7}} motion={{{{enter:{{from:{{opacity:0,y:12}},duration:0.4}}}}}}>'
      + txt('AUDIT OFFERT, LIEN EN BIO',0,capy(35,46),46,900,WHITE,1,'center',900) + '</frame>')
P.append((t0,t1,endc,'end','P13'))
# ---------- sortie ----------
out=['export default async ({ project }) => {',
 '  const p = await project({ dir: ".", size: "1080x1920", fps: 30, background: "#0D082E" });',
 '  const VPH = await p.add("../media/vid_phone.mp4"); const VEN = await p.add("../media/vid_entre.mp4");',
 '  const EUR = await p.add("../media/b_eurlex.jpg"); const CDC = await p.add("../media/b_cdc.jpg"); const IMP = await p.add("../media/b_impots.jpg");',
 '  const CRF = await p.add("../media/b_carf.jpg"); const MEU = await p.add("../media/map_eu.jpg"); const MWD = await p.add("../media/map_world.jpg");',
 '  const BER = await p.add("../media/berlaymont.jpg"); const LOGO = await p.add("../media/wordmark_white.png");']
for (t0,t1,body,kind,name) in P:
    out.append(f'  p.compose(<frame width={{{W}}} height={{{H}}} layout="none">{body}</frame>, {{ at: {t0:.3f}, dur: {t1-t0:.3f}, name: "{name}" }});')
out.append('  const T = (globalThis.process && process.env.FRAMES) ? process.env.FRAMES.split(",").map(Number) : [];')
out.append('  for (const t of T) await p.frame(t, `renders/f_${t.toFixed(2)}.png`);')
out.append('};')
open(D+'/edit.jsx','w').write('\n'.join(out))
plan_tab=[dict(name=n,t0=round(a,3),t1=round(b,3),kind=k) for a,b,_,k,n in P]
json.dump(plan_tab,open(D+'/plans.json','w'),indent=0)
for q in plan_tab: print(q)
