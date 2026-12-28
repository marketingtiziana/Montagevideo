# Shorts actu du 26/12/2026. Usage : python3 gen14.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm14.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
if K=='vtrep':
    HK='Un virement que tu n’as jamais autorisé part de ton compte ? Tu as 13 mois pour le contester. Mais parfois, seulement 70 jours'
    HOOK(HK,FR(),'WORR',7534380)
    PL(1,bgv()+duo('user','Toi','landmark','Banque qui reçoit',0.02),'Tout dépend de la banque qui reçoit')
    PL(2,bgv()+lab('Banque dans l’UE ou l’EEE',540,540,0.3,46,OFF)+B('13 MOIS',780,2.7,240,BEIGE)+flash(2.7,0.4)+lab('après la date du débit',540,970,3.2,46),'13 mois si elle est en Europe')
    PL(3,bgv()+lab('Banque ailleurs dans le monde',540,540,0.2,46,OFF)+B('70 JOURS',780,2.4,220,RED)+flash(2.4,0.4),'Hors d’Europe, le délai est très court')
    PL(4,bgv()+lab('Ton contrat peut l’allonger, jusqu’à',540,540,0.1,44,OFF)+B('120 JOURS',780,1.6,200)+flash(1.6,0.4)+lab('maximum',540,950,1.9,46),'120 jours au grand maximum')
    PL(5,bgv()+badge('file-text',540,560,0.02,80)+ch('ÉCRIS À TA BANQUE',780,0.5,BEIGE,INK,54),'La contestation se fait par courrier')
    PL(6,bgv()+stamp('REFUS',540,600,0.1,RED,-6,80)+badge('landmark',540,860,1.0,70)+lab('Médiateur bancaire',540,1010,1.3,46),'Si elle refuse : le médiateur')
    PL(7,bgv()+lab('Et ensuite, la justice pendant',540,540,0.1,46,OFF)+B('5 ANS',780,1.0,280,BEIGE)+flash(1.0,0.4)+lab('après l’opération',540,1000,1.6,46),'Le dernier recours')
    PL(8,PH('CARD',8937447,ch('OUVRE TON RELEVÉ',430,0.2,BEIGE,INK,54)),'Vérifie chaque virement, dès ce soir','real')
elif K=='colx':
    HK='Tu vends en ligne des produits envoyés de Chine ? Chaque petit colis peut te coûter 5 € de plus'
    HOOK(HK,WORLD(116.4,39.9,'Chine',0),'BOXS',6169674)
    PL(1,bgv()+badge('calendar',540,540,0.02,80)+B('1ER JUILLET 2026',780,0.5,130)+lab('un droit de douane fixe',540,920,2.3,46),'Un nouveau droit de douane européen')
    PL(2,bgv()+lab('Par catégorie d’article',540,540,0.4,46,OFF)+B('3 €',780,0.2,340,BEIGE)+flash(0.2,0.4)+lab('envois jusqu’à 150 €',540,1010,2.0,46),'3 € par catégorie d’article')
    PL(3,bgv()+lab('Depuis le 1er novembre 2026',540,540,0.1,46,OFF)+B('+ 2 €',780,1.4,320,RED)+flash(1.4,0.4)+lab('de frais de traitement',540,1010,1.9,46),'Des frais de traitement en plus')
    PL(4,bgv()+badge('package',540,560,0.02,80)+ch('SANS SEUIL DE VALEUR',780,0.6,BEIGE,INK,50),'Même sur un colis plus cher')
    PL(5,bgv()+two('Un tee-shirt : 5 €','Un jouet : 5 €',0.2,0.9)+B('10 €',1090,3.4,200,RED)+flash(3.4,0.4),'2 catégories dans le même colis')
    PL(6,bgv()+rows([('1','La plateforme',2.4),('2','Le vendeur',3.2),('3','Ou le transporteur',3.9)],560),'La douane ne réclame rien à ton client')
    PL(7,bgv()+badge('file-text',540,540,0.05,80)+ch('TVA À L’IMPORTATION',760,0.3,None,WHITE,50)+stamp('EN PLUS',540,960,1.8,RED,-6,84),'La TVA n’est pas dans ce calcul')
    PL(8,PH('CALC',35028998,ch('REFAIS TA MARGE',1110,0.3,BEIGE,INK,56)),'Produit par produit','real')
elif K=='pret5':
    HK='Un proche t’a prêté de l’argent ? Au-delà de 5 000 € sur l’année, tu dois le déclarer au fisc'
    HOOK(HK,FR(),'EURO',34862518)
    PL(1,bgv()+two('Même en famille','Même sans intérêts',0.1,1.0),'Aucune exception entre proches')
    PL(2,bgv()+two('Mars : 3 500 €','Juillet : 3 000 €',0.9,2.6)+B('6 500 €',1070,3.8,170,RED)+flash(3.8,0.4),'C’est le total de l’année qui compte')
    PL(3,bgv()+badge('user',540,540,0.02,80)+ch('L’EMPRUNTEUR D’ABORD',760,0.7,BEIGE,INK,50),'Tu as reçu l’argent : à toi de déclarer')
    PL(4,bgv()+duo('user','Toi : oubli','user','Le prêteur déclare'),'Sinon, c’est au prêteur de le faire')
    PL(5,bgv()+lab('Le prêt lui-même',540,560,0.3,46,OFF)+stamp('PAS IMPOSÉ',540,800,1.5,GREEN,-6,88),'Déclarer ne veut pas dire payer')
    PL(6,bgv()+badge('landmark',540,540,0.02,80)+ch('INTÉRÊTS IMPOSÉS',760,0.4,RED,WHITE,54)+lab('pour celui qui les reçoit',540,930,1.2,46),'Seuls les intérêts sont imposés')
    PL(7,bgv()+lab('Avec ta déclaration de revenus',540,540,0.2,46,OFF)+B('N° 2062',780,1.6,230,BEIGE)+flash(1.6,0.4),'Le formulaire à remplir')
    PL(8,PH('HAND',9017746,ch('METS-LE PAR ÉCRIT',1110,0.1,BEIGE,INK,54)),'Et garde la preuve du virement','real')
elif K=='adrs':
    HK='Ta LTD anglaise utilise une simple boîte postale comme adresse ? Elle peut être radiée du registre'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'POST',18111489)
    PL(1,bgv()+badge('house',540,540,0.02,80)+ch('ADRESSE PHYSIQUE',760,0.7,BEIGE,INK,54)+lab('au Royaume-Uni',540,930,1.5,46),'Une vraie adresse, sur place')
    PL(2,EUMAP([(-3.19,55.95)],T[3]-T[2]),'Société écossaise, adresse en Écosse')
    PL(3,bgv()+duo('mail','Courrier','user','Toi',0.02),'Le courrier doit vraiment te parvenir')
    PL(4,bgv()+badge('file-text',540,560,0.02,80)+ch('PREUVE DE REMISE',780,1.2,BEIGE,INK,54),'L’expéditeur doit pouvoir l’obtenir')
    PL(5,bgv()+badge('mail',540,540,0.02,80)+ch('BOÎTE POSTALE',760,0.1,None,WHITE,54)+stamp('REFUSÉE',540,970,1.4,RED,-6,88),'Elle ne suffit plus')
    PL(6,bgv()+duo('house','Ton adresse','landmark','Adresse du registre'),'Le registre la remplace d’office')
    PL(7,bgv()+lab('Pour donner une bonne adresse',540,540,0.1,46,OFF)+B('28 JOURS',780,0.5,220,RED)+flash(0.5,0.4)+lab('sinon, la radiation peut commencer',540,960,2.7,42),'28 jours pour corriger')
    PL(8,PH('REDB',2812166,ch('POSE LA QUESTION',1160,0.1,BEIGE,INK,54)),'Ton prestataire respecte-t-il ces règles ?','real')
elif K=='recla':
    HK='Tu as payé trop d’impôt en France ? Tu peux encore réclamer. Mais il y a une date limite'
    HOOK(HK,FR(),'TAXE',8970301)
    PL(1,bgv()+badge('calendar',540,540,0.02,80)+B('31 DÉCEMBRE',780,0.9,160,BEIGE)+flash(0.9,0.4)+lab('de la 2e année qui suit',540,930,1.9,46),'Pour l’impôt sur le revenu')
    PL(2,bgv()+badge('file-text',540,540,0.05,80)+lab('Impôt mis en recouvrement en',540,700,0.7,44,OFF)+B('2026',860,1.8,240),'Prenons un exemple')
    PL(3,bgv()+lab('Tu peux réclamer jusqu’au',540,540,0.05,46,OFF)+B('31/12/2028',780,0.9,170,BEIGE)+flash(0.9,0.4),'Il te reste jusqu’à fin 2028')
    PL(4,bgv()+badge('house',540,540,0.05,80)+ch('RÉSIDENCE SECONDAIRE',760,0.7,None,WHITE,48)+stamp('1 AN DE MOINS',540,970,2.0,RED,-6,72),'Taxe d’habitation : délai plus court')
    PL(5,bgv()+badge('mail',540,560,0.02,80)+ch('MESSAGERIE SÉCURISÉE',780,1.1,BEIGE,INK,48),'La demande se fait en ligne')
    PL(6,bgv()+lab('Pour traiter ta demande',540,540,0.02,46,OFF)+B('6 MOIS',780,0.4,260)+flash(0.4,0.4),'Le délai du fisc')
    PL(7,bgv()+two('Réclame','Demande le sursis',0.2,2.4),'Réclamer ne dispense pas de payer')
    PL(8,PH('ENVE',6963849,ch('RELIS TES AVIS',1160,0.2,BEIGE,INK,56)),'Ligne par ligne','real')
elif K=='regue':
    HK='Tu t’installes en Espagne pour plus de 3 mois ? Tu as une inscription obligatoire à faire. Même en étant européen'
    HOOK(HK,FR(),'VALE',17573938)
    PL(1,bgv()+badge('file-text',540,540,0.02,80)+lab('Registre central',540,720,0.4,60,WHITE,900)+lab('des étrangers',540,800,0.6,60,WHITE,900),'Le registre central des étrangers')
    PL(2,bgv()+lab('À partir de ton entrée',540,540,0.7,46,OFF)+B('3 MOIS',780,0.2,270,RED)+flash(0.2,0.4),'Le compte à rebours commence')
    PL(3,bgv()+two('Bureau des étrangers','Ou commissariat',1.2,2.4),'Tu y vas en personne')
    PL(4,bgv()+rows([('1','Passeport ou carte d’identité',0.4),('2','Formulaire EX18',2.3),('3','Taxe 790 payée',3.6)],560),'Les papiers à apporter')
    PL(5,bgv()+badge('file-text',540,560,0.02,80)+ch('TES JUSTIFICATIFS',780,0.3,BEIGE,INK,54),'Tu prouves que tu remplis les conditions')
    PL(6,bgv()+badge('user',540,540,0.02,80)+ch('REMIS TOUT DE SUITE',760,0.5,GREEN,INK,50)+lab('avec ton numéro d’étranger',540,930,1.6,46),'Le certificat est immédiat')
    PL(7,bgv()+lab('Résidence légale pendant',540,540,0.05,46,OFF)+B('5 ANS',780,0.4,290,BEIGE)+flash(0.4,0.4)+lab('certificat permanent possible',540,1000,2.0,44),'Après 5 ans, une autre étape')
    PL(8,PH('PASS',5405596,ch('DÈS TON ARRIVÉE',1160,0.1,BEIGE,INK,56)),'Prends vite ton rendez-vous','real')
elif K=='ctpa':
    HK='Tu as une LTD anglaise ? Ton impôt est dû avant même la date limite de ta déclaration'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'LOND',9344380)
    PL(1,bgv()+badge('mail',540,560,0.02,80)+stamp('PAS DE FACTURE',540,840,1.3,RED,-6,70),'Personne ne t’enverra la note')
    PL(2,bgv()+rows([('1','Calculer',0.5),('2','Déclarer',1.1),('3','Payer',1.8)],560),'Tout repose sur la société')
    PL(3,bgv()+lab('Payer l’impôt',540,540,0.05,46,OFF)+B('9 MOIS + 1 JOUR',780,0.8,130,RED)+flash(0.8,0.4)+lab('après la fin de la période comptable',540,930,1.7,42),'La première date, c’est le paiement')
    PL(4,bgv()+lab('Envoyer la déclaration',540,540,0.02,46,OFF)+B('12 MOIS',780,0.5,240,BEIGE)+flash(0.5,0.4),'La déclaration vient ensuite')
    PL(5,bgv()+two('9 mois + 1 jour : payer','12 mois : déclarer',0.1,0.8),'Beaucoup oublient la première date')
    PL(6,bgv()+rows([('1','1 jour de retard : 200 £',0.6),('2','3 mois : encore 200 £',2.6)],600),'Déclaration en retard')
    PL(7,bgv()+badge('file-text',540,540,0.02,80)+ch('MÊME EN PERTE',760,0.2,BEIGE,INK,58)+lab('si on te demande une déclaration',540,930,1.2,44),'Tu dois quand même l’envoyer')
    PL(8,PH('NOTB',34862446,ch('NOTE LES 2 DATES',1110,0.1,BEIGE,INK,56)),'Dans ton agenda, dès aujourd’hui','real')
elif K=='plaq':
    HK='Tu vis en Espagne et tu roules encore avec ta plaque française ? Tu risques une amende'
    HOOK(HK,FR(),'CARR',1410034)
    PL(1,bgv()+badge('car',540,540,0.02,80)+ch('NOUVELLE PLAQUE',760,1.5,BEIGE,INK,56)+lab('si tu t’installes pour de bon',540,930,0.4,46),'Ta voiture change aussi de pays')
    PL(2,EUMAPF(CAPS[1:]),'Partout dans l’UE, avec des délais différents')
    PL(3,bgv()+badge('car',540,560,0.02,80)+ch('CONTRÔLE TECHNIQUE ESPAGNOL',780,1.1,BEIGE,INK,46),'La première étape en Espagne')
    PL(4,bgv()+badge('file-text',540,540,0.05,80)+ch('CERTIFICAT DE CONFORMITÉ',760,0.5,BEIGE,INK,46)+lab('européen',540,920,1.4,46),'Le document à demander au constructeur')
    PL(5,bgv()+badge('landmark',540,560,0.02,80)+ch('TAXES À RÉGLER',780,0.7,RED,WHITE,56),'Avant d’obtenir la nouvelle plaque')
    PL(6,bgv()+lab('Seulement de passage',540,560,0.05,46,OFF)+stamp('PLAQUE FRANÇAISE OK',540,800,1.3,GREEN,-6,56),'Si ta résidence reste en France')
    PL(7,bgv()+duo('user','Toi','file-text','Preuve de résidence'),'En cas de contrôle, à toi de prouver')
    PL(8,PH('ROAD',26775523,ch('PRÉPARE TES PAPIERS',430,0.1,BEIGE,INK,52)),'Avant ton départ','real')
elif K=='diss':
    HK='Tu pars vivre à l’étranger et tu veux fermer ta société française ? Arrêter de facturer ne suffit pas'
    HOOK(HK,FR(),'CLOS',36677716)
    PL(1,bgv()+rows([('1','Dissolution',0.8),('2','Liquidation',1.5),('3','Radiation',2.2)],560),'3 étapes, dans cet ordre')
    PL(2,bgv()+two('Tu décides la dissolution','Tu nommes un liquidateur',0.4,1.8),'Première étape')
    PL(3,bgv()+badge('user',540,560,0.02,80)+ch('LE DIRIGEANT',780,0.4,BEIGE,INK,58),'Le liquidateur, ça peut être toi')
    PL(4,bgv()+lab('Pour déclarer la dissolution',540,540,0.05,46,OFF)+B('1 MOIS',780,0.3,270,RED)+flash(0.3,0.4)+lab('avec une annonce légale',540,980,2.0,46),'1 mois pour la déclarer')
    PL(5,bgv()+two('Vendre ce qui reste','Payer les dettes',0.3,1.2),'La liquidation')
    PL(6,bgv()+two('Derniers comptes','Dernières déclarations',0.5,1.7),'La fermeture se termine au fisc')
    PL(7,bgv()+lab('Tout doit être bouclé en',540,540,0.02,46,OFF)+B('3 ANS',780,0.9,290)+flash(0.9,0.4)+lab('maximum',540,1000,1.3,46),'Le délai pour finir')
    PL(8,PH('MOVE',7843987,ch('AVANT DE PARTIR',430,0.7,BEIGE,INK,56)),'Pas depuis l’autre bout du monde','real')
elif K=='chqi':
    HK='Un seul chèque sans provision, et tu peux être interdit de chèques pendant 5 ans. Dans toutes tes banques'
    HOOK(HK,FR(),'CHEQ',6862457)
    PL(1,bgv()+two('Avertissement de la banque','Pas de régularisation',1.7,0.6),'L’interdiction n’est pas immédiate')
    PL(2,bgv()+duo('user','Ton nom','landmark','Banque de France'),'Inscrit au fichier central des chèques')
    PL(3,bgv()+badge('landmark',540,560,0.02,80)+ch('TOUTES LES BANQUES',780,0.3,RED,WHITE,52),'Elles peuvent toutes le consulter')
    PL(4,bgv()+badge('file-text',540,560,0.02,80)+ch('CHÉQUIERS À RENDRE',780,0.1,BEIGE,INK,52),'Tous, sans exception')
    PL(5,bgv()+two('Plafonds réduits','Compte fermé',0.6,1.6),'Ce que ta banque peut faire aussi')
    PL(6,bgv()+duo('user','L’autre titulaire','user','Toi, bloqué aussi',0.05,760,True),'Attention au compte joint')
    PL(7,bgv()+badge('calendar',540,540,0.02,80)+lab('Chèques régularisés',540,700,0.5,46,OFF)+stamp('LEVÉE AVANT 5 ANS',540,900,2.2,GREEN,-6,60),'Régularise pour en sortir plus vite')
    PL(8,PH('PHON',7534630,ch('VÉRIFIE TON SOLDE',1160,0.1,BEIGE,INK,54)),'Un vieux chèque peut encore passer','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
