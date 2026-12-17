exec(open(__file__.rsplit('/',1)[0]+'/lib.py').read())
HL=json.load(open(D+'/media/bands.json'))
def T(x): return x+0.1
L=[0.15,3.89,9.15,22.03,25.29,28.68,33.06,38.91,47.43]; END=50.3
def add(i,body,kind):
    t0=L[i]; t1=L[i+1] if i+1<len(L) else END
    P.append((t0,t1,body(t0,t1),kind,f'B{i+1}'))
add(0,lambda t0,t1: gen_video('VEN',t1-t0)+tag('ill')+banners("TA SOCIÉTÉ EST À L'ÉTRANGER",'MAIS TOI, TU ES IMPOSÉ OÙ ?',T(0.28)-t0,T(2.96)-t0),'ill')
add(1,lambda t0,t1: bg()+tag('ill')+chapter('DOMICILE FISCAL')+banners('EN FRANCE','TROIS CRITÈRES',T(4.04)-t0,T(7.3)-t0)
    +bigfig('CODE GÉNÉRAL DES IMPÔTS','ARTICLE 4 B',T(5.06)-t0,y=820,fs=140)
    +''.join(chip(n,300+i*240,1120,T(7.3)-t0+i*0.12,60) for i,n in enumerate(['1','2','3'])),'ill')
add(2,lambda t0,t1: bg()+tag('ill')+banners('LES TROIS CRITÈRES','ARTICLE 4 B DU CGI',0.0,0.15,False,False)
    +rows([('1','FOYER OU SÉJOUR PRINCIPAL EN FRANCE',T(9.18)-t0),('2','ACTIVITÉ PRO EN FRANCE, NON ACCESSOIRE',T(13.58)-t0),('3','CENTRE DES INTÉRÊTS ÉCONOMIQUES',T(18.56)-t0)],y0=660,gap=170,h=140,fs=40)
    +legend('BOFIP · BOI-IR-CHAMP-10 · § 10',T(9.84)-t0),'ill')
add(3,lambda t0,t1: real_band('SUF',HL['B_suf'],t1-t0,T(23.78)-t0)+tag('real')
    +banners("L'ADMINISTRATION EST CLAIRE",'UN SEUL CRITÈRE SUFFIT',T(22.28)-t0,T(23.78)-t0)
    +legend('BOFIP · BOI-IR-CHAMP-10 · § 310',T(24.26)-t0)+credit('Image : BOFiP-Impôts, bofip.impots.gouv.fr'),'real')
def p5(t0,t1):
    f=fit('183 JOURS',170,900,950); w=int(tw('183 JOURS',f,900))
    fig=(f'<frame x={{{540-w/2:.0f}}} y={{820}} width={{{w+10}}} height={{{f+20}}} layout="none" at={{{T(25.84)-t0:.3f}}} motion={{{{enter:{{from:{{opacity:0,scale:0.9}},duration:0.4,easing:"house"}}}}}}>'
         +txt('183 JOURS',0,0,f,900,WHITE)+'</frame>')
    return (bg()+fig+strike(int(540-w/2)-10,820+int(f*0.48),w+20,T(27.82)-t0)
            +chip("PAS DANS L'ARTICLE 4 B",540,1140,T(28.1)-t0,44,'rgba(15,10,19,0.92)')+tag('ill')
            +banners('LES FAMEUX 183 JOURS ?',"ABSENTS DE L'ARTICLE 4 B",T(25.5)-t0,T(27.82)-t0))
add(4,p5,'ill')
add(5,lambda t0,t1: real_band('ABS',HL['B_abs'],t1-t0,T(31.5)-t0)+tag('real')
    +banners('PLUS DE 6 MOIS EN FRANCE','UN INDICE, PAS UN CRITÈRE ABSOLU',T(29.4)-t0,T(30.86)-t0)
    +legend('BOFIP · BOI-IR-CHAMP-10 · § 150',T(31.82)-t0)+credit('Image : BOFiP-Impôts, bofip.impots.gouv.fr'),'real')
def p7(t0,t1):
    a1=T(34.36)-t0; a2=T(36.6)-t0
    line=(f'<rect x={{536}} y={{850}} width={{8}} height={{230}} radius={{4}} fill="rgba(169,159,255,0.5)" '
          f'animate={{[{{property:"opacity",from:0,to:1,at:{a2-0.2:.3f},duration:0.3}}]}} />')
    return (bg()+chip('TA SOCIÉTÉ · DUBAÏ',540,720,a1,48,'rgba(15,10,19,0.92)')+line+chip('TOI · LYON',540,1090,a2,48)
            +stamp('IMPOSABLE EN FRANCE',540,1330,T(37.6)-t0,RED,-6,46)+tag('ill')
            +banners('TA SOCIÉTÉ ENCAISSE À DUBAÏ','TU TRAVAILLES DEPUIS LYON',a1,T(35.48)-t0))
add(6,p7,'ill')
add(7,lambda t0,t1: bg()+tag('ill')+banners('DEUX PAYS TE RÉCLAMENT ?','LES CONVENTIONS TRANCHENT',T(39.2)-t0,T(40.82)-t0)
    +rows([('1','FOYER PERMANENT',T(42.84)-t0),('2','INTÉRÊTS VITAUX',T(44.1)-t0),('3','SÉJOUR HABITUEL',T(45.1)-t0),('4','NATIONALITÉ',T(46.34)-t0)],y0=640,gap=150,h=120,fs=44)
    +legend("CONVENTIONS FISCALES · ORDRE DE DÉPARTAGE",T(42.22)-t0),'ill')
def p9(t0,t1):
    boxes=''
    for i in range(3):
        x=240+i*230; a=T(48.28)-t0+i*0.1
        boxes+=(f'<frame x={{{x}}} y={{840}} width={{140}} height={{140}} layout="none" origin="center" at={{{a:.3f}}} motion={{{{enter:{{from:{{scale:0.7}},duration:0.3,easing:{{kind:"overshoot",amount:1.5}}}}}}}} animate={{[{{property:"opacity",from:0,to:1,duration:0.15}}]}}>'
                f'<rect x={{0}} y={{0}} width={{140}} height={{140}} radius={{28}} fill="rgba(15,10,19,0.92)" strokeColor="{BEIGE}" strokeWidth={{6}} /></frame>')
    return (bg()+boxes+big_center(['COMBIEN TU','EN COCHES ?'],T(48.92)-t0,y=1060,fs=110)+tag('ill')
            +banners('SUR CES TROIS CASES','',T(48.02)-t0,0))
add(8,p9,'ill')
P.append((END,END+5.0,endcard(),'end','B10'))
write('edit_b',{'VEN':'vid_entre.mp4','SUF':'bB_suf.jpg','ABS':'bB_abs.jpg','LOGO':'wordmark_white.png'})
