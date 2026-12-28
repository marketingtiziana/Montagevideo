# Short actu « Comptes oubliés » : style news (bloc violet), images réelles, voix Kael resserrée.
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read())
LAV=BEIGE; END=33.2
def add(t0,t1,body,kind,n,fadein=True):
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
def hook():
    b=block(S('§ Ton compte oublié en France : le Sénat veut en prélever 35 %'),0,top=812,fs=72,maxw=880,reveal=False)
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
PX,PY=484,692; VX,VY=389,1164
ARC_UP='M119 484 Q 10 250 214 12'   # Valence -> Paris, boîte x280 y690 240x440
# H1a / H1b : hook complet dès la 1re image, centré
add(0,1.66,mapf(1.66,pulse(PX,PY,0.6)+badge('piggy-bank',PX,PY,0.6,60)
    +f'<frame x={{{PX+50}}} y={{{PY-150}}} width={{200}} height={{90}} layout="none" at={{0.8}} motion={{{{enter:{{from:{{opacity:0,y:20}},duration:0.3}}}}}}>'+txt('zZz',0,capy(45,54),54,900,BEIGE)+'</frame>')
    +mark()+hook(),'ill','H1a',False)
add(1.66,3.51,photo('SEN2',1.85,1.12,0.5)+mark()+hook()+flash(2.59-1.66,0.6),'real','H1b',False)
# P2 : frise 10 ans puis transfert à la Caisse des dépôts
t0=3.51; Y=620
add(t0,6.32,bgv()+wipe(160,Y-4,740,8,'rgba(169,159,255,0.55)',0.05,0.45,4)
    +f'<rect x={{150}} y={{{Y-14}}} width={{28}} height={{28}} radius={{14}} fill="{BEIGE}" />'+lab('Dernière opération',290,Y+110,0.1,38)+lab('10 ans',900,Y+110,1.1,44,BEIGE,900)
    +f'<frame x={{{900-62}}} y={{{Y-62}}} width={{124}} height={{124}} layout="none" at={{0.25}} motion={{{{enter:{{from:{{x:-740}},duration:0.9,easing:"house"}}}}}}>'+badge('wallet',62,62,0,58)+'</frame>'
    +rev(560,Y+150,360,250,dpath('M340 10 Q 330 200 40 235',360,250),1.25,0.45,'y',-1)
    +badge('landmark',540,Y+330,1.65,72)+lab('Caisse des dépôts',540,Y+450,1.8,44,WHITE,900)
    +mark()+cap(f'10 ans sans opération{NB}: ton compte part à la Caisse des dépôts'),'ill','P2')
# P3 / P4 : jauge 17 % puis 35 %
BX,BY,BW,BH=90,700,900,96
def gauge_base(): return (lab('Argent des comptes oubliés',540,600,0.0,44,OFF)
    +f'<rect x={{{BX}}} y={{{BY}}} width={{{BW}}} height={{{BH}}} radius={{{BH//2}}} fill="rgba(241,241,243,0.14)" />')
t0=6.32
add(t0,9.45,bgv()+gauge_base()+wipe(BX,BY,int(BW*0.17),BH,VIOLET,1.4,0.5,BH//2)
    +big(f'17{NB}%',920,1.9,200,WHITE)+lab('proposé par le gouvernement',540,1080,2.0,42)
    +mark()+cap(f'Le gouvernement propose d’y prélever 17{NB}%'),'ill','P3')
t0=9.45
add(t0,11.25,bgv()+gauge_base()+f'<rect x={{{BX}}} y={{{BY}}} width={{{int(BW*0.17)}}} height={{{BH}}} radius={{{BH//2}}} fill="{VIOLET}" />'
    +wipe(BX+int(BW*0.17)-BH//2,BY,int(BW*0.18)+BH//2,BH,BEIGE,0.85,0.35,BH//2)
    +f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" animate={{[{{property:"opacity",from:0.55,to:0,at:1.0,duration:0.12}}]}}>'+big(f'17{NB}%',920,0,200,WHITE,1.0)+'</frame>'
    +big(f'35{NB}%',920,1.14,230,BEIGE)+lab('voté par le Sénat',540,1080,1.25,42)+flash(1.14,0.6)
    +mark()+cap(f'Le Sénat a voté 35{NB}% sur ces comptes oubliés'),'ill','P4')
t0=11.25; add(t0,12.5,photo('BOURB',1.25,1.1,0.45)+mark()+cap('Rien n’est encore définitif'),'real','P5a')
t0=12.5; add(t0,14.44,bgv()+lab('Assemblée nationale',540,420,0.0,44,OFF)+hemicycle(0.05,0.9)+f'<frame x={{0}} y={{1060}} width={{{W}}} height={{100}} layout="none">'+chip('BUDGET 2027 EN DISCUSSION',540,0,12.6-t0,40,BEIGE,INK)+'</frame>'+flash(12.6-t0,0.3)+mark()+cap('Rien n’est encore définitif'),'ill','P5b')
# P6 : billets (Pexels)
t0=14.44; add(t0,17.04,photo('EUR',2.6,1.14,0.45)+flash(14.94-t0,0.4)+mark()+cap(f'8 à 8,5{NB}milliards d’euros dorment là-bas'),'real','P6')
# P7 : 100 personnes, 12 récupèrent leur argent
t0=17.04; g=''
for i in range(100):
    r,c=divmod(i,10); x=150+c*80; y=392+r*82
    g+=ico('user-round',x,y,62,'rgba(241,241,243,0.22)')
    if i<12: g+=(f'<frame x={{{x}}} y={{{y}}} width={{62}} height={{62}} layout="none" animate={{[{{property:"opacity",from:0,to:1,at:{0.35+i*0.05:.3f},duration:0.12}}]}}>'+ico('user-round',0,0,62,BEIGE,2.6)+'</frame>')
add(t0,20.21,bgv()+g+mark()+cap(f'Seulement 12{NB}% ont été rendus depuis 2016'),'ill','P7')
# P8 : flux de remboursement
t0=20.21; FY=760
add(t0,23.99,bgv()+badge('landmark',230,FY,0.1,90)+lab('Caisse des dépôts',230+0,FY+150,0.25,38)
    +rev(340,FY-40,400,80,dpath('M0 40 L380 40 M352 14 L382 40 L352 66',400,80,BEIGE,8,False),0.6,0.5,'x',-1)
    +badge('wallet',850,FY,1.1,90,BEIGE,INK)+lab('Toi',850,FY+150,1.2,44,WHITE,900)
    +f'<frame x={{0}} y={{{FY-215}}} width={{{W}}} height={{100}} layout="none">'+chip('+ intérêts',540,0,22.79-t0,44,GREEN,INK)+'</frame>'
    +flash(22.79-t0,0.35)+mark()+cap('Si tu réclames, la somme t’est rendue avec les intérêts'),'ill','P8')
t0=23.99; add(t0,27.28,card_media('CIC',3.29)+mark()+cap('Vérifie gratuitement sur Ciclade, le site officiel'),'real','P9')
t0=27.28; add(t0,30.46,photo('ARN',3.18,1.12,0.45)+mark()+cap('La Caisse des dépôts ne contacte jamais les particuliers')+flash(27.9-t0,0.55),'real','P10')
# P11 : carte retour, on fait le tri avant de partir
t0=30.46
add(t0,END,mapf(END-t0,badge('list-checks',PX,PY,0.05,60,BEIGE,INK)+pulse(PX,PY,0.1)
    +rev(270,680,240,500,dpath(ARC_UP,240,500),0.5,0.6,'y',-1)
    +badge('plane',VX,VY,1.1,52,BEIGE,INK),1.05)
    +mark()+cap('Avant de partir, fais le tri dans tes comptes'),'ill','P11')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_des',{'SEN':'senat_n.jpg','SEN2':'senat_n.jpg','CDC':'cdc_n.jpg','CDC2':'cdc2_n.jpg','AN':'an_n.jpg','BOURB':'px_bourbon_n.jpg','EUR':'px_euros_n.jpg','ARN':'px_arnaque_n.jpg','ART':'cap_art23.jpg','CIC':'cap_ciclade.jpg',
                  'A1':'a1.mp4','A2':'a2.mp4','EIF':'eiffel_n.jpg','EU':'europe.png','LOGO':'wordmark_white.png'})
