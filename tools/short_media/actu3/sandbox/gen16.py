# Shorts actu du 28/12/2026. Usage : python3 gen16.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm16.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
EUMAPX=EUMAPH=lambda pts,t=2.4: EUMAP(pts,t)
if K=='fr430':
    HK='Tu rentres de Dubaï en avion, avec une montre ou un sac ? Au-delà de 430 €, tu dois le déclarer à la douane'
    HOOK(HK,WORLD(55.3,25.2,'Dubaï',207,0.6),'WATC',31642726)
    PL(1,bgv()+lab('Par personne, en avion',540,540,0.1,46,OFF)+B('430 €',780,0.6,270,BEIGE)+flash(0.6,0.4)+lab('retour d’un pays hors UE',540,980,1.6,46),'La limite pour tes achats')
    PL(2,bgv()+rows([('+','Une montre',0.2),('+','Un sac',0.6),('+','Un parfum',1.0)],540)+lab('un seul total',540,1070,1.7,50,BEIGE),'On compte le total, pas chaque objet')
    PL(3,bgv()+badge('gift',540,560,0.02,80)+ch('LES CADEAUX AUSSI',780,0.4,BEIGE,INK,56),'Même si tu ne les as pas payés')
    PL(4,bgv()+B('430 + 430',660,0.3,150)+stamp('IMPOSSIBLE',540,900,1.5,RED,-6,80),'Pas d’addition pour un seul objet')
    PL(5,bgv()+badge('car',540,540,0.02,80)+B('300 €',790,1.4,250,BEIGE)+flash(1.4,0.4),'En voiture ou en train')
    PL(6,bgv()+lab('Si tu ne déclares pas',540,560,0.05,48,OFF)+stamp('CONFISCATION',540,800,1.5,RED,-6,84),'Et des sanctions possibles')
    PL(7,bgv()+duo('plane','Avant d’entrer','landmark','La douane',0.02),'Déclare tes achats à l’aéroport')
    PL(8,PH('AIRP',28927716,ch('GARDE LA FACTURE',430,0.1,BEIGE,INK,56)),'Sinon, la douane estime la valeur','real')
elif K=='liv2':
    HK='Tu as 2 livrets A ? C’est interdit. Et l’amende est de 2 % du deuxième'
    HOOK(HK,FR(),'PIGG',11427660)
    PL(1,bgv()+B('1',640,0.8,300,BEIGE)+flash(0.8,0.4)+ch('LIVRET A PAR PERSONNE',860,1.2,None,WHITE,52),'La règle est simple')
    PL(2,bgv()+duo('landmark','Banque A','landmark','Banque B',0.02,760,False)+stamp('INTERDIT AUSSI',540,1080,1.3,RED,-6,64),'Même dans 2 banques différentes')
    PL(3,bgv()+lab('10 000 € sur le deuxième livret',540,540,0.4,46,OFF)+B('200 €',780,2.8,270,RED)+flash(2.8,0.4)+lab('d’amende',540,980,3.0,50),'Un exemple simple')
    PL(4,bgv()+lab('Amende de moins de',540,540,0.05,46,OFF)+B('50 €',780,0.4,270)+flash(0.4,0.4),'Elle n’est pas réclamée')
    PL(5,bgv()+duo('landmark','Ta banque','landmark','Le fisc',0.02),'Vérification avant chaque ouverture')
    PL(6,bgv()+badge('file-text',540,560,0.02,80)+ch('UN VIEUX LIVRET OUBLIÉ',780,0.4,BEIGE,INK,50),'Parfois ouvert par tes parents')
    PL(7,bgv()+badge('plane',540,540,0.02,80)+ch('LIVRET A AUTORISÉ',760,1.9,BEIGE,INK,56)+lab('même en vivant à l’étranger',540,930,2.6,46),'Pas besoin de résider en France')
    PL(8,PH('COIN',7118211,ch('FERME CELUI EN TROP',430,1.1,BEIGE,INK,54)),'Vérifie tes anciens comptes','real')
elif K=='tva3':
    HK='Ta société possède un bien immobilier en France ? Sans la bonne déclaration, elle peut devoir 3 % de sa valeur. Tous les ans'
    HOOK(HK,FR(),'IMMO',2499395)
    PL(1,bgv()+B('3 %',740,0.7,330,RED)+flash(0.7,0.4),'La taxe de 3 %')
    PL(2,bgv()+two('Sociétés françaises','Sociétés étrangères',0.4,1.5),'Qui est visé')
    PL(3,bgv()+lab('Un appartement à 400 000 €',540,540,0.4,46,OFF)+B('12 000 €',780,2.4,210,RED)+flash(2.4,0.4)+lab('chaque année',540,960,3.0,48),'Un exemple simple')
    PL(4,bgv()+badge('landmark',540,540,0.02,80)+lab('Société basée en France ou en Europe',540,710,0.3,42,OFF)+ch('DÉCLARE TES ASSOCIÉS',800,3.4,BEIGE,INK,54),'La condition pour ne pas payer')
    PL(5,bgv()+lab('Date limite, chaque année',540,540,0.05,46,OFF)+B('15 MAI',780,0.8,260,BEIGE)+flash(0.8,0.4),'À noter dans ton agenda')
    PL(6,bgv()+badge('calendar',540,540,0.02,80)+ch('DEPUIS JANVIER 2027',760,0.3,None,WHITE,52)+stamp('PROMETTRE NE SUFFIT PLUS',540,1000,2.6,RED,-4,50),'Il faut vraiment déclarer')
    PL(7,bgv()+badge('house',540,540,0.02,80)+lab('SCI qui déclare déjà ses revenus',540,710,0.4,46,OFF)+ch('PAS CE FORMULAIRE',800,3.0,BEIGE,INK,54),'Sa déclaration annuelle suffit')
    PL(8,PH('SIGN',8962684,ch('VÉRIFIE AVANT MAI',430,0.1,BEIGE,INK,56)),'Fais le point sur ta situation','real')
elif K=='srt16':
    HK='Tu passes du temps à Londres ? Tu peux devenir résident fiscal britannique bien avant 183 jours'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'LRAI',30021788)
    PL(1,bgv()+B('183 JOURS',720,0.3,190,RED)+flash(0.3,0.4)+lab('résident automatiquement',540,930,2.3,48),'Le seuil que tout le monde connaît')
    PL(2,bgv()+duo('landmark','Le fisc','user','Tes liens',0.02),'En dessous, il regarde autre chose')
    PL(3,bgv()+rows([('1','Ta famille',0.05),('2','Ton travail',0.6),('3','Ton logement',1.1)],560),'Les liens avec le pays')
    PL(4,bgv()+two('Plus de liens','Moins de jours autorisés',0.05,0.8),'Tout se joue sur l’équilibre')
    PL(5,bgv()+lab('Moins de',540,540,1.0,50,OFF)+B('16 JOURS',780,1.5,220,BEIGE)+flash(1.5,0.4)+lab('en principe, non-résident',540,960,2.6,46),'Le seuil le plus sûr')
    PL(6,bgv()+lab('Moins de',540,540,0.05,50,OFF)+B('46 JOURS',780,0.4,220)+flash(0.4,0.4)+lab('si non-résident les 3 années d’avant',540,960,1.5,44),'Un seuil plus large existe')
    PL(7,bgv()+badge('calendar',540,540,0.02,80)+ch('DU 6 AVRIL AU 5 AVRIL',760,1.9,BEIGE,INK,52),'L’année fiscale britannique')
    PL(8,PH('REGE',9825919,ch('COMPTE TES JOURS',430,0.1,BEIGE,INK,56)),'Et fais le test en ligne officiel','real')
elif K=='disq':
    HK='Tu diriges une LTD anglaise ? Si tu négliges tes obligations, tu peux être interdit de diriger pendant 15 ans'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'STRE',13801830)
    PL(1,bgv()+lab('Maximum',540,540,0.05,48,OFF)+B('15 ANS',780,0.1,270,RED)+flash(0.1,0.4),'La durée de l’interdiction')
    PL(2,bgv()+badge('file-text',540,560,0.02,80)+ch('COMPTES NON ENVOYÉS',780,0.4,RED,WHITE,52),'Première faute possible')
    PL(3,bgv()+two('Impôts non payés','Comptabilité mal tenue',0.2,1.5),'D’autres fautes sur la liste')
    PL(4,bgv()+duo('landmark','Argent de la société','user','Toi',0.02)+lab('à éviter',540,1080,1.8,52,RED),'La société n’est pas ton portefeuille')
    PL(5,bgv()+two('Créer une société','Diriger une société',0.7,1.4)+stamp('INTERDIT',540,1080,2.2,RED,-6,72),'Au Royaume-Uni')
    PL(6,bgv()+badge('user',540,560,0.02,80)+ch('TON NOM EN LIGNE',780,0.2,RED,WHITE,56),'Tout le monde peut le voir')
    PL(7,bgv()+lab('Si tu ne respectes pas l’interdiction',540,540,0.1,44,OFF)+B('2 ANS',780,2.0,270,RED)+flash(2.0,0.4)+lab('de prison, au maximum',540,980,2.4,46),'Le risque devient pénal')
    PL(8,PH('NIGH',8382291,ch('METS TOUT À JOUR',430,0.1,BEIGE,INK,56)),'Vérifie ta société aujourd’hui','real')
elif K=='ibane':
    HK='On refuse ton IBAN parce qu’il ne commence pas par FR ? En Europe, c’est interdit'
    HOOK(HK,EUMAPH([(4.35,50.85),(13.4,52.5)]),'CONF',7534389)
    PL(1,bgv()+rows([('LT','Lituanie',0.3),('BE','Belgique',0.9),('DE','Allemagne',1.5)],560),'La même règle pour tous')
    PL(2,bgv()+rows([('1','Ton opérateur',0.1),('2','Ton assurance',0.7),('3','Un service public',1.2)],560),'Ils doivent accepter un IBAN européen')
    PL(3,bgv()+two('Virement en euros','Prélèvement en euros',0.1,0.9),'Les deux sont concernés')
    PL(4,bgv()+badge('landmark',540,560,0.02,80)+ch('DISCRIMINATION À L’IBAN',780,0.7,RED,WHITE,48),'C’est le nom de cette pratique')
    PL(5,bgv()+lab('Pour une société, jusqu’à',540,540,0.05,46,OFF)+B('375 000 €',780,1.6,190,RED)+flash(1.6,0.4)+lab('d’amende',540,940,2.4,48),'Ce que risque le professionnel')
    PL(6,bgv()+badge('mail',540,560,0.02,80)+ch('UN REFUS PAR ÉCRIT',780,0.3,BEIGE,INK,56),'C’est ta preuve')
    PL(7,bgv()+badge('file-text',540,560,0.02,80)+ch('SIGNALCONSO',780,0.9,BEIGE,INK,64),'Signale le refus en ligne')
    PL(8,PH('CARD',7534801,ch('GARDE UN 2E COMPTE',430,0.3,BEIGE,INK,54)),'Au cas où l’un des deux bloque','real')
elif K=='caf92':
    HK='Tu touches le RSA ou la prime d’activité, et tu pars souvent à l’étranger ? Au-delà de 92 jours par an, tu peux les perdre'
    HOOK(HK,FR(),'WALK',35150096)
    PL(1,bgv()+badge('house',540,560,0.02,80)+ch('RÉSIDENCE PRINCIPALE',780,1.2,BEIGE,INK,52),'Elle doit rester en France')
    PL(2,bgv()+lab('En France, plus de',540,540,0.05,46,OFF)+B('9 MOIS',780,0.4,260,BEIGE)+flash(0.4,0.4)+lab('par an',540,970,0.9,48),'La présence demandée')
    PL(3,bgv()+rows([('+','Un week-end',0.1),('+','Un mois',0.5),('+','Des vacances',0.9)],560),'Tous les séjours s’additionnent')
    PL(4,bgv()+two('Départ : absent','Retour : présent',0.2,1.7),'Comment compter tes jours')
    PL(5,bgv()+lab('Aides au logement',540,540,0.1,46,OFF)+B('122 JOURS',780,1.9,190)+flash(1.9,0.4),'Une autre limite d’absence')
    PL(6,bgv()+lab('Caf pas prévenue ?',540,560,0.05,48,OFF)+stamp('À REMBOURSER',540,800,1.4,RED,-6,80),'Tu peux devoir rendre l’argent')
    PL(7,bgv()+badge('file-text',540,560,0.02,80)+ch('SALARIÉ DÉTACHÉ',780,1.8,BEIGE,INK,56),'Des exceptions existent')
    PL(8,PH('PHON',5951328,ch('PRÉVIENS TA CAF',430,0.8,BEIGE,INK,58)),'Avant de partir, avec tes dates','real')
elif K=='demen':
    HK='Tu rentres vivre en France après Dubaï ou Bali ? Tes meubles peuvent entrer sans droits de douane. Mais il y a 5 conditions'
    HOOK(HK,WORLD(55.3,25.2,'Dubaï',207,0.6),'BOXE',4568693)
    N1=lambda n,t,s,a,c=None: bgv()+B(n,540,0.05,200,BEIGE)+B(t,800,a,200,WHITE)+flash(a,0.4)+lab(s,540,970,a+0.4,44)
    PL(1,N1('1','1 AN','de vie hors de l’Union européenne',1.0),'Première condition')
    PL(2,bgv()+B('2',540,0.05,200,BEIGE)+ch('RÉSIDENCE PRINCIPALE',780,0.9,None,WHITE,52)+lab('pas une maison de vacances',540,960,2.2,46),'Deuxième condition')
    PL(3,N1('3','6 MOIS','que ces biens sont à toi',1.3),'Troisième condition')
    PL(4,N1('4','12 MOIS','pour les faire arriver',1.0),'Quatrième condition')
    PL(5,N1('5','1 AN','sans les vendre ni les louer',2.2),'Cinquième condition')
    PL(6,bgv()+badge('car',540,560,0.02,80)+ch('TA VOITURE AUSSI',780,0.3,BEIGE,INK,56),'Si elle est personnelle')
    PL(7,bgv()+rows([('1','Alcool',0.3),('2','Tabac',0.8),('3','Stock professionnel',1.4)],520)+stamp('EXCLU',540,1110,2.0,RED,-6,72),'Ce qui n’en profite pas')
    PL(8,PH('VANM',7464689,ch('INVENTAIRE SIGNÉ',430,0.3,BEIGE,INK,56)),'2 exemplaires, avant le départ','real')
elif K=='rett':
    HK='Tu es salarié à Dubaï ? Ces années peuvent ne pas compter du tout pour ta retraite française'
    HOOK(HK,WORLD(55.3,25.2,'Dubaï',207,0.6),'SENI',69752071)
    PL(1,bgv()+duo('landmark','France','landmark','Émirats',0.02,700,False)+stamp('PAS D’ACCORD',540,1020,1.4,RED,-6,76),'Aucun accord de sécurité sociale')
    PL(2,bgv()+two('Thaïlande','Indonésie',0.5,1.4),'Là non plus, pas d’accord')
    PL(3,bgv()+badge('landmark',540,560,0.02,80)+ch('TRIMESTRES FRANÇAIS',780,1.2,BEIGE,INK,52)+lab('et rien d’autre',540,950,2.0,46),'Ce que la France regarde')
    PL(4,bgv()+gauge(82,1.0,'140 trimestres sur 170',700)+stamp('RETRAITE RÉDUITE',540,1010,3.4,RED,-6,66),'Il manque 30 trimestres')
    PL(5,EUMAPX([(4.9,52.4),(-3.7,40.4),(12.5,41.9)],T[6]-T[5]),'En Europe, les périodes comptent')
    PL(6,bgv()+badge('user',540,540,0.02,80)+ch('COTISER VOLONTAIREMENT',760,1.0,BEIGE,INK,50)+lab('Caisse des Français de l’étranger',540,930,2.0,46),'La solution qui existe')
    PL(7,bgv()+lab('Les années déjà passées',540,560,0.1,48,OFF)+stamp('PAS RATTRAPÉES',540,800,0.9,RED,-6,76),'Il faut s’y prendre tôt')
    PL(8,PH('CPLS',6975208,ch('RELEVÉ DE CARRIÈRE',430,0.4,BEIGE,INK,54)),'À vérifier avant de partir','real')
elif K=='apos':
    HK='Tu pars vivre à l’étranger avec tes papiers français ? Sans un cachet officiel, ils peuvent être refusés'
    HOOK(HK,FR(),'STAM',7654118)
    PL(1,bgv()+two('Apostille','Légalisation',0.7,1.9),'Le bon cachet dépend du pays')
    PL(2,bgv()+badge('file-text',540,560,0.02,80)+ch('SIGNATURE VÉRIFIÉE',780,0.5,BEIGE,INK,54),'Ce que prouve ce cachet')
    PL(3,bgv()+rows([('1','Acte de naissance',0.05),('2','Jugement',1.1),('3','Diplôme',1.8)],560),'Exemples de papiers concernés')
    PL(4,bgv()+badge('landmark',540,560,0.02,80)+ch('CHEZ LES NOTAIRES',780,1.3,BEIGE,INK,56),'Depuis 2025')
    PL(5,bgv()+lab('Par document, hors taxes',540,540,0.1,46,OFF)+B('10 €',780,0.5,280)+flash(0.5,0.4)+lab('délai normal',540,980,2.2,48),'Le prix de base')
    PL(6,bgv()+lab('En 24 heures',540,540,0.05,48,OFF)+B('20 €',780,0.7,280,BEIGE)+flash(0.7,0.4)+lab('hors taxes',540,980,0.9,46),'Le prix si tu es pressé')
    PL(7,EUMAPX([(-3.7,40.4),(-9.14,38.72),(12.5,41.9)],T[8]-T[7]),'Acte de naissance : dispensé dans l’UE')
    PL(8,PH('SEAL',6358834,ch('FAIS-LE AVANT',430,1.2,BEIGE,INK,60)),'Vérifie la règle de ton pays','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
