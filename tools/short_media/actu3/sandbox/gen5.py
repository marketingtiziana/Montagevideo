# Shorts actu du 17/12/2026, 2e fournée. Usage : python3 gen5.py /home/user/a3 <clé>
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
if K=='llc':
    HK='Tu as une LLC américaine et tu vis hors des États-Unis ? Un formulaire oublié : 25 000 $'
    f=wp(-80,40); y0=150
    pins=pin(*wpt(wp(-75.5,39.2),f,y0,1.0),0.4,'États-Unis')
    add(0,2.4,world(2.4,[],f,y0,1.0,pins)+mark()+hk(HK),'ill','H1a',False)
    add(2.4,T[1],photo(ph('NYF',7044864),T[1]-2.4,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],bgv()+badge('user',540,600,0.05,90)+ch('ASSOCIÉ UNIQUE',800,0.4)+ch('NON AMÉRICAIN',940,0.9,BEIGE,INK)+mark()+C('Associé unique, pas américain : l’IRS a une règle pour toi'),'ill','P2')
    t0=T[2]; add(t0,T[3],bgv()+duo('user','Toi','landmark','Ta LLC')+ch('FORMULAIRE 5472',1010,1.6,BEIGE,INK,52)+mark()+C('Transactions entre toi et ta LLC : formulaire 5472'),'ill','P3')
    t0=T[3]; add(t0,T[4],photo(ph('FORM',6927530),T[4]-t0,1.1,0.45)+ch('+ FORMULAIRE 1120 « PRO FORMA »',640,0.3,BEIGE,INK,40)+mark()+C('Avec un formulaire 1120, rempli pour la forme'),'real','P4')
    t0=T[4]; add(t0,T[5],bgv()+badge('calendar',540,560,0.05,80)+B('15 avril',800,0.2,170,BEIGE)+lab('Exercice calé sur l’année civile',540,990,0.5,42)+mark()+C('Date limite : le 15 avril'),'ill','P5')
    t0=T[5]; add(t0,T[6],bgv()+lab('Dépôt oublié',540,560,0.05,48,OFF)+B('25 000 $',800,0.15,210)+flash(0.15,0.4)+stamp('AMENDE',540,1010,0.6)+mark()+C('Un dépôt oublié : 25 000 $ d’amende'),'ill','P6')
    t0=T[6]; add(t0,T[7],photo(ph('NYN',30532243),T[7]-t0,1.1,0.45)+ch('90 JOURS APRÈS LA RELANCE',560,0.3,VIOLET)+ch('+ 25 000 $',700,2.4,RED,WHITE,56)+flash(2.4,0.35)+mark()+C('Rien 90 jours après la relance : encore 25 000 $'),'real','P7')
    t0=T[7]; add(t0,T[8],bgv()+B('LLC',760,0.05,260)+stamp('OBLIGATIONS',540,1000,0.9)+flash(0.9,0.3)+mark()+C('Une LLC à la mode n’est pas une LLC sans obligations'),'ill','P8')
    t0=T[8]; add(t0,END,bgv()+rows([('1','Qui dépose le 5472 ?',0.1),('2','Qui dépose le 1120 ?',0.5),('3','Avant le 15 avril ?',0.9)],560)+mark()+C('Avant d’ouvrir : qui dépose tes formulaires chaque année ?'),'ill','P9')
elif K=='uae':
    HK='Tu crées ta société à Dubaï pour payer 0 % ? Au-delà d’un seuil, c’est 9 %'
    f=wp(55.3,25.2); y0=207
    pins=pin(*wpt(wp(55.3,25.2),f,y0,0.6),0.4,'Dubaï')+pin(*wpt(wp(2.35,48.86),f,y0,0.6),0.7,'France',WHITE)
    add(0,2.4,world(2.4,[],f,y0,0.6,pins)+mark()+hk(HK),'ill','H1a',False)
    add(2.4,T[1],photo(ph('DXB',31084537),T[1]-2.4,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,8.0,bgv()+badge('landmark',540,540,0.05,80)+B('1er juin 2023',780,0.2,130)+lab('IMPÔT SUR LES SOCIÉTÉS',540,980,0.5,42,BEIGE,900)+flash(0.2,0.3)+mark()+C('Impôt sur les sociétés : exercices ouverts depuis le 1er juin 2023'),'ill','P2a')
    add(8.0,T[2],photo(ph('EMT',30244994),T[2]-8.0,1.1,0.45)+mark()+C('Impôt sur les sociétés : exercices ouverts depuis le 1er juin 2023'),'real','P2b')
    t0=T[2]; add(t0,T[3],bgv()+lab('Bénéfice imposable',540,520,0.05,44,OFF)+B('0 %',760,0.2,230)+lab('jusqu’à 375 000 AED',540,980,0.6,52,BEIGE,900)+mark()+C('Jusqu’à 375 000 dirhams de bénéfice : 0 %'),'ill','P3')
    t0=T[3]; add(t0,T[4],bgv()+lab('Au-delà',540,560,0.0,48,OFF)+B('9 %',800,0.05,300,BEIGE)+flash(0.05,0.45)+mark()+C('Au-delà : 9 %'),'ill','P4')
    t0=T[4]; add(t0,T[5],bgv()+badge('file-text',540,600,0.05,90)+lab('Administration fiscale fédérale',540,800,0.3,42)+ch('INSCRIPTION OBLIGATOIRE',900,0.9,BEIGE,INK)+mark()+C('L’inscription auprès du fisc n’est pas facultative'),'ill','P5')
    t0=T[5]; add(t0,T[6],bgv()+lab('Inscription en retard',540,560,0.05,48,OFF)+B('10 000 AED',800,0.2,170)+flash(0.2,0.4)+stamp('PÉNALITÉ',540,1010,0.7)+mark()+C('Inscription en retard : 10 000 dirhams de pénalité'),'ill','P6')
    t0=T[6]; add(t0,T[7],photo(ph('DXB2',31084537),T[7]-t0,1.16,0.5)+ch('0 % ≠ 0 DÉMARCHE',640,0.2,VIOLET,WHITE,52)+mark()+C('Zéro pour cent, ce n’est pas zéro démarche'),'real','P7')
    t0=T[7]; add(t0,END,bgv()+rows([('1','Ton vrai bénéfice',0.1),('2','Le seuil de 375 000 AED',0.5),('3','L’inscription au fisc',0.9)],560)+mark()+C('Avant Dubaï, fais le calcul sur ton vrai bénéfice'),'ill','P8')
elif K=='fgdr':
    HK='Ton argent sur un compte de paiement en ligne ? La garantie des 100 000 € ne le couvre pas'
    add(0,2.2,mapE(2.2,badge('landmark',PX,PY,0.1,60)+pulse(PX,PY,0.2)+pulse(PX,PY,1.0))+mark()+hk(HK),'ill','H1a',False)
    add(2.2,T[1],photo(ph('APP',38289280),T[1]-2.2,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],photo(ph('VAULT',14866072),T[2]-t0,1.1,0.45)+ch('GARANTIE DES DÉPÔTS',640,0.3,BEIGE,INK)+mark()+C('Faillite de ta banque : dépôts garantis jusqu’à 100 000 €'),'real','P2')
    t0=T[2]; add(t0,T[3],bgv()+B('100 000 €',700,0.05,190)+lab('par client et par banque',540,900,0.3,44)+ch('REMBOURSÉS EN 7 JOURS OUVRABLES',1010,1.2,GREEN,INK,38)+mark()+C('Par client et par banque, remboursés en 7 jours ouvrables'),'ill','P3')
    t0=T[3]; add(t0,T[4],bgv()+badge('smartphone',540,600,0.05,90)+lab('Établissement de paiement',540,790,0.2,46,WHITE,900)+stamp('PAS COUVERT',540,960,0.9)+flash(0.9,0.35)+mark()+C('Établissements de paiement : pas couverts par cette garantie'),'ill','P4')
    t0=T[4]; add(t0,T[5],bgv()+ch('PROTÉGÉ AUTREMENT',460,0.05)+duo('shield-check','Assurance','lock','Cantonnement',0.4,780,False)+mark()+C('Protégé autrement : assurance ou compte de cantonnement'),'ill','P5')
    t0=T[5]; add(t0,T[6],bgv()+duo('smartphone','Ton compte','landmark','Banque',0.05)+ch('COMPTE SÉPARÉ',1000,0.9,BEIGE,INK)+mark()+C('Un compte séparé, ouvert dans une banque'),'ill','P6')
    t0=T[6]; add(t0,T[7],photo(ph('EUR',15965061),T[7]-t0,1.1,0.5)+ch('FAILLITE DE CETTE BANQUE',560,0.3,VIOLET)+ch('GARANTIE : 100 000 € PAR CLIENT',700,2.0,GREEN,INK,40)+mark()+C('Si cette banque fait faillite : garantie jusqu’à 100 000 €'),'real','P7')
    t0=T[7]; add(t0,T[8],bgv()+lab('Pour chaque compte',540,520,0.05,44,OFF)+rows([('?','Banque',0.3),('?','Établissement de paiement',0.8)],620)+mark()+C('Vérifie le statut de chaque compte'),'ill','P8')
    t0=T[8]; VX,VY=eu(-3.7,40.4)
    add(t0,END,mapE(END-t0,badge('landmark',PX,PY,0.05,60)+rev(270,680,240,500,dpath(ARC_UP,240,500),0.3,0.5,'y',-1)+badge('landmark',VX,VY,0.7,52,BEIGE,INK)
        +lab('Banque 1',PX,PY-110,0.1,34,WHITE,900)+lab('Banque 2',VX,VY+110,0.8,34,WHITE,900))+mark()+C('Ne laisse jamais toute ta trésorerie au même endroit'),'ill','P9')
elif K=='ukid':
    HK='Tu diriges une LTD anglaise ? Sans vérification d’identité, tu es dans l’illégalité'
    f=wp(-0.12,51.5); y0=330
    pins=pin(*wpt(wp(-0.12,51.5),f,y0,1.2),0.4,'Londres')
    add(0,2.4,world(2.4,[],f,y0,1.2,pins)+mark()+hk(HK),'ill','H1a',False)
    add(2.4,T[1],photo(ph('LON',19211707),T[1]-2.4,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],bgv()+badge('calendar',540,540,0.05,80)+B('18 nov. 2025',780,0.2,150)+lab('COMPANIES HOUSE',540,980,0.5,42,BEIGE,900)+flash(0.2,0.3)+mark()+C('Depuis le 18 novembre 2025, Companies House l’impose'),'ill','P2')
    t0=T[2]; add(t0,T[3],bgv()+duo('user','Directeurs','users','Contrôle',0.05,700,False)+ch('IDENTITÉ VÉRIFIÉE',1000,1.2,GREEN,INK)+mark()+C('Chaque directeur, chaque personne qui contrôle la société'),'ill','P3')
    t0=T[3]; add(t0,T[4],bgv()+ch('SOCIÉTÉS EXISTANTES',460,0.05)+track(760,90,990,0.3,'Nov. 2025','12 mois',1.4)+mark()+C('Sociétés existantes : 12 mois de transition'),'ill','P4')
    t0=T[4]; add(t0,T[5],photo(ph('DOC',6927546),T[5]-t0,1.1,0.45)+ch('CONFIRMATION ANNUELLE',640,0.3,BEIGE,INK)+mark()+C('Vérification avec la confirmation annuelle suivante'),'real','P5')
    t0=T[5]; add(t0,T[6],bgv()+lab('Transition',540,600,0.0,48,OFF)+B('TERMINÉE',800,0.05,170,BEIGE)+flash(0.05,0.45)+mark()+C('Cette transition est terminée'),'ill','P6')
    t0=T[6]; add(t0,T[7],photo(ph('BEN',14434677),T[7]-t0,1.1,0.45)+stamp('INFRACTION',540,700,0.5,RED,-8,64)+flash(0.5,0.35)+mark()+C('Diriger sans identité vérifiée : une infraction'),'real','P7')
    t0=T[7]; add(t0,T[8],bgv()+rows([('1','Poursuites',0.1),('2','Amendes',0.9),('3','Interdiction d’être directeur',1.8)],560)+mark()+C('Poursuites, amendes, interdiction d’être directeur'),'ill','P8')
    t0=T[8]; add(t0,END,bgv()+badge('search',540,620,0.05,90)+ch('VÉRIFIE TON STATUT',860,0.4,BEIGE,INK,52)+lab('Companies House',540,1040,0.7,44,WHITE,900)+mark()+C('Vérifie ton statut sur Companies House dès aujourd’hui'),'ill','P9')
elif K=='nr20':
    HK='Tu vis à l’étranger et tu touches encore des revenus en France ? Taux minimum : 20 %'
    add(0,2.4,mapE(2.4,badge('home',PX,PY,0.1,60)+pulse(PX,PY,0.2)+pulse(PX,PY,1.0))+mark()+hk(HK),'ill','H1a',False)
    add(2.4,T[1],photo(ph('ROOF',19241383),T[1]-2.4,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],bgv()+badge('landmark',540,580,0.05,90)+lab('Non-résidents',540,770,0.2,48,WHITE,900)+ch('UN PLANCHER D’IMPÔT',880,0.8,BEIGE,INK)+mark()+C('Non-résidents : l’impôt sur tes revenus français a un plancher'),'ill','P2')
    t0=T[2]; add(t0,T[3],photo(ph('APT',21856113),T[3]-t0,1.1,0.45)+ch('LOYERS DE SOURCE FRANÇAISE',640,0.3,BEIGE,INK)+mark()+C('Par exemple, les loyers d’un bien gardé en France'),'real','P3')
    t0=T[3]; add(t0,T[4],bgv()+B('20 %',720,0.05,260)+flash(0.05,0.4)+lab('jusqu’à 29 579 € de revenu net imposable',540,960,0.6,40)+mark()+C('20 % jusqu’à 29 579 € de revenu net imposable'),'ill','P4')
    t0=T[4]; add(t0,T[5],bgv()+B('30 %',720,0.05,260,BEIGE)+flash(0.05,0.4)+lab('au-delà de 29 579 €',540,960,0.4,44)+ch('REVENUS 2025',1040,1.4)+mark()+C('30 % au-delà : seuils des revenus 2025'),'ill','P5')
    t0=T[5]; add(t0,T[6],bgv()+lab('La porte de sortie',540,600,0.0,48,OFF)+B('TAUX MOYEN',800,0.1,150,BEIGE)+flash(0.1,0.4)+mark()+C('La porte de sortie : le taux moyen'),'ill','P6')
    t0=T[6]; add(t0,T[7],photo(ph('TAX',6863340),T[7]-t0,1.1,0.5)+ch('REVENUS FRANÇAIS + ÉTRANGERS',560,0.3,VIOLET)+ch('APPLIQUÉ S’IL EST PLUS FAVORABLE',700,2.2,GREEN,INK,38)+mark()+C('Tous tes revenus déclarés : taux moyen s’il est plus favorable'),'real','P7')
    t0=T[7]; add(t0,END,bgv()+rows([('1','Taux minimum : 20 % ou 30 %',0.1),('2','Taux moyen',0.5),('3','Garde le plus favorable',0.9)],560)+mark()+C('Avant ta déclaration, compare les deux calculs'),'ill','P8')
elif K=='beck':
    HK='Tu t’installes en Espagne pour travailler ? Un régime spécial peut fixer ton impôt à 24 %'
    f=wp(-3.7,40.4); y0=158
    pins=pin(*wpt(wp(-3.7,40.4),f,y0,1.0),0.4,'Espagne')+pin(*wpt(wp(2.35,48.86),f,y0,1.0),0.7,'France',WHITE)
    add(0,2.4,world(2.4,[],f,y0,1.0,pins)+mark()+hk(HK),'ill','H1a',False)
    add(2.4,T[1],photo(ph('MAD',39529819),T[1]-2.4,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],bgv()+ch('RÉGIME DES IMPATRIÉS',540,0.05)+B('LOI BECKHAM',780,0.3,140,BEIGE)+flash(0.3,0.3)+mark()+C('Le régime des impatriés : la loi Beckham'),'ill','P2')
    t0=T[2]; add(t0,T[3],bgv()+B('24 %',720,0.05,260)+flash(0.05,0.4)+lab('jusqu’à 600 000 € de base imposable générale',540,960,0.6,38)+mark()+C('24 % jusqu’à 600 000 € de base imposable générale'),'ill','P3')
    t0=T[3]; add(t0,T[4],bgv()+lab('Au-delà',540,560,0.0,48,OFF)+B('47 %',800,0.05,280,BEIGE)+flash(0.05,0.45)+mark()+C('47 % au-delà'),'ill','P4')
    t0=T[4]; add(t0,T[5],bgv()+ch('DURÉE DU RÉGIME',460,0.05)+track(760,90,990,0.3,'Arrivée','+ 5 ans',1.4)+mark()+C('L’année d’arrivée, plus les 5 suivantes'),'ill','P5')
    t0=T[5]; add(t0,T[6],photo(ph('BCN',9022637),T[6]-t0,1.1,0.45)+ch('PAS RÉSIDENT LES 5 ANS AVANT',640,0.3,BEIGE,INK,40)+mark()+C('Condition : pas résident fiscal en Espagne les 5 années précédentes'),'real','P6')
    t0=T[6]; add(t0,T[7],bgv()+badge('calendar',540,540,0.05,80)+B('6 MOIS',770,0.2,170,BEIGE)+lab('après le début de ton activité',540,960,0.6,42)+ch('SÉCURITÉ SOCIALE ESPAGNOLE',1040,1.6)+mark()+C('6 mois après le début d’activité déclaré à la sécurité sociale'),'ill','P7')
    t0=T[7]; add(t0,T[8],bgv()+badge('file-text',540,560,0.05,80)+B('MODELO 149',800,0.2,150)+mark()+C('La demande : modelo 149'),'ill','P8')
    t0=T[8]; add(t0,END,photo(ph('VAL',28898221),END-t0,1.1,0.45)+mark()+C('Arrive en Espagne avec ton dossier déjà prêt'),'real','P9')
elif K=='m720':
    HK='Tu vis en Espagne et tu as gardé des comptes en France ? Au-delà de 50 000 €, déclaration obligatoire'
    f=wp(-1,44); y0=220
    pins=pin(*wpt(wp(-3.7,40.4),f,y0,1.0),0.4,'Espagne')+pin(*wpt(wp(2.35,48.86),f,y0,1.0),0.7,'France',WHITE)
    add(0,2.4,world(2.4,[],f,y0,1.0,pins)+mark()+hk(HK),'ill','H1a',False)
    add(2.4,T[1],photo(ph('VST',17573943),T[1]-2.4,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],bgv()+badge('file-text',540,560,0.05,80)+B('MODELO 720',800,0.2,150,BEIGE)+lab('Biens et droits à l’étranger',540,990,0.5,42)+mark()+C('Modelo 720 : la déclaration des biens à l’étranger'),'ill','P2')
    t0=T[2]; add(t0,T[3],bgv()+rows([('1','Comptes',0.3),('2','Titres et assurances',1.7),('3','Immobilier',3.3)],560)+mark()+C('3 catégories : comptes, titres et assurances, immobilier'),'ill','P3')
    t0=T[3]; add(t0,T[4],bgv()+B('50 000 €',760,0.05,200)+flash(0.05,0.4)+lab('par catégorie',540,960,0.4,48)+mark()+C('Dès qu’une catégorie dépasse 50 000 €'),'ill','P4')
    t0=T[4]; add(t0,T[5],bgv()+ch('DÉLAI DE DÉPÔT',460,0.05)+track(760,90,990,0.3,'1er janvier','31 mars',1.4)+mark()+C('À déposer du 1er janvier au 31 mars'),'ill','P5')
    t0=T[5]; add(t0,T[6],bgv()+badge('landmark',540,540,0.05,80)+B('CJUE 2022',770,0.2,150)+stamp('DISPROPORTIONNÉ',540,980,2.2)+flash(2.2,0.3)+mark()+C('2022 : la Cour de justice de l’UE juge ses sanctions disproportionnées'),'ill','P6')
    t0=T[6]; add(t0,T[7],photo(ph('PAR',8910669),T[7]-t0,1.1,0.45)+ch('RÉGIME SPÉCIAL DE SANCTIONS SUPPRIMÉ',640,0.4,GREEN,INK,38)+mark()+C('L’Espagne a supprimé ce régime de sanctions spécial'),'real','P7')
    t0=T[7]; add(t0,T[8],bgv()+lab('Mais',540,580,0.0,48,OFF)+B('OBLIGATION',780,0.1,150,BEIGE)+ch('TOUJOURS EN VIGUEUR',940,0.9,RED,WHITE)+flash(0.9,0.35)+mark()+C('Mais l’obligation de déclarer est toujours là'),'ill','P8')
    t0=T[8]; add(t0,END,photo(ph('EUR2',3943745),END-t0,1.1,0.45)+mark()+C('Fais l’inventaire de tes avoirs hors d’Espagne avant le 31 mars'),'real','P9')
elif K=='ifici':
    HK='Tu vises le Portugal pour le régime des résidents non habituels ? Il est fermé aux nouveaux arrivants'
    f=wp(-9.14,38.72); y0=134
    pins=pin(*wpt(wp(-9.14,38.72),f,y0,1.0),0.4,'Portugal')+pin(*wpt(wp(2.35,48.86),f,y0,1.0),0.7,'France',WHITE)
    add(0,2.4,world(2.4,[],f,y0,1.0,pins)+mark()+hk(HK),'ill','H1a',False)
    add(2.4,T[1],photo(ph('TRM',18908575),T[1]-2.4,1.1,0.45)+mark()+hk(HK)+flash(0.0,0.5),'real','H1b',False)
    t0=T[1]; add(t0,T[2],bgv()+B('RNH',720,0.05,240)+stamp('ABROGÉ',540,930,0.5)+flash(0.5,0.35)+lab('1er janvier 2024',540,1080,0.8,44)+mark()+C('Abrogé au 1er janvier 2024'),'ill','P2')
    t0=T[2]; add(t0,T[3],bgv()+lab('Remplacé par',540,600,0.05,48,OFF)+B('IFICI',800,0.3,240,BEIGE)+flash(0.3,0.3)+mark()+C('Remplacé par un nouveau régime : l’IFICI'),'ill','P3')
    t0=T[3]; add(t0,T[4],bgv()+B('20 %',700,0.05,260)+lab('sur les revenus professionnels éligibles',540,930,0.4,40)+ch('PENDANT 10 ANS',1010,1.4,BEIGE,INK)+mark()+C('20 % sur les revenus éligibles, pendant 10 ans'),'ill','P4')
    t0=T[4]; add(t0,T[5],photo(ph('POR',9138127),T[5]-t0,1.1,0.45)+ch('PAS RÉSIDENT LES 5 ANS AVANT',640,0.3,BEIGE,INK,40)+mark()+C('Condition : pas résident au Portugal les 5 années précédentes'),'real','P5')
    t0=T[5]; add(t0,T[6],bgv()+rows([('1','Recherche',0.2),('2','Enseignement supérieur',1.4),('3','Startups certifiées',2.8),('4','Emplois hautement qualifiés',4.2)],480)+mark()+C('Seules certaines activités y ont droit'),'ill','P6')
    t0=T[6]; add(t0,T[7],bgv()+badge('calendar',540,540,0.05,80)+B('15 janvier',780,0.2,170,BEIGE)+lab('de l’année qui suit ton arrivée',540,970,0.5,42)+mark()+C('Inscription avant le 15 janvier de l’année suivante'),'ill','P7')
    t0=T[7]; add(t0,T[8],bgv()+stamp('EN RETARD',540,700,0.1,RED,-8,64)+flash(0.1,0.35)+lab('Des années de régime perdues',540,900,0.5,44,WHITE,900)+mark()+C('En retard : tu perds des années de régime'),'ill','P8')
    t0=T[8]; add(t0,END,photo(ph('TRM2',16338751),END-t0,1.1,0.45)+mark()+C('Vérifie que ton activité est éligible avant de faire tes valises'),'real','P9')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
