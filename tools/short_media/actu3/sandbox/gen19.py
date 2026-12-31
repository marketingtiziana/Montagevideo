# Shorts actu du 31/12/2026. Usage : python3 gen19.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm19.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
if K=='rsx80':
    HK='Tu dis vivre à l’étranger, mais tes posts racontent autre chose ? Le fisc français peut analyser tes publications publiques'
    HOOK(HK,FR(),'PHON',7616841)
    PL(1,bgv()+badge('landmark',540,540,0.02,80)+ch('LOI DE FINANCES 2027',760,0.6,BEIGE,INK,56)+lab('validée le 30 décembre 2026',540,930,3.2,48),'Par le Conseil constitutionnel')
    PL(2,bgv()+duo('smartphone','Tes publications','search','Outil automatique',0.1),'Une collecte sur les plateformes')
    PL(3,bgv()+badge('eye',540,540,0.02,80)+ch('CONTENUS PUBLICS',760,0.5,BEIGE,INK,58)+lab('même s’il faut un compte pour les voir',540,930,2.6,46),'Seulement ce que tu as rendu public')
    PL(4,mapE(T[5]-T[4],badge('house',PX,PY,0.1,60)+pulse(PX,PY,0.3)+pulse(PX,PY,1.2)),'Où vis-tu vraiment ?')
    PL(5,bgv()+two('Activité cachée','Recettes non déclarées',0.3,1.2),'Ce que le fisc peut aussi chercher')
    PL(6,bgv()+badge('user-x',540,540,0.02,80)+stamp('INTERDIT',540,820,1.9,RED,-6,84),'La reconnaissance faciale')
    PL(7,bgv()+badge('user-check',540,540,0.02,80)+ch('TA SITUATION EST EXAMINÉE',760,2.4,BEIGE,INK,48)+lab('avant toute procédure',540,930,3.9,48),'L’outil ne suffit pas à lui seul')
    PL(8,PH('SCRO',4062424,ch('GARDE TES PREUVES',430,0.1,BEIGE,INK,58)),'Bail, factures, billets d’avion','real')
elif K=='lmnp27':
    HK='Tu loues un logement meublé en France ? À partir de 2027, ton amortissement est plafonné à 10 000 € par an'
    HOOK(HK,FR(),'SOFA',5825419)
    PL(1,bgv()+badge('house',540,560,0.02,80)+ch('L’AMORTISSEMENT',780,0.1,BEIGE,INK,60)+lab('une part du prix, déduite chaque année',540,960,1.6,46),'Il réduit tes loyers imposables')
    PL(2,bgv()+badge('user',540,560,0.02,80)+ch('LOUEUR NON PROFESSIONNEL',780,1.3,BEIGE,INK,48),'Qui est concerné')
    PL(3,bgv()+two('2,5 % par an','10 000 € par foyer fiscal',0.7,3.0),'Les deux nouvelles limites')
    PL(4,bgv()+lab('Logement amorti sur 200 000 €',540,540,0.6,46,OFF)+B('5 000 €',780,3.1,230,BEIGE)+flash(3.1,0.4)+lab('par an, au maximum',540,960,3.8,48),'Un exemple simple')
    PL(5,bgv()+lab('Meublé de tourisme',540,520,0.1,48,OFF)+rows([('1','1,5 % par an',1.1),('2','5 000 € par foyer fiscal',2.4)],620),'Des limites plus basses')
    PL(6,bgv()+badge('calendar-x',540,540,0.02,80)+stamp('PERDU',540,820,1.9,RED,-6,96),'Ce que tu ne déduis pas dans l’année')
    PL(7,bgv()+lab('Anciens reports utilisables',540,540,0.1,48,OFF)+B('2036',780,1.9,290)+flash(1.9,0.4)+lab('jusqu’à la fin de l’année',540,970,2.3,46),'Ceux d’avant 2027')
    PL(8,PH('KEYS',8112187,ch('FAIS UNE SIMULATION',430,0.1,BEIGE,INK,54)),'Avec ton comptable','real')
elif K=='sepa8':
    HK='Un prélèvement que tu avais autorisé te pose problème ? Tu as 8 semaines pour le contester auprès de ta banque'
    HOOK(HK,FR(),'WOMA',5902273)
    PL(1,bgv()+badge('calendar',540,560,0.02,80)+ch('LE JOUR DU DÉBIT',780,0.7,BEIGE,INK,60),'C’est là que le délai commence')
    PL(2,bgv()+rows([('1','Messagerie de la banque',0.9),('2','Formulaire en ligne',1.8),('3','Lettre recommandée',3.0)],560),'Toujours par écrit')
    PL(3,bgv()+lab('Ta banque te rembourse sous',540,540,0.1,48,OFF)+B('10 JOURS',780,1.0,200,BEIGE)+flash(1.0,0.4)+lab('ouvrables, après ta demande',540,960,1.7,46),'Le délai de remboursement')
    PL(4,bgv()+badge('receipt',540,560,0.02,80)+ch('FRAIS BANCAIRES RENDUS',780,0.2,BEIGE,INK,50),'S’ils sont liés à ce prélèvement')
    PL(5,bgv()+lab('Jamais autorisé ?',540,540,0.1,50,OFF)+B('13 MOIS',780,2.6,230)+flash(2.6,0.4),'En principe, le délai est plus long')
    PL(6,bgv()+two('Le contrat continue','La dette reste due',0.7,2.4),'Être remboursé n’efface pas tout')
    PL(7,bgv()+duo('store','L’entreprise','landmark','Ta banque',2.0,700,False)+ch('PRÉVIENS PAR ÉCRIT',980,1.4,BEIGE,INK,52),'Pour arrêter les prochains prélèvements')
    PL(8,PH('LAPT',6963854,ch('GARDE LA PREUVE',430,0.1,BEIGE,INK,60)),'Et la date de ta demande','real')
elif K=='inci8':
    HK='Ta banque te prend des commissions d’intervention quand tu es à découvert ? C’est 8 € maximum par opération'
    HOOK(HK,FR(),'WALL',7927422)
    PL(1,bgv()+B('80 €',740,0.1,300,RED)+flash(0.1,0.4)+lab('par mois, au maximum',540,960,0.5,50),'L’autre plafond')
    PL(2,bgv()+lab('Offre « clients fragiles »',540,520,0.4,48,OFF)+rows([('1','4 € par opération',3.0),('2','20 € par mois',4.0)],620),'Des plafonds plus bas')
    PL(3,bgv()+lab('Prélèvement rejeté',540,540,0.05,50,OFF)+B('20 €',780,1.9,300,BEIGE)+flash(1.9,0.4),'Le maximum de frais')
    PL(4,bgv()+two('Prélèvement : 12 €','Frais : 12 € au maximum',1.9,3.3),'Jamais plus que le montant rejeté')
    PL(5,bgv()+lab('Rejeté une deuxième fois',540,540,0.1,48,OFF)+B('0 €',780,2.2,320,BEIGE)+flash(2.2,0.4)+lab('de nouveaux frais',540,980,2.6,48),'Pour le même prélèvement')
    PL(6,bgv()+B('14 JOURS',740,1.4,210)+flash(1.4,0.4)+lab('au moins, avant de te les prendre',540,930,1.9,46),'La banque doit t’annoncer ces frais')
    PL(7,bgv()+badge('file-text',540,560,0.02,80)+ch('À LA FIN DU RELEVÉ',780,1.1,BEIGE,INK,56),'En général, c’est écrit là')
    PL(8,PH('CALL',6963014,ch('REGARDE TES 3 DERNIERS RELEVÉS',1130,0.1,BEIGE,INK,46)),'Et réclame ce qui dépasse','real')
elif K=='ct3m':
    HK='Ta LTD anglaise commence à vendre ? Tu as 3 mois pour prévenir le fisc britannique'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'WORK',28683072)
    PL(1,bgv()+rows([('1','Vendre ou acheter',0.05),('2','Faire de la publicité',1.1),('3','Embaucher',2.2)],560),'C’est déjà une activité')
    PL(2,bgv()+badge('monitor',540,560,0.02,80)+ch('À LA CRÉATION EN LIGNE',780,1.2,BEIGE,INK,50),'L’inscription se fait souvent là')
    PL(3,bgv()+rows([('?','Un agent',0.9),('?','Un logiciel',1.5),('?','La poste',2.1)],560),'Dans ces cas, vérifie')
    PL(4,bgv()+lab('Numéro fiscal de ta société (UTR)',540,540,0.3,46,OFF)+B('10 CHIFFRES',780,1.9,150,BEIGE)+flash(1.9,0.4),'Tu en auras besoin')
    PL(5,bgv()+lab('Rien reçu après',540,540,0.1,48,OFF)+B('15 JOURS',780,0.3,210)+flash(0.3,0.4)+lab('ouvrés',540,950,0.8,48),'Demande ton numéro en ligne')
    PL(6,bgv()+badge('mail',540,560,0.02,80)+ch('ADRESSE OFFICIELLE',780,0.8,BEIGE,INK,56)+lab('elle doit être juste',540,960,2.6,48),'Toutes les lettres partent là')
    PL(7,bgv()+badge('store',540,560,0.02,80)+ch('SOCIÉTÉ INACTIVE',780,2.6,None,WHITE,58),'Si elle ne fait rien du tout')
    PL(8,PH('CALE',29509484,ch('VÉRIFIE TON COMPTE FISCAL',430,0.2,BEIGE,INK,48)),'L’impôt sur les sociétés doit être activé','real')
elif K=='conj5':
    HK='Ton conjoint travaille avec toi, sans être payé ni déclaré ? En France, il est automatiquement considéré comme ton salarié'
    HOOK(HK,FR(),'COUP',5197795)
    PL(1,bgv()+badge('calendar-check',540,560,0.02,80)+ch('UN TRAVAIL RÉGULIER',780,1.4,BEIGE,INK,54),'La condition pour être concerné')
    PL(2,bgv()+rows([('1','Mariés',0.05),('2','Pacsés',0.5),('3','En concubinage',1.0)],560),'La règle est la même')
    PL(3,bgv()+rows([('1','Collaborateur',1.3),('2','Associé',2.0),('3','Salarié',2.5)],560),'Un statut à choisir')
    PL(4,bgv()+lab('Conjoint collaborateur',540,520,0.05,48,OFF)+rows([('−','Pas de salaire',1.0),('+','Des droits pour la retraite',2.6)],620),'Il cotise quand même')
    PL(5,bgv()+B('5 ANS',720,0.7,280,BEIGE)+flash(0.7,0.4)+lab('puis salarié automatiquement',540,930,2.1,48),'La durée maximum de ce statut')
    PL(6,bgv()+lab('Statut pris entre 2017 et 2022',540,540,0.3,46,OFF)+ch('31 DÉCEMBRE 2026',760,4.7,RED,WHITE,62)+lab('la fin, en principe',540,930,5.3,48),'C’est peut-être déjà terminé')
    PL(7,bgv()+badge('user-check',540,560,0.02,80)+ch('AU MOINS LE SMIC',780,2.0,BEIGE,INK,60),'Pour un conjoint salarié à temps plein')
    PL(8,PH('SIGN',9870232,ch('FAITES LE POINT À DEUX',430,0.1,BEIGE,INK,52)),'Au guichet des entreprises, en ligne','real')
elif K=='permr':
    HK='Tu as échangé ton permis français à l’étranger, et tu rentres vivre en France ? Tu peux récupérer ton permis français'
    HOOK(HK,FR(),'DRIV',14959638)
    PL(1,bgv()+ch('LE RÉTABLISSEMENT',740,0.4,BEIGE,INK,60),'Le nom de la démarche')
    PL(2,bgv()+rows([('+','Permis obtenu avant le départ',0.3),('−','Suspension ou retrait en cours',2.6)],600),'Les conditions à vérifier')
    PL(3,bgv()+lab('Permis d’un pays hors d’Europe',540,540,1.3,46,OFF)+B('1 AN',780,4.1,300,RED)+flash(4.1,0.4)+lab('pour conduire en France',540,980,4.5,48),'Le délai à surveiller')
    PL(4,bgv()+badge('file-x',540,540,0.02,80)+ch('TOUJOURS POSSIBLE',760,1.5,BEIGE,INK,56),'Même si ton permis étranger a expiré')
    PL(5,mapE(T[6]-T[5],badge('check',PX,PY,0.1,60)+pulse(PX,PY,0.3)+pulse(PX,PY,1.2)),'Seulement ce que tu as obtenu en France')
    PL(6,bgv()+badge('bike',540,540,0.02,80)+ch('ÉCHANGE À PART',760,1.4,None,WHITE,60),'Pour un permis moto passé là-bas')
    PL(7,bgv()+badge('monitor',540,540,0.02,80)+ch('DEMANDE EN LIGNE',760,0.4,BEIGE,INK,58)+lab('sur le site de l’ANTS',540,930,1.2,48),'Avec une photo du permis étranger')
    PL(8,PH('ROAD',3767207,ch('N’ATTENDS PAS',430,0.1,BEIGE,INK,62)),'Lance la démarche dès ton retour','real')
elif K=='rb60':
    HK='Ta LLC américaine a changé de responsable ? Tu as 60 jours pour le dire au fisc américain'
    HOOK(HK,WORLD(-74,40.7,'États-Unis'),'NEWY',2239600)
    PL(1,bgv()+badge('user',540,540,0.02,80)+ch('LE RESPONSABLE',760,0.1,BEIGE,INK,60)+lab('la personne qui contrôle la société',540,930,1.2,46),'Son nom est donné pour l’EIN')
    PL(2,bgv()+lab('Le formulaire',540,540,1.4,48,OFF)+B('8822-B',780,2.2,240,BEIGE)+flash(2.2,0.4),'À envoyer si cette personne change')
    PL(3,bgv()+badge('store',540,540,0.02,80)+ch('OBLIGATOIRE',760,0.2,RED,WHITE,66),'Même si la société n’a pas d’activité')
    PL(4,bgv()+badge('map-pin',540,540,0.02,80)+ch('NOUVELLE ADRESSE',760,1.4,BEIGE,INK,58),'Le même formulaire sert aussi à ça')
    PL(5,bgv()+B('0 $',740,0.3,320,BEIGE)+flash(0.3,0.4)+lab('d’amende pour cet oubli',540,980,0.8,48),'Mais ne le néglige pas')
    PL(6,bgv()+rows([('−','Un courrier important raté',0.3),('−','Des pénalités sur un impôt dû',2.3)],600),'Le vrai risque')
    PL(7,bgv()+B('4 À 6',700,0.3,260)+flash(0.3,0.4)+lab('semaines de traitement',540,920,0.6,48),'Le temps à prévoir')
    PL(8,PH('READ',9841340,ch('VÉRIFIE NOM ET ADRESSE',430,0.1,BEIGE,INK,52)),'Ceux qui sont enregistrés pour ta LLC','real')
elif K=='ati6':
    HK='Tu es indépendant et ton activité s’arrête ? Tu peux peut-être toucher environ 800 € par mois, pendant 6 mois'
    HOOK(HK,FR(),'SHUT',28729135)
    PL(1,bgv()+B('ATI',700,0.2,300,BEIGE)+flash(0.2,0.4)+lab('allocation des travailleurs indépendants',540,930,0.5,44),'Le nom de cette aide')
    PL(2,bgv()+rows([('1','Liquidation',2.5),('2','Redressement',3.3),('3','Activité non viable',4.2)],560),'Fermer par choix ne suffit pas')
    PL(3,bgv()+badge('user-check',540,540,0.02,80)+ch('UN EXPERT-COMPTABLE',760,3.4,BEIGE,INK,54),'Il peut confirmer que ce n’est plus viable')
    PL(4,bgv()+B('2 ANS',720,0.5,290,BEIGE)+flash(0.5,0.4)+lab('sans interruption',540,930,1.4,48),'Dans la même entreprise')
    PL(5,bgv()+B('10 000 €',720,0.3,200)+flash(0.3,0.4)+lab('de revenus au moins',540,900,1.0,48),'Sur l’une des 2 dernières années')
    PL(6,bgv()+two('Ressources sous le RSA','Vivre en France',0.9,3.0),'Deux autres conditions')
    PL(7,bgv()+lab('Inscription à France Travail',540,540,0.1,48,OFF)+B('12 MOIS',780,1.7,230,RED)+flash(1.7,0.4),'Le délai après l’arrêt')
    PL(8,PH('TEST',3727454,ch('FAIS LE TEST AVANT',430,0.2,BEIGE,INK,58)),'Sur le site de France Travail','real')
elif K=='pret10':
    HK='Ta banque t’envoie une offre de prêt immobilier ? Tu ne peux pas l’accepter avant le 11e jour'
    HOOK(HK,FR(),'PENN',8470836)
    PL(1,bgv()+B('10 JOURS',740,0.9,210,BEIGE)+flash(0.9,0.4)+lab('de réflexion obligatoire',540,930,1.4,48),'C’est la loi en France')
    PL(2,bgv()+badge('mail',540,540,0.02,80)+ch('LE LENDEMAIN',760,0.7,BEIGE,INK,62),'Après la réception de l’offre')
    PL(3,bgv()+two('Reçue le 1er février','Acceptée dès le 12 février',0.5,2.4),'Un exemple simple')
    PL(4,bgv()+badge('calendar',540,540,0.02,80)+ch('DÉLAI NON RÉDUCTIBLE',760,0.6,RED,WHITE,52),'Même si le vendeur est pressé')
    PL(5,bgv()+badge('landmark',540,540,0.02,80)+stamp('AUCUN VERSEMENT',540,820,1.3,RED,-6,70),'Avant ton acceptation')
    PL(6,bgv()+lab('Les conditions sont maintenues',540,540,0.3,46,OFF)+B('30 JOURS',780,2.0,200)+flash(2.0,0.4)+lab('au moins',540,950,2.4,48),'L’obligation de la banque')
    PL(7,bgv()+two('Compare le coût total','Choisis ton assureur',1.2,3.5),'Profite de ce temps')
    PL(8,PH('HOME',7579206,ch('NOTE LA DATE',1130,0.1,BEIGE,INK,62)),'Celle où tu reçois l’offre','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
