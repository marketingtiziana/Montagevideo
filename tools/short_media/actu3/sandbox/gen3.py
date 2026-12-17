# Trois shorts actu (banques, CARF, comptes étrangers). Usage : python3 gen3.py /home/user/a3 bq|carf|cpt
import sys
K=sys.argv[2]
exec(open('/home/user/a3/common3.py').read()); exec(open('/home/user/a3/extra3.py').read())
N=lambda s: s.replace(' €',NB+'€').replace(' %',NB+'%')
import re
def C(s): return cap(N(re.sub(r'(\d) (\d{3})',lambda m:m.group(1)+NB+m.group(2),s)))
MED={'EU':'europe.png','LOGO':'wordmark_white.png','WB':'world_base.png','W27':'world_27.png','W28':'world_28.png','W29':'world_29.png'}
def ph(k,f): MED[k]=f'px{f}_n.jpg'; return k
PX,PY=eu(2.35,48.86); VX,VY=eu(-0.38,39.47)
ARC_UP='M119 484 Q 10 250 214 12'
if K=='bq':
    T=[0,3.182,8.984,11.971,14.975,18.836,22.77,27.547,34.14]; END=37.12; HK='Tu vis à l’étranger ? Ta banque française peut fermer ton compte'
    add(0,1.6,mapE(1.6,pulse(PX,PY,0.5)+badge('landmark',PX,PY,0.5,60))+mark()+hook(HK),'ill','H1a',False)
    add(1.6,T[1],photo(ph('BANK',35076215),T[1]-1.6,1.1,0.45)+mark()+hook(HK)+flash(0.4,0.5),'real','H1b',False)
    t0=T[1]; add(t0,5.9,bgv()+badge('users',540,560,0.05,90)+big(f'11{NB}557',840,0.2,200)+lab('CONSULTATION OFFICIELLE',540,1040,0.4,40,BEIGE,900)+mark()+C('11 557 Français de l’étranger interrogés'),'ill','P2a')
    add(5.9,T[2],photo(ph('AIR',30782813),T[2]-5.9,1.1,0.45)+mark()+C('11 557 Français de l’étranger interrogés'),'real','P2b')
    t0=T[2]; add(t0,T[3],bgv()+people(24,0.25)+flash(1.0,0.35)+mark()+C('24 % ont vu leur compte français fermé'),'ill','P3')
    t0=T[3]; add(t0,T[4],photo(ph('MAIL',4551930),T[4]-t0,1.12,0.45)+mark()+C('29 % n’ont même pas été prévenus'),'real','P4')
    t0=T[4]; add(t0,T[5],mapE(T[5]-t0,badge('landmark',PX,PY,0.05,60)+pulse(PX,PY,0.1)+rev(270,680,240,500,dpath(ARC_UP,240,500),0.4,0.6,'y',-1)+badge('plane',VX,VY,0.9,52,BEIGE,INK))
        +f'<frame x={{0}} y={{300}} width={{{W}}} height={{100}} layout="none">'+chip('PAS DE FERMETURE AUTOMATIQUE',540,0,1.3,38,BEIGE,INK)+'</frame>'+mark()+C('Vivre à l’étranger ne suffit pas à fermer un compte'),'ill','P5')
    t0=T[5]; FY=760
    add(t0,T[6],bgv()+badge('file-x',190,FY,0.05,80)+lab('Infos pas à jour',190,FY+130,0.15,34)+arrow(290,FY,0.5,150)
        +badge('landmark',540,FY,0.9,80)+lab('Banque',540,FY+130,1.0,34)+arrow(640,FY,1.3,150)+badge('lock',890,FY,1.7,80)
        +stamp('CLÔTURE',890,FY+150,2.1)+flash(2.1,0.3)+mark()+C('Infos pas à jour : la banque doit clôturer'),'ill','P6')
    t0=T[6]; add(t0,T[7],bgv()+gauge(79,0.4,'Ne connaissent pas le droit au compte')+big(f'79{NB}%',920,0.9,230,BEIGE)+lab('Recours auprès de la Banque de France',540,1090,1.2,40)+flash(0.9,0.4)+mark()+C('79 % ne connaissent pas le droit au compte'),'ill','P7')
    t0=T[7]; CT='Dès le 1er juillet 2027 : tes recours dans chaque courrier de clôture'
    add(t0,30.9,bgv()+badge('calendar',540,540,0.05,80)+big(f'1er{NB}juillet{NB}2027',780,0.2,104)+badge('mail',540,960,0.7,70)+f'<frame x={{0}} y={{1060}} width={{{W}}} height={{100}} layout="none">'+chip('+ VOIES DE RECOURS',540,0,1.0,38,GREEN,INK)+'</frame>'+mark()+C(CT),'ill','P8a')
    add(30.9,T[8],photo(ph('CARDS',7821530),T[8]-30.9,1.1,0.45)+mark()+C(CT),'real','P8b')
    t0=T[8]; add(t0,END,mapE(END-t0,badge('landmark',PX,PY,0.05,60)+rev(270,680,240,500,dpath(ARC_UP,240,500),0.3,0.5,'y',-1)+badge('landmark',VX,VY,0.7,52,BEIGE,INK)
        +lab('Banque 1',PX,PY-110,0.1,34,WHITE,900)+lab('Banque 2',VX,VY+110,0.8,34,WHITE,900))+mark()+C('Mets tes infos à jour et garde une deuxième banque'),'ill','P9')
elif K=='carf':
    T=[0,5.544,8.038,12.358,17.288,21.275,23.732,28.526,36.184]; END=39.09; HK='Dubaï, Suisse, Singapour : tes données crypto échangées entre fiscs dès 2028'
    D_,Z_,S_,NY_,PA_=(2594,655),(1940,345),(3273,989),(784,438),(1853,324)
    f=(2600,620); y0=260
    pins=''.join(pin(*wpt(p,f,y0),a,l) for p,a,l in ((Z_,0.5,'Suisse'),(D_,0.7,'Dubaï'),(S_,0.9,'Singapour')))
    add(0,2.6,world(2.6,['W28'],f,y0,0.5,pins,[0.3])+mark()+hook(HK),'ill','H1a',False)
    add(2.6,T[1],photo(ph('DXB',34025535),T[1]-2.6,1.1,0.45)+mark()+hook(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],bgv()+badge('file-text',540,560,0.05,90)+big(f'15{NB}déc.{NB}2026',800,0.2,120)+lab('LISTE OCDE MISE À JOUR',540,980,0.4,40,BEIGE,900)+mark()+C('15 décembre 2026 : l’OCDE met sa liste à jour'),'ill','P2')
    t0=T[2]; add(t0,T[3],world(T[3]-t0,['W27','W28','W29'],(2000,700),420,0.5,'',[0.3,0.9,1.5])+flash(0.3,0.25)+mark()+C('79 pays et territoires engagés'),'ill','P3')
    t0=T[3]; f=(2122,534); y0=266; sc=1.0
    ma=lambda lo,la: ((lo+130)*14,(72-la)*14)
    pins=pin(*wpt(ma(2.35,48.86),f,y0,sc),0.5,'France')+pin(*wpt(ma(-3.7,40.4),f,y0,sc),0.7,'Espagne')+pin(*wpt(ma(-9.14,38.72),f,y0,sc),0.9,'Portugal',WHITE,False)
    add(t0,T[4],world(T[4]-t0,['W27'],f,y0,sc,pins,[0.25])+f'<frame x={{0}} y={{1090}} width={{{W}}} height={{100}} layout="none">'+chip(f'2027{NB}:{NB}46',540,0,0.3,44,VIOLET,WHITE)+'</frame>'+mark()+C('2027 : 46, dont France, Espagne, Portugal'),'ill','P4')
    t0=T[4]; f=(2600,650); y0=420; sc=0.6
    pins=''.join(pin(*wpt(p,f,y0,sc),a,l) for p,a,l in ((Z_,0.5,'Suisse'),(D_,0.7,'Émirats'),(S_,0.9,'Singapour')))
    add(t0,T[5],world(T[5]-t0,['W27','W28'],f,y0,sc,pins,[0,0.25])+f'<frame x={{0}} y={{1130}} width={{{W}}} height={{100}} layout="none">'+chip(f'2028{NB}:{NB}27',540,0,0.3,44,BEIGE,INK)+'</frame>'+mark()+C('2028 : 27, dont Émirats, Suisse, Singapour'),'ill','P5')
    t0=T[5]; add(t0,T[6],photo(ph('NYC',27807670),T[6]-t0,1.1,0.45)+flash(0.0,0.5)+mark()+C('2029 : même les États-Unis'),'real','P6')
    t0=T[6]; add(t0,T[7],photo(ph('CRY',6771671),T[7]-t0,1.12,0.45)+mark()+C('Nom, numéro fiscal, opérations : tout est transmis'),'real','P7')
    t0=T[7]; CT='Résident fiscal en France : 750 € par compte crypto étranger non déclaré'
    add(t0,32.4,bgv()+lab('Compte crypto à l’étranger non déclaré',540,560,0.1,42)+big(f'750{NB}€',800,0.5,230,BEIGE)+lab('d’amende par compte',540,1000,0.7,44)+flash(0.5,0.4)+mark()+C(CT),'ill','P8a')
    add(32.4,T[8],photo(ph('SGP',39879579),T[8]-32.4,1.1,0.45)+mark()+C(CT),'real','P8b')
    t0=T[8]; add(t0,END,world(END-t0,['W27','W28','W29'],(2000,700),420,0.5)+mark()+C('Mets tes déclarations à jour avant que les données arrivent'),'ill','P9')
else:
    T=[0,4.045,7.821,10.67,15.171,20.685,24.026,30.71]; END=34.23; HK='Un compte à l’étranger oublié dans ta déclaration : 1 500 € d’amende'
    BE,ZU,MA=eu(13.4,52.5),eu(8.54,47.37),eu(-3.7,40.4)
    def link(a,b,at): return (f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" animate={{[{{property:"opacity",from:0,to:1,at:{at:.3f},duration:0.3}}]}}>'
                              +dpath(f'M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}',W,H,BEIGE,6)+'</frame>')
    add(0,1.9,mapE(1.9,link((PX,PY),BE,0.3)+link((PX,PY),ZU,0.5)+badge('user',PX,PY,0.1,56)+badge('wallet',BE[0],BE[1],0.4,48,BEIGE,INK)+badge('wallet',ZU[0],ZU[1],0.6,48,BEIGE,INK))+mark()+hook(N(HK)),'ill','H1a',False)
    add(1.9,T[1],photo(ph('WAL',6633634),T[1]-1.9,1.1,0.45)+mark()+hook(N(HK))+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],mapE(T[2]-t0,link((PX,PY),BE,0.4)+link((PX,PY),ZU,0.7)+link((PX,PY),MA,1.0)+badge('user',PX,PY,0.05,60)+pulse(PX,PY,0.1)
        +badge('wallet',BE[0],BE[1],0.5,50,BEIGE,INK)+badge('wallet',ZU[0],ZU[1],0.8,50,BEIGE,INK)+badge('wallet',MA[0],MA[1],1.1,50,BEIGE,INK))+mark()+C('Résident fiscal en France : chaque compte étranger se déclare'),'ill','P2')
    t0=T[2]; add(t0,T[3],bgv()+badge('wallet',300,700,0.05,100)+badge('link',300,880,0.3,46,BEIGE,INK)+lab('Rattaché à un compte français',300,1000,0.35,32)
        +badge('wallet',780,700,1.0,100)+stamp('FERMÉ',780,900,1.4)+lab('Clôturé dans l’année',780,1000,1.5,32)+flash(1.4,0.3)+mark()+C('Même rattaché à un compte français, même fermé dans l’année'),'ill','P3')
    t0=T[3]; add(t0,T[4],photo(ph('LAP',8062355),T[4]-t0,1.1,0.45)+f'<frame x={{0}} y={{640}} width={{{W}}} height={{100}} layout="none">'+chip('FORMULAIRE 3916',540,0,0.3,48,BEIGE,INK)+'</frame>'+mark()+C('Formulaire 3916, avec ta déclaration de revenus'),'real','P4')
    t0=T[4]; add(t0,T[5],bgv()+lab('Par compte oublié',540,500,0.1,44)+big(f'1{NB}500{NB}€',700,0.2,200,WHITE)+flash(0.2,0.4)
        +lab('Sans convention d’échange avec la France',540,920,2.6,40)+big(f'10{NB}000{NB}€',1090,2.7,170,BEIGE)+flash(2.7,0.4)+mark()+C('1 500 € par compte, 10 000 € sans convention d’échange'),'ill','P5')
    t0=T[5]; add(t0,T[6],photo(ph('CRY2',6771665),T[6]-t0,1.12,0.45)+mark()+C('Compte crypto étranger : 750 €'),'real','P6')
    add(T[6],27.3,photo(ph('SHOP',6347708),27.3-T[6],1.1,0.45)+mark()+C('Exception : compte de paiement en ligne lié à ton compte français'),'real','P7a')
    add(27.3,T[7],bgv()+badge('shopping-cart',540,560,0.05,80)+big(f'≤{NB}10{NB}000{NB}€',800,0.2,170,BEIGE)+lab('encaissés par an',540,990,0.4,44)+mark()+C('Et 10 000 € maximum encaissés par an'),'ill','P7b')
    t0=T[7]; add(t0,END,bgv()+rows([('1','Comptes bancaires',0.1),('2','Comptes crypto',0.4),('3','Comptes de paiement',0.7)],560)+mark()+C('Fais la liste de tes comptes avant ta déclaration 2027'),'ill','P8')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
import json; json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
