# Shorts actu du 25/12/2026. Usage : python3 gen13.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm13.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
if K=='rbef':
    HK='Tu as une société en France ? Une déclaration oubliée peut te coûter 200 000 € d’amende'
    HOOK(HK,FR(),'SIGN',8730852)
    PL(1,bgv()+badge('file-text',540,540,0.02,80)+ch('BÉNÉFICIAIRES EFFECTIFS',760,0.3,BEIGE,INK,46),'La déclaration des bénéficiaires effectifs')
    PL(2,bgv()+two('Qui possède la société','Qui la contrôle',0.5,1.5),'Qui est vraiment derrière ta société')
    PL(3,bgv()+lab('Capital ou droits de vote, plus de',540,540,0.05,44,OFF)+B('25 %',780,1.6,320,BEIGE)+flash(1.6,0.4),'Toute personne au-dessus de 25 %')
    PL(4,bgv()+badge('calendar',540,540,0.02,80)+B('28 MAI 2026',780,0.4,150)+lab('des amendes bien plus lourdes',540,930,2.2,46),'Les amendes ont fortement augmenté')
    PL(5,bgv()+lab('Avant : 7 500 €',540,540,0.9,50,OFF)+B('200 000 €',780,3.0,200,RED)+flash(3.0,0.4)+lab('pour le représentant légal',540,960,0.1,46),'L’amende du représentant légal')
    PL(6,bgv()+lab('Pour la société, jusqu’à',540,540,0.05,46,OFF)+B('1 000 000 €',780,1.0,170,RED)+flash(1.0,0.4),'Jusqu’à 1 million d’euros')
    PL(7,bgv()+badge('house',540,540,0.05,80)+B('30 JOURS',780,1.3,210,BEIGE)+flash(1.3,0.4)+lab('pour signaler un changement',540,960,1.8,46),'Tu as déménagé ? 30 jours pour le dire')
    PL(8,PH('PAPR',36808678,ch('VÉRIFIE LA TIENNE',1110,0.3,BEIGE,INK,54)),'La déclaration doit rester à jour','real')
elif K=='clot':
    HK='Ta banque peut fermer ton compte perso, même s’il fonctionne bien. Et elle n’a pas à te dire pourquoi'
    HOOK(HK,FR(),'BANK',35289992)
    PL(1,bgv()+badge('file-text',540,560,0.02,80)+ch('PAR ÉCRIT',780,0.3,BEIGE,INK,60),'Mais elle doit te prévenir')
    PL(2,bgv()+lab('Avant la fermeture, au moins',540,540,0.02,44,OFF)+B('2 MOIS',780,0.6,260,BEIGE)+flash(0.6,0.4),'2 mois de préavis minimum')
    PL(3,bgv()+badge('landmark',540,560,0.02,80)+stamp('PAS CONTESTABLE',540,840,0.7,RED,-6,64),'Tu ne peux pas contester la fermeture')
    PL(4,bgv()+two('Délai non respecté','Demande un dédommagement',0.5,2.0),'Réclame par écrit à ta banque')
    PL(5,bgv()+duo('user','Toi','landmark','Médiateur bancaire'),'En cas de refus : le médiateur bancaire')
    PL(6,bgv()+lab('Frais de fermeture',540,540,0.05,46,OFF)+B('0 €',780,0.4,300,BEIGE)+flash(0.4,0.4)+lab('et ton argent t’est rendu',540,1000,1.4,46),'La fermeture est gratuite')
    PL(7,bgv()+lab('Après la fermeture',540,540,0.05,46,OFF)+B('13 MOIS',780,0.3,240,BEIGE)+flash(0.3,0.4)+lab('d’alertes sur l’ancien compte',540,970,1.4,44),'Elle te signale les opérations reçues')
    PL(8,PH('PHON',5386549,ch('UN DEUXIÈME COMPTE',1110,0.2,BEIGE,INK,50)),'Avant d’en avoir besoin','real')
elif K=='ukva':
    HK='Ta LTD anglaise grossit ? Au-delà de 90 000 £ de ventes taxables, la TVA devient obligatoire'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'BIGB',37819359)
    PL(1,bgv()+lab('Le seuil se calcule sur les',540,540,0.05,44,OFF)+B('12 DERNIERS MOIS',780,0.8,130,BEIGE)+flash(0.8,0.4)+lab('pas sur l’année civile',540,930,1.9,46),'Un calcul à refaire chaque mois')
    PL(2,bgv()+lab('Pour t’inscrire',540,540,0.05,46,OFF)+B('30 JOURS',780,0.4,220,RED)+flash(0.4,0.4)+lab('après la fin du mois du dépassement',540,960,0.9,42),'30 jours pour t’inscrire')
    PL(3,bgv()+badge('calendar',540,540,0.05,80)+ch('DANS LES 30 JOURS',760,1.0,BEIGE,INK,52)+lab('dépassement prévu : inscris-toi aussi',540,930,2.4,42),'Même règle si tu prévois de dépasser')
    PL(4,bgv()+badge('store',540,540,0.02,80)+ch('VENTES HORS CHAMP',760,0.2,None,WHITE,50)+stamp('NON COMPTÉES',540,960,1.7,GREEN,-6,66),'Elles ne comptent pas dans le seuil')
    PL(5,bgv()+two('Toi hors du Royaume-Uni','Ton entreprise aussi',0.4,1.2)+stamp('PAS DE SEUIL',540,1020,2.4,RED,-6,72),'Hors du Royaume-Uni, tout change')
    PL(6,bgv()+badge('store',540,540,0.02,80)+B('1RE VENTE',780,1.1,200,RED)+flash(1.1,0.4)+lab('au Royaume-Uni',540,950,1.6,46),'Inscription dès la première vente')
    PL(7,bgv()+ch('INSCRIPTION EN RETARD',560,0.05,RED,WHITE,48)+lab('Tu dois la TVA sur tes ventes',540,760,1.0,46)+lab('depuis la date où tu devais t’inscrire',540,850,1.8,42,OFF),'La TVA est due rétroactivement')
    PL(8,PH('RECP',7680747,ch('REFAIS TON CALCUL',430,0.2,BEIGE,INK,52)),'Tes 12 derniers mois, chaque mois','real')
elif K=='cfex':
    HK='Tu pars vivre à l’étranger et tu veux garder une Sécu française ? Tu as 3 mois pour adhérer sans délai d’attente'
    HOOK(HK,FR(),'TRAV',6050133)
    PL(1,bgv()+badge('user',540,540,0.02,80)+lab('Caisse des Français',540,720,0.3,60,WHITE,900)+lab('de l’étranger',540,800,0.4,60,WHITE,900),'La Caisse des Français de l’étranger')
    PL(2,bgv()+two('Adhésion volontaire','Sans questionnaire de santé',0.2,1.2),'Tu choisis d’adhérer, ou pas')
    PL(3,bgv()+lab('Après ton départ, moins de',540,540,0.05,44,OFF)+B('3 MOIS',780,0.5,260,BEIGE)+flash(0.5,0.4)+stamp('PAS DE CARENCE',540,1010,1.9,GREEN,-6,60),'Adhère vite : pas de délai d’attente')
    PL(4,bgv()+badge('calendar',540,540,0.02,80)+ch('PLUS DE 3 MOIS ?',760,0.1,BEIGE,INK,52)+stamp('CARENCE',540,960,1.2,RED,-6,80),'Après 3 mois, un délai s’applique')
    PL(5,bgv()+rows([('3','mois, de 18 à 45 ans',0.1),('6','mois, au-delà',1.9)],600),'La durée dépend de ton âge')
    PL(6,bgv()+two('Tu cotises','Soins non remboursés',0.7,1.4),'Pendant la carence')
    PL(7,bgv()+lab('Si tu pars puis reviens',540,540,0.05,46,OFF)+B('1 AN',780,2.4,320,RED)+flash(2.4,0.4)+lab('de carence possible',540,1000,2.7,46),'Quitter puis revenir coûte du temps')
    PL(8,PH('DOCT',5327581,ch('COMPARE LES PRIX',1110,0.1,BEIGE,INK,54)),'Avant ton départ, pas après','real')
elif K=='radz':
    HK='Tu gardes une micro-entreprise vide, au cas où ? Après 2 ans sans chiffre d’affaires, elle peut être radiée d’office'
    HOOK(HK,FR(),'DESK',6893888)
    PL(1,bgv()+lab('Sans chiffre d’affaires pendant',540,540,0.05,44,OFF)+B('24 MOIS',780,0.6,240,RED)+flash(0.6,0.4)+lab('ou 8 trimestres de suite',540,970,1.7,46),'La règle des 24 mois')
    PL(2,bgv()+duo('landmark','L’Urssaf','store','Ta micro')+ch('RADIATION D’OFFICE',1010,0.9,RED,WHITE,50),'Tu n’as rien demandé')
    PL(3,bgv()+lab('Chiffre d’affaires déclaré',540,540,0.02,44,OFF)+B('0 €',780,0.3,300)+flash(0.3,0.4),'Même en déclarant zéro')
    PL(4,bgv()+badge('store',540,560,0.02,80)+stamp('PAS FERMÉE',540,840,1.0,RED,-6,84),'La radiation ne ferme pas l’entreprise')
    PL(5,bgv()+badge('file-text',540,540,0.05,80)+ch('CESSATION D’ACTIVITÉ',760,1.4,BEIGE,INK,50),'C’est à toi de la déclarer')
    PL(6,bgv()+two('Démarches fiscales','Démarches sociales',0.3,0.9),'Puis les dernières déclarations')
    PL(7,mapE(T[8]-T[7],badge('store',PX,PY,0.1,54)+pulse(PX,PY,0.3)+badge('user',*eu(-3.7,40.4),0.6,54,BEIGE,INK)),'Ne la laisse pas derrière toi')
    PL(8,PH('NOTE',6962993,ch('FERME-LA PROPREMENT',430,0.9,BEIGE,INK,50)),'Si tu ne t’en sers plus','real')
elif K=='etauk':
    HK='Tu vas à Londres voir ta banque ou tes clients ? Ton passeport français ne suffit plus'
    HOOK(HK,EUMAP([(2.35,48.86),(-0.12,51.5)]),'BUSL',18199132)
    PL(1,bgv()+badge('file-text',540,520,0.02,80)+B('ETA',780,1.7,320,BEIGE)+flash(1.7,0.4)+lab('autorisation de voyage électronique',540,1020,0.4,42),'Il te faut une autorisation : l’ETA')
    PL(2,bgv()+lab('Prix de la demande',540,540,0.02,46,OFF)+B('20 £',780,0.3,320,BEIGE)+flash(0.3,0.4)+lab('non remboursable',540,1010,1.0,46),'20 livres, sans remboursement')
    PL(3,bgv()+two('Souvent en 1 jour','Jusqu’à 3 jours ouvrés',0.5,1.8),'Le délai de réponse')
    PL(4,bgv()+badge('calendar',540,560,0.02,80)+ch('ATTENDS LA RÉPONSE',780,0.1,BEIGE,INK,50),'Ne pars pas sans la confirmation')
    PL(5,bgv()+lab('Durée de validité',540,540,0.05,46,OFF)+B('2 ANS',780,0.4,300)+flash(0.4,0.4)+lab('ou la fin de ton passeport',540,1000,1.2,46),'Valable 2 ans au maximum')
    PL(6,bgv()+rows([('1','Toi',0.2),('2','Ton associé',0.6),('3','Même un bébé',1.4)],560),'Une autorisation par personne')
    PL(7,bgv()+badge('user',540,540,0.02,80)+stamp('ENTRÉE NON GARANTIE',540,820,0.4,RED,-6,54),'Elle ne garantit pas l’entrée')
    PL(8,PH('KIOS',3943947,ch('LE SITE OFFICIEL : GOV.UK',430,0.4,BEIGE,INK,46)),'D’autres sites facturent plus cher','real')
elif K=='cfem':
    HK='Tu es en micro-entreprise, sans local ? Tu peux quand même devoir un impôt local'
    HOOK(HK,FR(),'BILL',5900133)
    PL(1,bgv()+B('CFE',700,0.4,340,BEIGE)+flash(0.4,0.4)+lab('cotisation foncière des entreprises',540,950,0.9,44),'Un impôt local pour les entreprises')
    PL(2,bgv()+two('Tu travailles chez toi','Ou chez tes clients',0.8,1.8),'Même sans local')
    PL(3,bgv()+lab('L’année de ta création',540,560,0.02,46,OFF)+stamp('EXONÉRÉ',540,800,0.7,GREEN,-6,92),'Rien à payer la première année')
    PL(4,bgv()+lab('Chiffre d’affaires jusqu’à',540,540,0.5,44,OFF)+B('5 000 €',780,3.0,240,BEIGE)+flash(3.0,0.4)+lab('exonéré aussi',540,970,3.4,46),'Pas de CFE sous ce seuil')
    PL(5,bgv()+two('Ta commune','Ton chiffre d’affaires',0.9,1.9),'Le montant change selon la ville')
    PL(6,bgv()+badge('file-text',540,540,0.05,80)+ch('PAS DE COURRIER',760,0.4,RED,WHITE,54)+lab('l’avis est dans ton compte en ligne',540,930,1.7,44),'Personne ne te prévient par la poste')
    PL(7,bgv()+badge('calendar',540,540,0.05,80)+B('15 DÉCEMBRE',780,1.4,150,RED)+flash(1.4,0.4)+lab('au plus tard, en général',540,930,1.9,46),'La date limite de paiement')
    PL(8,PH('LAPT',12902938,ch('REGARDE TON ESPACE PRO',1110,0.3,BEIGE,INK,46)),'Un avis t’attend peut-être','real')
elif K=='permi':
    HK='Tu vis en Espagne avec un permis français sans date de fin ? Au bout de 2 ans, tu dois le renouveler là-bas'
    HOOK(HK,FR(),'MADR',33381724)
    PL(1,bgv()+badge('file-text',540,540,0.02,80)+lab('Permis délivré',540,680,0.3,44,OFF)+B('AVANT 2013',830,1.2,170,BEIGE)+flash(1.2,0.4),'Les anciens permis sont concernés')
    PL(2,bgv()+lab('Permis voiture valable plus de',540,540,0.02,44,OFF)+B('15 ANS',780,1.4,280,BEIGE)+flash(1.4,0.4),'Et les permis de très longue durée')
    PL(3,bgv()+badge('house',540,560,0.02,80)+ch('DÈS TON INSTALLATION',780,0.3,BEIGE,INK,48),'Le délai part de ton installation')
    PL(4,bgv()+lab('Court séjour, moins de',540,540,0.05,46,OFF)+B('6 MOIS',780,0.7,260)+flash(0.7,0.4)+stamp('PERMIS FRANÇAIS OK',540,1010,2.0,GREEN,-6,54),'S’il est encore valide')
    PL(5,bgv()+badge('file-text',540,540,0.05,80)+ch('DROITS À CONDUIRE',760,2.0,BEIGE,INK,52)+lab('une attestation peut être demandée',540,930,0.8,44),'Le document à préparer')
    PL(6,bgv()+badge('landmark',540,540,0.05,80)+ch('MES POINTS PERMIS',760,1.8,BEIGE,INK,52)+lab('le site officiel français',540,930,1.0,46),'L’attestation se demande en ligne')
    PL(7,mapE(T[8]-T[7],''.join(badge('landmark',*eu(lo,la),0.1+0.2*j,44)+pulse(*eu(lo,la),0.3+0.2*j) for j,(lo,la) in enumerate(CAPS[1:]))),'Même délai de 2 ans ailleurs en Europe')
    PL(8,PH('WHEE',4391487,ch('REGARDE TON PERMIS',1110,0.2,BEIGE,INK,52)),'La date de fin est au dos','real')
elif K=='viesn':
    HK='Tu factures sans TVA une entreprise en Europe ? Si son numéro n’est pas valide, la TVA française peut s’appliquer'
    HOOK(HK,EUMAP(CAPS),'PARC',6169158)
    PL(1,bgv()+badge('store',540,540,0.05,80)+ch('NUMÉRO DE TVA',760,1.2,BEIGE,INK,56)+lab('propre à chaque pays',540,930,2.4,46),'Chaque pays a son format')
    PL(2,bgv()+lab('En France',540,540,0.02,46,OFF)+B('FR + 2 + SIREN',780,0.6,130,BEIGE)+flash(0.6,0.4)+lab('2 chiffres, puis ton numéro SIREN',540,930,1.4,44),'À quoi ressemble un numéro français')
    PL(3,bgv()+two('Vérifie le numéro','Envoie la facture',0.2,1.1),'Avant chaque vente')
    PL(4,bgv()+lab('Le service officiel en ligne',540,540,0.05,44,OFF)+B('VIES',780,1.9,320,BEIGE)+flash(1.9,0.4),'L’outil s’appelle VIES')
    PL(5,bgv()+stamp('NON VALIDE',540,560,0.5,RED,-6,80)+badge('file-text',540,790,1.6,70)+lab('Attestation de son fisc',540,940,2.0,46),'Ton client doit fournir une attestation')
    PL(6,bgv()+badge('file-text',540,540,0.05,80)+ch('AVEC TVA FRANÇAISE',760,1.6,RED,WHITE,50),'Pas d’attestation ? Tu factures la TVA')
    PL(7,bgv()+badge('file-text',540,560,0.02,80)+ch('GARDE LA PREUVE',780,0.1,BEIGE,INK,56),'À chaque vérification')
    PL(8,PH('DESK',8296949,ch('TES CLIENTS RÉGULIERS',1110,0.2,BEIGE,INK,48)),'Commence par eux, aujourd’hui','real')
elif K=='certa':
    HK='Tu es indépendant en France et tu pars en mission en Europe ? Ce certificat t’évite de cotiser là-bas'
    HOOK(HK,EUMAP(CAPS),'TOOL',8447736)
    PL(1,bgv()+B('A1',760,0.1,420,BEIGE)+flash(0.1,0.4),'Le certificat A1')
    PL(2,bgv()+duo('user','Toi','landmark','Sécu française'),'Tu restes rattaché à la France')
    PL(3,bgv()+lab('Durée maximum',540,540,0.02,46,OFF)+B('24 MOIS',780,0.7,240)+flash(0.7,0.4),'24 mois au maximum')
    PL(4,bgv()+lab('Déjà en activité en France depuis',540,540,0.02,42,OFF)+B('2 MOIS',780,1.0,260,BEIGE)+flash(1.0,0.4),'Au moins 2 mois d’activité')
    PL(5,bgv()+two('Activité gardée en France','Mission semblable',0.2,1.7),'Les autres conditions')
    PL(6,bgv()+duo('user','Toi','landmark','Pays de mission')+ch('TU COTISES LÀ-BAS',1010,1.8,RED,WHITE,50),'Sans ces conditions, en principe')
    PL(7,bgv()+badge('landmark',540,540,0.02,80)+ch('TON COMPTE URSSAF',760,0.8,BEIGE,INK,52),'La demande se fait en ligne')
    PL(8,PH('SUIT',16340997,ch('AVANT DE PARTIR',430,0.1,BEIGE,INK,56)),'Pas une fois sur place','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
