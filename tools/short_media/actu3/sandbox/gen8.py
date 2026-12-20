# Shorts actu du 20/12/2026. Usage : python3 gen8.py /home/user/a3 <clé>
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
if K=='dac':
    HK='Ta banque française a fermé ton compte parce que tu vis à l’étranger ? La loi te donne un droit au compte'
    HOOK(HK,FR(),'BANK',16760549)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+B('DROIT AU COMPTE',780,0.2,120,BEIGE)+lab('Aussi pour les Français de l’étranger',540,980,0.5,40),'Le droit au compte vaut aussi si tu vis à l’étranger')
    PL(2,bgv()+lab('Condition',540,540,0.05,44,OFF)+B('ZÉRO COMPTE',780,0.2,150)+lab('de dépôt individuel en France',540,980,0.5,42),'Ne plus avoir aucun compte individuel en France')
    PL(3,PH('CARDS',7821530,ch('LETTRE DE REFUS OU 15 JOURS SANS RÉPONSE',640,0.3,BEIGE,INK,32)),'Une lettre de refus, ou 15 jours sans réponse','real')
    PL(4,bgv()+duo('file-text','Ton refus','landmark','Banque de France'),'Tu saisis la Banque de France')
    PL(5,bgv()+badge('calendar',540,540,0.05,80)+B('1 JOUR OUVRÉ',780,0.2,150,BEIGE)+flash(0.2,0.4)+lab('pour désigner une banque',540,980,0.5,44),'Une banque désignée en 1 jour ouvré')
    PL(6,bgv()+B('3 JOURS OUVRÉS',760,0.05,130)+lab('pour ouvrir ton compte',540,960,0.4,44)+ch('DOSSIER COMPLET',1100,0.8,BEIGE,INK,40),'Ouverture en 3 jours ouvrés, dossier complet')
    PL(7,PH('CARD2',6956818,ch('SERVICES DE BASE GRATUITS',640,0.3,VIOLET,WHITE,44)),'Carte, virements, prélèvements, RIB : gratuits','real')
    PL(8,bgv()+rows([('1','Demande écrite',0.1),('2','Refus gardé',0.5),('3','Banque de France',0.9)],560),'Garde chaque refus par écrit')
elif K=='reprise':
    HK='Tu as un compte à l’étranger que tu n’as pas déclaré ? Le fisc peut remonter 10 ans en arrière. Pas 3'
    HOOK(HK,FR(),'TAX',6927546)
    PL(1,bgv()+lab('En temps normal',540,540,0.05,44,OFF)+B('3 ANS',780,0.2,250)+lab('pour corriger ton impôt sur le revenu',540,1000,0.5,38),'En temps normal : 3 ans pour corriger ton impôt')
    PL(2,bgv()+ch('REVENUS 2026',460,0.05)+track(760,90,990,0.3,'2026','31/12/2029',1.2),'Revenus 2026 : contrôlables jusqu’au 31 décembre 2029')
    PL(3,bgv()+lab('Comptes à l’étranger non déclarés',540,540,0.05,40,OFF)+B('10 ANS',780,0.2,250,RED)+flash(0.2,0.4),'Comptes étrangers non déclarés : 10 ans')
    PL(4,PH('LOUPE',7691731,ch('PLUS DE 50 000 € DANS L’ANNÉE',640,0.3,BEIGE,INK,40)),'Dès que le total a dépassé 50 000 € dans l’année','real')
    PL(5,bgv()+B('10 ANS',720,0.05,220)+lab('activité jamais déclarée',540,920,0.4,48,BEIGE,900)+stamp('NI FORMALITÉS, NI FISC',540,1080,0.8,RED,-6,38),'Activité jamais déclarée : 10 ans aussi')
    PL(6,bgv()+ch('ANNÉE N',460,0.05)+track(760,90,990,0.3,'N','31/12 N+10',1.2),'Jusqu’au 31 décembre de la 10e année')
    PL(7,PH('DOCS',8970297,ch('LISTE TOUS TES COMPTES',640,0.3,BEIGE,INK,44)),'Liste tous tes comptes dans ta prochaine déclaration','real')
elif K=='ps75':
    HK='Tu loues un bien en France et tu vis ailleurs en Europe ? Tes prélèvements sociaux peuvent tomber à 7,5 %'
    HOOK(HK,EUMAP(CAPS),'VAL',17573929)
    PL(1,bgv()+lab('Loyers et plus-values en France',540,540,0.05,42,OFF)+B('17,2 %',780,0.2,240)+flash(0.2,0.4)+lab('de prélèvements sociaux',540,1000,0.5,44),'Loyers et plus-values immobilières : 17,2 %')
    PL(2,bgv()+rows([('9,2','CSG',0.1),('0,5','CRDS',0.6),('7,5','Prélèvement de solidarité',1.1)],520),'CSG, CRDS et prélèvement de solidarité')
    PL(3,PH('GRC',18319631,ch('SÉCURITÉ SOCIALE UE, EEE OU SUISSE',640,0.3,BEIGE,INK,36)),'Affilié à la sécurité sociale d’un autre pays de l’EEE ou de la Suisse','real')
    PL(4,bgv()+B('CSG + CRDS',740,0.05,150)+stamp('EXONÉRÉ',540,960,0.5,GREEN,-6,60),'Exonéré de CSG et de CRDS')
    PL(5,bgv()+lab('Il ne reste que',540,540,0.05,44,OFF)+B('7,5 %',780,0.2,260,BEIGE)+flash(0.2,0.4)+lab('prélèvement de solidarité',540,1000,0.5,44),'Il ne reste que 7,5 %')
    PL(6,bgv()+EUMAP([(-0.12,51.5)],T[7]-T[6])+ch('ROYAUME-UNI AUSSI',1100,0.4,BEIGE,INK,44),'Les résidents britanniques aussi')
    PL(7,bgv()+badge('file-text',540,560,0.05,80)+ch('ATTESTATION SUR L’HONNEUR',780,0.3,BEIGE,INK,40),'Tu attestes sur l’honneur de ton affiliation')
    PL(8,PH('KEY',7578984),'Vérifie le taux sur ton dernier avis d’impôt','real')
elif K=='pvnr':
    HK='Tu as quitté la France et tu vends ton ancien logement ? Jusqu’à 150 000 € de plus-value peuvent être exonérés'
    HOOK(HK,FR(),'PAR',31543003)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+B('ARTICLE 150 U',780,0.2,150,BEIGE)+lab('Réservé aux non-résidents',540,980,0.5,44),'Une exonération réservée aux non-résidents')
    PL(2,bgv()+EUMAP(CAPS,T[3]-T[2])+ch('RESSORTISSANT UE OU EEE',1100,0.4,BEIGE,INK,40),'Être ressortissant de l’UE ou de l’EEE')
    PL(3,bgv()+lab('Domicilié fiscalement en France',540,540,0.05,42,OFF)+B('2 ANS',780,0.2,250)+lab('d’affilée, avant la vente',540,1000,0.5,44),'Au moins 2 ans d’affilée en France, avant la vente')
    PL(4,PH('BOX',4554242,ch('JUSQU’À LA 10E ANNÉE APRÈS LE DÉPART',640,0.3,BEIGE,INK,34)),'Jusqu’au 31 décembre de la 10e année après ton départ','real')
    PL(5,bgv()+badge('house',540,560,0.05,80)+ch('LOGEMENT LIBRE',760,0.3,BEIGE,INK,56)+lab('depuis le 1er janvier de l’année précédente',540,920,0.6,36),'Au-delà : logement à ta libre disposition')
    PL(6,bgv()+B('150 000 €',740,0.05,200,BEIGE)+flash(0.05,0.4)+ch('UNE SEULE RÉSIDENCE',980,0.5,VIOLET,WHITE,44),'150 000 € de plus-value nette, une seule résidence')
    PL(7,bgv()+duo('user','Toi','house','Le logement')+stamp('PAS PAR UNE SOCIÉTÉ',540,1080,1.4,RED,-6,40),'Détenu en direct, pas par une société')
    PL(8,PH('KEYS',7599735,ch('NOTE LA DATE DE TON DÉPART',640,0.3,BEIGE,INK,40)),'Note la date de ton départ','real')
elif K=='ifi':
    HK='Tu vis à l’étranger et tu as de l’immobilier en France ? L’IFI te concerne dès 1,3 million d’euros'
    HOOK(HK,FR(),'PAR2',2499395)
    PL(1,bgv()+B('IFI',740,0.05,280)+lab('Impôt sur la fortune immobilière',540,960,0.4,44),'L’IFI ne s’arrête pas à la frontière')
    PL(2,bgv()+badge('house',540,560,0.05,80)+ch('IMMOBILIER SITUÉ EN FRANCE',780,0.3,BEIGE,INK,40)+lab('seul imposable',540,930,0.6,44),'Domicile à l’étranger : seul l’immobilier en France est imposable')
    PL(3,PH('VILLA',39102530,ch('BIENS À L’ÉTRANGER : HORS IFI',640,0.3,VIOLET,WHITE,40)),'Tes biens à l’étranger ne comptent pas','real')
    PL(4,bgv()+duo('file-text','Parts de sociétés','house','Immobilier en France'),'Parts de sociétés : selon leur immobilier en France')
    PL(5,bgv()+lab('Patrimoine net taxable',540,520,0.05,44,OFF)+B('1 300 000 €',760,0.2,150,BEIGE)+flash(0.2,0.4)+lab('au 1er janvier',540,980,0.5,44),'Seuil : 1 300 000 € au 1er janvier')
    PL(6,bgv()+lab('Au-dessus du seuil',540,540,0.05,44,OFF)+B('dès 800 000 €',780,0.2,150)+lab('l’impôt se calcule',540,990,0.5,44),'Au-dessus du seuil, calcul dès 800 000 €')
    PL(7,bgv()+badge('file-text',540,560,0.05,80)+ch('DETTES DÉDUCTIBLES',780,0.3,BEIGE,INK,48)+lab('si tu les justifies',540,930,0.6,44),'Dettes liées à ces biens déductibles, si justifiées')
    PL(8,PH('PAR3',31543034),'Fais l’inventaire au 1er janvier','real')
elif K=='div10':
    HK='Tu es gérant majoritaire de ta SARL et tu te verses des dividendes ? Au-delà de 10 %, tu paies des cotisations'
    HOOK(HK,FR(),'DESK',6927353)
    PL(1,bgv()+badge('user',540,540,0.05,80)+ch('GÉRANT MAJORITAIRE SARL OU EURL',760,0.3,BEIGE,INK,36)+lab('régime des indépendants',540,920,0.6,44),'Gérant majoritaire de SARL ou d’EURL : régime des indépendants')
    PL(2,bgv()+lab('Sans cotisations sociales',540,540,0.05,44,OFF)+B('10 %',780,0.2,280,BEIGE)+flash(0.2,0.4)+lab('maximum',540,1000,0.5,44),'Dividendes sans cotisations : jusqu’à 10 %')
    PL(3,bgv()+rows([('1','Capital social',0.1),('2','Primes d’émission',0.6),('3','Compte courant d’associé',1.1)],520),'Capital, primes d’émission, compte courant')
    PL(4,bgv()+duo('user','Toi','users','Conjoint et enfants mineurs',arrowed=False)+ch('ON ADDITIONNE',1010,1.2,BEIGE,INK,48),'On compte aussi conjoint, partenaire de PACS, enfants mineurs')
    PL(5,PH('COINS',7111553,ch('AU-DELÀ : COTISATIONS SOCIALES',640,0.3,BEIGE,INK,40)),'Au-delà : soumis aux cotisations sociales','real')
    PL(6,bgv()+lab('1 000 € de capital',540,520,0.05,44,OFF)+B('100 €',760,0.2,260)+flash(0.2,0.4)+lab('de dividendes sans cotisations',540,990,0.5,40),'1 000 € de capital : 100 € seulement')
    PL(7,bgv()+lab('Président de SAS',540,560,0.05,48,OFF)+B('0 COTISATION',790,0.2,140,BEIGE)+lab('sur les dividendes',540,990,0.5,44),'Président de SAS : pas de cotisations sur les dividendes')
    PL(8,PH('HAND',8112186,ch('CALCULE TON SEUIL DE 10 %',640,0.3,BEIGE,INK,40)),'Avant de distribuer, calcule ton seuil','real')
elif K=='autoliq':
    HK='Tu factures un client professionnel ailleurs dans l’UE ? Ta facture part sans TVA, mais pas sans mention'
    HOOK(HK,EUMAP(CAPS),'EU',15871440)
    PL(1,bgv()+duo('store','Toi en France','landmark','Client pro UE')+ch('PAS DE TVA FRANÇAISE',1010,1.6,BEIGE,INK,44),'Pas de TVA française pour un client pro dans l’UE')
    PL(2,bgv()+B('HORS TAXE',780,0.05,190)+flash(0.05,0.4),'Facture émise hors taxe')
    PL(3,bgv()+lab('Mention obligatoire',540,540,0.05,44,OFF)+B('AUTOLIQUIDATION',780,0.2,110,BEIGE)+flash(0.2,0.4),'Mention obligatoire : autoliquidation')
    PL(4,PH('LAPI',6963848,ch('LA TVA EST DUE PAR TON CLIENT',640,0.3,BEIGE,INK,40)),'La TVA est due par ton client','real')
    PL(5,bgv()+badge('file-text',540,540,0.05,80)+B('DES',760,0.2,250)+lab('Déclaration européenne de services',540,960,0.5,38)+ch('DANS LES 10 JOURS DU MOIS SUIVANT',1100,0.8,BEIGE,INK,32),'Déclaration européenne de services : 10 jours du mois suivant')
    PL(6,bgv()+lab('Client hors UE',540,520,0.05,44,OFF)+ch('TVA NON APPLICABLE',740,0.3,BEIGE,INK,56)+lab('art. 259-1 du CGI',540,900,0.6,48,WHITE,900),'Client hors UE : TVA non applicable, art. 259-1 du CGI')
    PL(7,PH('EU2',33401027,ch('RELIS TES MODÈLES DE FACTURE',640,0.3,BEIGE,INK,40)),'Relis tes modèles de facture','real')
elif K=='retard':
    HK='Tu as déposé ta déclaration de revenus en retard ? C’est 10 % de majoration, et ça peut monter à 40 %'
    HOOK(HK,FR(),'CAL',8962466)
    PL(1,bgv()+lab('Déclaration en retard',540,540,0.05,44,OFF)+B('+ 10 %',780,0.2,260)+flash(0.2,0.4)+lab('sur ton impôt',540,1000,0.5,44),'Déclaration en retard : + 10 %')
    PL(2,bgv()+badge('file-text',540,520,0.05,80)+ch('MISE EN DEMEURE',700,0.3,BEIGE,INK,48)+B('+ 20 %',900,0.6,200)+lab('déclaration dans les 30 jours',540,1080,0.8,40),'Après mise en demeure, dans les 30 jours : 20 %')
    PL(3,bgv()+lab('Toujours rien après 30 jours',540,540,0.05,44,OFF)+B('+ 40 %',780,0.2,260,RED)+flash(0.2,0.4),'Rien après 30 jours : 40 %')
    PL(4,bgv()+lab('Activité occulte',540,540,0.05,44,OFF)+B('+ 80 %',780,0.2,260,RED)+flash(0.2,0.4)+stamp('SANS MISE EN DEMEURE',540,1010,0.7,RED,-6,40),'Activité occulte : 80 %, sans mise en demeure')
    PL(5,PH('CAL2',8962470,ch('0,20 % PAR MOIS EN PLUS',640,0.3,BEIGE,INK,44)),'Plus 0,20 % d’intérêts par mois','real')
    PL(6,bgv()+B('2,4 %',760,0.05,260,BEIGE)+lab('par an d’intérêts de retard',540,980,0.4,44),'Soit 2,4 % sur un an')
    PL(7,PH('PEN',6892909,ch('NOTE LA DATE LIMITE',640,0.3,BEIGE,INK,48)),'Note la date limite dès sa publication','real')
elif K=='ret500':
    HK='Tu vends ta société pour partir à la retraite ? 500 000 € de ta plus-value peuvent échapper à l’impôt sur le revenu'
    HOOK(HK,FR(),'DEAL',8441789)
    PL(1,bgv()+badge('user',540,540,0.05,80)+ch('ABATTEMENT FIXE',760,0.3,BEIGE,INK,56)+lab('Dirigeants de PME qui partent à la retraite',540,920,0.6,36),'L’abattement fixe des dirigeants de PME')
    PL(2,bgv()+lab('Retirés de ta plus-value',540,520,0.05,44,OFF)+B('500 000 €',760,0.2,190,BEIGE)+flash(0.2,0.4)+lab('avant l’impôt sur le revenu',540,990,0.5,44),'500 000 € retirés avant l’impôt sur le revenu')
    PL(3,bgv()+duo('file-text','Flat tax','file-text','Barème',arrowed=False)+ch('DANS LES DEUX CAS',1010,1.2,BEIGE,INK,48),'Flat tax ou barème : dans les deux cas')
    PL(4,bgv()+lab('Titres détenus depuis',540,560,0.05,44,OFF)+B('1 AN',790,0.2,260)+lab('au moins',540,1000,0.5,44),'Titres détenus depuis au moins 1 an')
    PL(5,bgv()+badge('calendar',540,540,0.05,80)+B('31/12/2031',780,0.2,150,BEIGE)+lab('cessions jusqu’à cette date',540,980,0.5,42),'Cessions jusqu’au 31 décembre 2031')
    PL(6,bgv()+lab('Prélèvements sociaux',540,560,0.05,44,OFF)+B('TOUJOURS DUS',780,0.2,140,RED)+lab('sur tout le gain, avant abattement',540,990,0.5,40),'Prélèvements sociaux dus sur tout le gain')
    PL(7,PH('SIGN',8441783,ch('VÉRIFIE TOUTES LES CONDITIONS',640,0.3,BEIGE,INK,40)),'Vérifie les autres conditions avant de signer','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
