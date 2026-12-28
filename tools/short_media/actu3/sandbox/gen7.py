# Shorts actu du 19/12/2026. Usage : python3 gen7.py /home/user/a3 <clé>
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
if K=='vop':
    HK='Tu encaisses sur le compte de ta société ? Si ton client tape le mauvais nom, sa banque affiche : ne correspond pas'
    HOOK(HK,EUMAP(CAPS),'PAY',6567548)
    PL(1,bgv()+badge('calendar',540,540,0.05,80)+B('9 octobre 2025',780,0.2,120,BEIGE)+lab('Vérification du bénéficiaire',540,980,0.5,44)+flash(0.2,0.3),'Depuis le 9 octobre 2025 : la vérification du bénéficiaire')
    PL(2,bgv()+duo('user','Ton client','landmark','Ta banque')+ch('NOM + IBAN : ÇA CORRESPOND ?',1010,1.6,BEIGE,INK,44),'Sa banque interroge la tienne : le nom et l’IBAN correspondent-ils ?')
    PL(3,PH('INV',6862446,ch('RAISON SOCIALE OU NOM COMMERCIAL',640,0.3,BEIGE,INK,36)),'Pour une entreprise : raison sociale ou nom commercial','real')
    PL(4,bgv()+rows([('1','Correspond',0.2),('2','Correspond partiellement',0.8),('3','Ne correspond pas',1.4),('4','Vérification impossible',2.0)],480),'Quatre réponses possibles')
    PL(5,bgv()+lab('Ton client peut valider quand même',540,560,0.05,40,OFF)+B('À SES RISQUES',780,0.2,130)+flash(0.2,0.4),'L’argent peut ne pas arriver au bon destinataire')
    PL(6,PH('PAY2',6214377,ch('OBLIGATOIRE ET GRATUIT',640,0.3,VIOLET,WHITE,48)),'Obligatoire et gratuit, virements classiques et instantanés','real')
    PL(7,bgv()+rows([('1','Ton RIB',0.1),('2','Le nom exact du titulaire',0.5),('3','Sur chaque facture',0.9)],560),'Mets le nom exact du titulaire, comme sur ton RIB')
elif K=='cash':
    HK='Tu vis à l’étranger et tu paies en espèces en France ? Le plafond n’est pas le même que pour les résidents'
    HOOK(HK,FR(),'EUR',4201343)
    PL(1,bgv()+lab('Particulier vers professionnel',540,540,0.05,44,OFF)+B('1 000 €',780,0.2,220)+flash(0.2,0.4)+lab('maximum en espèces',540,990,0.5,44),'En France : 1 000 € maximum en espèces')
    PL(2,bgv()+badge('house',540,560,0.05,80)+ch('DOMICILE FISCAL EN FRANCE',780,0.3,BEIGE,INK,40),'Si ton domicile fiscal est en France')
    PL(3,PH('EUR2',22305030,ch('DOMICILE FISCAL HORS DE FRANCE',640,0.3,BEIGE,INK,38)),'Dépense personnelle, domicile fiscal hors de France : le plafond monte','real')
    PL(4,bgv()+B('15 000 €',760,0.05,210,BEIGE)+flash(0.05,0.4)+lab('Professionnel soumis à l’anti-blanchiment',540,980,0.4,36),'15 000 € si le professionnel est soumis à l’anti-blanchiment')
    PL(5,bgv()+B('10 000 €',760,0.05,210)+lab('dans les autres cas',540,980,0.4,44),'10 000 € dans les autres cas')
    PL(6,bgv()+lab('En cas de dépassement',540,540,0.05,44,OFF)+B('5 %',780,0.2,260,RED)+flash(0.2,0.4)+lab('d’amende sur les sommes payées',540,1010,0.5,40),'Amende jusqu’à 5 % des sommes payées en espèces')
    PL(7,bgv()+duo('user','Toi','store','Le professionnel')+ch('MOITIÉ CHACUN',1010,1.6,BEIGE,INK,50),'Partagée entre toi et le professionnel')
    PL(8,PH('EUR3',14608043,ch('PREUVE DE DOMICILE OU VIREMENT',640,0.3,BEIGE,INK,38)),'Garde la preuve de ton domicile fiscal, ou paie par virement','real')
elif K=='douane':
    HK='Tu quittes l’Union européenne avec 10 000 € en liquide ? Sans déclaration, jusqu’à 50 % d’amende'
    HOOK(HK,EUMAP(CAPS),'AIR',38870929)
    PL(1,bgv()+B('10 000 €',760,0.05,210)+flash(0.05,0.4)+lab('ou l’équivalent en devises',540,980,0.4,44),'Dès 10 000 € : déclaration en entrant ou en sortant de l’UE')
    PL(2,bgv()+B('PAS QUE',720,0.05,190)+lab('les billets',540,930,0.4,64,BEIGE,900),'Pas seulement les billets')
    PL(3,bgv()+rows([('1','Pièces',0.1),('2','Chèques au porteur',0.6),('3','Chèques de voyage',1.1),('4','Or',1.6)],480),'Pièces, chèques au porteur, chèques de voyage, or')
    PL(4,PH('GOLD',33539235,ch('MÊME SI L’ARGENT N’EST PAS À TOI',640,0.3,BEIGE,INK,38)),'Celui qui transporte déclare, même si l’argent n’est pas à lui','real')
    PL(5,bgv()+badge('file-text',540,560,0.05,80)+ch('DALIA',760,0.3,BEIGE,INK,64)+lab('En ligne, jusqu’à 30 jours avant',540,920,0.6,42),'En ligne sur DALIA, jusqu’à 30 jours avant')
    PL(6,bgv()+badge('landmark',540,560,0.05,80)+ch('FORMULAIRE EN DOUANE',780,0.3)+lab('avant de passer la frontière',540,930,0.6,42),'Ou sur formulaire, avant de passer la frontière')
    PL(7,bgv()+lab('Sans déclaration',540,540,0.05,44,OFF)+B('50 %',780,0.2,260,RED)+flash(0.2,0.4)+stamp('ARGENT RETENU',540,1010,0.8),'Amende jusqu’à 50 %, et l’argent peut être retenu')
    PL(8,PH('EUR4',19878432),'Liquide ou or : déclare avant de partir','real')
elif K=='efact':
    HK='Tu factures en micro-entreprise ? Le PDF envoyé par mail, c’est bientôt fini'
    HOOK(HK,FR(),'LAPF',6963846)
    PL(1,bgv()+badge('calendar',540,540,0.05,80)+B('1er septembre 2026',780,0.2,110,BEIGE)+lab('Réception électronique pour toutes',540,980,0.5,42),'Depuis le 1er septembre 2026 : toutes les entreprises reçoivent en électronique')
    PL(2,bgv()+lab('Grandes entreprises et ETI',540,560,0.05,44,OFF)+B('ÉMISSION',780,0.2,170)+ch('DÉJÀ OBLIGATOIRE',990,0.6,BEIGE,INK),'Grandes entreprises et ETI : émission déjà obligatoire')
    PL(3,bgv()+lab('PME et micro-entreprises',540,540,0.05,44,OFF)+B('1er septembre 2027',770,0.2,110,BEIGE)+flash(0.2,0.4)+lab('émission obligatoire',540,980,0.5,44),'PME et micro : émission au 1er septembre 2027')
    PL(4,PH('LAP2',6964335,ch('FRANCHISE DE TVA : CONCERNÉ AUSSI',640,0.3,BEIGE,INK,38)),'Même en franchise de TVA, les auto-entrepreneurs sont concernés','real')
    PL(5,bgv()+B('PDF PAR MAIL',760,0.05,130)+stamp('NON CONFORME',540,980,0.7)+flash(0.7,0.35),'Facture scannée ou PDF par mail : plus conforme entre pros')
    PL(6,bgv()+duo('store','Ta facture','landmark','Plateforme agréée'),'La facture passe par une plateforme agréée')
    PL(7,bgv()+badge('users',540,560,0.05,80)+ch('CLIENTS PROS AVEC UN SIREN',780,0.3,BEIGE,INK,40),'Pour tes factures à des pros avec un SIREN en France')
    PL(8,PH('PAP',6862442,ch('TON LOGICIEL EST-IL RELIÉ ?',640,0.3,BEIGE,INK,40)),'Demande à ton logiciel s’il est relié à une plateforme agréée','real')
elif K=='esp':
    HK='Tu vis entre la France et l’Espagne ? Même sous 183 jours, l’Espagne peut te considérer résident fiscal'
    HOOK(HK,WORLD(-3.7,40.4,'Espagne',150,1.0),'MAD',21561716)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+B('ARTICLE 9',780,0.2,170,BEIGE)+lab('Loi espagnole de l’impôt sur le revenu',540,980,0.5,38),'Article 9 de la loi espagnole sur l’impôt sur le revenu')
    PL(2,bgv()+ch('CRITÈRE 1',520,0.05)+B('+ de 183 jours',790,0.2,140)+lab('sur l’année civile',540,990,0.5,44),'Plus de 183 jours en Espagne sur l’année civile')
    PL(3,PH('MAD2',39529819,ch('ABSENCES PONCTUELLES COMPTÉES',640,0.3,BEIGE,INK,38)),'Absences ponctuelles comptées, sauf preuve de résidence ailleurs','real')
    PL(4,bgv()+ch('CRITÈRE 2',520,0.05)+lab('Centre de tes activités',540,740,0.3,52,WHITE,900)+lab('ou de tes intérêts économiques',540,830,0.6,46,BEIGE,900),'Le centre de tes activités ou intérêts économiques en Espagne')
    PL(5,bgv()+B('PRÉSOMPTION',780,0.05,150)+flash(0.05,0.4),'Et il y a une présomption')
    PL(6,PH('FAM',39952007,ch('CONJOINT ET ENFANTS MINEURS',640,0.3,BEIGE,INK,40)),'Conjoint non séparé et enfants mineurs en Espagne : présumé résident','real')
    PL(7,bgv()+B('PRÉSUMÉ RÉSIDENT',760,0.05,120)+stamp('SAUF PREUVE CONTRAIRE',540,980,0.6,RED,-6,40),'Sauf preuve contraire, même si tu voyages')
    PL(8,bgv()+rows([('1','Où vit ta famille',0.1),('2','Où est ton activité',0.5),('3','Où tu passes tes jours',0.9)],560),'Regarde où vivent ta famille et ton activité')
elif K=='prt':
    HK='Tu dors au Portugal plus de 183 nuits ? Tu y es résident fiscal, et pas seulement sur l’année civile'
    HOOK(HK,WORLD(-9.14,38.72,'Portugal',150,1.0),'LIS',5069373)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+B('ARTICLE 16',780,0.2,170,BEIGE)+lab('Code portugais de l’impôt sur le revenu',540,980,0.5,38),'Article 16 du code portugais de l’impôt sur le revenu')
    PL(2,bgv()+B('+ de 183 jours',760,0.05,140)+flash(0.05,0.4)+lab('consécutifs ou non',540,960,0.4,44),'Plus de 183 jours, consécutifs ou non')
    PL(3,bgv()+ch('12 MOIS GLISSANTS',460,0.05)+track(760,90,990,0.3,'Début','12 mois',1.2),'Sur toute période de 12 mois qui commence ou finit dans l’année')
    PL(4,PH('NIGHT',11971258,ch('1 NUIT SUR PLACE = 1 JOUR',640,0.3,BEIGE,INK,44)),'Un jour compte dès qu’il inclut une nuit sur place','real')
    PL(5,bgv()+lab('Moins de 183 jours ?',540,560,0.05,48,OFF)+B('RÉSIDENT QUAND MÊME',790,0.2,110)+flash(0.2,0.4),'Moins de jours : tu peux quand même être résident')
    PL(6,bgv()+badge('house',540,560,0.05,80)+ch('UN LOGEMENT',760,0.3,BEIGE,INK,56)+lab('pour en faire ta résidence habituelle',540,920,0.6,40),'Un logement qui laisse penser à une résidence habituelle')
    PL(7,bgv()+badge('calendar',540,560,0.05,80)+B('JOUR 1',790,0.2,220,BEIGE)+lab('résident dès le premier jour',540,1000,0.5,44),'En principe, résident dès le premier jour')
    PL(8,PH('TRAM',20157706),'Compte tes nuits sur 12 mois glissants','real')
elif K=='sui':
    HK='Tu rêves du forfait fiscal suisse ? Pour l’impôt fédéral, ta base minimum est de 435 000 CHF'
    HOOK(HK,EUMAP([(8.54,47.37)]),'ZRH',28732782)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+B('ARTICLE 14',780,0.2,170,BEIGE)+lab('Imposition d’après la dépense',540,980,0.5,42),'L’imposition d’après la dépense, article 14 de la loi fédérale')
    PL(2,bgv()+duo('file-text','Tes revenus','house','Ton train de vie'),'Calculé sur tes dépenses, pas sur tes revenus')
    PL(3,bgv()+ch('CONDITION 1',520,0.05)+B('PAS SUISSE',780,0.2,160)+lab('pas de nationalité suisse',540,980,0.5,44),'Ne pas avoir la nationalité suisse')
    PL(4,PH('LAKE',40437631,ch('1RE INSTALLATION OU 10 ANS D’ABSENCE',640,0.3,BEIGE,INK,36)),'Première installation, ou après 10 ans d’absence','real')
    PL(5,bgv()+ch('CONDITION 3',520,0.05)+B('AUCUNE ACTIVITÉ',780,0.2,120)+lab('lucrative en Suisse',540,980,0.5,44),'Aucune activité lucrative en Suisse')
    PL(6,bgv()+lab('Base minimum en 2026',540,520,0.05,44,OFF)+B('435 000 CHF',740,0.2,150,BEIGE)+flash(0.2,0.4)+lab('ou 7 fois ton loyer annuel si c’est plus',540,960,0.5,36),'435 000 CHF en 2026, ou 7 fois ton loyer annuel')
    PL(7,bgv()+duo('user','Toi','user','Ton conjoint',arrowed=False)+stamp('FORFAIT PERDU POUR LES DEUX',540,1080,1.4,RED,-6,36),'Si ton conjoint travaille en Suisse, vous le perdez tous les deux')
    PL(8,PH('ZUG',41138775),'Tu comptes travailler en Suisse ? Ce régime n’est pas pour toi','real')
elif K=='uk':
    HK='Tu pensais t’installer à Londres avec le statut de non-dom ? Il n’existe plus depuis avril 2025'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'LDN',18351703)
    PL(1,bgv()+badge('calendar',540,540,0.05,80)+B('6 avril 2025',780,0.2,130,BEIGE)+lab('La résidence remplace le domicile',540,980,0.5,42),'Depuis le 6 avril 2025 : la résidence remplace le domicile')
    PL(2,bgv()+B('NON-DOM',760,0.05,190)+stamp('SUPPRIMÉ',540,980,0.6)+flash(0.6,0.35),'La remittance basis est supprimée')
    PL(3,bgv()+ch('NOUVEAUX ARRIVANTS',460,0.05)+track(760,90,990,0.3,'Arrivée','4 ans',1.2),'Un régime de 4 ans pour les nouveaux arrivants')
    PL(4,bgv()+B('100 %',760,0.05,250,BEIGE)+flash(0.05,0.4)+lab('d’exonération sur tes revenus et plus-values étrangers',540,980,0.4,32),'Revenus et plus-values étrangers exonérés 4 ans')
    PL(5,PH('LDN2',19211707,ch('10 ANS SANS RÉSIDENCE BRITANNIQUE',640,0.3,BEIGE,INK,36)),'Condition : pas résident britannique les 10 ans avant ton arrivée','real')
    PL(6,bgv()+lab('Droits de succession',540,520,0.05,44,OFF)+B('10 ANS SUR 20',760,0.2,140,BEIGE)+lab('et ton patrimoine étranger est concerné',540,980,0.5,38),'10 ans de résidence sur 20 : ton patrimoine étranger est concerné')
    PL(7,PH('LDN3',17649471),'Compte tes années de résidence avant de partir','real')
elif K=='vitale':
    HK='Tu pars travailler à l’étranger et tu gardes ta carte Vitale au cas où ? Tu dois la rendre'
    HOOK(HK,FR(),'HEALTH',7163947)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+B('FIN',760,0.2,240)+flash(0.2,0.4)+lab('du rattachement à la sécurité sociale française',540,980,0.5,34),'Travail à l’étranger : tu ne dépends plus de la sécurité sociale française')
    PL(2,PH('CARD',7821465,ch('RÉSIDENT ET ASSURÉ EN FRANCE',640,0.3,BEIGE,INK,40)),'La carte Vitale : seulement si tu résides et es assuré en France','real')
    PL(3,bgv()+ch('UE, EEE, SUISSE',520,0.05)+lab('Le régime de ton',540,740,0.3,52,WHITE,900)+lab('pays d’installation',540,830,0.6,52,BEIGE,900),'UE, EEE ou Suisse : le régime de ton pays d’installation')
    PL(4,bgv()+ch('AILLEURS',520,0.05)+B('CONVENTION ?',780,0.2,140)+lab('entre la France et ton pays',540,980,0.5,44),'Ailleurs : tout dépend d’une convention de sécurité sociale')
    PL(5,bgv()+lab('Sans convention',540,560,0.05,48,OFF)+B('RÈGLES LOCALES',790,0.2,130),'Sans convention : les règles locales')
    PL(6,bgv()+badge('users',540,560,0.05,80)+B('CFE',790,0.2,240,BEIGE)+lab('Caisse des Français de l’étranger',540,1000,0.5,40),'Adhésion volontaire : la Caisse des Français de l’étranger')
    PL(7,bgv()+duo('landmark','Ton pays','file-text','CFE')+ch('EN PLUS, PAS À LA PLACE',1010,1.6,BEIGE,INK,40),'Elle s’ajoute aux cotisations de ton pays')
    PL(8,PH('GATE',13404732),'Vérifie ta couverture santé avant de partir','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
