# Short « Créer avant de partir » : version ultra dynamique.
# Usage (sandbox) : python3 gen_ca.py ~/ca   (lib.py des shorts cerveau dans le même dossier)
exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read())
HL=json.load(open(D+'/media/bands_ca.json'))
SUF=[[16, 424, 928, 456]]
LAV=BEIGE
END=36.8

def add(t0,t1,body,kind,n,fadein=True):
    # chaque plan entre en fondu rapide avec un léger dézoom (jamais de bord dur)
    wrap=(f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" origin="center" '
          f'motion={{{{enter:{{from:{{opacity:0,scale:1.06}},duration:0.18,easing:"house"}}}}}}>{body}</frame>')
    P.append((t0,t1,wrap if fadein else body,kind,n))

def photo(img,dur,z=1.12,dark=0.55):
    return (f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" origin="center" '
            f'motion={{{{timeline:{{from:{{scale:1}},to:{{scale:{z}}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
            f'<media file={{{img}}} x={{0}} y={{0}} width={{{W}}} height={{{H}}} fit="cover" /></frame>'
            f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill={{{{kind:"linear",angle:180,stops:[{{offset:0,color:"rgba(13,8,46,{dark+0.2})"}},{{offset:0.4,color:"rgba(13,8,46,{dark-0.25})"}},{{offset:0.75,color:"rgba(13,8,46,{dark-0.1})"}},{{offset:1,color:"rgba(13,8,46,0.9)"}}]}}}} />')

def clip(vid,dur):
    """Plan vidéo 16:9 : fond flou de la même vidéo + grande carte arrondie nette, zoom lent."""
    return (f'<media file={{{vid}}} x={{0}} y={{0}} width={{{W}}} height={{{H}}} fit="cover" effects={{[{{kind:"layer-blur",params:{{value:70}}}},{{kind:"brightness",params:{{value:0.45}}}}]}} />'
            f'<rect x={{0}} y={{0}} width={{{W}}} height={{{H}}} fill="rgba(13,8,46,0.55)" />'
            f'<frame x={{40}} y={{600}} width={{1000}} height={{700}} layout="none" clip={{true}} radius={{28}}>'
            f'<frame x={{0}} y={{0}} width={{1000}} height={{700}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1.02}},to:{{scale:1.12}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
            f'<media file={{{vid}}} x={{0}} y={{0}} width={{1000}} height={{700}} fit="cover" /></frame></frame>'
            f'<rect x={{40}} y={{600}} width={{1000}} height={{700}} radius={{28}} fill="rgba(0,0,0,0)" strokeColor="rgba(169,159,255,0.45)" strokeWidth={{3}} />')

def hook_text(l1,l2,at,y=780,fs=118):
    out=''
    for i,(s,c) in enumerate([(l1,WHITE),(l2,LAV)]):
        f=fit(s,fs,900,960)
        out+=(f'<frame x={{40}} y={{{y+i*int(fs*1.1)}}} width={{1000}} height={{{fs+24}}} layout="none" origin="center" at={{{at+(i*0.08 if at>0.01 else 0):.3f}}} '
              f'motion={{{{enter:{{from:{{scale:{1.12 if at<0.01 else 1.35}}},duration:{0.14 if at<0.01 else 0.22},easing:"ease-out"}}}}}}>'
              + txt(s,0,0,f,900,c,0,'center',1000) + '</frame>')
    return out

def arrow(x,y0,y1,at,color='rgba(169,159,255,0.7)'):
    h=y1-y0
    return (f'<frame x={{{x-5}}} y={{{y0}}} width={{10}} height={{{h}}} layout="none" clip={{true}} radius={{5}}>'
            f'<frame x={{0}} y={{0}} width={{10}} height={{{h}}} layout="none" at={{{at:.3f}}} motion={{{{enter:{{from:{{y:{-h}}},duration:0.3,easing:"house"}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{10}} height={{{h}}} radius={{5}} fill="{color}" /></frame></frame>')

def blink(s,cx,cy,fs,a,b,color=WHITE):
    """texte visible de a à b (compteur)"""
    w=int(tw(s,fs,900)+20)
    return (f'<frame x={{{cx-w/2:.0f}}} y={{{cy-fs/2:.0f}}} width={{{w}}} height={{{fs+20}}} layout="none" '
            f'animate={{[{{property:"opacity",from:0,to:1,at:{a:.3f},duration:0.01}}]}}>'
            f'<frame x={{0}} y={{0}} width={{{w}}} height={{{fs+20}}} layout="none" animate={{[{{property:"opacity",from:1,to:0,at:{b:.3f},duration:0.01}}]}}>'
            + txt(s,10,0,fs,900,color) + '</frame></frame>')

# ---------------- plans (temps absolus de la voix) ----------------
def P1(t0,t1):  # HOOK : lisible dès la 1re image
    return (photo('EIF',t1-t0,1.2,0.62)+tag('real')
            +chip('ENTREPRENEUR FRANÇAIS',540,600,0.0,40,'rgba(15,10,19,0.92)')
            +hook_text('CRÉER TA SOCIÉTÉ','AVANT DE PARTIR ?',0.0)
            +credit('Photo : Benh LIEU SONG, domaine public, Wikimedia Commons'))
add(0.0,1.62,P1(0,1.62),'real','H1',False)
add(1.62,3.78,clip('V2',2.16)+tag('ill')+banners("C'EST POSSIBLE",'AVANT MÊME DE PARTIR',1.66-1.62,2.64-1.62)
    +chip('+ POSSIBLE',540,1200,2.06-1.62,40,GREEN,INK)+credit('Image générée par IA'),'ill','H2')
def P3(t0,t1):
    return (photo('BER',t1-t0,1.1,0.55)+tag('real')
            +banners('TANT QUE TU VIS','EN FRANCE',3.82-t0,4.38-t0)
            +stamp('LA FRANCE ENCAISSE',540,1000,5.62-t0,RED,-7,64)
            +credit('Photo : Dinkum, CC0, Wikimedia Commons (ministère de l’Économie, Bercy)'))
add(3.78,6.4,P3(3.78,6.4),'real','P3')
def P4(t0,t1):
    return (bg()+tag('ill')+banners('LE FISC REGARDE','3 CHOSES',6.5-t0,7.04-t0)
            +rows([('1','OÙ TU VIS',7.82-t0),('2','OÙ TU TRAVAILLES',8.58-t0),('3','OÙ SONT TES INTÉRÊTS ÉCONOMIQUES',9.46-t0)],y0=720,gap=180,h=150,fs=44)
            +legend('CGI · ARTICLE 4 B',9.9-t0))
add(6.4,10.72,P4(6.4,10.72),'ill','P4')
add(10.72,13.12,real_band('SUF',SUF,2.4,11.0-10.72)+tag('real')
    +banners('UNE SEULE SUFFIT','POUR RESTER RÉSIDENT FRANÇAIS',10.98-10.72,12.14-10.72)
    +legend('BOFIP · BOI-IR-CHAMP-10 · § 310',11.4-10.72)+credit('Image : BOFiP-Impôts, bofip.impots.gouv.fr'),'real','P5')
add(13.12,14.75,clip('V3',1.63)+tag('ill')+banners('TU TRAVAILLES','DEPUIS LA FRANCE ?',13.5-13.12,13.82-13.12)+credit('Image générée par IA'),'ill','P6')
def P7(t0,t1):
    a=lambda x: x-t0
    coin=(f'<frame x={{{540-34}}} y={{{760}}} width={{68}} height={{68}} layout="none" at={{{a(15.4):.3f}}} '
          f'motion={{{{enter:{{from:{{y:-110,opacity:0}},duration:0.35,easing:"house"}}}}}}>'
          f'<rect x={{0}} y={{0}} width={{68}} height={{68}} radius={{34}} fill="{LAV}" />'+txt('€',0,capy(34,40),40,900,INK,0,'center',68)+'</frame>')
    return (bg()+tag('ill')+banners('CE QUE TA SOCIÉTÉ ENCAISSE','PEUT ÊTRE IMPOSÉ À TON NOM',a(14.82),a(16.48))
            +chip('TES CLIENTS',540,620,a(14.82),44,'rgba(15,10,19,0.92)')
            +arrow(540,716,840,a(15.0))
            +chip('TA SOCIÉTÉ · ÉTRANGER',540,850,a(15.1),44,'rgba(15,10,19,0.92)')+coin
            +strike(250,894,580,a(17.1))
            +arrow(540,946,1060,a(17.2),LAV)
            +chip('TOI · EN FRANCE',540,1070,a(17.35),48)
            +stamp('IMPOSABLE À TON NOM',540,1250,a(18.1),RED,-5,50))
add(14.75,19.12,P7(14.75,19.12),'ill','P7')
add(19.12,22.35,real_band('B155',HL['D_155'],3.23,19.9-19.12)+tag('real')
    +banners('ARTICLE 155 A DU CGI','IMPOSÉ À TON NOM',19.5-19.12,21.0-19.12)
    +legend('BOFIP · BOI-IR-DOMIC-30 · § 70',20.2-19.12)+credit('Image : BOFiP-Impôts, bofip.impots.gouv.fr'),'real','P8')
add(22.35,23.68,photo('PAS',1.33,1.12,0.5)+tag('real')+banners('ET TON COMPTE','À L’ÉTRANGER ?',22.5-22.35,23.22-22.35)
    +credit('Photo : DFMNE404, CC BY-SA 4.0, Wikimedia Commons'),'real','P9')
add(23.68,25.6,real_band('B1736',HL['D_1736'],1.92,24.4-23.68)+tag('real')
    +banners('SE DÉCLARE CHAQUE ANNÉE','AVEC TA DÉCLARATION DE REVENUS',23.72-23.68,24.42-23.68)
    +legend('BOFIP · BOI-CF-INF-20-10-50 · § 10',24.2-23.68)+credit('Image : BOFiP-Impôts, bofip.impots.gouv.fr'),'real','P10')
def P11(t0,t1):
    a=lambda x: x-t0
    seq=['0 €','300 €','650 €','900 €','1 200 €']; c=''
    s0=a(26.4)
    for i,s in enumerate(seq): c+=blink(s,540,900,170,s0+i*0.06,s0+(i+1)*0.06)
    final=(f'<frame x={{90}} y={{{900-85}}} width={{900}} height={{190}} layout="none" origin="center" at={{{s0+0.3:.3f}}} '
           f'motion={{{{enter:{{from:{{scale:1.3}},duration:0.2,easing:"ease-out"}}}}}}>'+txt('1 500 €',0,0,170,900,WHITE,0,'center',900)+'</frame>')
    return (bg()+tag('ill')+banners('SINON','PAR COMPTE ET PAR ANNÉE',a(25.64),a(27.36))+c+final
            +chip("D'AMENDE",540,1110,a(27.06),48)
            +stamp('NON DÉCLARÉ',540,700,a(25.9),RED,-6,54)
            +legend('BOFIP · BOI-CF-INF-20-10-50 · § 10 ET § 20',a(26.6)))
add(25.6,28.06,P11(25.6,28.06),'ill','P11')
add(28.06,30.02,photo('GAR',1.96,1.14,0.55)+tag('real')
    +chip('+ OUI',540,620,28.4-28.06,44,GREEN,INK)
    +hook_text('CRÉE TA STRUCTURE','MAINTENANT',28.98-28.06,y=800,fs=104)
    +credit('Photo : Dev Jadiya, CC BY-SA 4.0, Wikimedia Commons'),'real','P12')
add(30.02,31.78,bg()+tag('ill')+banners('PRÉPARE','',30.12-30.02,0)
    +rows([('1','TA BANQUE',30.46-30.02),('2','TES CLIENTS',30.92-30.02),('3','TON PAYS',31.42-30.02)],y0=700,gap=190,h=150,fs=52),'ill','P13')
add(31.78,33.15,clip('V1',1.37)+tag('ill')+banners('MAIS ELLE ENCAISSE','POUR TOI',31.86-31.78,32.38-31.78)+credit('Image générée par IA'),'ill','P14')
add(33.15,34.95,clip('V4',1.8)+tag('ill')+banners('LE JOUR OÙ TU PARS','VRAIMENT',33.2-33.15,33.74-33.15)+credit('Image générée par IA'),'ill','P15')
add(34.95,END,clip('V5',END-34.95)+tag('ill')+banners('LE BON TIMING','POUR TON PROJET ?',35.54-34.95,36.08-34.95)+credit('Image générée par IA'),'ill','P16')
P.append((END,END+3.4,endcard(),'end','END'))

# ---------------- sous-titres mot à mot (mot actif en lavande) ----------------
CH=[(["Entrepreneur","français"],[0.0,0.58]),(["tu","peux","créer"],[1.28,1.36,1.46]),(["ta","société","à","l'étranger"],[1.66,1.8,2.06,2.26]),
 (["avant","même","de","partir."],[2.64,2.92,3.16,3.28]),(["Mais","tant","que","tu","vis"],[3.82,3.9,4.04,4.18,4.28]),(["en","France,"],[4.38,4.52]),
 (["c'est","la","France"],[5.18,5.24,5.36]),(["qui","encaisse."],[5.56,5.72]),(["Le","fisc","regarde"],[6.44,6.56,6.84]),(["trois","choses"],[7.04,7.32]),
 (["où","tu","vis,"],[7.82,7.98,8.06]),(["où","tu","travailles,"],[8.58,8.66,8.74]),(["où","sont","tes","intérêts"],[9.46,9.5,9.62,9.76]),(["économiques."],[10.08]),
 (["Et","il","suffit"],[10.78,10.88,10.98]),(["d'une","seule"],[11.28,11.48]),(["pour","rester"],[11.76,12.14]),(["résident","français."],[12.32,12.64]),
 (["Tant","que","tu","travailles"],[13.2,13.28,13.42,13.5]),(["depuis","la","France,"],[13.82,14.02,14.2]),(["ce","que","ta","société"],[14.82,14.88,14.98,15.1]),
 (["encaisse"],[15.4]),(["pour","ton","travail"],[15.88,16.06,16.18]),(["peut","être","imposé"],[16.48,16.94,17.1]),(["directement"],[17.58]),
 (["à","ton","nom."],[18.06,18.28,18.36]),(["C'est","l'article","155 A"],[19.2,19.4,19.76]),(["du","Code","général","des","impôts."],[21.2,21.3,21.42,21.76,21.98]),
 (["Et","ton","compte","bancaire"],[22.44,22.5,22.6,22.8]),(["à","l'étranger"],[23.22,23.34]),(["se","déclare","chaque","année."],[23.72,24.14,24.42,24.62]),
 (["Sinon,"],[25.64]),(["c'est","1 500 €"],[26.3,26.4]),(["d'amende,","par","compte."],[27.06,27.36,27.5]),(["Alors","oui,"],[28.16,28.4]),
 (["crée","ta","structure"],[28.98,29.1,29.2]),(["maintenant."],[29.42]),(["Prépare","ta","banque,"],[30.12,30.32,30.46]),(["tes","clients,"],[30.88,30.92]),
 (["ton","pays."],[31.32,31.42]),(["Mais","elle","encaisse"],[31.86,31.92,32.06]),(["pour","toi"],[32.38,32.56]),(["le","jour","où","tu","pars"],[32.76,33.2,33.36,33.5,33.6]),
 (["vraiment."],[33.74]),(["Tu","veux","le","bon","timing"],[35.24,35.32,35.42,35.54,35.64]),(["pour","ton","projet ?"],[35.84,36.08,36.2])]
CFS=54; CY=1350
for k,(ws,ts) in enumerate(CH):
    if ts[0]<1.62: continue   # le hook porte déjà le texte
    t0=ts[0]-0.04; nxt=CH[k+1][1][0]-0.04 if k+1<len(CH) else END
    t1=min(nxt, ts[-1]+0.9, END)
    sp=tw(' ',CFS,900); wl=[tw(w,CFS,900) for w in ws]; tot=sum(wl)+sp*(len(ws)-1)
    pw=int(tot+60); ph=CFS+36; x0=540-pw/2
    b=(f'<frame x={{{x0:.0f}}} y={{{CY}}} width={{{pw}}} height={{{ph}}} layout="none" origin="center" '
       f'motion={{{{enter:{{from:{{scale:0.86,y:10}},duration:0.14,easing:"house"}}}}}}>'
       f'<rect x={{0}} y={{0}} width={{{pw}}} height={{{ph}}} radius={{{ph//2}}} fill="rgba(15,10,19,0.86)" />')
    x=30
    for w,ww,tt in zip(ws,wl,ts):
        a=max(0.0,tt-t0)
        b+=txt(w,x,capy(ph/2,CFS),CFS,900,WHITE)
        b+=(f'<frame x={{{x-2:.1f}}} y={{0}} width={{{ww+16:.0f}}} height={{{ph}}} layout="none" '
            f'animate={{[{{property:"opacity",from:0,to:1,at:{a:.3f},duration:0.04}}]}}>'+txt(w,2,capy(ph/2,CFS),CFS,900,LAV)+'</frame>')
        x+=ww+sp
    b+='</frame>'
    P.append((t0,t1,b,'cap',f'C{k}'))

write('edit_ca',{'EIF':'eiffel.jpg','BER':'bercy.jpg','PAS':'passport.jpg','GAR':'garnier.jpg','SUF':'bB_suf.jpg','B155':'bD_155.jpg','B1736':'bD_1736.jpg',
                 'V1':'v1.mp4','V2':'v2.mp4','V3':'v3.mp4','V4':'v4.mp4','V5':'v5.mp4','LOGO':'wordmark_white.png'})
