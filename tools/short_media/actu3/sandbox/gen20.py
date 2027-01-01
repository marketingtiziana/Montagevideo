# Shorts actu du 01/01/2027. Usage : python3 gen20.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm20.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
if K=='monac':
    HK='Tu es français et tu pars vivre à Monaco pour ne plus payer d’impôt ? En principe, la France continue de t’imposer'
    HOOK(HK,photo(ph('AERI',41770868),2.4,1.1,0.45),'CASI',36883116)
    PL(1,bgv()+badge('file-text',540,540,0.02,80)+ch('ACCORD FRANCE MONACO',760,0.9,BEIGE,INK,54)+lab('signé en 1963',540,930,2.6,50),'La règle est écrite noir sur blanc')
    PL(2,bgv()+two('Nationalité française','Installé à Monaco',0.2,1.3),'L’impôt sur le revenu reste dû en France')
    PL(3,mapE(T[4]-T[3],badge('house',PX,PY,0.1,60)+pulse(PX,PY,0.3)+pulse(PX,PY,1.0)),'Comme si tu habitais encore ici')
    PL(4,bgv()+badge('globe',540,540,0.02,80)+ch('TOUS TES REVENUS',760,0.3,RED,WHITE,62),'Pas seulement ceux de France')
    PL(5,bgv()+badge('user-check',540,540,0.02,80)+ch('NÉ À MONACO',760,2.4,BEIGE,INK,64)+lab('et y avoir toujours vécu',540,930,3.3,48),'Un exemple d’exception')
    PL(6,bgv()+lab('Conseil d’État',540,540,0.1,50,OFF)+B('2014',780,1.2,290)+flash(1.2,0.4),'L’exception est confirmée')
    PL(7,bgv()+badge('user',540,540,0.02,80)+ch('NATIONALITÉ FRANÇAISE',760,0.8,BEIGE,INK,52),'C’est elle qui déclenche la règle')
    PL(8,PH('PORT',2231298,ch('VÉRIFIE AVANT DE PARTIR',430,0.1,BEIGE,INK,50)),'Avec un professionnel','real')
elif K=='esp210':
    HK='Tu as une maison de vacances en Espagne, et tu vis en France ? Même sans la louer, tu dois y payer un impôt'
    HOOK(HK,photo(ph('TARR',6113161),2.4,1.1,0.45),'TERR',32894344)
    PL(1,bgv()+badge('house',540,540,0.02,80)+ch('UN REVENU FICTIF',760,1.0,BEIGE,INK,60)+lab('même si le logement est vide',540,930,2.7,48),'Ce que l’Espagne impose')
    PL(2,bgv()+badge('receipt',540,540,0.02,80)+ch('VALEUR CADASTRALE',760,0.9,BEIGE,INK,58)+lab('écrite sur ta taxe foncière (IBI)',540,930,2.2,46),'La base du calcul')
    PL(3,bgv()+two('2 % de cette valeur','1,1 % dans certaines communes',0.2,1.9),'Le revenu retenu')
    PL(4,bgv()+B('19 %',740,0.9,320,RED)+flash(0.9,0.4)+lab('de ce montant',540,960,1.3,50),'Si tu vis dans l’Union européenne')
    PL(5,bgv()+lab('Valeur cadastrale : 100 000 €',540,540,0.7,46,OFF)+B('380 €',780,3.0,280,BEIGE)+flash(3.0,0.4)+lab('d’impôt par an, à 2 %',540,970,3.4,48),'Un exemple simple')
    PL(6,bgv()+lab('Le formulaire',540,540,0.3,48,OFF)+B('210',780,1.7,320)+flash(1.7,0.4),'La déclaration des non-résidents')
    PL(7,bgv()+lab('Pour l’année 2026',540,500,1.2,48,OFF)+rows([('1','Dès le 1er avril 2027',2.7),('2','Jusqu’au 31 décembre 2027',3.9)],600),'Les dates ont changé')
    PL(8,PH('BALC',4093855,ch('PRÉPARE TA DÉCLARATION',1130,0.9,BEIGE,INK,50)),'Retrouve ta taxe foncière espagnole','real')
elif K=='cni27':
    HK='Ta carte d’identité française date de 2012, et elle a l’air périmée ? Elle est peut-être encore valable, jusqu’en 2027'
    HOOK(HK,FR(),'AIRP',27019194)
    PL(1,bgv()+badge('id-card',540,540,0.02,80)+ch('CARTE BLEUE PLASTIFIÉE',760,1.2,BEIGE,INK,50),'Seulement l’ancien modèle')
    PL(2,bgv()+B('15 ANS',740,1.0,250,BEIGE)+flash(1.0,0.4)+lab('au lieu de 10',540,930,1.5,50),'La date écrite dessus n’a pas changé')
    PL(3,bgv()+badge('user-check',540,540,0.02,80)+ch('ÊTRE MAJEUR',760,0.6,BEIGE,INK,64)+lab('le jour où elle a été faite',540,930,1.2,48),'La condition à remplir')
    PL(4,bgv()+lab('Carte faite en 2013',540,540,0.1,48,OFF)+B('2028',780,1.9,290)+flash(1.9,0.4),'Elle peut durer un an de plus')
    PL(5,bgv()+lab('Ne l’acceptent pas, par exemple',540,500,0.3,46,OFF)+rows([('−','Belgique',1.6),('−','Norvège',2.3),('−','Roumanie',3.1)],580),'En voyage, attention')
    PL(6,EUMAP([(-3.7,40.4),(-9.14,38.72)],T[7]-T[6]),'Espagne et Portugal : tolérée d’habitude')
    PL(7,bgv()+badge('check',540,540,0.02,80)+ch('PRENDS TON PASSEPORT',760,0.7,BEIGE,INK,54),'S’il est valable, c’est plus sûr')
    PL(8,PH('SUIT',9186152,ch('DEMANDE UNE NOUVELLE CARTE',430,0.3,BEIGE,INK,46)),'Avant de partir','real')
elif K=='thai180':
    HK='Tu vis en Thaïlande plus de 180 jours par an ? Tu y deviens résident fiscal'
    HOOK(HK,WORLD(100.5,13.75,'Thaïlande'),'PLAG',34329938)
    PL(1,bgv()+badge('calendar',540,540,0.02,80)+ch('ANNÉE CIVILE',760,0.7,BEIGE,INK,64)+lab('plusieurs séjours s’additionnent',540,930,1.6,46),'Comment compter tes jours')
    PL(2,bgv()+badge('coins',540,540,0.02,80)+ch('REVENUS DE THAÏLANDE',760,0.9,BEIGE,INK,52),'Le résident y paie l’impôt')
    PL(3,bgv()+duo('globe','Gagné ailleurs','landmark','Entré dans le pays',0.6),'En principe, c’est imposé aussi')
    PL(4,bgv()+lab('Un impôt progressif',540,540,0.1,48,OFF)+B('35 %',780,2.1,320,RED)+flash(2.1,0.4),'Le taux le plus haut')
    PL(5,bgv()+badge('calendar-check',540,540,0.02,80)+ch('FIN MARS AU PLUS TARD',760,0.9,BEIGE,INK,62),'La déclaration de l’année d’avant')
    PL(6,bgv()+lab('180 jours ou moins',540,540,0.1,50,OFF)+ch('REVENUS DE THAÏLANDE',760,1.3,BEIGE,INK,52)+lab('seulement',540,930,1.7,50),'Ce qui est imposé là-bas')
    PL(7,mapE(T[8]-T[7],badge('house',PX,PY,0.1,60)+pulse(PX,PY,0.3)+pulse(PX,PY,1.6)),'La France peut encore te compter résident')
    PL(8,PH('BANG',16000743,ch('COMPTE TES JOURS',430,0.1,BEIGE,INK,60)),'Garde tes tampons d’entrée et de sortie','real')
elif K=='permi7':
    HK='Tu pars à l’étranger et tu comptes y conduire ? Dans certains pays, ton permis français ne suffit pas'
    HOOK(HK,FR(),'SCOO',20538274)
    PL(1,EUMAP([(13.4,52.5),(-0.12,51.5),(7.45,46.95)],T[2]-T[1]),'Ici, ton permis français suffit')
    PL(2,bgv()+badge('id-card',540,540,0.02,80)+ch('PERMIS INTERNATIONAL',760,1.6,BEIGE,INK,52),'Demandé en plus par certains pays')
    PL(3,bgv()+B('7,50 €',740,0.2,260,BEIGE)+flash(0.2,0.4)+lab('demande en ligne',540,930,1.5,50),'Le prix de la démarche')
    PL(4,bgv()+B('1 MOIS',740,0.4,250)+flash(0.4,0.4)+lab('avant ton départ, au moins',540,930,1.0,48),'Le bon moment pour le demander')
    PL(5,bgv()+badge('house',540,540,0.02,80)+stamp('TROP TARD',540,820,1.9,RED,-6,90),'Si tu vis déjà à l’étranger')
    PL(6,bgv()+B('185 JOURS',740,0.6,190,RED)+flash(0.6,0.4)+lab('par an dans l’autre pays',540,930,1.5,48),'Sauf études ou mission temporaire')
    PL(7,bgv()+two('Échanger ton permis','Passer le permis local',0.7,3.0),'Les deux solutions sur place')
    PL(8,PH('PALM',20637885,ch('VÉRIFIE AVANT DE PARTIR',430,0.1,BEIGE,INK,50)),'Chaque pays a ses règles','real')
elif K=='arce60':
    HK='Tu es au chômage et tu crées ton entreprise ? Tu peux recevoir 60 % de tes droits restants, en 2 fois'
    HOOK(HK,FR(),'STAR',9430881)
    PL(1,bgv()+B('ARCE',740,1.9,270,BEIGE)+flash(1.9,0.4)+lab('une aide de France Travail',540,930,0.3,48),'Le nom à retenir')
    PL(2,bgv()+two('La moitié au début','Le reste 6 mois après',0.4,2.5),'Deux versements')
    PL(3,bgv()+lab('Droits restants : 20 000 €',540,540,0.7,48,OFF)+B('12 000 €',780,3.0,200,BEIGE)+flash(3.0,0.4)+lab('moins 3 % de retenue',540,950,4.2,48),'Un exemple simple')
    PL(4,bgv()+rows([('1','Fin du contrat de travail',0.5),('2','Création de l’entreprise',1.6)],600),'L’ordre à respecter')
    PL(5,bgv()+badge('check',540,540,0.02,80)+ch('D’ABORD L’ACRE',760,0.8,BEIGE,INK,62)+lab('la réduction de cotisations',540,930,1.9,48),'La condition à ne pas oublier')
    PL(6,bgv()+rows([('+','Activité toujours en cours',1.2),('−','CDI à temps plein',3.3)],600),'Pour le deuxième versement')
    PL(7,bgv()+badge('ban',540,540,0.02,80)+ch('PLUS DE CUMUL',760,1.2,RED,WHITE,62)+lab('allocations et revenus d’activité',540,930,2.1,46),'Ce que tu perds avec cette aide')
    PL(8,PH('DUOS',3747115,ch('COMPARE LES 2 OPTIONS',430,0.1,BEIGE,INK,52)),'Avec France Travail, avant de créer','real')
elif K=='retr1k':
    HK='Tu touches une retraite imposée en France ? Ton abattement de 10 % est maintenant limité à 1 000 €'
    HOOK(HK,FR(),'SENI',6975193)
    PL(1,bgv()+badge('calculator',540,540,0.02,80)+ch('L’ABATTEMENT',760,0.1,BEIGE,INK,64)+lab('enlevé avant le calcul de l’impôt',540,930,1.9,46),'Une part de retraite non imposée')
    PL(2,bgv()+lab('Le maximum, jusqu’ici',540,540,0.1,48,OFF)+B('4 439 €',780,1.3,230)+flash(1.3,0.4),'L’ancienne limite')
    PL(3,bgv()+badge('house',540,540,0.02,80)+ch('PAR FOYER FISCAL',760,0.8,RED,WHITE,60),'Pas par personne')
    PL(4,bgv()+lab('Couple, 30 000 € de retraites',540,500,0.4,46,OFF)+rows([('1','Avant : 3 000 € déduits',2.9),('2','Maintenant : 1 000 €',4.9)],600),'Un exemple simple')
    PL(5,bgv()+B('+ 2 000 €',740,0.9,200,RED)+flash(0.9,0.4)+lab('de revenu imposable',540,920,1.3,48),'Le résultat pour ce couple')
    PL(6,bgv()+badge('shield-check',540,540,0.02,80)+ch('UNE EXCEPTION',760,2.8,BEIGE,INK,62)+lab('pour les revenus de 2026',540,930,3.6,48),'Si tu n’as pas payé d’impôt sur 2025')
    PL(7,bgv()+two('Pensions d’invalidité','Pensions alimentaires',0.2,1.3),'Non concernées par cette limite')
    PL(8,PH('CALC',6517342,ch('VÉRIFIE LE MONTANT',430,0.1,BEIGE,INK,58)),'Dans ta prochaine déclaration','real')
elif K=='itin3':
    HK='Tu as un numéro fiscal américain à ton nom ? Si tu ne l’utilises pas pendant 3 ans, il expire'
    HOOK(HK,WORLD(-74,40.7,'États-Unis'),'NYCS',32479337)
    PL(1,bgv()+B('ITIN',740,0.1,300,BEIGE)+flash(0.1,0.4)+lab('sans numéro de sécurité sociale américain',540,950,1.3,42),'À quoi il sert')
    PL(2,bgv()+badge('calendar-x',540,540,0.02,80)+ch('31 DÉCEMBRE',760,0.4,RED,WHITE,66)+lab('après 3 années sans déclaration',540,930,1.9,46),'La date où il expire')
    PL(3,bgv()+lab('Deux numéros différents',540,500,0.2,48,OFF)+rows([('1','ITIN : toi',0.9),('2','EIN : ta LLC',1.7)],600),'Ne les confonds pas')
    PL(4,bgv()+badge('file-text',540,540,0.02,80)+ch('RENOUVELLEMENT',760,2.3,BEIGE,INK,58),'Avant ta prochaine déclaration')
    PL(5,bgv()+rows([('−','Du retard',0.6),('−','Des pénalités',2.5),('−','Des intérêts',3.3)],560),'Ce que tu risques')
    PL(6,bgv()+lab('Le formulaire',540,540,0.2,48,OFF)+B('W-7',780,1.2,320,BEIGE)+flash(1.2,0.4),'Celui du fisc américain')
    PL(7,bgv()+badge('receipt',540,540,0.02,80)+ch('PAS DE RENOUVELLEMENT',760,2.9,None,WHITE,50),'Si des tiers l’utilisent pour tes paiements')
    PL(8,PH('FORM',6927546,ch('VÉRIFIE LA DATE',1130,0.1,BEIGE,INK,60)),'Celle de ta dernière déclaration américaine','real')
elif K=='depg10':
    HK='Tu quittes ton logement en France pour partir à l’étranger ? Ton propriétaire a 1 ou 2 mois pour te rendre ton dépôt de garantie'
    HOOK(HK,FR(),'KEYS',7578984)
    PL(1,bgv()+B('1 MOIS',740,0.1,250,BEIGE)+flash(0.1,0.4)+lab('si tout est conforme à l’entrée',540,930,1.2,46),'Après l’état des lieux de sortie')
    PL(2,bgv()+B('2 MOIS',740,0.05,250)+flash(0.05,0.4),'S’il y a des différences')
    PL(3,bgv()+badge('key',540,540,0.02,80)+ch('REMISE DES CLÉS',760,0.5,BEIGE,INK,60),'Le délai commence ce jour-là')
    PL(4,bgv()+B('+ 10 %',740,1.5,270,RED)+flash(1.5,0.4)+lab('du loyer, par mois de retard commencé',540,950,2.3,44),'La pénalité pour le propriétaire')
    PL(5,bgv()+lab('Loyer 800 €, 3 mois de retard',540,540,0.6,46,OFF)+B('+ 240 €',780,3.3,240,BEIGE)+flash(3.3,0.4),'Un exemple simple')
    PL(6,bgv()+badge('map-pin',540,540,0.02,80)+stamp('PÉNALITÉ PERDUE',540,820,2.5,RED,-6,70),'Si ton adresse manquante cause le retard')
    PL(7,bgv()+badge('mail',540,540,0.02,80)+ch('LETTRE RECOMMANDÉE',760,1.0,BEIGE,INK,54)+lab('avec avis de réception',540,930,2.1,48),'Pour réclamer ton argent')
    PL(8,PH('BOXE',4569338,ch('DONNE TA NOUVELLE ADRESSE',430,0.1,BEIGE,INK,46)),'Le jour où tu rends les clés','real')
elif K=='urs30':
    HK='Tu es indépendant, ou tu as des salariés en France ? L’Urssaf peut contrôler tes 3 dernières années'
    HOOK(HK,FR(),'LETT',9841341)
    PL(1,bgv()+two('Tes cotisations','Les montants déclarés',0.5,1.7),'Ce que l’Urssaf vérifie')
    PL(2,bgv()+lab('L’avis de contrôle',540,540,0.9,48,OFF)+B('30 JOURS',780,2.2,210,BEIGE)+flash(2.2,0.4)+lab('avant, au moins',540,950,2.6,48),'En principe, tu es prévenu')
    PL(3,bgv()+lab('Fraude ou travail dissimulé',540,540,0.1,46,OFF)+B('5 ANS',780,3.0,290,RED)+flash(3.0,0.4),'Là, le contrôle remonte plus loin')
    PL(4,bgv()+badge('mail',540,540,0.02,80)+ch('LETTRE D’OBSERVATIONS',760,0.7,BEIGE,INK,52),'À la fin du contrôle')
    PL(5,bgv()+rows([('+','Tout est en ordre',0.5),('−','Des cotisations à payer',1.8)],600),'Ce qu’elle peut dire')
    PL(6,bgv()+B('30 JOURS',740,0.4,210,BEIGE)+flash(0.4,0.3),'Le minimum pour répondre')
    PL(7,bgv()+badge('ban',540,540,0.02,80)+ch('PAS DE MISE EN DEMEURE',760,1.6,BEIGE,INK,50),'Pendant ce délai')
    PL(8,PH('FILE',34293526,ch('CLASSE TES DOCUMENTS',430,0.1,BEIGE,INK,54)),'Factures, contrats, déclarations','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
