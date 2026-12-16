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
def W_(s,*ts):
    ws=s.split(' '); assert len(ws)==len(ts),(s,len(ws),len(ts)); return list(zip(ws,ts))
# ---------------- plans ----------------
add(0,3.51,photo('SEN',3.51,1.16,0.55)+tag('real')+mark()
    +block(W_('EXPAT, TON VIEUX COMPTE EN FRANCE ?',0,0,0,0,0,0),0,top=420,fs=70,reveal=False)
    +big('35 %',900,0,300,LAV,1.0)
    +block(W_('LE SÉNAT VEUT EN PRENDRE',1.66,1.84,2.02,2.16,2.38),0,bottom=1450,fs=62,at=1.6)
    +credit('Photo : auteur inconnu, domaine public, Wikimedia Commons (Palais du Luxembourg, Sénat)'),'real','H1',False)
t0=3.51; add(t0,6.32,photo('CDC',2.81,1.1,0.5)+tag('real')+mark()
    +chip('LOI ECKERT, 2014',540,560,0.35,40,'rgba(15,10,19,0.92)')
    +block(W_('UN COMPTE SANS AUCUNE OPÉRATION PENDANT 10 ANS PART À LA CAISSE DES DÉPÔTS',3.64,3.70,3.88,4.14,4.38,4.74,4.96,5.14,5.34,5.52,5.60,5.72,5.84,6.02),t0)
    +credit('Photo : Dinkum, CC0, Wikimedia Commons (Caisse des dépôts, Paris)'),'real','P2')
t0=6.32; add(t0,9.45,card_media('ART',3.13)+tag('real')+mark()
    +legend('RAPPORT DU SÉNAT · PROJET DE LOI DE FINANCES 2027 · ART. 23',0.3)
    +block(W_('POUR 2027, LE GOUVERNEMENT PROPOSE D’Y PRÉLEVER 17 %',6.32,6.46,7.21,7.33,7.71,8.04,8.26,8.58),t0,bottom=1420)
    +credit('Capture : senat.fr, rapport général n° 156'),'real','P3')
t0=9.45; add(t0,11.25,photo('SEN2',1.8,1.08,0.7)+tag('real')+mark()
    +big('17 %',760,0,200,'rgba(241,241,243,0.55)',1.0)+strike(330,760,420,0.75)
    +big('35 %',1000,10.59-t0,280,LAV)
    +block(W_('LE SÉNAT, LUI, A VOTÉ 35 %',9.45,9.66,9.98,10.27,10.39,10.59),t0)
    +legend('AMENDEMENT I-33 · COMMISSION DES FINANCES DU SÉNAT',0.3)
    +credit('Photo : auteur inconnu, domaine public, Wikimedia Commons'),'real','P4')
t0=11.25; add(t0,14.44,photo('AN',3.19,1.12,0.5)+tag('real')+mark()
    +stamp('EN DISCUSSION',540,1000,12.6-t0,LAV,-6,54)
    +block(W_('MAIS RIEN N’EST DÉFINITIF : LE BUDGET 2027 EST ENCORE EN DISCUSSION',11.25,11.44,11.73,11.86,12.43,12.53,12.73,13.35,13.58,13.82,14.0),t0)
    +credit('Photo : PanierAvide, CC BY-SA 4.0, Wikimedia Commons (Assemblée nationale)'),'real','P5')
t0=14.44; add(t0,17.04,card_media('A2',2.6)+tag('ill')+mark()
    +chip('8 À 8,5 MILLIARDS €',540,1010,14.94-t0,52,LAV,INK)
    +block(W_('ENTRE 8 ET 8,5 MILLIARDS D’EUROS DORMENT LÀ-BAS',14.44,14.66,14.94,15.0,15.24,16.14,16.29,16.66),t0,bottom=1460)
    +credit('Image générée par IA'),'ill','P6')
t0=17.04; add(t0,20.21,card_media('A1',3.17)+tag('ill')+mark()
    +bar(12,1010,17.39-t0,'12 % RENDUS SUR 2016-2025')
    +block(W_('SEULEMENT 12 % ONT ÉTÉ RENDUS À LEURS PROPRIÉTAIRES DEPUIS 2016',17.12,17.39,18.04,18.18,18.38,18.64,18.74,18.92,19.44,19.66),t0,bottom=1460)
    +credit('Image générée par IA · Chiffres : rapport du Sénat'),'ill','P7')
t0=20.21; add(t0,23.99,photo('CDC2',3.78,1.1,0.55)+tag('real')+mark()
    +chip('BONNE NOUVELLE',540,560,0.1,46,GREEN,INK)
    +chip('+ REMBOURSABLE',540,700,22.79-t0,46,GREEN,INK)
    +block(W_('SI TU RÉCLAMES TON ARGENT, LA SOMME PRÉLEVÉE T’EST RENDUE AVEC LES INTÉRÊTS',21.0,21.16,21.23,21.52,21.66,22.09,22.19,22.39,22.79,23.01,23.39,23.53,23.77),t0)
    +credit('Photo : GFreihalter, CC BY-SA 4.0, Wikimedia Commons (Caisse des dépôts)'),'real','P8')
t0=23.99; add(t0,27.28,card_media('CIC',3.29)+tag('real')+mark()
    +legend('CICLADE.CAISSEDESDEPOTS.FR',0.4)
    +block(W_('VÉRIFIE GRATUITEMENT SUR CICLADE, LE SITE OFFICIEL DE LA CAISSE DES DÉPÔTS',23.99,24.27,25.03,25.25,25.83,25.89,26.09,26.45,26.59,26.71,26.83,26.99),t0,bottom=1420,fs=62)
    +credit('Capture : ciclade.caissedesdepots.fr'),'real','P9')
t0=27.28; add(t0,30.46,photo('CDC',3.18,1.14,0.6)+tag('real')+mark()
    +stamp('ARNAQUE',540,640,27.9-t0,RED,-7,70)
    +block(W_('ATTENTION AUX ARNAQUES : LA CAISSE DES DÉPÔTS NE CONTACTE JAMAIS LES PARTICULIERS',27.40,27.66,27.86,28.31,28.35,28.53,28.71,29.0,29.2,29.52,29.7,29.91),t0)
    +credit('Photo : Dinkum, CC0, Wikimedia Commons'),'real','P10')
t0=30.46; add(t0,END,photo('EIF',END-t0,1.12,0.55)+tag('real')+mark()
    +block(W_('EXPAT : AVANT DE PARTIR, FAIS LE TRI DANS TES COMPTES FRANÇAIS',30.46,30.90,31.0,31.18,31.68,31.72,31.90,31.98,32.14,32.2,32.46),t0)
    +credit('Photo : Benh LIEU SONG, domaine public, Wikimedia Commons'),'real','P11')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_des',{'SEN':'senat.jpg','SEN2':'senat.jpg','CDC':'cdc.jpg','CDC2':'cdc2.jpg','AN':'an.jpg','ART':'cap_art23.jpg','CIC':'cap_ciclade.jpg',
                  'A1':'a1.mp4','A2':'a2.mp4','EIF':'eiffel.jpg','LOGO':'wordmark_white.png'})
