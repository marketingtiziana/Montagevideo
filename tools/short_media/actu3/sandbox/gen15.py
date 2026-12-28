# Shorts actu du 27/12/2026. Usage : python3 gen15.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm15.py). Photos Pexels recadrées en media/px<id>_n.jpg.
import sys,json,re
K=sys.argv[2]
exec(open('/home/user/a3/common3.py').read()); exec(open('/home/user/a3/extra3.py').read())
N=lambda s: s.replace(' €',NB+'€').replace(' %',NB+'%').replace(' $',NB+'$').replace(' £',NB+'£').replace(' AED',NB+'AED').replace(' ?',NB+'?').replace(' :',NB+':')
def C(s): return cap(N(re.sub(r'(\d) (\d{3})',lambda m:m.group(1)+NB+m.group(2),s)))
MED={'EU':'europe.png','LOGO':'wordmark_white.png','WB':'world_base.png'}
def ph(k,i): MED[k]=f'px{i}_n.jpg'; return k
L=json.load(open(f'/home/user/a3/lines_{K}.json'))
T=[0.0]+[round(l[0]-0.05,3) for l in L[1:]]; END=round(L[-1][1]+0.35,3)
PX,PY=eu(2.35,48.86)
ARC_UP='M119 484 Q 10 250 214 12'
def wp(lon,lat): return ((lon+130)*14,(72-lat)*14)
def ch(s,y,at,fill=None,color=WHITE,fs=44):
    fs=fit(s,fs,900,900)
    return f'<frame x={{0}} y={{{y}}} width={{{W}}} height={{120}} layout="none">'+chip(s,540,0,at,fs,fill,color)+'</frame>'
def B(s,cy,at,fs=200,color=WHITE): return big(N(s),cy,at,fit(N(s),fs,900,980),color)
def track(y,x0,x1,at,l0,l1,d=0.9):
    return (f'<rect x={{90}} y={{{y}}} width={{900}} height={{40}} radius={{20}} fill="rgba(241,241,243,0.14)" />'
            +wipe(x0,y,x1-x0,40,VIOLET,at,d,20)
            +lab(l0,x0+30,y+110,at,36,OFF,800)+lab(l1,x1-120,y+110,at+d,36,BEIGE,900))
def duo(i1,l1,i2,l2,at=0.05,FY=760,arrowed=True):
    return (badge(i1,220,FY,at,80)+lab(l1,220,FY+140,at+0.1,34)+(arrow(320,FY,at+0.4,200) if arrowed else '')
            +badge(i2,800,FY,at+0.8,80,BEIGE,INK)+lab(l2,800,FY+140,at+0.9,34))
def hk(s): return hook(N(re.sub(r'(\d) (\d{3})',lambda m:m.group(1)+NB+m.group(2),s)))
def PL(i,body,cap,kind='ill'):
    t0=T[i]; t1=T[i+1] if i+1<len(T) else END
    add(t0,t1,(body(t1-t0) if callable(body) else body)+mark()+C(cap),kind,f'P{i+1}')
def PH(key,pid,extra=''): return lambda d: photo(ph(key,pid),d,1.1,0.45)+extra
def HOOK(HK,opening,key,pid,t=2.4):
    add(0,t,opening+mark()+hk(HK),'ill','H1a',False)
    add(t,T[1],photo(ph(key,pid),T[1]-t,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
def EUMAP(pts,t=2.4):
    g=''.join(badge('landmark',*eu(lo,la),0.1+0.25*j,44)+pulse(*eu(lo,la),0.3+0.25*j) for j,(lo,la) in enumerate(pts))
    return mapE(t,g)
def EUMAPF(pts): return EUMAP(pts,T[3]-T[2])
def WORLD(lon,lat,label,y0=200,sc=1.0,t=2.4):
    f=wp(lon,lat); return world(t,[],f,y0,sc,pin(*wpt(wp(lon,lat),f,y0,sc),0.4,label)+pin(*wpt(wp(2.35,48.86),f,y0,sc),0.7,'France',WHITE))
FR=lambda: mapE(2.4,badge('landmark',PX,PY,0.1,60)+pulse(PX,PY,0.2)+pulse(PX,PY,1.0))
CAPS=[(2.35,48.86),(13.4,52.5),(-3.7,40.4),(12.5,41.9),(4.9,52.4),(-9.14,38.72)]
def two(a,b,at1=0.1,at2=0.9): return rows([('1',a,at1),('2',b,at2)],600)
if K=='cosi':
    HK='Tu déposes ou tu retires beaucoup de liquide en France ? Au-delà de 10 000 € dans le mois, ta banque prévient Tracfin'
    HOOK(HK,FR(),'CASH',3943735)
    PL(1,bgv()+badge('landmark',540,560,0.02,80)+ch('TRACFIN',780,0.1,BEIGE,INK,64)+lab('renseignement financier',540,950,1.2,46),'Un service de l’État français')
    PL(2,bgv()+duo('landmark','Ta banque','landmark','Tracfin',0.02),'Le signalement est automatique')
    PL(3,bgv()+badge('calendar',540,540,0.02,80)+ch('DU 1ER AU DERNIER JOUR',760,0.7,BEIGE,INK,50),'Le total se calcule sur le mois civil')
    PL(4,bgv()+rows([('1','Dépôt : 4 000 €',0.3),('2','Dépôt : 4 000 €',0.8),('3','Dépôt : 4 000 €',1.3)],520)+B('12 000 €',1130,2.2,150,RED)+flash(2.2,0.4),'Trois dépôts, et le seuil est dépassé')
    PL(5,bgv()+two('Total des dépôts','Total des retraits',0.2,0.9),'Deux compteurs séparés')
    PL(6,bgv()+lab('Rester juste sous le seuil',540,560,0.1,46,OFF)+stamp('REPÉRÉ AUSSI',540,800,2.1,RED,-6,80),'Les banques surveillent aussi ça')
    PL(7,bgv()+badge('file-text',540,540,0.02,80)+lab('Signalé ne veut pas dire coupable',540,710,0.2,46,OFF)+ch('PROUVE L’ORIGINE',810,2.6,BEIGE,INK,54),'Tu dois expliquer d’où vient l’argent')
    PL(8,PH('PAPR',6249385,ch('GARDE TES PREUVES',430,0.1,BEIGE,INK,54)),'Avant de passer au guichet','real')
elif K=='fbarl':
    HK='Tu as une LLC américaine avec un compte hors des États-Unis ? Au-delà de 10 000 $, il y a une déclaration à faire'
    HOOK(HK,WORLD(-74,40.7,'États-Unis',200),'NYCS',20011284)
    PL(1,bgv()+B('FBAR',760,0.2,300,BEIGE)+flash(0.2,0.4),'Le nom de cette déclaration')
    PL(2,bgv()+badge('landmark',540,540,0.02,80)+ch('LLC CRÉÉE AUX ÉTATS-UNIS',760,0.4,BEIGE,INK,48)+lab('même si tu n’es pas américain',540,930,2.4,46),'C’est la société qui est concernée')
    PL(3,bgv()+rows([('1','Compte hors États-Unis',0.2),('+','Autre compte à l’étranger',0.9)],600),'Tous les comptes s’additionnent')
    PL(4,bgv()+lab('Total des soldes, à un moment de l’année',540,540,0.1,42,OFF)+B('+ 10 000 $',780,0.6,180,RED)+flash(0.6,0.4)+lab('1 seul jour suffit',540,950,1.8,46),'Au-dessus du seuil, tu déclares')
    PL(5,bgv()+lab('Date limite',540,540,0.05,46,OFF)+B('15 AVRIL',780,0.8,200,BEIGE)+flash(0.8,0.4)+lab('report automatique : 15 octobre',540,950,2.4,44),'Pour les comptes de l’année d’avant')
    PL(6,bgv()+badge('mail',540,560,0.02,80)+ch('EN LIGNE',780,0.3,BEIGE,INK,58)+lab('à part de la déclaration d’impôt',540,950,1.0,44),'Sur le site du FinCEN')
    PL(7,bgv()+lab('Oublié ?',540,560,0.05,50,OFF)+stamp('AMENDE POSSIBLE',540,800,1.0,RED,-6,72),'Un oubli peut coûter cher')
    PL(8,PH('LIST',7504756,ch('LISTE TES COMPTES',430,0.2,BEIGE,INK,54)),'Note le solde le plus haut de l’année','real')
elif K=='hagma':
    HK='Vous êtes mariés sans contrat et vous vivez à l’étranger ? Après 10 ans, la loi de votre couple peut changer toute seule'
    HOOK(HK,FR(),'COUP',6075568)
    PL(1,bgv()+two('Dès septembre 1992','Jusqu’à janvier 2019',1.4,4.0),'Mariés entre ces 2 dates ? Lis bien')
    PL(2,EUMAP([(4.3,52.08)],T[3]-T[2]),'La Convention de La Haye de 1978')
    PL(3,bgv()+two('Pas de contrat','Pas de choix de loi',0.1,0.8)+lab('votre pays de résidence compte',540,1080,2.0,46),'Sans choix, un autre critère s’applique')
    PL(4,bgv()+lab('Dans le même pays depuis',540,540,0.1,46,OFF)+B('10 ANS',780,0.4,270,RED)+flash(0.4,0.4)+lab('sa loi peut remplacer la loi française',540,1000,1.8,42),'Le changement se fait tout seul')
    PL(5,bgv()+stamp('AUCUN AVIS',540,760,0.1,RED,-6,92),'Personne ne vous prévient')
    PL(6,bgv()+two('Avant : l’ancienne loi','Après : la nouvelle',0.2,2.4),'Un couple, deux lois pour ses biens')
    PL(7,bgv()+two('Divorce','Décès',0.2,0.8),'C’est là que tout se complique')
    PL(8,PH('NOTA',9870146,ch('CHOISIR VOTRE LOI',430,0.7,BEIGE,INK,54)),'Par écrit, chez un notaire','real')
elif K=='confs':
    HK='Tu as une LTD anglaise ? Il y a une déclaration obligatoire chaque année, même si rien n’a changé'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'BIGB',18338090)
    PL(1,bgv()+badge('file-text',540,540,0.02,80)+ch('CONFIRMATION STATEMENT',760,0.4,BEIGE,INK,50),'Le nom à retenir')
    PL(2,bgv()+rows([('1','Activité',0.5),('2','Actionnaires',0.9),('3','Capital',1.3)],560),'Tu confirmes que tout est à jour')
    PL(3,bgv()+lab('Au moins une fois tous les',540,540,0.05,46,OFF)+B('12 MOIS',780,0.7,250,BEIGE)+flash(0.7,0.4),'Une obligation annuelle')
    PL(4,bgv()+lab('Pour l’envoyer, ensuite',540,540,0.05,46,OFF)+B('14 JOURS',780,0.6,220,RED)+flash(0.6,0.4),'14 jours, pas plus')
    PL(5,bgv()+two('En ligne : 50 £','Par courrier : 110 £',0.4,2.0),'Ce que coûte la démarche')
    PL(6,bgv()+lab('Ta société dort ?',540,560,0.05,50,OFF)+stamp('OBLIGATOIRE',540,800,1.2,RED,-6,84),'Même sans aucune activité')
    PL(7,bgv()+lab('Amende : jusqu’à',540,540,0.05,46,OFF)+B('5 000 £',780,0.6,230,RED)+flash(0.6,0.4)+lab('et radiation possible',540,960,2.0,46),'Ce que tu risques')
    PL(8,PH('LAPT',5725551,ch('VÉRIFIE TA DATE',430,0.1,BEIGE,INK,56)),'Et active le rappel par mail','real')
elif K=='hcsf':
    HK='Tu veux acheter un logement en France avec un crédit ? Au-delà de 35 % d’endettement, la banque peut dire non'
    HOOK(HK,FR(),'KEYS',7579199)
    PL(1,bgv()+badge('landmark',540,560,0.02,80)+ch('RÈGLE NATIONALE',780,1.7,BEIGE,INK,56),'Ce n’est pas une habitude de banquier')
    PL(2,bgv()+gauge(35,0.4,'Tes revenus',700)+B('35 %',980,1.7,220,BEIGE)+flash(1.7,0.4),'Le maximum pour tes crédits')
    PL(3,bgv()+lab('Avec 4 000 € par mois',540,540,0.4,46,OFF)+B('1 400 €',780,1.9,230)+flash(1.9,0.4)+lab('de crédits par mois, maximum',540,960,2.5,46),'Un exemple simple')
    PL(4,bgv()+lab('Durée maximum',540,540,0.1,46,OFF)+B('25 ANS',780,1.5,270,RED)+flash(1.5,0.4),'La durée est limitée aussi')
    PL(5,bgv()+badge('house',540,540,0.02,80)+B('27 ANS',780,0.2,220)+lab('surtout dans le neuf',540,950,1.2,46),'Une exception existe')
    PL(6,bgv()+gauge(20,0.8,'Les crédits des banques',700)+B('20 %',980,2.0,220,BEIGE)+flash(2.0,0.4),'La marge pour déroger')
    PL(7,bgv()+duo('landmark','La banque choisit','user','Toi, peut-être',0.02),'Ce n’est pas un droit pour toi')
    PL(8,PH('CALC',8296969,ch('FAIS TON CALCUL',430,0.1,BEIGE,INK,56)),'Avant de signer quoi que ce soit','real')
elif K=='retr14':
    HK='Tu vends en ligne à des particuliers ? Oublie une seule information, et ton client a 1 an de plus pour annuler'
    HOOK(HK,FR(),'PARC',7621385)
    PL(1,bgv()+lab('Pour changer d’avis',540,540,0.1,46,OFF)+B('14 JOURS',780,0.8,220)+flash(0.8,0.4),'Le délai normal pour ton client')
    PL(2,bgv()+lab('Client pas informé de ce droit',540,540,0.1,46,OFF)+B('+ 12 MOIS',780,2.4,200,RED)+flash(2.4,0.4),'Le délai est prolongé')
    PL(3,bgv()+badge('calendar',540,540,0.02,80)+B('19 JUIN 2026',780,0.5,150,BEIGE)+flash(0.5,0.4),'Une nouvelle obligation')
    PL(4,bgv()+badge('file-text',540,560,0.02,80)+ch('BOUTON DE RÉTRACTATION',780,0.9,BEIGE,INK,48),'Directement sur ton site')
    PL(5,bgv()+rows([('1','Visible',0.05),('2','Gratuit',0.6),('3','Toujours disponible',1.1)],560),'Pendant tout le délai')
    PL(6,bgv()+lab('Pour une société : jusqu’à',540,540,0.4,46,OFF)+B('75 000 €',780,1.3,210,RED)+flash(1.3,0.4)+lab('d’amende',540,950,2.0,46),'Ce que tu risques')
    PL(7,bgv()+two('Prix du produit','Frais de livraison',0.5,1.8),'Ce que tu rembourses')
    PL(8,PH('SHOP',6207729,ch('TESTE TON SITE',430,0.1,BEIGE,INK,58)),'Comme si tu étais ton client','real')
elif K=='cons10':
    HK='Tu as fermé ta société française et tu veux jeter les papiers ? Attends. Certains se gardent 10 ans'
    HOOK(HK,FR(),'ARCH',6636100)
    PL(1,bgv()+lab('Factures clients et fournisseurs',540,540,0.1,46,OFF)+B('10 ANS',780,1.7,270,BEIGE)+flash(1.7,0.4),'Toutes tes factures')
    PL(2,bgv()+two('Livres comptables','Comptes annuels',0.1,1.1)+lab('10 ans aussi',540,1080,2.3,50,BEIGE),'La comptabilité, même durée')
    PL(3,bgv()+badge('calendar',540,540,0.02,80)+ch('CLÔTURE DE L’EXERCICE',760,0.7,BEIGE,INK,50),'C’est là que le délai démarre')
    PL(4,bgv()+lab('Documents fiscaux',540,540,0.02,46,OFF)+B('6 ANS',780,0.8,280)+flash(0.8,0.4),'Pour les impôts')
    PL(5,bgv()+lab('Activité cachée',540,540,0.05,46,OFF)+B('10 ANS',780,0.4,270,RED)+flash(0.4,0.4),'Le délai s’allonge')
    PL(6,bgv()+two('Relevés de banque','Contrats commerciaux',0.1,0.9)+lab('5 ans',540,1080,1.9,56,BEIGE),'Ne les jette pas trop vite')
    PL(7,bgv()+badge('landmark',540,560,0.02,80)+ch('CONTRÔLE POSSIBLE',780,1.0,RED,WHITE,54),'Même après la fermeture')
    PL(8,PH('FOLD',5668485,ch('SCANNE TOUT',430,0.6,BEIGE,INK,60)),'Et garde une copie en lieu sûr','real')
elif K=='men4':
    HK='Tu factures avec une petite société française ? 4 mentions de plus arrivent sur tes factures'
    HOOK(HK,FR(),'WRIT',16282320)
    PL(1,bgv()+badge('landmark',540,540,0.02,80)+lab('Grandes entreprises',540,710,0.2,46,OFF)+ch('DEPUIS SEPTEMBRE 2026',800,1.7,None,WHITE,50),'Elles y sont déjà')
    PL(2,bgv()+badge('calendar',540,540,0.02,80)+lab('PME et micro-entreprises',540,710,0.4,46,OFF)+ch('1ER SEPTEMBRE 2027',800,2.1,BEIGE,INK,56),'Et pour toi, c’est bientôt')
    PL(3,bgv()+B('1',560,0.05,220,BEIGE)+ch('SIREN DU CLIENT',800,0.6,None,WHITE,54)+lab('si c’est une entreprise',540,970,2.2,46),'Première mention')
    PL(4,bgv()+B('2',560,0.05,220,BEIGE)+ch('ADRESSE DE LIVRAISON',800,0.6,None,WHITE,50)+lab('si elle est différente',540,970,1.6,46),'Deuxième mention')
    PL(5,bgv()+B('3',560,0.05,220,BEIGE)+ch('BIENS OU SERVICES',800,1.0,None,WHITE,54)+lab('ou les deux',540,970,2.3,46),'Troisième mention')
    PL(6,bgv()+B('4',560,0.05,220,BEIGE)+ch('TVA SUR LES DÉBITS',800,0.7,None,WHITE,54)+lab('si tu as choisi cette option',540,970,1.7,46),'Quatrième mention')
    PL(7,bgv()+two('4 nouvelles mentions','Facture électronique',0.1,1.1),'Tout arrive en même temps')
    PL(8,PH('SOFT',6614802,ch('TON LOGICIEL EST PRÊT ?',430,0.6,BEIGE,INK,50)),'Pose la question dès maintenant','real')
elif K=='depco':
    HK='Tu as une société en France et tu n’as pas déposé tes comptes ? L’amende est pour toi, le dirigeant'
    HOOK(HK,FR(),'COUR',38157671)
    PL(1,bgv()+B('1 500 €',680,0.05,230,RED)+flash(0.05,0.4)+lab('et si ça recommence',540,880,1.2,46,OFF)+B('3 000 €',1050,1.5,190),'L’amende, pour le dirigeant')
    PL(2,bgv()+lab('Après l’approbation des comptes',540,540,0.1,46,OFF)+B('1 MOIS',780,1.4,260,BEIGE)+flash(1.4,0.4),'Le délai pour déposer')
    PL(3,bgv()+lab('Si tu déposes en ligne',540,540,0.05,46,OFF)+B('2 MOIS',780,0.1,260),'Un mois de plus en ligne')
    PL(4,bgv()+badge('landmark',540,540,0.02,80)+ch('1 MOIS POUR RÉGULARISER',760,1.4,RED,WHITE,48),'Le tribunal peut te l’ordonner')
    PL(5,bgv()+badge('calendar',540,560,0.02,80)+ch('+ 1 SOMME PAR JOUR',780,0.4,RED,WHITE,54),'L’addition monte chaque jour')
    PL(6,bgv()+badge('file-text',540,540,0.02,80)+ch('COMPTES CONFIDENTIELS',760,1.0,BEIGE,INK,50)+lab('si ta société est assez petite',540,930,2.6,46),'Tes chiffres peuvent rester secrets')
    PL(7,bgv()+lab('Confidentiel',540,560,0.3,50,OFF)+stamp('PAS DISPENSÉ',540,800,1.0,RED,-6,84),'Il faut quand même déposer')
    PL(8,PH('DESK',8296948,ch('VÉRIFIE AU GREFFE',430,0.1,BEIGE,INK,54)),'Tes derniers comptes y sont-ils ?','real')
elif K=='ukdi':
    HK='Tu vis au Royaume-Uni et ta LTD te verse des dividendes ? Seules les 500 premières livres sont exonérées'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'LOND',28376322)
    PL(1,bgv()+two('500 £ de dividendes','Abattement personnel',0.05,0.6),'Ce qui n’est pas imposé')
    PL(2,bgv()+badge('landmark',540,560,0.02,80)+ch('IMPÔT SUR LES DIVIDENDES',780,0.5,RED,WHITE,46),'Au-delà, tu paies')
    PL(3,bgv()+lab('Première tranche',540,540,0.05,46,OFF)+B('10,75 %',780,0.9,230)+flash(0.9,0.4),'Le taux le plus bas')
    PL(4,bgv()+lab('Deuxième tranche',540,540,0.05,46,OFF)+B('35,75 %',780,0.8,230,BEIGE)+flash(0.8,0.4),'Le saut est brutal')
    PL(5,bgv()+lab('Tranche la plus haute',540,540,0.05,46,OFF)+B('39,35 %',780,0.9,230,RED)+flash(0.9,0.4),'Le taux maximum')
    PL(6,bgv()+rows([('+','Salaire et autres revenus',0.3),('+','Dividendes',1.2)],600),'Le total décide de ta tranche')
    PL(7,bgv()+duo('user','Toi','landmark','HMRC',0.02),'À déclarer au fisc britannique')
    PL(8,PH('NOTE',5909811,ch('CALCULE AVANT',430,2.4,BEIGE,INK,58)),'Taux valables jusqu’au 5 avril 2027','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
