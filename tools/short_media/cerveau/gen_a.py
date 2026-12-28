exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read())
HL=json.load(open(D+'/media/bands.json'))
def T(x): return x+0.1
L=[0.15,4.75,13.09,17.46,22.04,27.43,31.07,35.64,41.2,50.18]; END=54.3
def add(i,body,kind,t1=None):
    t0=L[i]; t1=t1 or (L[i+1] if i+1<len(L) else END)
    P.append((t0,t1,body(t0,t1),kind,f'A{i+1}'))
# 1 accroche
add(0,lambda t0,t1: gen_video('VPH',t1-t0)+tag('ill')+banners('TON COMPTE BLOQUÉ','DU JOUR AU LENDEMAIN',T(0.3)-t0,T(1.88)-t0)
    +stamp('COMPTE BLOQUÉ',540,1290,T(0.94)-t0,RED,-7,52)+legend('ET TA BANQUE EN A LE DROIT',T(3.52)-t0),'ill')
# 2 la règle
add(1,lambda t0,t1: bg()+tag('ill')+chapter('LUTTE ANTI-BLANCHIMENT')+banners('LA RÈGLE ANTI-BLANCHIMENT','DROIT EUROPÉEN ET FRANÇAIS',T(5.08)-t0,T(8.1)-t0)
    +bigfig('DIRECTIVE (UE)','2015/849',T(6.86)-t0,y=760,fs=150)
    +chip('CODE MONÉTAIRE ET FINANCIER',540,1100,T(11.52)-t0,40,'rgba(15,10,19,0.92)')
    +legend('REPRISE DANS LE DROIT FRANÇAIS',T(11.02)-t0),'ill')
# 3 vigilance constante : historique régulier
def p3(t0,t1):
    bars=''
    vals=[0.42,0.38,0.45,0.40,0.44,0.39,0.43,0.41]
    for i,v in enumerate(vals):
        h=int(420*v); x=110+i*110; a=T(15.26)-t0+i*0.06
        bars+=(f'<rect x={{{x}}} y={{{1260-h}}} width={{70}} height={{{h}}} radius={{14}} fill="rgba(169,159,255,0.55)" '
               f'animate={{[{{property:"opacity",from:0,to:1,at:{a:.3f},duration:0.25}}]}} />')
    prof=(f'<frame x={{64}} y={{660}} width={{952}} height={{110}} layout="none" at={{{T(16.68)-t0:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:-12}},duration:0.3}}}}}}>'
          f'<rect x={{0}} y={{52}} width={{952}} height={{6}} radius={{3}} fill="{BEIGE}" />'
          + txt('CE QUE LA BANQUE SAIT DE TOI',0,0,30,800,BEIGE,3) + '</frame>')
    return (bg()+bars+prof+f'<rect x={{80}} y={{1272}} width={{920}} height={{4}} radius={{2}} fill="rgba(241,241,243,0.25)" />'
            +tag('ill')+banners('VIGILANCE CONSTANTE','TES OPÉRATIONS COLLENT À TON PROFIL ?',T(13.58)-t0,T(15.26)-t0)
            +legend('ART. 13 DIRECTIVE · ART. L561-6 CMF',T(14.48)-t0))
add(2,p3,'ill')
# 4 virement inhabituel
def p4(t0,t1):
    bars=''
    vals=[0.30,0.27,0.32,0.29,0.31,0.28]
    for i,v in enumerate(vals):
        h=int(420*v); x=110+i*110
        bars+=f'<rect x={{{x}}} y={{{1260-h}}} width={{70}} height={{{h}}} radius={{14}} fill="rgba(169,159,255,0.45)" />'
    a=T(18.5)-t0
    big=(f'<frame x={{{110+6*110}}} y={{{1260-560}}} width={{70}} height={{560}} layout="none" clip={{true}} radius={{14}}>'
         f'<frame x={{0}} y={{0}} width={{70}} height={{560}} layout="none" at={{{a:.3f}}} motion={{{{enter:{{from:{{y:560}},duration:0.5,easing:"house"}}}}}}>'
         f'<rect x={{0}} y={{0}} width={{70}} height={{560}} radius={{14}} fill="{VIOLET}" /></frame></frame>')
    return (bg()+bars+big+f'<rect x={{80}} y={{1272}} width={{920}} height={{4}} radius={{2}} fill="rgba(241,241,243,0.25)" />'
            +chip("D'OÙ VIENT L'ARGENT ?",540,1330,T(21.14)-t0,44)
            +tag('ill')+banners('UN VIREMENT INHABITUEL','LA BANQUE DOIT DEMANDER',T(17.72)-t0,T(20.46)-t0))
add(3,p4,'ill')
# 5 EUR-Lex art. 14 §4
add(4,lambda t0,t1: real_band('EUR',HL['A_eur'],t1-t0,T(25.86)-t0)+tag('real')
    +banners('SANS LES INFORMATIONS','AUCUNE OPÉRATION, FIN DE LA RELATION',T(23.08)-t0,T(24.64)-t0)
    +legend('DIRECTIVE (UE) 2015/849 · ART. 14 §4',T(23.96)-t0)+credit("Image : EUR-Lex, Journal officiel de l'UE"),'real')
# 6 Tracfin
def p6(t0,t1):
    inner=(txt('DÉCLARATION DE SOUPÇON',48,48,30,800,BEIGE,3)
           +f'<rect x={{48}} y={{110}} width={{704}} height={{2}} fill="rgba(241,241,243,0.15)" />'
           +''.join(f'<rect x={{48}} y={{{150+i*52}}} width={{{[600,520,640,420][i]}}} height={{18}} radius={{9}} fill="rgba(241,241,243,0.14)" />' for i in range(4))
           +txt('DESTINATAIRE : TRACFIN',48,370,34,900,WHITE))
    return (bg()+card(140,660,800,460,inner)+stamp('CONFIDENTIEL',540,1270,T(29.32)-t0,RED,-6,50)+tag('ill')
            +banners('SIGNALEMENT À TRACFIN',"INTERDIT DE TE LE DIRE",T(27.92)-t0,T(29.54)-t0)
            +legend('ART. 39 DIRECTIVE · ART. L561-18 CMF',T(28.68)-t0))
add(5,p6,'ill')
# 7 en appel
add(6,lambda t0,t1: gen_video('VEN',t1-t0)+tag('ill')+banners("EN APPEL, ON L'ENTEND SANS ARRÊT",'UN GROS VIREMENT, TOUT EST GELÉ',T(31.32)-t0,T(33.32)-t0)
    +stamp('GELÉ',540,1290,T(34.88)-t0,RED,-7,64),'ill')
# 8 réflexe 1
def p8(t0,t1):
    inner=(txt('FACTURE',48,48,40,900,WHITE)
           +f'<rect x={{48}} y={{120}} width={{704}} height={{2}} fill="rgba(241,241,243,0.15)" />'
           +''.join(f'<rect x={{48}} y={{{160+i*56}}} width={{{[520,440,560][i]}}} height={{18}} radius={{9}} fill="rgba(241,241,243,0.14)" />' for i in range(3))
           +f'<rect x={{48}} y={{340}} width={{704}} height={{70}} radius={{14}} fill="rgba(169,159,255,0.16)" />'
           +txt('ENCAISSEMENT JUSTIFIÉ',72,capy(375,30),30,900,BEIGE,2))
    return (bg()+card(140,660,800,450,inner,T(39.4)-t0-0.2)+chip('1',540,1180,T(37.64)-t0,50)+tag('ill')+chapter('DEUX RÉFLEXES')
            +banners('RÉFLEXE 1 : UNE ACTIVITÉ CLAIRE','UNE FACTURE PAR ENCAISSEMENT',T(37.84)-t0,T(39.4)-t0))
add(7,p8,'ill')
# 9 réflexe 2 + 3916
def p9(t0,t1):
    acc=''
    for i,(s,x) in enumerate((('COMPTE 1',110),('COMPTE 2',570))):
        a=T(41.62)-t0+i*0.15
        acc+=(f'<frame x={{{x}}} y={{660}} width={{400}} height={{240}} layout="none" at={{{a:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:30}},duration:0.35,easing:"house"}}}}}}>'
              f'<rect x={{0}} y={{0}} width={{400}} height={{240}} radius={{28}} fill={{{{kind:"linear",angle:135,stops:[{{offset:0,color:"#1d1650"}},{{offset:1,color:"{INK}"}}]}}}} strokeColor="rgba(169,159,255,0.35)" strokeWidth={{2}} />'
              f'<rect x={{36}} y={{40}} width={{80}} height={{60}} radius={{12}} fill="{BEIGE}" />'+txt(s,36,150,40,900,WHITE)+'</frame>')
    return (bg()+acc+bigfig('AMENDE PAR COMPTE NON DÉCLARÉ','1 500 €',T(48.02)-t0,y=1030,fs=150)+tag('ill')
            +banners('RÉFLEXE 2 : AU MOINS DEUX COMPTES',"À L'ÉTRANGER ? DÉCLARE-LE",T(41.62)-t0,T(44.98)-t0)
            +legend('FORMULAIRE 3916 · ART. 1736 IV-2 CGI',T(45.92)-t0))
add(8,p9,'ill')
# 10 question finale
add(9,lambda t0,t1: bg()+big_center(['TU AURAIS','LA RÉPONSE ?'],T(52.96)-t0,y=860,fs=120)+tag('ill')
    +banners('SI TA BANQUE TE DEMANDAIT',"D'OÙ VIENT TON DERNIER VIREMENT",T(50.52)-t0,T(51.74)-t0),'ill')
P.append((END,END+3.0,endcard(),'end','A11'))
write('edit_a',{'VPH':'vid_phone.mp4','VEN':'vid_entre.mp4','EUR':'bA_eur.jpg','LOGO':'wordmark_white.png'})
