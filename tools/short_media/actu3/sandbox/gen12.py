# Shorts actu du 24/12/2026. Usage : python3 gen12.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm12.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
def EUMAPF(pts): return EUMAP(pts,T[3]-T[2])
def WORLD(lon,lat,label,y0=200,sc=1.0,t=2.4):
    f=wp(lon,lat); return world(t,[],f,y0,sc,pin(*wpt(wp(lon,lat),f,y0,sc),0.4,label)+pin(*wpt(wp(2.35,48.86),f,y0,sc),0.7,'France',WHITE))
FR=lambda: mapE(2.4,badge('landmark',PX,PY,0.1,60)+pulse(PX,PY,0.2)+pulse(PX,PY,1.0))
CAPS=[(2.35,48.86),(13.4,52.5),(-3.7,40.4),(12.5,41.9),(4.9,52.4),(-9.14,38.72)]
if K=='tvars':
    HK='Ta société déclare la TVA une seule fois par an ? C’est fini depuis le 1er janvier 2027'
    HOOK(HK,FR(),'INVO',8872400)
    PL(1,bgv()+badge('file-text',540,540,0.02,80)+lab('Régime simplifié de TVA',540,710,0.1,46)+stamp('SUPPRIMÉ',540,890,0.7,RED,-6,84),'Le régime simplifié de TVA est supprimé')
    PL(2,bgv()+ch('AVANT',480,0.05,VIOLET,WHITE,50)+rows([('1','Une déclaration par an',0.6),('2','Des acomptes',2.0)],640),'Avant : une déclaration annuelle')
    PL(3,bgv()+ch('MAINTENANT',480,0.05,VIOLET,WHITE,50)+B('3 MOIS',780,0.9,220,BEIGE)+flash(0.9,0.4)+lab('entre deux déclarations : la CA3',540,970,1.6,44),'Une déclaration CA3 par trimestre')
    PL(4,bgv()+lab('Chiffre d’affaires au-delà de',540,520,0.05,44,OFF)+B('1 000 000 €',750,0.5,170)+flash(0.5,0.4)+ch('TOUS LES MOIS',920,1.7,BEIGE,INK,54),'Au-delà d’1 million d’euros : chaque mois')
    PL(5,bgv()+duo('landmark','Le fisc','calendar','Nouveau rythme')+ch('AUTOMATIQUE',1010,0.6,BEIGE,INK,56),'Tu n’as rien à demander')
    PL(6,bgv()+lab('Dernière déclaration annuelle',540,540,0.05,44,OFF)+B('4 MAI 2027',780,2.4,170,RED)+flash(2.4,0.4)+lab('pour l’année 2026',540,960,2.8,46),'Au plus tard le 4 mai 2027')
    PL(7,bgv()+badge('store',540,540,0.05,80)+ch('FRANCHISE DE TVA',760,0.2,BEIGE,INK,52)+stamp('PAS CONCERNÉ',540,960,1.3,GREEN,-6,62),'En franchise de TVA, tu n’es pas concerné')
    PL(8,PH('CALC',6962992,ch('METS TA TVA DE CÔTÉ',1000,0.3,BEIGE,INK,52)),'Et note tes nouvelles échéances','real')
elif K=='delax':
    HK='Ta LLC est dans le Delaware ? Elle doit 400 $ par an à l’État, même si elle ne gagne rien'
    HOOK(HK,WORLD(-75.5,39.1,'Delaware',200,1.0),'DOOR',8650104)
    PL(1,bgv()+lab('Taxe annuelle du Delaware',540,540,0.02,44,OFF)+B('400 $',780,0.2,280,RED)+flash(0.2,0.4),'La taxe annuelle du Delaware')
    PL(2,bgv()+rows([('1','LLC créée au Delaware',0.4),('2','LLC enregistrée au Delaware',1.2)],600),'Toutes les LLC de l’État la doivent')
    PL(3,bgv()+badge('calendar',540,540,0.02,80)+B('1ER JUIN',780,0.4,200,BEIGE)+flash(0.4,0.4),'Date limite : le 1er juin')
    PL(4,bgv()+lab('En retard',540,540,0.02,46,OFF)+B('200 $',780,0.6,280,RED)+flash(0.6,0.4)+lab('de pénalité',540,1000,0.8,46),'En retard : 200 $ de pénalité')
    PL(5,bgv()+lab('Plus des intérêts',540,540,0.02,44,OFF)+B('1,5 %',780,0.3,280,RED)+lab('par mois',540,1000,0.8,48),'Plus 1,5 % d’intérêts par mois')
    PL(6,bgv()+badge('calendar',540,540,0.05,80)+ch('PAS DE PRORATA',760,0.4,BEIGE,INK,54)+lab('même active une partie de l’année',540,930,1.8,44),'La taxe est due en entier')
    PL(7,PH('MAILB',35376412,ch('FAUX COURRIERS',640,0.4,BEIGE,INK,54)),'L’État alerte sur ces arnaques','real')
    PL(8,bgv()+rows([('1','Note le 1er juin',0.2),('2','Garde la preuve du paiement',1.2)],600),'À faire chaque année')
elif K=='ficoba':
    HK='Tu as un compte bancaire en France ? Il est dans un fichier du fisc, jusqu’à 10 ans après sa fermeture'
    HOOK(HK,FR(),'BANK',20169931)
    PL(1,bgv()+badge('landmark',540,540,0.02,80)+B('FICOBA',780,0.1,200,BEIGE)+flash(0.1,0.4),'Le fichier des comptes bancaires')
    PL(2,bgv()+rows([('1','Comptes courants',1.5),('2','Comptes d’épargne',2.1),('3','Comptes-titres',2.7)],560),'Tous les comptes ouverts en France')
    PL(3,bgv()+rows([('1','Ton nom',0.5),('2','Ton adresse',1.0),('3','Le numéro du compte',1.6)],560),'Ce que contient le fichier')
    PL(4,bgv()+duo('landmark','Ta banque','file-text','Le fichier')+ch('7 JOURS',1010,0.6,BEIGE,INK,60),'7 jours pour signaler une ouverture')
    PL(5,bgv()+rows([('1','Ton solde',0.2),('2','Tes opérations',0.7)],560)+stamp('ABSENTS',540,1010,1.3,GREEN,-6,76),'Ton solde n’y figure pas')
    PL(6,bgv()+badge('user',540,560,0.02,80)+stamp('REFUS IMPOSSIBLE',540,840,0.3,RED,-6,62),'Tu ne peux pas t’y opposer')
    PL(7,bgv()+badge('file-text',540,540,0.05,80)+B('0 €',780,1.6,280,BEIGE)+flash(1.6,0.4)+lab('pour obtenir ta liste',540,1000,1.9,46),'Demande la liste de tes comptes')
    PL(8,PH('PHON',7534800,ch('SUR IMPOTS.GOUV.FR',640,0.3,BEIGE,INK,50)),'Vérifie que ces comptes sont à toi','real')
elif K=='cptd':
    HK='Tu encaisses ta micro-entreprise sur ton compte perso ? À partir d’un seuil, la loi t’oblige à séparer'
    HOOK(HK,FR(),'CAFE',12663189)
    PL(1,bgv()+lab('Chiffre d’affaires, plus de',540,520,0.05,44,OFF)+B('10 000 €',750,0.6,220,BEIGE)+flash(0.6,0.4)+lab('2 années de suite',540,950,2.4,48),'Le seuil : 10 000 € de chiffre d’affaires')
    PL(2,bgv()+duo('user','Compte perso','store','Compte dédié',arrowed=False),'Il te faut alors un compte dédié')
    PL(3,bgv()+badge('store',540,540,0.05,80)+ch('ACTIVITÉ COMMERCIALE',760,0.4,BEIGE,INK,48)+stamp('OBLIGATOIRE',540,960,1.9,RED,-6,66),'Quel que soit ton chiffre d’affaires')
    PL(4,bgv()+ch('COMPTE PROFESSIONNEL',600,0.05,None,WHITE,48)+stamp('PAS EXIGÉ',540,840,0.8,GREEN,-6,80),'Un compte professionnel n’est pas exigé')
    PL(5,bgv()+badge('landmark',540,540,0.05,80)+ch('2E COMPTE COURANT',760,0.3,BEIGE,INK,52)+lab('réservé à ton activité',540,930,1.5,46),'Un deuxième compte courant peut suffire')
    PL(6,bgv()+lab('Mention sur le compte',540,540,0.05,44,OFF)+B('EI',780,0.8,340,BEIGE)+flash(0.8,0.4)+lab('entrepreneur individuel',540,1020,1.5,46),'Il doit porter la mention EI')
    PL(7,bgv()+rows([('1','Ta banque refuse',0.1),('2','Lettre de refus',1.2),('3','Banque de France',2.4)],560),'La Banque de France peut en désigner une')
    PL(8,PH('DESK',8297145,ch('AVANT LE SEUIL',1000,0.3,BEIGE,INK,56)),'Sépare tes comptes dès maintenant','real')
elif K=='cryp':
    HK='Tu vis en France avec un compte crypto sur une plateforme étrangère ? Oublié, c’est 750 € d’amende'
    HOOK(HK,FR(),'COIN',6771985)
    PL(1,bgv()+badge('calendar',540,540,0.02,80)+B('CHAQUE ANNÉE',780,0.2,130),'À déclarer chaque année')
    PL(2,bgv()+rows([('1','Ouvert ou détenu',0.1),('2','Utilisé',0.9),('3','Fermé dans l’année',1.4)],560),'Tous ces comptes sont concernés')
    PL(3,bgv()+badge('file-text',540,540,0.02,80)+ch('MÊME SANS VENTE',760,0.05,BEIGE,INK,56),'Même si tu n’as rien vendu')
    PL(4,bgv()+lab('Amende',540,540,0.02,46,OFF)+B('750 €',780,0.5,280,RED)+flash(0.5,0.4)+lab('par compte non déclaré',540,1000,1.0,46),'750 € par compte oublié')
    PL(5,bgv()+lab('Valeur au-dessus de 50 000 €',540,540,1.6,44,OFF)+B('1 500 €',780,0.3,240,RED)+flash(0.3,0.4)+lab('par compte non déclaré',540,980,0.8,46),'Plus de 50 000 € dans l’année : 1 500 €')
    PL(6,bgv()+lab('Majoration en cas de rappel d’impôt',540,540,0.05,42,OFF)+B('80 %',780,1.9,300,RED)+flash(1.9,0.4),'Et une majoration sur l’impôt rappelé')
    PL(7,bgv()+lab('Avec ta déclaration de revenus',540,540,0.05,44,OFF)+B('3916 BIS',780,2.4,200,BEIGE)+flash(2.4,0.4)+lab('le formulaire à remplir',540,960,2.8,46),'Le formulaire 3916 bis')
    PL(8,PH('GOLD',6770521,ch('LISTE TES PLATEFORMES',640,0.1,BEIGE,INK,48)),'Avant ta prochaine déclaration','real')
elif K=='ccas':
    HK='Tu te sers dans le compte de ta SARL ? Devoir de l’argent à ta propre société, c’est interdit'
    HOOK(HK,FR(),'CASHX',34862454)
    PL(1,bgv()+badge('user',540,540,0.02,80)+ch('COMPTE COURANT D’ASSOCIÉ',760,0.2,BEIGE,INK,44),'Ton compte courant d’associé')
    PL(2,bgv()+duo('user','Toi','store','Ta société')+stamp('PERMIS',540,1050,2.5,GREEN,-6,72),'Tu avances de l’argent : permis')
    PL(3,bgv()+duo('store','Ta société','user','Toi')+ch('SOLDE NÉGATIF',1010,1.5,RED,WHITE,54),'Tu retires trop : il devient négatif')
    PL(4,bgv()+badge('user',540,560,0.02,80)+ch('TU DOIS DE L’ARGENT',780,0.4,BEIGE,INK,50)+lab('à ta propre société',540,940,1.0,46),'C’est toi qui dois de l’argent')
    PL(5,bgv()+lab('En SARL',540,470,0.02,50,OFF)+rows([('1','Gérants',1.1),('2','Associés',1.7)],560)+stamp('INTERDIT',540,1010,0.4,RED,-6,76),'Gérants et associés personnes physiques')
    PL(6,bgv()+lab('En SAS, pour les dirigeants',540,560,0.02,46,OFF)+stamp('INTERDIT',540,800,0.5,RED,-6,88),'En SAS, interdit aux dirigeants')
    PL(7,bgv()+lab('En SCI',540,560,0.02,50,OFF)+stamp('POSSIBLE',540,800,0.9,GREEN,-6,88),'En SCI, c’est possible')
    PL(8,PH('BOSS',7534769,ch('REGARDE TON SOLDE',1110,0.3,BEIGE,INK,54)),'Avant la fin de ton exercice','real')
elif K=='rel40':
    HK='Ton client professionnel te paie en retard ? Il te doit 40 € de plus. Et des pénalités'
    HOOK(HK,FR(),'WAIT',7927353)
    PL(1,bgv()+lab('Délai de paiement, en principe',540,540,0.05,44,OFF)+B('30 JOURS',780,1.6,210,BEIGE)+flash(1.6,0.4),'En principe, 30 jours pour payer')
    PL(2,bgv()+badge('file-text',540,540,0.05,80)+ch('PLUS LONG : POSSIBLE',760,0.3,None,WHITE,48)+ch('AVEC UN MAXIMUM',900,1.4,BEIGE,INK,50),'La loi fixe un délai maximum')
    PL(3,bgv()+lab('Indemnité en cas de retard',540,540,0.05,44,OFF)+B('40 €',780,2.0,320,BEIGE)+flash(2.0,0.4),'Une indemnité de 40 €')
    PL(4,bgv()+lab('Plus des pénalités',540,540,0.05,44,OFF)+B('CHAQUE JOUR',780,0.7,150,RED)+flash(0.7,0.4)+lab('de retard',540,930,1.0,48),'Des pénalités par jour de retard')
    PL(5,bgv()+rows([('1','Sans relance',0.5),('2','Sans mise en demeure',1.1)],600),'Tu n’as pas à relancer avant')
    PL(6,bgv()+badge('file-text',540,540,0.02,80)+ch('CONDITIONS DE VENTE',760,1.0,BEIGE,INK,50),'À écrire dans tes conditions de vente')
    PL(7,PH('INVX',8872719,ch('40 € : SUR LA FACTURE',640,0.6,BEIGE,INK,48)),'Et l’indemnité, sur tes factures','real')
    PL(8,bgv()+badge('calendar',540,560,0.02,80)+ch('AUJOURD’HUI',780,0.2,BEIGE,INK,58),'Relis ton modèle de facture')
elif K=='udeux':
    HK='Tu es au chômage et tu veux partir vivre en Europe ? Tu peux garder tes allocations françaises pendant 3 mois'
    HOOK(HK,EUMAP(CAPS),'TERM',13404735)
    PL(1,bgv()+ch('UNE CONDITION',540,0.05,VIOLET,WHITE,50)+badge('user',540,730,0.4,80,BEIGE,INK)+lab('chercher du travail sur place',540,900,1.0,46),'Partir pour chercher du travail')
    PL(2,mapE(T[3]-T[2],''.join(badge('landmark',*eu(lo,la),0.1+0.2*j,44)+pulse(*eu(lo,la),0.3+0.2*j) for j,(lo,la) in enumerate(CAPS+[(7.45,46.95)]))),'Union européenne, EEE et Suisse')
    PL(3,bgv()+lab('Avant le départ',540,540,0.05,46,OFF)+B('U2',780,1.2,340,BEIGE)+flash(1.2,0.4)+lab('à demander à France Travail',540,1020,1.7,44),'Demande le document U2')
    PL(4,bgv()+lab('Pour t’inscrire sur place',540,540,0.05,44,OFF)+B('7 JOURS',780,1.5,230,RED)+flash(1.5,0.4),'Inscris-toi à l’emploi dans les 7 jours')
    PL(5,bgv()+badge('calendar',540,540,0.02,80)+ch('TROP TARD ?',760,0.1,RED,WHITE,54)+lab('payé seulement dès l’inscription',540,930,1.0,44),'Le paiement ne reprend qu’à l’inscription')
    PL(6,bgv()+lab('La date de fin',540,540,0.02,46,OFF)+B('3 MOIS',780,0.5,250)+flash(0.5,0.4)+lab('ne bouge pas',540,980,1.4,48),'La fin des 3 mois ne bouge pas')
    PL(7,PH('INTER',5439438,ch('RECHERCHE CONTRÔLÉE',1000,0.5,BEIGE,INK,50)),'Ta recherche d’emploi est contrôlée','real')
    PL(8,bgv()+rows([('1','Demande ton U2',0.1),('2','Réserve ton départ',0.9)],600),'Dans cet ordre')
elif K=='loisu':
    HK='Tu vis en Espagne ou au Portugal ? Ta succession suivra en principe la loi de ce pays. Pas la loi française'
    HOOK(HK,FR(),'LISB',19295146)
    PL(1,bgv()+duo('house','Dernier pays de vie','file-text','Sa loi s’applique')+ch('RÈGLE EUROPÉENNE',1010,0.3,BEIGE,INK,52),'La loi du dernier pays où tu as vécu')
    PL(2,bgv()+rows([('1','Qui hérite',0.4),('2','De quelle part',1.0)],600),'Ce que cette loi décide')
    PL(3,mapE(T[4]-T[3],badge('house',PX,PY,0.1,54)+badge('house',*eu(-3.7,40.4),0.4,54)+badge('house',*eu(12.5,41.9),0.7,54)),'Pour tous tes biens, où qu’ils soient')
    PL(4,bgv()+badge('user',540,540,0.05,80)+ch('TU PEUX CHOISIR',760,0.8,BEIGE,INK,54)+lab('la loi française, si tu es français',540,930,1.4,44),'Tu peux choisir la loi française')
    PL(5,bgv()+badge('file-text',540,540,0.05,80)+ch('DANS UN TESTAMENT',760,1.4,BEIGE,INK,52),'Ce choix s’écrit clairement')
    PL(6,bgv()+lab('Droits de succession à payer',540,560,0.05,46,OFF)+stamp('INCHANGÉS',540,800,0.9,RED,-6,80),'Ça ne change pas l’impôt')
    PL(7,bgv()+rows([('1','Danemark',0.6),('2','Irlande',1.3)],560)+stamp('NON CONCERNÉS',540,1010,1.7,RED,-6,64),'La règle ne s’y applique pas')
    PL(8,PH('OLDC',6975185,ch('FAIS RELIRE TON TESTAMENT',430,0.6,BEIGE,INK,44)),'Par un notaire, après un déménagement','real')
elif K=='estdd':
    HK='Ta société estonienne paie 0 % d’impôt ? Seulement tant que tu ne te verses rien'
    HOOK(HK,WORLD(24.75,59.43,'Estonie',200,1.0),'TALL',37611183)
    PL(1,bgv()+badge('store',540,500,0.05,80)+lab('Bénéfice gardé dans la société',540,660,0.4,44)+B('0 %',850,1.5,260,BEIGE)+flash(1.5,0.4),'Le bénéfice gardé n’est pas taxé')
    PL(2,bgv()+duo('store','Ta société','user','Toi')+ch('L’IMPÔT TOMBE ICI',1010,0.9,RED,WHITE,52),'L’impôt tombe quand tu distribues')
    PL(3,bgv()+lab('Taux de l’impôt',540,540,0.02,46,OFF)+B('22 %',780,0.4,320,RED)+flash(0.4,0.4),'Le taux : 22 %')
    PL(4,bgv()+lab('Exemple : tu te verses',540,540,0.05,44,OFF)+B('10 000 €',780,1.0,220,BEIGE)+flash(1.0,0.4)+lab('de dividendes',540,970,1.4,46),'Exemple : 10 000 € de dividendes')
    PL(5,bgv()+lab('Impôt dû par ta société',540,540,0.05,44,OFF)+B('+ 2 821 €',780,0.9,210,RED)+flash(0.9,0.4)+lab('10 000 € × 22/78',540,960,1.6,46),'2 821 € d’impôt en plus')
    PL(6,bgv()+rows([('1','Les cadeaux',0.1),('2','Les avantages en nature',0.7)],600),'Taxés aussi')
    PL(7,bgv()+duo('landmark','Estonie','landmark','Ton pays'),'Ton pays peut encore taxer tes dividendes')
    PL(8,PH('CALCX',8297147,ch('CALCULE CE QU’IL RESTE',1000,0.4,BEIGE,INK,48)),'Avant de créer ta société là-bas','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
