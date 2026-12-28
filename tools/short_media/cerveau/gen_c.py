exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read())
HL=json.load(open(D+'/media/bands.json'))
def T(x): return x+0.1
L=[0.15,5.83,11.0,19.2,24.49,28.61,35.43,42.51,48.29,52.27]; END=55.5
def add(i,body,kind):
    t0=L[i]; t1=L[i+1] if i+1<len(L) else END
    P.append((t0,t1,body(t0,t1),kind,f'C{i+1}'))
add(0,lambda t0,t1: gen_video('VPH',t1-t0)+tag('ill')+banners('« SERVICE EN LIGNE, DONC PAS DE TVA »',"ON L'ENTEND TOUT LE TEMPS EN APPEL",T(0.56)-t0,T(3.36)-t0)
    +stamp('FAUX',540,1290,T(5.26)-t0,RED,-7,72),'ill')
def p2(t0,t1):
    return (bg()+card(140,660,800,300,txt('FORMATION EN LIGNE',48,60,52,900,WHITE)+txt('AUTOMATISÉE · VENDUE À UN PARTICULIER',48,150,28,800,BEIGE,2),T(6.04)-t0)
            +f'<rect x={{536}} y={{990}} width={{8}} height={{90}} radius={{4}} fill="rgba(169,159,255,0.5)" animate={{[{{property:"opacity",from:0,to:1,at:{T(9.42)-t0:.3f},duration:0.3}}]}} />'
            +chip('SERVICE ÉLECTRONIQUE',540,1110,T(9.66)-t0,52)+tag('ill')
            +banners('FORMATION AUTOMATISÉE','= SERVICE ÉLECTRONIQUE',T(6.04)-t0,T(9.66)-t0)
            +legend('RÈGLEMENT (UE) 282/2011 · ANNEXE I, POINT 5',T(10.04)-t0))
add(1,p2,'ill')
def p3(t0,t1):
    data=[('FRANCE','20 %',13.5),('BELGIQUE','21 %',15.0),('ESPAGNE','21 %',17.06),('ALLEMAGNE','19 %',17.78)]
    r=''
    for i,(c,v,t) in enumerate(data):
        y=640+i*150; a=T(t)-t0
        r+=(f'<frame x={{64}} y={{{y}}} width={{952}} height={{120}} layout="none" at={{{a:.3f}}} motion={{{{enter:{{from:{{opacity:0,x:-30}},duration:0.32,easing:"house"}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{952}} height={{120}} radius={{24}} fill="rgba(15,10,19,0.9)" strokeColor="rgba(169,159,255,0.3)" strokeWidth={{2}} />'
            + txt(c,40,capy(60,44),44,900,WHITE) + txt(v,600,capy(60,64),64,900,BEIGE,0,'right',312) + '</frame>')
    return (bg()+r+tag('ill')+banners('TVA DU PAYS DU CLIENT','TAUX NORMAUX',T(12.32)-t0,T(13.5)-t0)
            +legend('DIRECTIVE 2006/112/CE · ART. 58',T(12.7)-t0)+credit("Taux : Your Europe, site officiel de l'UE"))
add(2,p3,'ill')
add(3,lambda t0,t1: bg()+tag('ill')+banners('UN SEUIL PAR AN','EN DESSOUS : TVA DE TON PAYS',T(19.88)-t0,T(22.16)-t0)
    +bigfig('SEUIL ANNUEL','10 000 €',T(20.32)-t0,y=820,fs=170)
    +legend('DIRECTIVE 2006/112/CE · ART. 59 QUATER',T(21.04)-t0),'ill')
add(4,lambda t0,t1: real_band('TVA',HL['C_tva'],t1-t0,T(26.1)-t0)+tag('real')
    +banners('MAIS CE SEUIL EST RÉSERVÉ',"AUX ÉTABLIS DANS UN SEUL PAYS DE L'UE",T(24.96)-t0,T(26.1)-t0)
    +legend('BOFIP · BOI-TVA-CHAMP-20-50-40 · § 220',T(27.32)-t0)+credit('Image : BOFiP-Impôts, bofip.impots.gouv.fr'),'real')
def p6(t0,t1):
    return (bg()+chip('LLC AMÉRICAINE',330,700,T(28.82)-t0,44,'rgba(15,10,19,0.92)')+chip('LTD ANGLAISE',760,700,T(30.42)-t0,44,'rgba(15,10,19,0.92)')
            +stamp('PAS DE SEUIL',540,880,T(32.06)-t0,RED,-6,52)
            +bigfig('TVA DU CLIENT','DÈS LE 1ER EURO',T(34.5)-t0,y=1050,fs=110)+tag('ill')
            +banners('LLC OU LTD : HORS UNION','PAS DROIT AU SEUIL',T(28.82)-t0,T(31.76)-t0))
add(5,p6,'ill')
add(6,lambda t0,t1: bg()+tag('ill')+banners('COURS EN DIRECT, VENDU À UN PARTICULIER','TAXÉ DANS LE PAYS DU CLIENT',T(38.58)-t0,T(41.16)-t0)
    +bigfig('DEPUIS LE','1ER JANVIER 2025',T(36.02)-t0,y=820,fs=110)
    +legend('DIRECTIVE (UE) 2022/542 · ART. 54',T(39.76)-t0),'ill')
add(7,lambda t0,t1: bg()+tag('ill')+banners('TOUT DÉCLARER EN UN SEUL ENDROIT','LE GUICHET UNIQUE',T(42.86)-t0,T(45.12)-t0)
    +bigfig('GUICHET UNIQUE','OSS',T(46.38)-t0,y=820,fs=200)
    +legend('RÉGIME NON UNION · ART. 358 BIS À 369',T(46.82)-t0),'ill')
def p9(t0,t1):
    inner=(txt('EXONÉRATION',48,60,56,900,WHITE)+txt('SOUS CONDITIONS STRICTES',48,150,32,800,BEIGE,2))
    return (bg()+card(140,700,800,280,inner,T(49.68)-t0)+tag('ill')
            +banners('CERTAINES FORMATIONS','PEUVENT ÊTRE EXONÉRÉES',T(48.76)-t0,T(49.68)-t0)
            +legend('BOFIP · BOI-TVA-CHAMP-20-50-40 · § 200',T(50.82)-t0))
add(8,p9,'ill')
add(9,lambda t0,t1: bg()+big_center(['INTÈGRE-T-IL','LA TVA DE','TES CLIENTS ?'],T(53.46)-t0,y=760,fs=110)+tag('ill')
    +banners('TON PRIX DE VENTE','',T(52.42)-t0,0),'ill')
P.append((END,END+3.0,endcard(),'end','C11'))
write('edit_c',{'VPH':'vid_phone.mp4','TVA':'bC_tva.jpg','LOGO':'wordmark_white.png'})
