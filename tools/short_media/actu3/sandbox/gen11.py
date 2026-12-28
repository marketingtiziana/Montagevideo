# Shorts actu du 23/12/2026. Usage : python3 gen11.py /home/user/a3 <clé>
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
def EUMAPF(pts): return EUMAP(pts,T[3]-T[2])
def WORLD(lon,lat,label,y0=200,sc=1.0,t=2.4):
    f=wp(lon,lat); return world(t,[],f,y0,sc,pin(*wpt(wp(lon,lat),f,y0,sc),0.4,label)+pin(*wpt(wp(2.35,48.86),f,y0,sc),0.7,'France',WHITE))
FR=lambda: mapE(2.4,badge('landmark',PX,PY,0.1,60)+pulse(PX,PY,0.2)+pulse(PX,PY,1.0))
CAPS=[(2.35,48.86),(13.4,52.5),(-3.7,40.4),(12.5,41.9),(4.9,52.4),(-9.14,38.72)]
if K=='boi':
    HK='Tu as une LLC américaine ? Une déclaration obligatoire a été supprimée pour de bon'
    HOOK(HK,WORLD(-77.0,38.9,'États-Unis',200,1.0),'FLAGS',16584311)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+ch('BÉNÉFICIAIRES EFFECTIFS',760,0.3,BEIGE,INK,48)+lab('déclaration au FinCEN',540,920,0.6,44),'La déclaration des bénéficiaires effectifs')
    PL(2,bgv()+duo('store','Société','user','Qui la contrôle ?'),'Qui se cache derrière la société')
    PL(3,bgv()+badge('calendar',540,540,0.05,80)+B('14 AOÛT 2026',780,0.4,150,BEIGE)+flash(0.4,0.4)+lab('règle définitive',540,960,0.8,44),'La règle est définitive')
    PL(4,bgv()+badge('store',540,540,0.02,80)+lab('Créée aux États-Unis',540,710,0.1,46)+stamp('EXEMPTÉE',540,900,0.7,GREEN,-6,84),'Sociétés créées aux États-Unis : exemptées')
    PL(5,PH('NYC',23021269,ch('ON TE FAIT ENCORE PAYER ?',640,0.3,BEIGE,INK,44)),'On te réclame de l’argent ? Pose des questions','real')
    PL(6,bgv()+duo('landmark','Société étrangère','file-text','Enregistrée aux États-Unis')+ch('PEUT RESTER CONCERNÉE',1010,2.4,BEIGE,INK,46),'Exception : les sociétés étrangères')
    PL(7,bgv()+lab('Obligations fiscales',540,540,0.05,44,OFF)+B('5472',780,1.6,280)+flash(1.6,0.4)+lab('ce formulaire reste dû',540,1000,2.4,44),'Tes obligations fiscales restent')
    PL(8,PH('DOCS',8297020,ch('QUOI DÉPOSER, ET À QUI ?',640,0.3,BEIGE,INK,46)),'Demande la liste de tes formulaires','real')
elif K=='ein':
    HK='Tu paies pour obtenir l’EIN de ta LLC ? Le fisc américain le donne gratuitement'
    HOOK(HK,WORLD(-77.0,38.9,'États-Unis',200,1.0),'CHRYS',12383955)
    PL(1,bgv()+badge('store',540,540,0.05,80)+B('EIN',780,0.2,260,BEIGE)+lab('le numéro fiscal de ta société',540,1000,0.6,44),'Le numéro fiscal de ta société')
    PL(2,bgv()+lab('Prix officiel de l’EIN',540,540,0.05,44,OFF)+B('0 $',780,1.4,300,BEIGE)+flash(1.4,0.4),'L’IRS : tu ne dois jamais payer de frais')
    PL(3,bgv()+lab('Pour la demande en ligne',540,480,0.05,44,OFF)+rows([('1','Un numéro fiscal américain',0.6),('2','Une activité aux États-Unis',2.2)],600),'En ligne : deux conditions')
    PL(4,bgv()+duo('file-text','Par fax','landmark','Par courrier',arrowed=False)+ch('SINON',1010,0.3,BEIGE,INK,56),'Sinon, par fax ou par courrier')
    PL(5,bgv()+lab('Le formulaire',540,540,0.05,44,OFF)+B('SS-4',780,0.6,260)+flash(0.6,0.4),'Le formulaire SS-4')
    PL(6,bgv()+lab('Réponse par fax, en général',540,540,0.05,44,OFF)+B('4 JOURS',780,0.8,220,BEIGE)+flash(0.8,0.4)+lab('ouvrés',540,980,1.0,48),'En général sous 4 jours ouvrés')
    PL(7,bgv()+duo('user','L’aide : payante','file-text','Le numéro : gratuit',arrowed=False),'On peut te facturer l’aide, pas le numéro')
    PL(8,PH('LETTER',7083910,ch('GARDE TA LETTRE',640,0.3,BEIGE,INK,54)),'Garde ta lettre de confirmation','real')
elif K=='ltds':
    HK='Tu as plusieurs sociétés pour payer moins d’impôt ? En Angleterre, le taux réduit se divise'
    HOOK(HK,mapE(2.4,badge('landmark',*eu(-0.12,51.5),0.1,60)+pulse(*eu(-0.12,51.5),0.2)+pulse(*eu(-0.12,51.5),1.0)),'LDN',28935017)
    PL(1,bgv()+lab('Jusqu’à 50 000 £ de bénéfice',540,540,0.05,44,OFF)+B('19 %',780,0.4,300,BEIGE)+flash(0.4,0.4),'Le taux réduit : 19 %')
    PL(2,bgv()+lab('Plus de 250 000 £ de bénéfice',540,540,0.05,44,OFF)+B('25 %',780,1.6,300,RED)+flash(1.6,0.4),'Au-delà de 250 000 £ : 25 %')
    PL(3,bgv()+duo('store','Société 1','store','Société 2',arrowed=False)+ch('SEUILS PARTAGÉS',1010,0.9,BEIGE,INK,54),'Les seuils se partagent')
    PL(4,bgv()+badge('user',540,540,0.05,80)+ch('MÊME PERSONNE AUX COMMANDES',760,0.4,BEIGE,INK,42),'Associées : contrôlées par la même personne')
    PL(5,bgv()+lab('Avec 4 sociétés, le seuil tombe à',540,540,0.05,44,OFF)+B('12 500 £',780,1.2,220,RED)+flash(1.2,0.4)+lab('au lieu de 50 000 £',540,980,1.6,44),'50 000 £ divisés par 4')
    PL(6,mapE(T[7]-T[6],badge('store',*eu(-0.12,51.5),0.1,50)+badge('store',*eu(-3.7,40.4),0.6,50)+badge('store',*eu(-9.14,38.72),0.9,50)+badge('store',*eu(12.5,41.9),1.2,50)),'Même une société à l’étranger compte')
    PL(7,bgv()+badge('store',540,560,0.05,80)+ch('SANS AUCUNE ACTIVITÉ',780,0.3,BEIGE,INK,50)+lab('la seule ignorée',540,940,0.9,46),'Seule une société sans activité est ignorée')
    PL(8,PH('POUNDS',30240818,ch('COMPTE TES SOCIÉTÉS',640,0.3,BEIGE,INK,54)),'Avant d’en créer une de plus','real')
elif K=='nosta':
    HK='Tu encaisses des clients en France sans avoir de statut ? Ça porte un nom : travail dissimulé'
    HOOK(HK,FR(),'NIGHT',30756720)
    PL(1,bgv()+badge('file-text',540,540,0.05,80)+stamp('NON DÉCLARÉE',540,840,0.4,RED,-6,72),'Une activité non déclarée est une infraction')
    PL(2,bgv()+lab('Jusqu’à',540,540,0.05,44,OFF)+B('3 ANS',780,0.2,260,RED)+flash(0.2,0.4)+lab('de prison',540,1000,0.4,48),'Jusqu’à 3 ans de prison')
    PL(3,bgv()+lab('Amende, jusqu’à',540,540,0.05,44,OFF)+B('45 000 €',780,0.2,220,RED)+flash(0.2,0.4),'Et 45 000 € d’amende')
    PL(4,PH('CASH',7654184,ch('COTISATIONS À PAYER',640,0.3,BEIGE,INK,52)),'Plus les cotisations jamais versées','real')
    PL(5,bgv()+lab('Majoration',540,540,0.05,44,OFF)+B('+ 35 %',780,0.2,260,RED)+flash(0.2,0.4),'Avec une majoration de 35 %')
    PL(6,bgv()+lab('Interdiction d’exercer',540,540,0.05,44,OFF)+B('5 ANS',780,1.6,260)+flash(1.6,0.4)+lab('maximum',540,1000,1.9,48),'Le tribunal peut t’interdire d’exercer')
    PL(7,bgv()+duo('user','Tes clients','store','Ton activité')+ch('N’ATTENDS PAS',1010,1.2,BEIGE,INK,56),'Tes clients paient déjà ? N’attends pas')
    PL(8,bgv()+badge('landmark',540,540,0.05,80)+ch('GUICHET DES FORMALITÉS',760,0.3,BEIGE,INK,46)+lab('des entreprises',540,920,0.6,46),'Déclare ton activité en ligne')
elif K=='ficp':
    HK='Tu vis à l’étranger avec un crédit impayé en France ? Tu peux être fiché à la Banque de France'
    HOOK(HK,FR(),'CARD',5900093)
    PL(1,bgv()+badge('landmark',540,540,0.02,80)+B('FICP',780,0.15,260,BEIGE)+flash(0.15,0.4),'Le fichier des incidents de crédit')
    PL(2,EUMAPF(CAPS),'Il vise aussi les Français à l’étranger')
    PL(3,bgv()+lab('Mensualités impayées',540,540,0.05,44,OFF)+B('2',780,0.2,320,RED)+flash(0.2,0.4)+lab('d’affilée',540,1000,0.6,48),'Deux mensualités d’affilée')
    PL(4,bgv()+lab('Découvert impayé, dès',540,520,0.05,44,OFF)+B('500 €',760,0.8,260)+flash(0.8,0.4)+lab('60 jours après la mise en demeure',540,980,2.2,44),'Un découvert peut suffire aussi')
    PL(5,bgv()+badge('file-text',540,540,0.05,80)+B('30 JOURS',780,1.5,200,BEIGE)+flash(1.5,0.4)+lab('pour régulariser',540,960,2.0,46),'Un courrier, puis 30 jours')
    PL(6,bgv()+lab('Fiché jusqu’à',540,540,0.05,44,OFF)+B('5 ANS',780,0.6,280,RED)+flash(0.6,0.4),'Sinon, fiché jusqu’à 5 ans')
    PL(7,bgv()+badge('file-text',540,560,0.05,80)+stamp('SUPPRIMÉE',540,840,1.2,GREEN,-6,76),'Tu paies ? L’inscription est supprimée')
    PL(8,PH('PHONE',6964335,ch('DEMANDE TON RELEVÉ',640,0.3,BEIGE,INK,54)),'En ligne, à la Banque de France','real')
elif K=='rfisc':
    HK='Tu vis à Dubaï ou à Londres et tu vends un bien en France ? Il te faut peut-être un représentant fiscal'
    HOOK(HK,FR(),'FACADE',15032465)
    PL(1,mapE(T[2]-T[1],badge('house',PX,PY,0.1,60)+badge('user',*eu(-0.12,51.5),0.5,50,BEIGE,INK)+pulse(*eu(-0.12,51.5),0.7)),'Vendeurs hors de l’Union européenne')
    PL(2,bgv()+duo('user','Représentant','landmark','Impôt'),'Il répond du paiement de l’impôt')
    PL(3,bgv()+ch('DISPENSE 1',480,0.05,VIOLET,WHITE,50)+rows([('1','Union européenne',1.0),('2','Islande, Norvège',2.4)],640),'Tu vis dans l’UE, en Islande ou en Norvège')
    PL(4,bgv()+ch('DISPENSE 2',480,0.05,VIOLET,WHITE,50)+B('150 000 €',780,1.6,200,BEIGE)+flash(1.6,0.4)+lab('prix de vente maximum, par vendeur',540,960,2.0,42),'Prix de vente : 150 000 € maximum')
    PL(5,bgv()+ch('DISPENSE 3',480,0.05,VIOLET,WHITE,50)+B('30 ANS',780,2.2,240,BEIGE)+flash(2.2,0.4)+lab('de détention',540,980,2.6,46),'Plus-value totalement exonérée')
    PL(6,bgv()+badge('user',540,560,0.02,80)+stamp('PAS LE NOTAIRE',540,840,0.4,RED,-6,66),'Ton notaire ne peut pas jouer ce rôle')
    PL(7,bgv()+duo('landmark','Banque en France','file-text','Organisme accrédité',arrowed=False),'Une banque ou un organisme accrédité')
    PL(8,PH('KEYS',8293654,ch('AVANT DE SIGNER',640,0.1,BEIGE,INK,56)),'À régler avant la vente','real')
elif K=='cvie':
    HK='Tu touches ta retraite française à l’étranger ? Un seul papier oublié, et elle peut s’arrêter'
    HOOK(HK,EUMAP(CAPS),'SEA',37405510)
    PL(1,bgv()+badge('file-text',540,540,0.02,80)+ch('CERTIFICAT DE VIE',760,0.3,BEIGE,INK,58),'Le certificat de vie')
    PL(2,bgv()+badge('calendar',540,540,0.05,80)+B('CHAQUE ANNÉE',780,0.4,130),'Il peut être demandé chaque année')
    PL(3,bgv()+lab('Pour le renvoyer',540,540,0.05,44,OFF)+B('1 MOIS',780,0.2,260,BEIGE)+flash(0.2,0.4)+lab('dès la notification',540,1000,1.2,46),'1 mois à partir de la notification')
    PL(4,bgv()+badge('landmark',540,560,0.05,80)+stamp('PENSION SUSPENDUE',540,840,1.2,RED,-6,60),'Passé ce délai, elle peut être suspendue')
    PL(5,bgv()+B('1 SEUL',720,0.8,240,BEIGE)+flash(0.8,0.4)+lab('pour toutes tes caisses',540,940,1.2,48),'Un seul certificat suffit')
    PL(6,PH('SENIOR',7545106,ch('SUR TON TÉLÉPHONE',640,0.3,BEIGE,INK,54)),'Par reconnaissance biométrique','real')
    PL(7,bgv()+badge('user',540,540,0.05,80)+ch('MON CERTIFICAT DE VIE',760,0.8,BEIGE,INK,50)+lab('application gratuite',540,920,0.3,46),'L’application est gratuite')
    PL(8,bgv()+rows([('1','Ton e-mail',0.6),('2','Ton adresse',1.2)],600),'Vérifie ton compte retraite')
elif K=='lep':
    HK='Tu quittes la France avec un livret d’épargne populaire ? Ta banque doit le fermer'
    HOOK(HK,FR(),'PIGGY',3943724)
    PL(1,bgv()+badge('landmark',540,540,0.05,80)+ch('DOMICILE FISCAL EN FRANCE',760,0.3,BEIGE,INK,44)+lab('obligatoire pour le LEP',540,920,0.8,44),'Réservé aux résidents fiscaux de France')
    PL(2,bgv()+duo('file-text','L’ouvrir','calendar','Le garder',arrowed=False),'Pour l’ouvrir, et pour le garder')
    PL(3,bgv()+badge('landmark',540,560,0.05,80)+stamp('LEP CLÔTURÉ',540,840,1.4,RED,-6,72),'La banque a l’obligation de le clôturer')
    PL(4,bgv()+lab('Même condition à l’ouverture',540,540,0.05,44,OFF)+B('LDDS',780,0.2,260)+flash(0.2,0.4),'Le LDDS aussi, à l’ouverture')
    PL(5,PH('BOXES',4569338,ch('UNE FOIS PARTI : TROP TARD',640,0.3,BEIGE,INK,42)),'Tu ne peux plus en ouvrir un','real')
    PL(6,bgv()+duo('user','Ton départ','landmark','Ta banque'),'Ne la laisse pas le découvrir seule')
    PL(7,bgv()+rows([('1','Liste tes livrets',0.6),('2','Préviens ta banque',1.6)],600),'Avant ton départ')
elif K=='cparts':
    HK='Tu rachètes les parts de ton associé ? En SARL, l’État prend 3 %. En SAS, 0,1 %'
    HOOK(HK,FR(),'PARTN',8068656)
    PL(1,bgv()+badge('landmark',540,540,0.02,80)+ch('DROITS D’ENREGISTREMENT',760,0.1,BEIGE,INK,46),'Les droits d’enregistrement')
    PL(2,bgv()+lab('Parts de SARL',540,540,0.05,46,OFF)+B('3 %',780,0.6,320)+flash(0.6,0.4)+lab('après abattement',540,1000,1.8,44),'3 % du prix, après abattement')
    PL(3,bgv()+lab('50 % des parts, vendues',540,540,0.05,44,OFF)+B('100 000 €',780,1.2,200,BEIGE)+flash(1.2,0.4),'Exemple : la moitié des parts')
    PL(4,bgv()+lab('Droits à payer en SARL',540,540,0.05,44,OFF)+B('2 655 €',780,1.0,230,RED)+flash(1.0,0.4),'En SARL : 2 655 €')
    PL(5,bgv()+lab('Actions de SAS, même prix',540,540,0.05,44,OFF)+B('100 €',780,1.5,280,BEIGE)+flash(1.5,0.4),'En SAS : 100 €')
    PL(6,PH('DEAL',7693144,ch('L’ACHETEUR PAIE',640,0.3,BEIGE,INK,56)),'En principe, c’est l’acheteur','real')
    PL(7,bgv()+lab('Pour enregistrer l’acte',540,540,0.05,44,OFF)+B('1 MOIS',780,0.5,260)+flash(0.5,0.4),'L’acte s’enregistre dans le mois')
    PL(8,bgv()+badge('calendar',540,560,0.02,80)+ch('AVANT DE FIXER LE PRIX',780,0.2,BEIGE,INK,48),'Prévois ces droits')
elif K=='impat':
    HK='Tu vis à l’étranger depuis plus de 5 ans et une entreprise te recrute en France ? Une partie de ton salaire peut être exonérée'
    HOOK(HK,FR(),'LUGG',11045296)
    PL(1,bgv()+B('IMPATRIÉS',720,0.1,170,BEIGE)+lab('un régime prévu par la loi',540,920,0.3,46),'Le régime des impatriés')
    PL(2,bgv()+lab('Jusqu’à la fin de la',540,540,0.05,44,OFF)+B('8E ANNÉE',780,0.8,210)+flash(0.8,0.4)+lab('après ta prise de poste',540,980,1.4,44),'Jusqu’à la fin de la 8e année')
    PL(3,bgv()+badge('user',540,540,0.05,80)+ch('PRIME D’IMPATRIATION',760,0.2,BEIGE,INK,50)+stamp('EXONÉRÉE',540,970,1.4,GREEN,-6,62),'La prime liée à ta venue')
    PL(4,bgv()+lab('Sur option, prime évaluée à',540,540,0.05,44,OFF)+B('30 %',780,1.2,300,BEIGE)+flash(1.2,0.4)+lab('de ta rémunération',540,1000,1.6,44),'Une évaluation forfaitaire')
    PL(5,bgv()+lab('Certains revenus étrangers',540,540,0.05,44,OFF)+B('50 %',780,0.3,300)+flash(0.3,0.4)+lab('exonérés, sous conditions',540,1000,0.8,44),'Par exemple, des dividendes')
    PL(6,PH('PARIS',19680532,ch('DE TA PROPRE INITIATIVE : NON',640,0.5,BEIGE,INK,40)),'Il faut avoir été recruté depuis l’étranger','real')
    PL(7,bgv()+badge('file-text',540,560,0.02,80)+ch('NÉGOCIE AVANT DE RENTRER',780,0.2,BEIGE,INK,46),'Ton contrat se négocie avant')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
