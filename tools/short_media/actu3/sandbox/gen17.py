# Shorts actu du 29/12/2026. Usage : python3 gen17.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm17.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
if K=='vot27':
    HK='Tu vis à l’étranger et tu veux voter à la présidentielle ? Tu as jusqu’au 5 mars pour t’inscrire'
    HOOK(HK,FR(),'MAIR',35363397)
    PL(1,bgv()+lab('Date limite d’inscription',540,540,0.05,46,OFF)+B('5 MARS',780,0.7,230,BEIGE)+flash(0.7,0.4)+lab('2027',540,960,1.4,54),'Après, c’est en principe trop tard')
    PL(2,bgv()+badge('landmark',540,560,0.02,80)+ch('LISTE DU CONSULAT',780,1.6,BEIGE,INK,56),'Pour voter depuis ton pays')
    PL(3,bgv()+duo('landmark','Consulat','landmark','Commune',0.02,700,False)+stamp('PAS LES DEUX',540,1020,1.8,RED,-6,76),'Une seule liste électorale')
    PL(4,bgv()+badge('user',540,560,0.02,80)+ch('RETIRÉ DE TA COMMUNE',780,1.2,None,WHITE,50),'Si tu t’inscris au consulat')
    PL(5,bgv()+badge('smartphone',540,560,0.02,80)+ch('EN LIGNE',780,0.5,BEIGE,INK,64)+lab('Registre des Français établis hors de France',540,960,1.5,40),'La démarche à distance')
    PL(6,bgv()+two('Pièce d’identité','Justificatif de domicile',1.4,2.4),'Ou directement au consulat')
    PL(7,bgv()+badge('search',540,560,0.02,80)+ch('SERVICE-PUBLIC.GOUV.FR',780,2.4,BEIGE,INK,48),'Vérifie où tu es inscrit')
    PL(8,PH('ENVE',7319305,ch('FAIS-LE CETTE SEMAINE',430,0.1,BEIGE,INK,52)),'Pas le 4 mars au soir','real')
elif K=='platf':
    HK='Tu es en micro-entreprise et tu passes par une plateforme ? Depuis janvier, elle doit prélever tes cotisations avant de te payer'
    HOOK(HK,FR(),'RIDE',17364662)
    PL(1,bgv()+badge('calendar',540,540,0.02,80)+ch('1ER JANVIER 2027',760,0.8,BEIGE,INK,58),'La date d’entrée en vigueur')
    PL(2,bgv()+duo('smartphone','Plateforme','landmark','Urssaf',0.02),'Elle calcule et verse tes cotisations')
    PL(3,bgv()+two('Tu reçois moins','Rien à payer après',0.2,1.6),'Ce qui change sur ton compte')
    PL(4,bgv()+badge('file-text',540,560,0.02,80)+ch('DÉCLARÉ TOUS LES MOIS',780,1.0,BEIGE,INK,50),'Ton chiffre d’affaires part à l’Urssaf')
    PL(5,bgv()+two('Toi : par trimestre','Elle : chaque mois',0.4,1.3),'Même si tu avais choisi autrement')
    PL(6,bgv()+badge('user',540,560,0.02,80)+lab('Clients hors plateforme',540,720,0.3,46,OFF)+ch('C’EST À TOI DE DÉCLARER',810,1.6,RED,WHITE,48),'Ne les oublie pas')
    PL(7,bgv()+badge('file-text',540,560,0.02,80)+ch('ATTESTATION DE L’URSSAF',780,2.4,BEIGE,INK,48)+lab('demandée par France Travail',540,960,3.0,44),'Si tu touches le chômage')
    PL(8,PH('PHOR',13431999,ch('VÉRIFIE LES MONTANTS',430,1.2,BEIGE,INK,52)),'Regarde tes prochains versements','real')
elif K=='ape27':
    HK='Tu as une entreprise en France ? Son code d’activité a changé depuis janvier. Et s’il est faux, c’est à toi de le signaler'
    HOOK(HK,FR(),'DESK',8297022)
    PL(1,bgv()+B('CODE APE',740,0.3,170,BEIGE)+flash(0.3,0.4),'Le code de ton activité principale')
    PL(2,bgv()+badge('calendar',540,540,0.02,80)+lab('1er janvier 2027',540,710,0.3,48,OFF)+ch('NOUVEAU CODE POUR TOUS',800,2.0,BEIGE,INK,48),'Toutes les entreprises')
    PL(3,bgv()+two('Micro-entreprises aussi','Même activité, nouveau code',0.1,1.6),'Personne n’y échappe')
    PL(4,bgv()+duo('landmark','L’Insee','store','Ton entreprise',0.02),'Le code est attribué automatiquement')
    PL(5,bgv()+badge('check',540,560,0.02,80)+ch('AUCUNE OBLIGATION EN PLUS',780,1.0,BEIGE,INK,46),'La bonne nouvelle')
    PL(6,bgv()+duo('file-text','Ton code','store','Ton activité',0.02)+lab('ça doit correspondre',540,1070,0.9,48,BEIGE),'Le point à vérifier')
    PL(7,bgv()+badge('search',540,560,0.02,80)+ch('SIRENE.GOUV.FR',780,0.8,BEIGE,INK,60)+lab('avec ton numéro Siren',540,960,3.0,46),'Pour voir ton nouveau code')
    PL(8,PH('COMP',16129705,ch('DEMANDE UNE CORRECTION',430,0.9,BEIGE,INK,50)),'S’il ne correspond pas','real')
elif K=='av60':
    HK='Tu vis en France avec un compte à l’étranger jamais déclaré ? Si tu ne peux pas prouver d’où vient l’argent, il peut être taxé à 60 %'
    HOOK(HK,EUMAP([(6.13,49.61),(8.54,47.37)]),'NOIR',18568585)
    PL(1,bgv()+B('60 %',740,0.2,320,RED)+flash(0.2,0.4),'Comment on en arrive là')
    PL(2,bgv()+badge('file-x',540,540,0.02,80)+ch('COMPTE NON DÉCLARÉ',760,0.9,RED,WHITE,54)+lab('au moins une fois en 10 ans',540,930,2.2,46),'Le point de départ')
    PL(3,bgv()+duo('landmark','Le fisc','user','Toi',0.02),'Il demande d’où vient l’argent')
    PL(4,bgv()+lab('Pour répondre',540,540,0.05,48,OFF)+B('60 JOURS',780,0.4,210,BEIGE)+flash(0.4,0.4),'Le délai est court')
    PL(5,bgv()+two('Pas de réponse','Pas assez de preuves',0.1,0.9)+lab('traité comme une donation',540,1070,2.2,48,RED),'Ce qui déclenche la taxe')
    PL(6,bgv()+B('60 %',720,0.3,280,RED)+flash(0.3,0.4)+lab('du montant le plus élevé connu en 10 ans',540,950,1.4,42),'La base de calcul')
    PL(7,bgv()+lab('50 000 € sans justificatif',540,540,0.4,46,OFF)+B('30 000 €',780,2.9,210,RED)+flash(2.9,0.4)+lab('de droits à payer',540,960,3.4,46),'Un exemple simple')
    PL(8,PH('FOLD',6325886,ch('GARDE LES PREUVES',430,1.2,BEIGE,INK,56)),'Et déclare tes comptes','real')
elif K=='llc2':
    HK='Vous êtes 2 associés dans une LLC américaine ? Une déclaration en retard peut coûter 520 $ par mois'
    HOOK(HK,WORLD(-75.5,39.7,'États-Unis',200,0.6),'ASSO',8730178)
    PL(1,bgv()+badge('users',540,560,0.02,80)+ch('SOCIÉTÉ DE PERSONNES',780,2.2,BEIGE,INK,52),'Une LLC à 2 associés ou plus')
    PL(2,bgv()+lab('Formulaire',540,540,1.4,48,OFF)+B('1065',780,2.2,290,BEIGE)+flash(2.2,0.4),'La déclaration de votre LLC')
    PL(3,bgv()+lab('Date limite',540,540,0.05,48,OFF)+B('15 MARS',780,0.7,220)+flash(0.7,0.4)+lab('si votre exercice suit l’année civile',540,960,1.7,42),'À noter tout de suite')
    PL(4,bgv()+lab('Pénalité en 2027',540,540,0.05,48,OFF)+B('260 $',780,1.9,270,RED)+flash(1.9,0.4)+lab('par mois et par associé',540,980,3.4,48),'Le prix du retard')
    PL(5,bgv()+B('12 MOIS',740,0.2,220),'La durée maximale')
    PL(6,bgv()+lab('2 associés × 260 $ × 12 mois',540,540,0.1,46,OFF)+B('6 240 $',780,1.0,230,RED)+flash(1.0,0.4),'Le total possible à deux')
    PL(7,bgv()+two('Aucun revenu','Aucune dépense',1.5,2.4)+lab('pas de déclaration',540,1070,2.9,48,BEIGE),'Rien à envoyer dans ce cas')
    PL(8,PH('PLAN',7428205,ch('AVANT LE 15 MARS',430,1.5,BEIGE,INK,56)),'Déclare, ou demande un délai','real')
elif K=='w8ben':
    HK='Un client ou une plateforme américaine te demande un formulaire W-8BEN ? Si tu l’ignores, on peut te retenir 30 %'
    HOOK(HK,WORLD(-74,40.7,'États-Unis',200,0.6),'NEWY',129830)
    PL(1,bgv()+badge('user',540,560,0.02,80)+ch('PAS RÉSIDENT AMÉRICAIN',780,1.4,BEIGE,INK,50),'Ce que dit ce formulaire')
    PL(2,bgv()+rows([('1','Dividendes',0.9),('2','Intérêts',1.6),('3','Droits d’auteur',2.2)],560),'Des revenus de source américaine')
    PL(3,bgv()+lab('Sans ce formulaire',540,540,0.05,48,OFF)+B('30 %',780,1.8,300,RED)+flash(1.8,0.4),'Gardés par celui qui te paie')
    PL(4,bgv()+badge('landmark',540,560,0.02,80)+ch('TAUX RÉDUIT POSSIBLE',780,1.2,BEIGE,INK,52)+lab('si ton pays a une convention fiscale',540,960,2.4,44),'Avec le formulaire')
    PL(5,bgv()+duo('user','Toi','wallet','Celui qui te paie',0.02),'Pas au fisc américain')
    PL(6,bgv()+lab('Valable en général jusqu’à la fin de la',540,540,0.8,42,OFF)+B('3E ANNÉE',780,2.0,200)+flash(2.0,0.4)+lab('après la signature',540,960,3.0,46),'Oui, il expire')
    PL(7,bgv()+badge('plane',540,520,0.02,80)+B('30 JOURS',790,1.3,200,BEIGE)+flash(1.3,0.4)+lab('si tu utilisais une convention fiscale',540,970,3.0,42),'Pour signaler ton nouveau pays')
    PL(8,PH('FORM',9870220,ch('VÉRIFIE LA DATE',430,0.1,BEIGE,INK,58)),'Sur ton dernier formulaire','real')
elif K=='san3m':
    HK='Tu rentres vivre en France sans travail ? Tu peux rester 3 mois sans assurance maladie'
    HOOK(HK,FR(),'VALI',10028387)
    PL(1,bgv()+badge('plane',540,560,0.02,80)+stamp('PAS AUTOMATIQUE',540,820,1.4,RED,-6,72),'Tes droits ne reviennent pas tout seuls')
    PL(2,bgv()+badge('check',540,540,0.02,80)+ch('DÈS LA 1RE HEURE',760,1.6,BEIGE,INK,58),'Si tu reprends un travail')
    PL(3,bgv()+lab('Sans travail',540,540,0.05,48,OFF)+B('3 MOIS',780,0.9,260,RED)+flash(0.9,0.4)+lab('de résidence, d’affilée',540,970,2.3,48),'Avant d’ouvrir tes droits')
    PL(4,bgv()+rows([('1','Quittance de loyer',0.6),('2','Quittance de loyer',0.9),('3','Quittance de loyer',1.2)],560),'Une preuve possible')
    PL(5,bgv()+badge('shield-check',540,540,0.02,80)+ch('COUVERT PENDANT 3 MOIS',760,2.6,BEIGE,INK,48)+lab('sous conditions',540,930,3.2,46),'Si tu cotisais à la CFE')
    PL(6,bgv()+badge('wallet',540,560,0.02,80)+ch('CHÔMAGE FRANÇAIS',780,0.5,BEIGE,INK,56),'Il peut aussi t’ouvrir des droits')
    PL(7,bgv()+duo('user','Toi','landmark','Ta CPAM',0.02),'Là où tu fais la demande')
    PL(8,PH('WAIT',18623554,ch('ANTICIPE CES 3 MOIS',430,0.1,BEIGE,INK,54)),'Avant de prendre ton billet','real')
elif K=='media':
    HK='Ta banque ne répond pas à ta réclamation ? Tu as un recours gratuit. Voilà comment l’utiliser'
    HOOK(HK,FR(),'STRS',7926668)
    PL(1,bgv()+badge('landmark',540,560,0.02,80)+ch('LE MÉDIATEUR BANCAIRE',780,0.5,BEIGE,INK,50),'Son nom à retenir')
    PL(2,bgv()+duo('landmark','Ta banque','user','Son médiateur',0.0,760),'Chaque banque en a un')
    PL(3,bgv()+badge('mail',540,560,0.02,80)+ch('RÉCLAMATION ÉCRITE',780,0.7,BEIGE,INK,54)+lab('obligatoire',540,960,2.4,50,RED),'La première étape')
    PL(4,bgv()+lab('Pas de réponse au bout de',540,540,0.05,46,OFF)+B('2 MOIS',780,0.7,260,BEIGE)+flash(0.7,0.4),'Tu peux saisir le médiateur')
    PL(5,bgv()+lab('Problème de paiement',540,540,0.05,46,OFF)+B('15 JOURS',780,1.1,210)+flash(1.1,0.4),'Le délai est plus court')
    PL(6,bgv()+lab('En principe',540,540,0.05,48,OFF)+B('90 JOURS',780,0.8,210)+flash(0.8,0.4),'Pour te proposer une solution')
    PL(7,bgv()+rows([('+','Compte personnel',0.7),('−','Refus de prêt',2.0)],600),'Ce qui passe, et ce qui ne passe pas')
    PL(8,PH('COUR',9870155,ch('GARDE UNE COPIE',430,1.0,BEIGE,INK,58)),'Écris à ta banque aujourd’hui','real')
elif K=='nais':
    HK='Ton enfant va naître à l’étranger ? Pour le déclarer au consulat de France, tu as 15 jours. Parfois 30'
    HOOK(HK,WORLD(55.3,25.2,'Dubaï',207,0.6),'BABY',19314748)
    PL(1,bgv()+lab('Après l’accouchement',540,540,0.05,46,OFF)+B('15 JOURS',780,0.9,210,RED)+flash(0.9,0.4),'Le délai de base')
    PL(2,bgv()+B('30 JOURS',600,1.6,190,BEIGE)+flash(1.6,0.4)+rows([('1','Hors d’Europe : Dubaï, Bali',0.1),('2','Espagne et Portugal',2.8)],800),'Là où le délai est plus long')
    PL(3,bgv()+badge('landmark',540,560,0.02,80)+ch('D’ABORD L’ÉTAT CIVIL LOCAL',780,1.4,None,WHITE,46),'La règle de certains pays')
    PL(4,bgv()+duo('file-text','Acte local','landmark','Consulat',0.02),'Tu demandes ensuite la transcription')
    PL(5,bgv()+badge('calendar',540,560,0.02,80)+ch('PAS DE DATE LIMITE',780,0.9,BEIGE,INK,56),'Pour la transcription')
    PL(6,bgv()+badge('file-text',540,560,0.02,80)+ch('ACTE DE NAISSANCE FRANÇAIS',780,2.2,BEIGE,INK,46)+lab('pas obligatoire, mais utile',540,960,2.8,46),'Ce que ça donne à ton enfant')
    PL(7,bgv()+badge('globe',540,560,0.02,80)+ch('TRADUCTEUR ASSERMENTÉ',780,2.2,BEIGE,INK,50),'Si l’acte est en langue étrangère')
    PL(8,PH('BAB2',12521117,ch('AVANT LA NAISSANCE',430,1.2,BEIGE,INK,56)),'Renseigne-toi auprès du consulat','real')
elif K=='ltd14':
    HK='Tu as une LTD anglaise et tu déménages ? Tu as 14 jours pour prévenir le registre des sociétés'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'LCIT',15358556)
    PL(1,bgv()+badge('landmark',540,560,0.02,80)+ch('COMPANIES HOUSE',780,0.5,BEIGE,INK,60),'Le registre britannique')
    PL(2,bgv()+badge('user',540,560,0.02,80)+ch('TES COORDONNÉES',780,0.5,None,WHITE,58),'Celles de chaque dirigeant')
    PL(3,EUMAP([(2.35,48.86),(-9.14,38.72)],T[4]-T[3]),'De Paris à Lisbonne, ça compte')
    PL(4,bgv()+two('Un dirigeant arrive','Un dirigeant s’en va',0.1,1.1),'Le même délai de 14 jours')
    PL(5,bgv()+lab('Il contrôle la société',540,540,0.6,48,OFF)+B('+ DE 25 %',780,3.4,190,BEIGE)+flash(3.4,0.4)+lab('des parts, par exemple',540,950,4.0,46),'14 jours pour lui aussi')
    PL(6,bgv()+lab('Nouvelles parts',540,540,0.05,48,OFF)+B('1 MOIS',780,1.3,260)+flash(1.3,0.4),'Là, le délai est plus long')
    PL(7,bgv()+badge('smartphone',540,560,0.02,80)+ch('TOUT EN LIGNE',780,0.5,BEIGE,INK,62),'Sur le service de Companies House')
    PL(8,PH('MOVE',4568707,ch('VÉRIFIE TON ADRESSE',430,0.2,BEIGE,INK,54)),'Celle qui est enregistrée','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
