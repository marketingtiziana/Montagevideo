# Shorts actu du 18/12/2026. Usage : python3 gen6.py /home/user/a3 <clé>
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
if K=='cesop':
    HK='Tu encaisses des paiements venus d’autres pays de l’UE ? Au-delà de 25 par trimestre, le fisc reçoit tes données'
    HOOK(HK,EUMAP(CAPS),'TPE',5239804)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+B('CESOP',780,0.2,220,BEIGE)+lab('Depuis le 1er janvier 2024',540,990,0.5,44)+flash(0.2,0.3),'Depuis le 1er janvier 2024 : le fichier européen CESOP')
    PL(2,PH('EUP',38298900,ch('BANQUES ET PRESTATAIRES DE PAIEMENT',640,0.3,BEIGE,INK,36)),'Banques et prestataires de paiement déclarent les bénéficiaires','real')
    PL(3,bgv()+lab('Paiements reçus d’un autre pays de l’UE',540,540,0.05,40,OFF)+B('+ de 25',780,0.2,230)+flash(0.2,0.4)+ch('PAR TRIMESTRE',990,0.7,BEIGE,INK),'Plus de 25 paiements transfrontaliers sur un trimestre')
    PL(4,bgv()+rows([('1','Ton nom',0.2),('2','Ton IBAN',0.9),('3','Le montant',1.6),('4','La date et l’heure',2.3)],480),'Nom, IBAN, montant, date et heure de chaque paiement')
    PL(5,bgv()+ch('TRANSMISSION CHAQUE TRIMESTRE',520,0.05)+B('5 ans',800,0.3,220,BEIGE)+lab('de conservation dans la base européenne',540,1000,0.6,38),'Transmis chaque trimestre, gardé 5 ans')
    PL(6,PH('IBAN',6214377,ch('EUROFISC',640,0.3,VIOLET,WHITE,56)),'Partagé entre experts antifraude via Eurofisc','real')
    PL(7,bgv()+B('INVISIBLE',760,0.05,170)+stamp('FAUX',540,980,0.7)+flash(0.7,0.35),'Encaisser depuis l’étranger n’a jamais été invisible')
    PL(8,bgv()+rows([('1','Où tu vis',0.1),('2','Où tu vends',0.5),('3','Où tu déclares',0.9)],560),'Déclare tes ventes là où elles doivent l’être')
elif K=='dac7':
    HK='Tu vends sur une plateforme en ligne ? Dès 30 ventes ou plus de 2 000 €, le fisc est prévenu'
    HOOK(HK,EUMAP(CAPS),'BOX',4440800)
    PL(1,bgv()+badge('store',540,560,0.05,80)+ch('PLATEFORMES EN LIGNE',780,0.3)+lab('déclarent leurs vendeurs depuis 2023',540,930,0.6,42),'Depuis 2023, les plateformes déclarent leurs vendeurs')
    PL(2,bgv()+B('DAC7',760,0.05,260,BEIGE)+flash(0.05,0.4)+lab('Règle européenne, reprise dans le CGI',540,990,0.5,40),'La règle européenne DAC7, reprise dans le code général des impôts')
    PL(3,bgv()+lab('Seule exception',540,500,0.05,44,OFF)+B('– de 30 ventes',700,0.2,130)+lab('et',540,850,0.6,44,OFF)+B('2 000 € max',990,0.8,130,BEIGE),'Exception : moins de 30 ventes et 2 000 € maximum')
    PL(4,PH('SHOP',6969926,ch('TRANSMIS AVANT LE 31 JANVIER',640,0.3,BEIGE,INK,40)),'Au-delà : transmis au fisc avant le 31 janvier','real')
    PL(5,bgv()+badge('file-text',540,560,0.05,80)+ch('TON RÉCAPITULATIF',780,0.3,BEIGE,INK)+lab('Nombre d’opérations et montant perçu',540,930,0.6,40),'Tu reçois un récapitulatif : opérations et montant')
    PL(6,bgv()+B('DÉCLARÉ',700,0.05,170)+lab('≠',540,860,0.4,90,WHITE,900)+B('IMPOSABLE',1010,0.5,160,BEIGE),'Déclaré ne veut pas dire imposable')
    PL(7,PH('BOX2',6169022,ch('LE FISC A DÉJÀ LES CHIFFRES',640,0.2,RED,WHITE,40)+flash(0.2,0.3)),'Mais le fisc a déjà les chiffres','real')
    PL(8,bgv()+rows([('1','Récap de chaque plateforme',0.1),('2','Ta déclaration',0.5),('3','Compare les deux',0.9)],560),'Compare chaque récapitulatif à ta déclaration')
elif K=='oss':
    HK='Tu vends en ligne à des particuliers dans l’UE ? Au-delà de 10 000 €, c’est la TVA de leur pays'
    HOOK(HK,EUMAP(CAPS),'LAP',8937449)
    PL(1,bgv()+badge('calendar',540,540,0.05,80)+B('1er juillet 2021',780,0.2,120,BEIGE)+lab('Un seuil unique pour toute l’UE',540,980,0.5,42),'Depuis le 1er juillet 2021 : un seuil unique pour toute l’UE')
    PL(2,bgv()+B('10 000 €',740,0.05,210)+flash(0.05,0.4)+lab('HT par an, ventes à distance additionnées',540,960,0.4,38),'10 000 € HT par an, toutes tes ventes à distance additionnées')
    PL(3,bgv()+lab('En dessous',540,560,0.05,48,OFF)+B('TVA de ton pays',800,0.2,120),'En dessous : la TVA de ton pays')
    PL(4,PH('PARC',6169022,ch('AU-DELÀ : TVA DU PAYS DU CLIENT',640,0.3,BEIGE,INK,40)),'Au-delà : le taux du pays où vit ton client','real')
    PL(5,bgv()+badge('landmark',540,560,0.05,80)+B('OSS',800,0.2,240,BEIGE)+lab('Le guichet unique',540,1000,0.5,44),'Un guichet unique : l’OSS')
    PL(6,bgv()+ch('1 DÉCLARATION PAR TRIMESTRE',520,0.05)+track(760,90,990,0.3,'Trimestre','+ 1 mois',1.2),'Une déclaration par trimestre, avant la fin du mois suivant')
    PL(7,PH('EUR',15965061,ch('MAUVAIS TAUX = MARGE PERDUE',640,0.2,RED,WHITE,40)+flash(0.2,0.3)),'Un mauvais taux pendant des années : ta marge part en TVA','real')
    PL(8,bgv()+rows([('1','Ventes vers l’UE',0.1),('2','Pays par pays',0.5),('3','Avant le 31 décembre',0.9)],560),'Additionne tes ventes vers l’UE, pays par pays')
elif K=='b123':
    HK='Tu vis en France avec une société à l’étranger ? Ses bénéfices peuvent être taxés chez toi'
    HOOK(HK,FR(),'PAR',22250268)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+B('ARTICLE 123 bis',780,0.2,120,BEIGE)+lab('Code général des impôts',540,980,0.5,44),'L’article 123 bis du code général des impôts')
    PL(2,bgv()+duo('user','Domicilié en France','landmark','Structure à l’étranger')+ch('AU MOINS 10 %',1010,1.6,BEIGE,INK,52),'Domicilié en France, au moins 10 % d’une structure étrangère')
    PL(3,bgv()+lab('Impôt inférieur d’au moins',540,560,0.05,44,OFF)+B('40 %',790,0.2,260)+flash(0.2,0.4)+lab('à l’impôt français',540,1010,0.5,44),'Régime privilégié : impôt inférieur d’au moins 40 %')
    PL(4,PH('DOCS',8970297,ch('ACTIF SURTOUT FINANCIER',640,0.3,BEIGE,INK,40)),'Et un actif surtout financier : titres, créances, placements','real')
    PL(5,bgv()+lab('Bénéfices imposés en France',540,560,0.05,44,OFF)+B('REVENUS',780,0.2,170)+lab('de capitaux mobiliers',540,980,0.5,48,BEIGE,900),'Imposés en France comme revenus de capitaux mobiliers')
    PL(6,bgv()+ch('UNION EUROPÉENNE',520,0.05)+B('EN PRINCIPE NON',780,0.2,110,GREEN)+stamp('SAUF MONTAGE ARTIFICIEL',540,1000,0.9,RED,-6,40),'Dans l’UE : en principe non, sauf montage artificiel')
    PL(7,bgv()+lab('Oubli de déclaration',540,560,0.05,48,OFF)+B('10 ANS',790,0.2,240,BEIGE)+flash(0.2,0.4)+lab('de reprise pour le fisc',540,1010,0.5,44),'Oubli de déclaration : le fisc remonte 10 ans')
    PL(8,PH('PAR2',8910669),'La société ne change pas l’endroit où tu vis','real')
elif K=='pfu':
    HK='Tu te verses des dividendes ? Depuis 2026, la flat tax est passée à 31,4 %'
    HOOK(HK,FR(),'STK',35638668)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+ch('LFSS 2026',740,0.3,BEIGE,INK,56)+lab('Hausse de la CSG sur les placements',540,900,0.6,42),'La LFSS 2026 augmente la CSG sur les revenus de placement')
    PL(2,bgv()+lab('Prélèvements sociaux',540,520,0.05,44,OFF)+B('17,2 %',720,0.2,170,OFF)+arrow(440,880,0.8,200)+B('18,6 %',1060,1.0,200,BEIGE)+flash(1.0,0.35),'Prélèvements sociaux : de 17,2 % à 18,6 %')
    PL(3,bgv()+lab('12,8 % d’impôt + 18,6 %',540,560,0.05,48,OFF)+B('31,4 %',800,0.3,260)+flash(0.3,0.4),'12,8 % d’impôt + 18,6 % = 31,4 %')
    PL(4,bgv()+badge('calendar',540,560,0.05,80)+lab('Dividendes perçus depuis le',540,760,0.2,44,OFF)+B('1er janvier 2026',900,0.4,120,BEIGE),'Pour les dividendes perçus depuis le 1er janvier 2026')
    PL(5,bgv()+rows([('1','Assurance vie',0.2),('2','Plan épargne logement',0.9),('3','Revenus fonciers',1.6)],520)+ch('RESTENT À 17,2 %',1040,2.2,GREEN,INK),'Assurance vie, PEL et revenus fonciers restent à 17,2 %')
    PL(6,PH('TAX',7111497,ch('BARÈME : ABATTEMENT DE 40 %',640,0.3,BEIGE,INK,40)),'Option barème : abattement de 40 % sur les dividendes','real')
    PL(7,bgv()+B('TOUT OU RIEN',760,0.05,140)+lab('L’option vaut pour tous tes revenus de placement',540,980,0.5,36),'Ce choix vaut pour tous tes revenus de placement de l’année')
    PL(8,bgv()+rows([('1','Flat tax à 31,4 %',0.1),('2','Barème avec abattement',0.5),('3','Compare avant de verser',0.9)],560),'Avant ton prochain versement, fais les deux calculs')
elif K=='regul':
    HK='Tu as oublié de déclarer des revenus ? Corrige avant le fisc : intérêts de retard divisés par 2'
    HOOK(HK,FR(),'NIGHT',21336097)
    PL(1,bgv()+lab('Intérêt de retard',540,520,0.05,44,OFF)+B('0,2 %',740,0.2,230)+lab('par mois, soit 2,4 % par an',540,960,0.5,44),'Intérêt de retard : 0,2 % par mois, 2,4 % par an')
    PL(2,bgv()+badge('file-text',540,540,0.05,80)+ch('DÉCLARATION RECTIFICATIVE SPONTANÉE',740,0.3,BEIGE,INK,36)+B('– 50 %',940,0.8,200,GREEN)+flash(0.8,0.35),'Rectificative spontanée, de bonne foi : intérêts réduits de moitié')
    PL(3,PH('DOC2',8970300,ch('PAYER LES DROITS EN MÊME TEMPS',640,0.3,BEIGE,INK,38)),'Condition : payer les droits en même temps','real')
    PL(4,bgv()+lab('Pendant un contrôle',540,560,0.05,48,OFF)+B('– 30 %',800,0.2,230)+flash(0.2,0.4),'Pendant le contrôle : la réduction tombe à 30 %')
    PL(5,bgv()+lab('Manquement délibéré',540,560,0.05,48,OFF)+B('+ 40 %',800,0.2,240,BEIGE)+stamp('MAJORATION',540,1010,0.7),'Manquement délibéré : 40 % de majoration')
    PL(6,bgv()+lab('Manœuvres frauduleuses',540,560,0.05,48,OFF)+B('+ 80 %',800,0.2,260,RED)+flash(0.2,0.45),'Manœuvres frauduleuses : 80 %')
    PL(7,PH('NIGHT2',6615073),'La peur de réveiller le passé coûte souvent plus cher','real')
    PL(8,bgv()+rows([('1','Tes déclarations passées',0.1),('2','Ce qui manque',0.5),('3','Corrige avant le fisc',0.9)],560),'Fais le point avant que quelqu’un d’autre le fasse')
elif K=='ita':
    HK='Tu passes plus de la moitié de l’année en Italie ? Tu y es résident fiscal, même sans le vouloir'
    HOOK(HK,WORLD(12.5,41.9,'Italie',150,1.0),'MIL',12738635)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+B('2024',780,0.2,220,BEIGE)+lab('Nouvelle règle de résidence fiscale',540,990,0.5,42),'Depuis 2024, l’Italie a réécrit sa règle de résidence')
    PL(2,bgv()+ch('LA MAJEURE PARTIE DE L’ANNÉE',520,0.05)+B('1 SEULE',790,0.3,200)+lab('condition suffit',540,1000,0.6,48,BEIGE,900),'Majeure partie de l’année : une seule condition suffit')
    PL(3,bgv()+rows([('1','Résidence civile',0.2),('2','Domicile',1.0),('3','Présence physique',1.8)],560),'Résidence civile, domicile ou présence physique')
    PL(4,bgv()+B('183 jours',760,0.05,170)+flash(0.05,0.4)+lab('184 les années bissextiles',540,960,0.5,44),'183 jours, 184 les années bissextiles')
    PL(5,PH('ROM',20386742,ch('LES FRACTIONS DE JOURNÉE COMPTENT',640,0.2,BEIGE,INK,38)),'Les fractions de journée comptent','real')
    PL(6,bgv()+badge('house',540,560,0.05,80)+ch('DOMICILE',760,0.3,BEIGE,INK,56)+lab('Relations personnelles et familiales',540,920,0.6,42),'Domicile : là où sont tes relations personnelles et familiales')
    PL(7,bgv()+badge('file-text',540,560,0.05,80)+B('ANAGRAFE',790,0.2,170)+stamp('PRÉSUMÉ RÉSIDENT',540,1010,0.8,RED,-6,44),'Inscrit à l’anagrafe : présumé résident')
    PL(8,PH('ROM2',19855229),'Compte tes jours de présence avant la fin de l’année','real')
elif K=='ita300':
    HK='Tu veux t’installer en Italie avec le forfait fiscal ? Depuis 2026, c’est 300 000 € par an'
    HOOK(HK,WORLD(12.5,41.9,'Italie',150,1.0),'COMO',38835099)
    PL(1,bgv()+ch('FORFAIT NOUVEAUX RÉSIDENTS',520,0.05)+lab('Un montant fixe à la place de l’impôt',540,760,0.3,42)+lab('sur tes revenus de l’étranger',540,840,0.5,42,BEIGE,900),'Un montant fixe à la place de l’impôt sur tes revenus étrangers')
    PL(2,bgv()+lab('Au départ',540,500,0.05,40,OFF)+B('100 000 €',640,0.1,130,OFF)+lab('Arrivée après le 10 août 2024',540,800,0.8,40,OFF)+B('200 000 €',940,1.0,130),'100 000 €, puis 200 000 € après le 10 août 2024')
    PL(3,bgv()+lab('Loi de finances 2026',540,560,0.05,48,OFF)+B('300 000 €',800,0.2,190,BEIGE)+flash(0.2,0.45),'Loi de finances 2026 : 300 000 €')
    PL(4,bgv()+badge('users',540,560,0.05,80)+B('+ 50 000 €',800,0.2,170)+lab('par membre de la famille',540,1000,0.5,44),'+ 50 000 € par membre de la famille')
    PL(5,PH('ROMA',19855229,ch('NON-RÉSIDENT 9 DES 10 ANS',640,0.3,BEIGE,INK,40)),'Non-résident au moins 9 des 10 années précédentes','real')
    PL(6,bgv()+ch('DURÉE MAXIMALE',460,0.05)+track(760,90,990,0.1,'Option','15 ans',0.8),'15 ans au maximum')
    PL(7,PH('COMO2',4886947),'À ce prix : les très gros revenus de l’étranger','real')
    PL(8,bgv()+rows([('1','Ton année d’arrivée',0.1),('2','Le montant de cette année',0.5),('3','Tes vrais revenus',0.9)],560),'Vérifie le montant de l’année de ton arrivée')
elif K=='dxbres':
    HK='Tu pars vivre à Dubaï ? Pour y être résident fiscal : 183 jours, ou 90 avec conditions'
    HOOK(HK,WORLD(55.3,25.2,'Dubaï',207,0.6),'DXM',17963445)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+B('2022',780,0.2,220,BEIGE)+lab('Critères de résidence fiscale des Émirats',540,990,0.5,38),'Les Émirats ont fixé leurs critères en 2022')
    PL(2,bgv()+ch('CRITÈRE 1',520,0.05)+lab('Résidence principale',540,740,0.3,52,WHITE,900)+lab('+ centre de tes intérêts',540,830,0.6,48,BEIGE,900),'Résidence principale et centre de tes intérêts aux Émirats')
    PL(3,bgv()+ch('CRITÈRE 2',520,0.05)+B('183 jours',790,0.2,170)+lab('sur 12 mois consécutifs',540,990,0.5,44),'183 jours sur 12 mois consécutifs')
    PL(4,bgv()+ch('CRITÈRE 3',440,0.05)+B('90 jours',640,0.2,150)+rows([('+','Permis de résidence',0.8),('+','Logement permanent ou emploi',1.6)],800),'90 jours + permis de résidence + logement ou emploi')
    PL(5,PH('DXM2',36070165,ch('JOURS PARTIELS COMPTÉS',640,0.3,BEIGE,INK,40)),'Jours partiels comptés, pas besoin qu’ils se suivent','real')
    PL(6,bgv()+badge('file-text',540,560,0.05,80)+ch('CERTIFICAT DE RÉSIDENCE FISCALE',780,0.3,BEIGE,INK,40),'De quoi demander un certificat de résidence fiscale')
    PL(7,bgv()+lab('Mais la France garde ses critères',540,520,0.05,40,OFF)+rows([('1','Foyer',0.3),('2','Activité',0.8),('3','Intérêts économiques',1.3)],640),'La France applique toujours ses propres critères')
    PL(8,PH('DXM3',16358925),'Garde la preuve de chaque jour passé sur place','real')
elif K=='grc':
    HK='Tu vises la Grèce ? Un forfait de 100 000 € par an peut remplacer l’impôt sur tes revenus étrangers'
    HOOK(HK,WORLD(23.7,37.98,'Grèce',200,1.0),'ATH',14375295)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+B('ARTICLE 5A',780,0.2,150,BEIGE)+lab('Code grec de l’impôt sur le revenu',540,980,0.5,42),'L’article 5A du code grec de l’impôt sur le revenu')
    PL(2,bgv()+B('100 000 €',760,0.05,200)+flash(0.05,0.4)+lab('par an, quel que soit le revenu étranger',540,980,0.4,38),'100 000 € par an, quel que soit ton revenu étranger')
    PL(3,bgv()+badge('users',540,560,0.05,80)+B('+ 20 000 €',800,0.2,170)+lab('par proche ajouté',540,1000,0.5,44),'+ 20 000 € par proche ajouté')
    PL(4,PH('ATH2',38558582,ch('NON-RÉSIDENT 7 DES 8 ANS',640,0.3,BEIGE,INK,40)),'Non-résident 7 des 8 années précédentes','real')
    PL(5,bgv()+lab('Investissement en Grèce',540,540,0.05,44,OFF)+B('500 000 €',770,0.2,190,BEIGE)+lab('dans les 3 ans, sauf cas particulier',540,980,0.5,40),'Investir au moins 500 000 € dans les 3 ans')
    PL(6,bgv()+ch('DURÉE MAXIMALE',460,0.05)+track(760,90,990,0.3,'Option','15 ans',1.4),'15 ans au maximum')
    PL(7,PH('SAN',22880071,ch('FORFAIT ≠ ZÉRO IMPÔT',640,0.2,RED,WHITE,48)+flash(0.2,0.3)),'Un forfait, ce n’est pas zéro impôt','real')
    PL(8,bgv()+rows([('1','Tes vrais revenus',0.1),('2','Le forfait',0.5),('3','Le coût de la vie',0.9)],560),'Fais le calcul sur tes vrais revenus avant de choisir')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
