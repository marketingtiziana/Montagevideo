# Shorts actu du 21/12/2026. Usage : python3 gen9.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm5.py). Photos Pexels recadrées en media/px<id>_n.jpg.
import sys,json,re
K=sys.argv[2]
exec(open('/home/user/a3/common3.py').read()); exec(open('/home/user/a3/extra3.py').read())
N=lambda s: s.replace(' €',NB+'€').replace(' %',NB+'%').replace(' $',NB+'$').replace(' AED',NB+'AED').replace(' ?',NB+'?').replace(' :',NB+':')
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
def WORLD(lon,lat,label,y0=200,sc=1.0,t=2.4):
    f=wp(lon,lat); return world(t,[],f,y0,sc,pin(*wpt(wp(lon,lat),f,y0,sc),0.4,label)+pin(*wpt(wp(2.35,48.86),f,y0,sc),0.7,'France',WHITE))
FR=lambda: mapE(2.4,badge('landmark',PX,PY,0.1,60)+pulse(PX,PY,0.2)+pulse(PX,PY,1.0))
CAPS=[(2.35,48.86),(13.4,52.5),(-3.7,40.4),(12.5,41.9),(4.9,52.4),(-9.14,38.72)]
if K=='rp':
    HK='Tu pars vivre à l’étranger et tu mets ta maison en vente ? Pour garder l’exonération, tu as en principe 1 an'
    HOOK(HK,FR(),'SALE',7937763)
    PL(1,bgv()+badge('house',540,540,0.05,80)+ch('RÉSIDENCE PRINCIPALE',760,0.3,BEIGE,INK,52)+stamp('PLUS-VALUE EXONÉRÉE',540,960,0.7,GREEN,-6,44),'Plus-value sur ta résidence principale : exonérée')
    PL(2,bgv()+badge('calendar',540,540,0.05,80)+B('AU JOUR DE LA VENTE',780,0.2,110)+lab('encore ta résidence principale',540,980,0.5,44),'Encore ta résidence principale au jour de la vente')
    PL(3,PH('BOX',4569338,ch('DÉJÀ DÉMÉNAGÉ ?',640,0.3,BEIGE,INK,56)),'Déjà parti ? La vente doit intervenir dans un délai normal','real')
    PL(4,bgv()+lab('Délai normal de vente',540,540,0.05,44,OFF)+B('1 AN',780,0.2,260,BEIGE)+flash(0.2,0.4)+lab('en principe, au maximum',540,1000,0.5,44),'En principe 1 an maximum')
    PL(5,bgv()+duo('house','Le logement','users','Ta famille',arrowed=False)+stamp('NI LOUÉ, NI PRÊTÉ',540,1060,1.0,RED,-6,48),'Ni loué, ni prêté, même à ta famille')
    PL(6,bgv()+rows([('1','Annonces',0.1),('2','Agence',0.5),('3','Prix demandé',0.9)],560),'Le fisc regarde tes démarches')
    PL(7,PH('KEYS2',8112187,ch('GARDE LA PREUVE DE CHAQUE DÉMARCHE',640,0.3,BEIGE,INK,34)),'Mets en vente dès ton départ','real')
elif K=='micro':
    HK='Tu es en micro-entreprise et ton chiffre d’affaires explose ? Au-delà de 83 600 €, ton régime peut sauter'
    HOOK(HK,FR(),'LAPM',6963846)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+ch('PLAFONDS DE CA ENCAISSÉ',760,0.3,BEIGE,INK,48),'La micro-entreprise a des plafonds')
    PL(2,bgv()+lab('Services et activités libérales',540,540,0.05,42,OFF)+B('83 600 €',780,0.2,200,BEIGE)+flash(0.2,0.4),'Services et libéral : 83 600 €')
    PL(3,bgv()+lab('Vente de marchandises',540,540,0.05,44,OFF)+B('203 100 €',780,0.2,200)+flash(0.2,0.4),'Vente de marchandises : 203 100 €')
    PL(4,PH('RCPT',5900135,ch('1 ANNÉE AU-DESSUS : TU RESTES',640,0.3,BEIGE,INK,40)),'Une seule année au-dessus : tu restes en micro','real')
    PL(5,bgv()+B('2 ANS DE SUITE',740,0.05,150,RED)+flash(0.05,0.4)+stamp('RÉGIME RÉEL',540,980,0.6,RED,-6,56),'Deux années de suite : régime réel')
    PL(6,bgv()+badge('calendar',540,540,0.05,80)+B('1ER JANVIER',780,0.2,170)+lab('de l’année qui suit',540,980,0.5,44),'Dès le 1er janvier de l’année qui suit')
    PL(7,bgv()+rows([('1','Comptabilité plus lourde',0.1),('2','Autre régime social',0.6)],600),'Comptabilité plus lourde, autre régime social')
    PL(8,bgv()+badge('calendar',540,560,0.05,80)+ch('SUIS TON CA CHAQUE TRIMESTRE',780,0.3,BEIGE,INK,40),'Surveille ton chiffre d’affaires encaissé')
elif K=='rescrit':
    HK='Tu as un doute sur ta situation fiscale ? Tu peux poser la question au fisc, et sa réponse l’engage'
    HOOK(HK,FR(),'MEET',12903178)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+B('RESCRIT FISCAL',780,0.2,130,BEIGE)+flash(0.2,0.4),'Le rescrit fiscal')
    PL(2,bgv()+duo('user','Particuliers','store','Professionnels',arrowed=False)+ch('OUVERT À TOUS',1010,1.2,BEIGE,INK,48),'Particuliers comme professionnels')
    PL(3,PH('MAIL',4551930,ch('PAR ÉCRIT, COMPLET ET SINCÈRE',640,0.3,BEIGE,INK,40)),'Ta situation par écrit, complète et sincère','real')
    PL(4,bgv()+lab('Rescrit général',540,540,0.05,44,OFF)+B('3 MOIS',780,0.2,240)+flash(0.2,0.4)+lab('pour répondre',540,1000,0.5,44),'Trois mois pour répondre')
    PL(5,bgv()+badge('file-text',540,540,0.05,80)+ch('DOSSIER COMPLET',760,0.3,BEIGE,INK,56)+lab('point de départ du délai',540,920,0.6,44),'Le délai part d’un dossier complet')
    PL(6,bgv()+lab('Sa réponse',540,540,0.05,44,OFF)+B('L’ENGAGE',780,0.2,200,BEIGE)+flash(0.2,0.4)+lab('le fisc ne peut plus changer d’avis',540,1000,0.5,40),'Sa réponse engage l’administration')
    PL(7,bgv()+badge('user',540,560,0.05,80)+ch('SI TU SUIS SA POSITION',780,0.3,VIOLET,WHITE,48),'À condition de suivre sa position')
    PL(8,bgv()+badge('file-text',540,560,0.05,80)+ch('POSE TA QUESTION AVANT D’AGIR',780,0.3,BEIGE,INK,40),'Pose ta question par écrit, avant d’agir')
elif K=='airbnb':
    HK='Tu loues ton appartement en France en meublé de tourisme ? Non classé, ton abattement n’est que de 30 %'
    HOOK(HK,FR(),'FLAT',29559675)
    PL(1,bgv()+duo('house','Non classé','house','Classé',arrowed=False)+ch('REVENUS 2026',1010,1.2,BEIGE,INK,48),'Tout dépend du classement')
    PL(2,bgv()+lab('Non classé : micro jusqu’à',540,540,0.05,44,OFF)+B('15 000 €',780,0.2,220)+flash(0.2,0.4)+lab('de recettes',540,1000,0.5,44),'Non classé : micro jusqu’à 15 000 €')
    PL(3,bgv()+lab('Abattement pour frais',540,540,0.05,44,OFF)+B('30 %',780,0.2,280,RED)+flash(0.2,0.4),'Abattement de 30 % seulement')
    PL(4,PH('ROOM',10819861,ch('CLASSÉ : JUSQU’À 83 600 €',640,0.3,BEIGE,INK,44)),'Classé : micro jusqu’à 83 600 €','real')
    PL(5,bgv()+lab('Meublé classé',540,540,0.05,44,OFF)+B('50 %',780,0.2,280,BEIGE)+flash(0.2,0.4)+lab('d’abattement',540,1000,0.5,44),'Classé : abattement de 50 %')
    PL(6,bgv()+lab('Non classé, au-delà de 15 000 €',540,540,0.05,40,OFF)+B('RÉGIME RÉEL',780,0.2,150),'Au-delà : régime réel')
    PL(7,PH('KEY3',18691046,ch('FRAIS ET CHARGES RÉELS',640,0.3,BEIGE,INK,48)),'Tu déduis tes frais et charges réels','real')
    PL(8,bgv()+badge('house',540,560,0.05,80)+ch('VÉRIFIE LE CLASSEMENT',780,0.3,BEIGE,INK,48),'Vérifie le classement de ton meublé')
elif K=='esfp':
    HK='Tu reçois un avis de contrôle fiscal sur ta situation personnelle ? En principe, il ne peut pas durer plus d’1 an'
    HOOK(HK,FR(),'DOCS2',8970297)
    PL(1,bgv()+badge('user',540,520,0.05,80)+ch('EXAMEN DE SITUATION FISCALE PERSONNELLE',740,0.3,BEIGE,INK,30)+lab('ESFP',540,900,0.6,60,WHITE,900),'L’examen de situation fiscale personnelle')
    PL(2,bgv()+badge('file-text',540,540,0.05,80)+ch('RÉCEPTION DE L’AVIS',760,0.3,BEIGE,INK,52)+lab('début du contrôle',540,920,0.6,44),'Il commence à la réception de l’avis')
    PL(3,bgv()+lab('Durée maximale',540,540,0.05,44,OFF)+B('1 AN',780,0.2,260,BEIGE)+flash(0.2,0.4),'La loi limite sa durée à 1 an')
    PL(4,PH('FORMS',6927543,ch('RELEVÉS NON FOURNIS EN 60 JOURS',640,0.3,BEIGE,INK,36)),'Prolongé si tu ne fournis pas tes relevés en 60 jours','real')
    PL(5,bgv()+lab('Activité occulte',540,540,0.05,44,OFF)+B('2 ANS',780,0.2,260,RED)+flash(0.2,0.4),'Activité occulte : 2 ans')
    PL(6,bgv()+duo('file-text','Avis d’examen','file-text','Proposition de rectification')+ch('DÉBUT ET FIN',1010,1.4,BEIGE,INK,48),'Fin : la proposition de rectification')
    PL(7,bgv()+badge('calendar',540,560,0.05,80)+ch('NOTE LA DATE DE RÉCEPTION',780,0.3,BEIGE,INK,42),'Note la date, et compte 1 an')
elif K=='tvafr':
    HK='Tu vends tes services sans TVA en micro-entreprise ? Au-delà de 41 250 €, c’est dès le premier jour'
    HOOK(HK,FR(),'PAPER',6862442)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+ch('FRANCHISE EN BASE DE TVA',760,0.3,BEIGE,INK,46)+lab('pas de TVA facturée',540,920,0.6,44),'La franchise te dispense de facturer la TVA')
    PL(2,bgv()+lab('Prestations de services',540,540,0.05,44,OFF)+B('37 500 €',780,0.2,200,BEIGE)+flash(0.2,0.4),'Services : seuil de 37 500 €')
    PL(3,bgv()+badge('calendar',540,540,0.05,80)+B('1ER JANVIER',780,0.2,170)+lab('TVA dès l’année suivante',540,980,0.5,44),'Dépassé sur l’année : TVA au 1er janvier suivant')
    PL(4,bgv()+lab('Dans l’année en cours',540,540,0.05,44,OFF)+B('41 250 €',780,0.2,200,RED)+flash(0.2,0.4),'Au-delà de 41 250 € dans l’année')
    PL(5,PH('CALC',7680683,ch('TVA DÈS LE 1ER JOUR DU DÉPASSEMENT',640,0.3,BEIGE,INK,34)),'TVA dès le premier jour du dépassement','real')
    PL(6,bgv()+lab('Vente de marchandises',540,520,0.05,44,OFF)+B('85 000 €',760,0.2,200)+lab('seuil majoré : 93 500 €',540,980,0.5,44,BEIGE,900),'Marchandises : 85 000 € et 93 500 €')
    PL(7,bgv()+lab('Seuil unique prévu',540,540,0.05,44,OFF)+B('25 000 €',780,0.2,160)+stamp('ABANDONNÉ',540,1000,0.6,RED,-6,60),'Le seuil unique de 25 000 € : abandonné')
    PL(8,bgv()+badge('calendar',540,560,0.05,80)+ch('SUIS TON CA CHAQUE MOIS',780,0.3,BEIGE,INK,46),'Suis ton chiffre d’affaires mois par mois')
elif K=='cotis':
    HK='Tu es en micro-entreprise ? Tes cotisations se calculent sur ton chiffre d’affaires, pas sur ton bénéfice'
    HOOK(HK,FR(),'LAPC',6963848)
    PL(1,bgv()+lab('Cotisations sociales',540,540,0.05,44,OFF)+ch('% DU CHIFFRE D’AFFAIRES',760,0.3,BEIGE,INK,50),'Un pourcentage de ton chiffre d’affaires')
    PL(2,bgv()+lab('Vente de marchandises',540,540,0.05,44,OFF)+B('12,3 %',780,0.2,260)+flash(0.2,0.4),'Vente de marchandises : 12,3 %')
    PL(3,bgv()+lab('Prestations commerciales ou artisanales',540,540,0.05,38,OFF)+B('21,2 %',780,0.2,260)+flash(0.2,0.4),'Prestations BIC : 21,2 %')
    PL(4,bgv()+lab('Libéral non réglementé',540,540,0.05,44,OFF)+B('25,6 %',780,0.2,260,BEIGE)+flash(0.2,0.4),'Libéral non réglementé : 25,6 %')
    PL(5,PH('SHOP',8422729,ch('LIBÉRAL CIPAV : 23,2 %',640,0.3,BEIGE,INK,48)),'Libéral relevant de la Cipav : 23,2 %','real')
    PL(6,bgv()+duo('file-text','Ta facture','store','Tes frais',arrowed=False)+stamp('HORS CALCUL',540,1060,1.0,RED,-6,52),'Tes frais n’entrent pas dans le calcul')
    PL(7,bgv()+badge('file-text',540,560,0.05,80)+ch('CALCULE CE QU’IL TE RESTE',780,0.3,BEIGE,INK,44),'Calcule ce qu’il te reste sur chaque facture')
elif K=='rectif':
    HK='Tu as reçu une proposition de rectification du fisc ? Tu as 30 jours pour répondre. Et tu peux en demander 30 de plus'
    HOOK(HK,FR(),'TAXF',6863336)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+ch('PROPOSITION DE RECTIFICATION',760,0.3,BEIGE,INK,38)+lab('les corrections envisagées',540,920,0.6,44),'Le courrier qui annonce les corrections envisagées')
    PL(2,bgv()+rows([('1','Acceptation',0.1),('2','Observations',0.6)],600),'Acceptation ou observations')
    PL(3,bgv()+B('30 JOURS',760,0.05,220)+flash(0.05,0.4)+lab('à compter de la réception',540,980,0.4,44),'30 jours à compter de la réception')
    PL(4,bgv()+B('+ 30 JOURS',760,0.05,200,BEIGE)+flash(0.05,0.4)+lab('sur simple demande',540,980,0.4,44),'Prolongeable de 30 jours')
    PL(5,PH('DOC3',12899096,ch('DEMANDE AVANT LA FIN DES 30 JOURS',640,0.3,BEIGE,INK,34)),'Ta demande doit arriver avant la fin du délai','real')
    PL(6,bgv()+B('60 JOURS',760,0.05,220,BEIGE)+flash(0.05,0.4)+lab('au total',540,980,0.4,44),'60 jours au total')
    PL(7,bgv()+badge('calendar',540,560,0.05,80)+ch('DEMANDE LA PROLONGATION',780,0.3,BEIGE,INK,44),'Demande la prolongation tout de suite')
elif K=='don100':
    HK='Tu veux aider tes enfants à démarrer ? Chaque parent peut donner 100 000 € à chaque enfant, sans droits de donation'
    HOOK(HK,FR(),'FAM',5922291)
    PL(1,bgv()+lab('Abattement en ligne directe',540,540,0.05,44,OFF)+B('100 000 €',780,0.2,200,BEIGE)+flash(0.2,0.4),'Abattement en ligne directe : 100 000 €')
    PL(2,bgv()+duo('user','Parent 1','user','Parent 2',arrowed=False)+ch('POUR CHAQUE ENFANT',1010,1.2,BEIGE,INK,48),'Des donations de chacun des deux parents')
    PL(3,bgv()+lab('Deux parents',540,540,0.05,44,OFF)+B('200 000 €',780,0.2,200)+flash(0.2,0.4)+lab('par enfant',540,1000,0.5,44),'200 000 € par enfant')
    PL(4,bgv()+badge('users',540,560,0.05,80)+ch('PROPRE À CHAQUE ENFANT',780,0.3,BEIGE,INK,46),'L’abattement est propre à chaque enfant')
    PL(5,bgv()+lab('2 parents, 2 enfants',540,520,0.05,44,OFF)+B('400 000 €',760,0.2,200,BEIGE)+flash(0.2,0.4)+lab('sans droits de donation',540,990,0.5,44),'Jusqu’à 400 000 € sans droits')
    PL(6,PH('PIG',3943724,ch('AU-DELÀ : BARÈME',640,0.3,BEIGE,INK,52)),'Au-delà, le barème s’applique','real')
    PL(7,bgv()+badge('calendar',540,540,0.05,80)+B('15 ANS',780,0.2,260)+lab('l’abattement se recharge',540,1000,0.5,44),'L’abattement se recharge tous les 15 ans')
    PL(8,bgv()+badge('user',540,560,0.05,80)+ch('COMMENCE TÔT',780,0.3,BEIGE,INK,56),'Plus tu commences tôt, plus tu transmets')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
