# Short actu « Comptes oubliés » : style news (bloc violet), images réelles, voix Kael resserrée.
exec(open('/home/user/a3/lib.py').read())
LAV=BEIGE; END=33.2
FLP=[];BOOMS=[]
def add(t0,t1,body,kind,n,fadein=True):
    BOOMS.extend(t0+a for a in FLP); FLP.clear()
    wrap=(f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" origin="center" '
          f'motion={{{{enter:{{from:{{opacity:0,scale:1.05}},duration:0.16,easing:"house"}}}}}}>{body}</frame>')
    P.append((t0,t1,wrap if fadein else body,kind,n))
def photo(img,dur,z=1.12,dark=0.5):
    return (f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" origin="center" '
            f'motion={{{{timeline:{{from:{{scale:1}},to:{{scale:{z}}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
            f'<media file={{{img}}} x={{0}} y={{0}} width={{{W}}} height={{{H}}} fit="cover" /></frame>'
            f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill={{{{kind:"linear",angle:180,stops:[{{offset:0,color:"rgba(0,0,0,{dark})"}},{{offset:0.35,color:"rgba(0,0,0,0)"}},{{offset:0.6,color:"rgba(0,0,0,0.1)"}},{{offset:1,color:"rgba(0,0,0,0.82)"}}]}}}} />')
def card_media(m,dur,y=360,h=620,blur=True):
    return ((f'<media file={{{m}}} x={{0}} y={{0}} width={{{W}}} height={{{H}}} fit="cover" effects={{[{{kind:"layer-blur",params:{{value:70}}}},{{kind:"brightness",params:{{value:0.4}}}}]}} />'
             f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill="rgba(13,8,46,0.6)" />')
            +f'<frame x={{40}} y={{{y}}} width={{1000}} height={{{h}}} layout="none" clip={{true}} radius={{26}}>'
            f'<frame x={{0}} y={{0}} width={{1000}} height={{{h}}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1.02}},to:{{scale:1.1}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
            f'<media file={{{m}}} x={{0}} y={{0}} width={{1000}} height={{{h}}} fit="cover" /></frame></frame>'
            f'<rect x={{40}} y={{{y}}} width={{1000}} height={{{h}}} radius={{26}} fill="rgba(0,0,0,0)" strokeColor="rgba(169,159,255,0.5)" strokeWidth={{3}} />')
def mark():
    return f'<media file={{LOGO}} x={{776}} y={{293}} width={{240}} height={{18}} fit="fill" />'
PFW=150
def prefix(x,cy):
    return (f'<rect x={{{x:.0f}}} y={{{cy-22:.0f}}} width={{44}} height={{44}} radius={{22}} fill="#FF3B30" />'
            f'<frame x={{{x+58:.0f}}} y={{{cy-22:.0f}}} width={{66}} height={{44}} layout="none" clip={{true}} radius={{7}}>'
            f'<rect x={{0}} y={{0}} width={{22}} height={{44}} fill="#0055A4" /><rect x={{22}} y={{0}} width={{22}} height={{44}} fill="#FFFFFF" /><rect x={{44}} y={{0}} width={{22}} height={{44}} fill="#EF4135" /></frame>'
            f'<rect x={{{x+142:.0f}}} y={{{cy-30:.0f}}} width={{6}} height={{60}} radius={{3}} fill="#FFFFFF" />')
def block(words,t0,bottom=1470,top=None,fs=66,maxw=900,reveal=True,at=0.0):
    """Bloc violet façon news : mots révélés au rythme de la voix. words=[(mot,temps_absolu)]"""
    sp=tw(' ',fs,900); lines=[[]]; cur=0
    for w,t in words:
        ww=PFW if w=='§' else tw(w,fs,900)
        if lines[-1] and cur+sp+ww>maxw: lines.append([]); cur=0
        cur=(cur+sp+ww) if lines[-1] else ww; lines[-1].append((w,ww,t))
    lh=int(fs*1.14); pad=34
    bw=int(max(sum(x[1] for x in l)+sp*(len(l)-1) for l in lines)+2*pad+6); bh=lh*len(lines)+2*pad-int(fs*0.14)
    y=top if top is not None else bottom-bh; x0=(W-bw)/2
    b=(f'<frame x={{{x0:.0f}}} y={{{y}}} width={{{bw}}} height={{{bh}}} layout="none" origin="center" at={{{at:.3f}}} '
       f'motion={{{{enter:{{from:{{scale:0.82,y:30}},duration:0.26,easing:{{kind:"overshoot",amount:1.4}}}}}}}}>'
       f'<rect x={{0}} y={{0}} width={{{bw}}} height={{{bh}}} radius={{22}} fill="{VIOLET}" />')
    for i,l in enumerate(lines):
        lw=sum(x[1] for x in l)+sp*(len(l)-1); x=(bw-lw)/2; cy=pad+i*lh+fs*0.5
        for w,ww,t in l:
            a=max(0.0,t-t0-at)
            if w=='§': b+=prefix(x,cy)
            elif reveal and a>0.05:
                b+=txt(w,x,capy(cy,fs),fs,900,'rgba(255,255,255,0.32)')
                b+=(f'<frame x={{{x-2:.1f}}} y={{0}} width={{{ww+12:.0f}}} height={{{bh}}} layout="none" '
                    f'animate={{[{{property:"opacity",from:0,to:1,at:{a:.3f},duration:0.05}}]}}>'+txt(w,2,capy(cy,fs),fs,900,WHITE)+'</frame>')
            else: b+=txt(w,x,capy(cy,fs),fs,900,WHITE)
            x+=ww+sp
    return b+'</frame>'
def big(s,cy,at,fs=230,color=WHITE,from_scale=1.6):
    w=tw(s,fs,900)+40
    return (f'<frame x={{{(W-w)/2:.0f}}} y={{{cy-fs*0.6:.0f}}} width={{{w:.0f}}} height={{{fs*1.2:.0f}}} layout="none" origin="center" at={{{at:.3f}}} '
            f'motion={{{{enter:{{from:{{scale:{from_scale}}},duration:0.2,easing:"ease-out"}}}}}}>'+txt(s,20,capy(fs*0.6,fs),fs,900,color)+'</frame>')
def bar(pct,y,at,label):
    w=900; fw=int(w*pct/100)
    return (f'<rect x={{90}} y={{{y}}} width={{{w}}} height={{36}} radius={{18}} fill="rgba(241,241,243,0.18)" />'
            +wipe(90,y,fw,36,LAV,at,0.5,18)
            +txt(label,90,y+56,40,800,OFF,1,'left',w))
def flash(a,o=0.6):
    FLP.append(a)
    return (f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" at={{{a:.3f}}}>'
            f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" animate={{[{{property:"opacity",from:{o},to:0,at:0,duration:0.3}}]}}>'
            f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill="#F1F1F3" /></frame></frame>')
def punch(a):
    # anneau lavande qui s'ouvre autour du chiffre
    return (f'<frame x={{240}} y={{600}} width={{600}} height={{600}} layout="none" origin="center" at={{{a:.3f}}} '
            f'motion={{{{enter:{{from:{{scale:0.4}},duration:0.35,easing:"ease-out"}}}}}}>'
            f'<frame x={{0}} y={{0}} width={{600}} height={{600}} layout="none" animate={{[{{property:"opacity",from:0.9,to:0,at:0,duration:0.35}}]}}>'
            f'<rect x={{20}} y={{20}} width={{560}} height={{560}} radius={{280}} fill="rgba(0,0,0,0)" strokeColor="{LAV}" strokeWidth={{10}} /></frame></frame>')
def W_(s,*ts):
    ws=s.split(' '); assert len(ws)==len(ts),(s,len(ws),len(ts)); return list(zip(ws,ts))
# ---------------- plans V4 : cartes et schémas en alternance avec les photos ----------------
NB='\u00a0'
def S(s): return [(w,0.0) for w in s.split(' ')]
def cap(s): return block(S(s),0,bottom=1500,fs=64,maxw=880,reveal=False)
def ico(name,x,y,size,color=WHITE,sw=2):
    return '{icon("%s",{x:%d,y:%d,size:%d,color:"%s",strokeWidth:%s})}'%(name,x,y,size,color,sw)
def badge(name,cx,cy,at,r=64,fill=VIOLET,color=WHITE):
    sz=int(r*1.05)
    return (f'<frame x={{{cx-r}}} y={{{cy-r}}} width={{{2*r}}} height={{{2*r}}} layout="none" origin="center" at={{{at:.3f}}} '
            f'motion={{{{enter:{{from:{{scale:0.3}},duration:0.3,easing:{{kind:"overshoot",amount:1.6}}}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{{2*r}}} height={{{2*r}}} radius={{{r}}} fill="{fill}" />'+ico(name,r-sz//2,r-sz//2,sz,color)+'</frame>')
def pulse(cx,cy,at,r=90):
    return (f'<frame x={{{cx-r}}} y={{{cy-r}}} width={{{2*r}}} height={{{2*r}}} layout="none" origin="center" at={{{at:.3f}}} '
            f'motion={{{{enter:{{from:{{scale:0.4}},duration:0.7,easing:"ease-out"}}}}}}>'
            f'<frame x={{0}} y={{0}} width={{{2*r}}} height={{{2*r}}} layout="none" animate={{[{{property:"opacity",from:0.9,to:0,at:0,duration:0.7}}]}}>'
            f'<rect x={{4}} y={{4}} width={{{2*r-8}}} height={{{2*r-8}}} radius={{{r}}} fill="rgba(0,0,0,0)" strokeColor="{BEIGE}" strokeWidth={{6}} /></frame></frame>')
def rev(x,y,w,h,inner,at,d=0.6,axis='x',sign=-1):
    a,b=(w,h) if axis=='x' else (h,w)
    o=f'{axis}:{sign*a}'; i=f'{axis}:{-sign*a}'
    return (f'<frame x={{{x}}} y={{{y}}} width={{{w}}} height={{{h}}} layout="none" clip={{true}} at={{{at:.3f}}} motion={{{{enter:{{from:{{{o}}},duration:{d},easing:"linear"}}}}}}>'
            f'<frame x={{0}} y={{0}} width={{{w}}} height={{{h}}} layout="none" motion={{{{enter:{{from:{{{i}}},duration:{d},easing:"linear"}}}}}}>{inner}</frame></frame>')
def dpath(d,w,h,color=None,sw=7,dash=True):
    color=color or BEIGE
    return f'<path d="{d}" x={{0}} y={{0}} width={{{w}}} height={{{h}}} stroke={{{{width:{sw},color:"{color}",cap:"round"}}}}'+(' dash={[20,16]}' if dash else '')+' />'
def lab(s,cx,cy,at,fs=42,color=OFF,w=800):
    return (f'<frame x={{0}} y={{{cy-fs}}} width={{{W}}} height={{{fs*2}}} layout="none" at={{{at:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:14}},duration:0.25}}}}}}>'
            +txt(s,cx-450,capy(fs,fs),fs,w,color,0,'center',900)+'</frame>')
def mapf(dur,inner,z=1.07):
    return (f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" origin="center" '
            f'motion={{{{timeline:{{from:{{scale:1}},to:{{scale:{z}}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
            f'<media file={{EU}} x={{-84}} y={{-300}} width={{1249}} height={{2220}} fit="fill" />{inner}</frame>')
def bgv(): return bg()
def hook(txt_):
    b=block(S('§ '+txt_),0,top=812,fs=72,maxw=880,reveal=False)
    import re
    return re.sub(r' motion=\{\{enter:.*?\}\}>','>',b,count=1)
# hémicycle de l'Assemblée : 577 sièges en demi-cercle, allumés par secteurs
def hemicycle(at0=0.1,span=1.1,cx=540,cy=1010):
    import math
    rows=[(200+i*26) for i in range(11)]; tot=sum(rows); seats=[]
    for r in rows:
        n=round(577*r/tot)
        for k in range(n):
            a=math.pi*(k+0.5)/n; seats.append((cx-r*math.cos(a),cy-r*math.sin(a),a))
    NW=18; out=''
    cols=['#A99FFF','#5B4BFF','#F1F1F3','#7B6DFF']
    for w in range(NW):
        a0,a1=math.pi*w/NW,math.pi*(w+1)/NW; g=''
        for (x,y,a) in seats:
            if a0<=a<a1 or (w==NW-1 and a>=a1):
                g+=f'<rect x={{{x-9:.0f}}} y={{{y-9:.0f}}} width={{18}} height={{18}} radius={{9}} fill="{cols[w%4] if w%3 else cols[0]}" />'
        out+=(f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" animate={{[{{property:"opacity",from:0,to:1,at:{at0+span*w/NW:.3f},duration:0.15}}]}}>{g}</frame>')
    out+=(f'<rect x={{{cx-70}}} y={{{cy-24}}} width={{140}} height={{40}} radius={{10}} fill="rgba(241,241,243,0.85)" />')
    return out
