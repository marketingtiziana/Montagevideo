# Shorts actu du 22/12/2026. Usage : python3 gen10.py /home/user/a3 <clé>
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
if K=='dirl':
    HK='Ta société est à l’étranger, mais tu la diriges depuis la France ? Son impôt peut être dû en France'
    HOOK(HK,FR(),'DESK',7128956)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+ch('SIÈGE DANS LES STATUTS',760,0.3,BEIGE,INK,50)+lab('ne suffit pas toujours',540,920,0.6,44),'L’adresse des statuts ne suffit pas toujours')
    PL(2,bgv()+duo('file-text','Siège fictif','landmark','Siège réel'),'Siège fictif ? Le siège réel est retenu')
    PL(3,bgv()+rows([('1','Direction',0.1),('2','Administration',0.9),('3','Contrôle',1.8)],560),'Là où sont les organes de la société')
    PL(4,PH('EMPTY',35278717,ch('D’OÙ EST-ELLE DIRIGÉE ?',640,0.3,BEIGE,INK,48)),'L’endroit d’où elle est vraiment dirigée','real')
    PL(5,mapE(T[6]-T[5],badge('landmark',PX,PY,0.1,60)+pulse(PX,PY,0.3)+pulse(PX,PY,1.1))+ch('EXPLOITÉE EN FRANCE',1010,0.4,BEIGE,INK,52),'Entreprise exploitée en France : imposable en France')
    PL(6,bgv()+badge('file-text',540,540,0.05,80)+ch('CONVENTION FISCALE',760,0.3,BEIGE,INK,54)+lab('pays par pays',540,920,0.6,44),'Une convention peut changer la règle')
    PL(7,PH('SIGN',8815843,ch('GARDE DES PREUVES',640,0.3,BEIGE,INK,54)),'Note où se prennent les décisions','real')
elif K=='crs':
    HK='Tu penses que le compte de ta société échappe à l’échange automatique ? Ton nom peut partir avec'
    HOOK(HK,EUMAP(CAPS),'CARD',6969809)
    PL(1,bgv()+duo('user','Compte personnel','store','Compte société',arrowed=False)+ch('LES DEUX SONT VISÉS',1010,1.2,BEIGE,INK,48),'Pas seulement les comptes personnels')
    PL(2,bgv()+ch('CAS 1',540,0.05,VIOLET,WHITE,56)+duo('store','Société résidente','landmark','Pays partenaire',at=0.4,FY=800),'Société résidente d’un pays partenaire : à déclarer, en principe')
    PL(3,bgv()+ch('CAS 2',540,0.05,VIOLET,WHITE,56)+B('SOCIÉTÉ PASSIVE',780,0.3,130,BEIGE)+flash(0.3,0.4),'Deuxième cas : la société passive')
    PL(4,bgv()+lab('Dividendes, intérêts',540,540,0.05,44,OFF)+B('50 %',780,0.2,280)+flash(0.2,0.4)+lab('des revenus',540,1000,0.5,44),'La moitié de revenus passifs')
    PL(5,bgv()+lab('Qui la contrôle ?',540,540,0.05,44,OFF)+B('+ DE 25 %',780,0.2,180,BEIGE)+flash(0.2,0.4)+lab('du capital, en général',540,1000,0.5,44),'La banque cherche qui la contrôle')
    PL(6,bgv()+rows([('1','La société',0.4),('2','La personne qui la contrôle',1.6)],600)+stamp('DÉCLARÉES',540,1010,3.0,RED,-6,56),'La banque déclare les deux')
    PL(7,PH('OFFICE',9300721,ch('TA VRAIE RÉSIDENCE FISCALE',640,0.3,BEIGE,INK,42)),'Un dossier cohérent avec ta banque','real')
elif K=='dorm':
    HK='Ta LTD anglaise ne fait plus rien ? Elle doit quand même déposer ses comptes tous les ans'
    HOOK(HK,mapE(2.4,badge('landmark',*eu(-0.12,51.5),0.1,60)+pulse(*eu(-0.12,51.5),0.2)+pulse(*eu(-0.12,51.5),1.0)),'CHAIR',29422356)
    PL(1,bgv()+badge('store',540,540,0.05,80)+B('SOCIÉTÉ DORMANTE',780,0.2,120,BEIGE)+lab('sans transaction significative',540,980,0.6,44),'Aucune transaction significative sur l’exercice')
    PL(2,PH('LDN',940289,ch('2 OBLIGATIONS',640,0.3,BEIGE,INK,56)),'Au registre anglais, deux obligations restent','real')
    PL(3,bgv()+rows([('1','Déclaration de confirmation',0.1),('2','Comptes annuels',1.4)],600),'Chaque année, même sans activité')
    PL(4,bgv()+badge('file-text',540,540,0.05,80)+ch('COMPTES DORMANTS',760,0.3,BEIGE,INK,54)+lab('si la société est petite',540,920,0.6,44),'Des comptes simplifiés, si elle est petite')
    PL(5,bgv()+lab('Comptes en retard',540,540,0.05,44,OFF)+B('150 £',780,0.2,260)+flash(0.2,0.4)+lab('jusqu’à 1 mois de retard',540,1000,0.5,44),'150 £ d’amende, même pour moins d’un mois')
    PL(6,bgv()+lab('Plus de 6 mois de retard',540,540,0.05,44,OFF)+B('1 500 £',780,0.2,240,RED)+flash(0.2,0.4),'Plus de 6 mois : 1 500 £')
    PL(7,bgv()+lab('2 années de suite',540,540,0.05,44,OFF)+B('X 2',780,0.2,280,RED)+flash(0.2,0.4),'Deux ans de suite : amende doublée')
    PL(8,bgv()+duo('file-text','Déposer','store','Fermer',arrowed=False)+ch('CHOISIS, MAIS AGIS',1010,1.0,BEIGE,INK,50),'Dépose tes comptes, ou ferme proprement')
elif K=='strk':
    HK='Tu fermes ta LTD anglaise ? L’argent oublié sur son compte revient à la Couronne britannique'
    HOOK(HK,mapE(2.4,badge('landmark',*eu(-0.12,51.5),0.1,60)+pulse(*eu(-0.12,51.5),0.2)+pulse(*eu(-0.12,51.5),1.0)),'CITY',18078307)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+ch('DEMANDE DE RADIATION',760,0.3,BEIGE,INK,50)+lab('formulaire DS01',540,920,0.6,44),'Une demande au registre anglais')
    PL(2,PH('PEN',41000010,ch('MAJORITÉ DES DIRIGEANTS',640,0.3,BEIGE,INK,46)),'Signée par la majorité des dirigeants','real')
    PL(3,bgv()+lab('Sans activité depuis',540,540,0.05,44,OFF)+B('3 MOIS',780,0.2,240)+flash(0.2,0.4),'Pas d’activité depuis 3 mois')
    PL(4,bgv()+badge('landmark',540,540,0.05,80)+ch('PAS DE LIQUIDATION EN VUE',760,0.2,BEIGE,INK,44),'Ni menace de liquidation')
    PL(5,bgv()+duo('file-text','Publication','store','Radiation')+ch('2 MOIS',1010,1.4,BEIGE,INK,64),'Sans opposition : radiée après 2 mois')
    PL(6,PH('CLOSED',16723181,ch('COMPTES INACCESSIBLES',640,0.3,BEIGE,INK,48)),'Tu perds l’accès à ses comptes bancaires','real')
    PL(7,bgv()+lab('Solde et remboursements à venir',540,540,0.05,42,OFF)+B('À LA COURONNE',780,0.3,130,RED)+flash(0.3,0.4),'Tout ce qui reste passe à la Couronne')
    PL(8,bgv()+rows([('1','Ferme les comptes',0.1),('2','Règle les actifs',0.8),('3','Envoie la demande',1.6)],560),'Dans cet ordre, pas l’inverse')
elif K=='satd':
    HK='Tu as un impôt impayé en France ? Le fisc peut saisir directement ton compte bancaire'
    HOOK(HK,FR(),'BILLS',7927413)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+ch('SAISIE ADMINISTRATIVE',740,0.3,BEIGE,INK,50)+lab('à tiers détenteur',540,900,0.6,48,WHITE,900),'La saisie administrative à tiers détenteur')
    PL(2,bgv()+duo('user','Toi','landmark','Ta banque',arrowed=False)+ch('EN MÊME TEMPS',1010,1.0,BEIGE,INK,50),'L’avis part chez toi et à ta banque')
    PL(3,bgv()+lab('Compte bloqué',540,540,0.05,44,OFF)+B('15 JOURS',760,0.1,200,RED)+flash(0.1,0.4),'Compte saisi : bloqué 15 jours')
    PL(4,bgv()+lab('Versement à l’administration',540,540,0.05,44,OFF)+B('30 JOURS',760,0.2,200)+flash(0.2,0.4),'La banque verse sous 30 jours')
    PL(5,bgv()+lab('Minimum protégé',540,540,0.05,44,OFF)+B('651,69 €',780,0.2,210,BEIGE)+flash(0.2,0.4)+lab('solde bancaire insaisissable',540,1000,0.6,42),'Un minimum reste sur ton compte')
    PL(6,PH('CARD2',6956818,ch('FRAIS : 10 %, 100 € MAXIMUM',640,0.3,BEIGE,INK,42)),'Les frais de la banque sont plafonnés','real')
    PL(7,bgv()+lab('Pour contester',540,540,0.05,44,OFF)+B('2 MOIS',780,0.2,240,BEIGE)+flash(0.2,0.4)+lab('par écrit, avec justificatifs',540,1000,0.5,44),'2 mois pour contester par écrit')
    PL(8,PH('DESK2',7012252,ch('VÉRIFIE LE MONTANT',640,0.3,BEIGE,INK,54)),'Vérifie le montant, note la date','real')
elif K=='pea':
    HK='Tu quittes la France avec un PEA ? Tu peux le garder. Sauf si tu pars dans certains pays'
    HOOK(HK,FR(),'STOCK',7989073)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+ch('DOMICILE FISCAL EN FRANCE',760,0.3,BEIGE,INK,44)+lab('pour ouvrir un PEA',540,920,0.6,44),'Pour l’ouvrir : domicile fiscal en France')
    PL(2,bgv()+duo('house','France','landmark','Autre pays')+stamp('PEA CONSERVÉ',540,1050,1.4,GREEN,-6,52),'Partir ne le ferme plus automatiquement')
    PL(3,bgv()+lab('L’exception',540,540,0.05,44,OFF)+B('NON COOPÉRATIF',780,0.2,130,RED)+flash(0.2,0.4)+lab('États et territoires',540,960,0.5,44),'Les États et territoires non coopératifs')
    PL(4,bgv()+badge('file-text',540,560,0.05,80)+stamp('PEA CLÔTURÉ',540,840,0.6,RED,-6,72),'Là-bas, ton PEA doit être clôturé')
    PL(5,bgv()+lab('Plan de moins de 5 ans',540,520,0.05,44,OFF)+rows([('1','Impôt sur le revenu',0.8),('2','Prélèvements sociaux',2.0)],640),'Moins de 5 ans : les deux, sur le gain')
    PL(6,bgv()+lab('Plan de plus de 5 ans',540,520,0.05,44,OFF)+rows([('1','Prélèvements sociaux',0.6)],680),'Plus de 5 ans : prélèvements sociaux seulement')
    PL(7,PH('PHONE',5717763,ch('LISTE FIXÉE PAR ARRÊTÉ',640,0.3,BEIGE,INK,48)),'La liste des pays peut changer','real')
    PL(8,bgv()+badge('calendar',540,560,0.05,80)+ch('AVANT TON DÉPART',780,0.3,BEIGE,INK,54),'Vérifie la liste, préviens ta banque')
elif K=='succ':
    HK='Tes parents vivent à l’étranger et toi en France ? Leur héritage peut être taxé en France, même leurs biens à l’étranger'
    HOOK(HK,EUMAP(CAPS),'HOUSE',19178627)
    PL(1,bgv()+duo('user','Défunt hors de France','user','Héritier')+ch('L’HÉRITIER COMPTE',1010,1.3,BEIGE,INK,50),'Tout dépend de l’héritier')
    PL(2,bgv()+ch('CONDITION 1',540,0.05,VIOLET,WHITE,50)+badge('house',540,740,0.3,80,BEIGE,INK)+lab('domicile fiscal en France',540,900,0.6,48),'En France le jour de la transmission')
    PL(3,bgv()+ch('CONDITION 2',500,0.05,VIOLET,WHITE,50)+B('6 ANS SUR 10',780,0.4,150,BEIGE)+flash(0.4,0.4),'6 ans sur les 10 années précédentes')
    PL(4,PH('HOUSE2',20185458,ch('TAXABLES EN FRANCE',640,0.3,BEIGE,INK,54)),'Les biens reçus, où qu’ils soient','real')
    PL(5,mapE(T[6]-T[5],badge('house',PX,PY,0.1,60)+pulse(PX,PY,0.3)),'Sinon : seulement les biens situés en France')
    PL(6,bgv()+badge('file-text',540,540,0.05,80)+ch('CONVENTION FISCALE',760,0.2,BEIGE,INK,54),'Une convention peut changer la règle')
    PL(7,PH('WRITE',5387261,ch('COMPTE TES ANNÉES EN FRANCE',640,0.3,BEIGE,INK,42)),'Et cherche la convention du pays concerné','real')
elif K=='div12':
    HK='Tu vis à l’étranger et ta société française te verse des dividendes ? La France prélève 12,8 %'
    HOOK(HK,FR(),'LAP',4022011)
    PL(1,bgv()+lab('Particuliers non-résidents',540,540,0.05,44,OFF)+B('12,8 %',780,0.2,260,BEIGE)+flash(0.2,0.4),'Le taux pour les non-résidents')
    PL(2,bgv()+duo('store','Société','user','Toi',at=0.02)+ch('À LA SOURCE',1010,0.4,BEIGE,INK,54),'Prélevé à la source')
    PL(3,bgv()+badge('file-text',540,560,0.02,80)+ch('CONVENTION FISCALE',780,0.15,BEIGE,INK,54),'Une convention peut prévoir mieux')
    PL(4,bgv()+lab('Prélèvements sociaux',540,540,0.05,44,OFF)+B('0 €',780,0.2,280)+lab('si tu n’es pas résident fiscal',540,1000,0.6,44),'Pas de prélèvements sociaux dessus')
    PL(5,bgv()+lab('État non coopératif',540,540,0.05,44,OFF)+B('75 %',780,0.3,300,RED)+flash(0.3,0.4),'Payés dans un État non coopératif : 75 %')
    PL(6,PH('COINS',3943715,ch('À DÉCLARER AUSSI',640,0.3,BEIGE,INK,54)),'Si tu déclares déjà d’autres revenus en France','real')
    PL(7,bgv()+badge('file-text',540,560,0.05,80)+ch('LIS LA CONVENTION AVANT',780,0.3,BEIGE,INK,46),'Avant de te verser un dividende')
elif K=='eres':
    HK='Tu as l’e-résidence estonienne ? Ça ne fait pas de toi un résident fiscal en Estonie'
    HOOK(HK,WORLD(24.75,59.0,'Estonie',330,1.0),'TLL',36177625)
    PL(1,bgv()+badge('user',540,540,0.05,80)+ch('IDENTITÉ NUMÉRIQUE',760,0.3,BEIGE,INK,54)+lab('pour s’identifier en ligne',540,920,0.6,44),'Une identité numérique, délivrée par l’État')
    PL(2,bgv()+duo('user','Toi','store','Société en ligne'),'Créer et gérer une société en ligne')
    PL(3,bgv()+lab('E-résidence',540,540,0.05,48,OFF)+B('N’EST PAS',760,0.2,170,RED)+flash(0.2,0.4)+lab('une résidence fiscale',540,960,0.6,48,WHITE,900),'Ce n’est pas une résidence fiscale')
    PL(4,PH('TLL2',41157548,ch('IMPÔT PERSONNEL',640,0.3,BEIGE,INK,54)),'En général, là où tu es résident fiscal','real')
    PL(5,bgv()+duo('user','Tu diriges d’ici','landmark','Taxée ici'),'Un autre pays peut taxer ta société')
    PL(6,bgv()+rows([('1','Lieu des décisions',0.4),('2','Lieu de l’activité',1.8),('3','Lieu des clients',2.6)],560),'Ce que regardent les fiscs')
    PL(7,bgv()+badge('house',540,560,0.05,80)+ch('LES RÈGLES DE TON PAYS',780,0.3,BEIGE,INK,48),'Vérifie-les avant de créer ta société')
elif K=='thrs':
    HK='Tu as gardé ton appartement en France au cas où ? La taxe d’habitation, elle, n’a pas disparu pour toi'
    HOOK(HK,FR(),'APT',5798209)
    PL(1,bgv()+badge('house',540,540,0.05,80)+ch('RÉSIDENCE PRINCIPALE',760,0.3,BEIGE,INK,52)+stamp('SUPPRIMÉE',540,960,0.9,GREEN,-6,56),'Supprimée depuis 2023, pour les résidences principales')
    PL(2,PH('PARIS',12519381,ch('MEUBLÉ ET DISPONIBLE : TAXÉ',640,0.3,BEIGE,INK,42)),'Un logement que tu peux occuper à tout moment','real')
    PL(3,bgv()+badge('calendar',540,540,0.05,80)+B('1ER JANVIER',780,0.2,170)+lab('pour l’année entière',540,980,0.6,44),'Ta situation au 1er janvier compte')
    PL(4,bgv()+duo('user','Propriétaire','file-text','Déclaration')+ch('QUI OCCUPE LE LOGEMENT ?',1010,1.2,BEIGE,INK,44),'Tu déclares qui occupe le logement')
    PL(5,bgv()+lab('En cas de changement',540,540,0.05,44,OFF)+B('AVANT LE 1ER JUILLET',780,0.2,110,BEIGE)+flash(0.2,0.4),'Avant le 1er juillet')
    PL(6,bgv()+lab('Oubli ou erreur',540,540,0.05,44,OFF)+B('150 €',780,0.2,260,RED)+flash(0.2,0.4)+lab('par local',540,1000,0.6,44),'150 € d’amende par local')
    PL(7,PH('PARIS2',2422433,ch('GÉRER MES BIENS IMMOBILIERS',640,0.3,BEIGE,INK,42)),'Fais le point sur impots.gouv.fr','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
