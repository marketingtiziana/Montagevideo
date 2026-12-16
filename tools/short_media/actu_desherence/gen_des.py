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
            f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill={{{{kind:"linear",angle:180,stops:[{{offset:0,color:"rgba(13,8,46,{dark+0.25})"}},{{offset:0.35,color:"rgba(13,8,46,{dark-0.3})"}},{{offset:0.6,color:"rgba(13,8,46,{dark-0.15})"}},{{offset:1,color:"rgba(13,8,46,0.92)"}}]}}}} />')
def card_media(m,dur,y=360,h=620,blur=True):
    return ((f'<media file={{{m}}} x={{0}} y={{0}} width={{{W}}} height={{{H}}} fit="cover" effects={{[{{kind:"layer-blur",params:{{value:70}}}},{{kind:"brightness",params:{{value:0.4}}}}]}} />'
             f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill="rgba(13,8,46,0.6)" />')
            +f'<frame x={{40}} y={{{y}}} width={{1000}} height={{{h}}} layout="none" clip={{true}} radius={{26}}>'
            f'<frame x={{0}} y={{0}} width={{1000}} height={{{h}}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1.02}},to:{{scale:1.1}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
            f'<media file={{{m}}} x={{0}} y={{0}} width={{1000}} height={{{h}}} fit="cover" /></frame></frame>'
            f'<rect x={{40}} y={{{y}}} width={{1000}} height={{{h}}} radius={{26}} fill="rgba(0,0,0,0)" strokeColor="rgba(169,159,255,0.5)" strokeWidth={{3}} />')
def mark():
    return f'<media file={{LOGO}} x={{776}} y={{293}} width={{240}} height={{18}} fit="fill" />'
def block(words,t0,bottom=1470,top=None,fs=66,maxw=900,reveal=True,at=0.0):
    """Bloc violet façon news : mots révélés au rythme de la voix. words=[(mot,temps_absolu)]"""
    sp=tw(' ',fs,900); lines=[[]]; cur=0
    for w,t in words:
        ww=tw(w,fs,900)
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
            if reveal and a>0.05:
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
# ---------------- plans V3 : minimaliste, un seul bloc par plan ----------------
def S(s): return [(w,0.0) for w in s.split(' ')]
def cap(s,top=None): return block(S(s),0,bottom=1340,fs=64,maxw=880,reveal=False) if top is None else block(S(s),0,top=top,fs=64,maxw=880,reveal=False)
add(0,1.66,photo('SEN',1.66,1.08,0.5)+mark()+cap('Expat, ton vieux compte oublié en France ?'),'real','H1a',False)
add(1.66,3.51,photo('SEN2',1.85,1.12,0.5)+mark()+cap('Le Sénat veut prélever 35 % de l’argent des comptes oubliés')+flash(2.59-1.66,0.6),'real','H1b',False)
t0=3.51; add(t0,6.32,photo('CDC',2.81,1.1,0.5)+mark()+cap('10 ans sans opération : ton compte part à la Caisse des dépôts'),'real','P2')
t0=6.32; add(t0,9.45,card_media('ART',3.13)+mark()+cap('Le gouvernement propose d’y prélever 17 %'),'real','P3')
t0=9.45; add(t0,11.25,photo('SEN2',1.8,1.08,0.5)+mark()+cap('Le Sénat a voté 35 % sur ces comptes oubliés')+flash(10.59-t0,0.7),'real','P4')
t0=11.25; add(t0,14.44,photo('AN',3.19,1.12,0.5)+mark()+cap('Rien n’est encore définitif')+flash(12.6-t0,0.35),'real','P5')
t0=14.44; add(t0,17.04,card_media('A2',2.6)+mark()+cap('8 à 8,5 milliards d’euros dorment là-bas')+flash(14.94-t0,0.5),'ill','P6')
t0=17.04; add(t0,20.21,card_media('A1',3.17)+mark()+cap('Seulement 12 % ont été rendus depuis 2016')+flash(17.39-t0,0.4),'ill','P7')
t0=20.21; add(t0,23.99,photo('CDC2',3.78,1.1,0.5)+mark()+cap('Si tu réclames, la somme t’est rendue avec les intérêts')+flash(22.79-t0,0.45),'real','P8')
t0=23.99; add(t0,27.28,card_media('CIC',3.29)+mark()+cap('Vérifie gratuitement sur Ciclade, le site officiel'),'real','P9')
t0=27.28; add(t0,30.46,photo('CDC',3.18,1.14,0.55)+mark()+cap('La Caisse des dépôts ne contacte jamais les particuliers')+flash(27.9-t0,0.55),'real','P10')
t0=30.46; add(t0,END,photo('EIF',END-t0,1.12,0.5)+mark()+cap('Expat : fais le tri dans tes comptes avant de partir'),'real','P11')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_des',{'SEN':'senat_g.jpg','SEN2':'senat_g.jpg','CDC':'cdc_g.jpg','CDC2':'cdc2_g.jpg','AN':'an_g.jpg','ART':'cap_art23.jpg','CIC':'cap_ciclade.jpg',
                  'A1':'a1_g.mp4','A2':'a2_g.mp4','EIF':'eiffel_g.jpg','LOGO':'wordmark_white.png'})
