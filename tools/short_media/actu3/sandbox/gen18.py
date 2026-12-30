# Shorts actu du 30/12/2026. Usage : python3 gen18.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm18.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
if K=='m721':
    HK='Tu vis en Espagne avec des cryptos sur une plateforme étrangère ? Au-delà de 50 000 €, tu dois les déclarer au plus tard le 31 mars'
    HOOK(HK,EUMAP([(-3.7,40.4)]),'CRYP',7567441)
    PL(1,bgv()+lab('Le formulaire espagnol',540,540,0.05,48,OFF)+B('MODELO 721',780,0.9,160,BEIGE)+flash(0.9,0.4),'Son nom à retenir')
    PL(2,bgv()+badge('calendar',540,540,0.02,80)+ch('31 DÉCEMBRE',760,1.5,BEIGE,INK,64)+lab('la valeur totale de tes cryptos',540,930,1.9,46),'La date qui compte')
    PL(3,bgv()+duo('user','Toi','globe','Plateforme étrangère',0.02),'Gardées hors d’Espagne')
    PL(4,bgv()+badge('key',540,560,0.02,80)+ch('TES PROPRES CLÉS',780,0.7,None,WHITE,56)+lab('pas dans ce formulaire',540,960,2.2,48,BEIGE),'Si tu gères toi-même ton portefeuille')
    PL(5,bgv()+lab('Au total, au-delà de',540,540,0.05,48,OFF)+B('50 000 €',780,0.6,220,RED)+flash(0.6,0.4)+lab('tu déclares tout',540,960,2.6,50),'Même les petits montants')
    PL(6,bgv()+lab('Le total a augmenté de plus de',540,540,1.8,46,OFF)+B('20 000 €',780,3.2,220)+flash(3.2,0.4),'Pour le refaire l’année suivante')
    PL(7,bgv()+rows([('+','Une déclaration d’information',0.1),('−','Pas un impôt en plus',1.9)],600),'À quoi sert ce formulaire')
    PL(8,PH('TRAD',7567536,ch('VÉRIFIE TES SOLDES',430,0.2,BEIGE,INK,56)),'Ceux du 31 décembre','real')
elif K=='pacte':
    HK='Vous êtes 2 associés à 50/50 dans une SARL ? En cas de désaccord, personne n’a la majorité'
    HOOK(HK,FR(),'DISP',6632500)
    PL(1,bgv()+lab('Décision ordinaire',540,540,0.05,48,OFF)+B('+ DE 50 %',780,1.2,200,BEIGE)+flash(1.2,0.4)+lab('des parts représentées',540,960,1.8,46),'La majorité à atteindre')
    PL(2,bgv()+duo('check','50 % : oui','x','50 % : non',0.1,700,False)+stamp('BLOQUÉ',540,1020,2.6,RED,-6,84),'À égalité, rien ne passe')
    PL(3,bgv()+lab('Changer les statuts',540,540,0.1,48,OFF)+B('2/3',780,1.7,300)+flash(1.7,0.4),'En principe, la barre est plus haute')
    PL(4,bgv()+badge('file-text',540,560,0.02,80)+ch('LE PACTE D’ASSOCIÉS',780,1.6,BEIGE,INK,54),'La solution se prépare avant')
    PL(5,bgv()+two('Facultatif','Confidentiel',1.5,2.3),'Un contrat entre vous')
    PL(6,bgv()+badge('users',540,560,0.02,80)+ch('UN ARBITRE NEUTRE',780,2.4,BEIGE,INK,56),'Un moyen de régler un blocage')
    PL(7,bgv()+badge('user',540,560,0.02,80)+ch('SI L’UN VEUT VENDRE',780,1.8,None,WHITE,54),'La sortie d’un associé se prévoit aussi')
    PL(8,PH('TEAM',7688099,ch('SIGNEZ QUAND TOUT VA BIEN',1000,0.2,BEIGE,INK,46)),'Pas le jour du conflit','real')
elif K=='mobi':
    HK='Tu veux changer de banque en France sans tout refaire ? Ta nouvelle banque doit s’occuper des démarches. Gratuitement'
    HOOK(HK,FR(),'CARD',6969810)
    PL(1,bgv()+badge('landmark',540,560,0.02,80)+ch('LA MOBILITÉ BANCAIRE',780,0.6,BEIGE,INK,52),'Le nom de ce service')
    PL(2,bgv()+duo('landmark','Nouvelle banque','landmark','Ancienne banque',0.3)+lab('avec ton accord écrit',540,1070,1.3,48,BEIGE),'Elle fait la demande à ta place')
    PL(3,bgv()+two('Ceux qui te prélèvent','Ceux qui te paient',1.3,2.9),'Ils reçoivent ton nouveau RIB')
    PL(4,bgv()+B('22 JOURS',700,0.5,200,BEIGE)+flash(0.5,0.4)+lab('ouvrés, après ton accord écrit',540,900,1.1,46),'Le délai pour tout faire')
    PL(5,bgv()+badge('check',540,560,0.02,80)+ch('COMPTE COURANT PERSO',780,0.9,BEIGE,INK,50),'Les comptes concernés')
    PL(6,bgv()+rows([('−','Compte professionnel',0.1),('−','Livret',1.4)],600),'Les comptes exclus')
    PL(7,bgv()+two('Fermer l’ancien compte','Ou le garder',1.0,2.1),'C’est toi qui choisis')
    PL(8,PH('KITC',7191189,ch('GARDE DE QUOI PAYER',430,1.0,BEIGE,INK,54)),'Sur l’ancien compte, pendant le changement','real')
elif K=='dloan':
    HK='Tu te sers dans le compte de ta LTD anglaise ? Si tu ne rembourses pas à temps, ta société peut devoir 35,75 % au fisc britannique'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'LOND',17649449)
    PL(1,bgv()+rows([('−','Ni un salaire',0.6),('−','Ni un dividende',1.5),('−','Ni un remboursement',2.3)],520)+lab('c’est un prêt',540,1090,3.4,54,RED),'Ce que tu retires de ta société')
    PL(2,bgv()+lab('Pour rembourser',540,540,0.05,48,OFF)+B('9 MOIS',780,0.4,260,BEIGE)+flash(0.4,0.4)+lab('après la fin de l’exercice',540,970,1.0,46),'Le délai à ne pas rater')
    PL(3,bgv()+badge('store',540,560,0.02,80)+ch('TA SOCIÉTÉ PAIE UN IMPÔT',780,0.7,RED,WHITE,48),'Sur la somme encore due')
    PL(4,bgv()+lab('Prêt fait depuis le 6 avril 2026',540,540,0.2,46,OFF)+B('35,75 %',780,3.0,240,RED)+flash(3.0,0.4),'Le taux britannique')
    PL(5,bgv()+lab('10 000 £ non rendues',540,540,0.8,48,OFF)+B('3 575 £',780,2.8,230,RED)+flash(2.8,0.4)+lab('d’impôt',540,960,3.4,48),'Un exemple simple')
    PL(6,bgv()+rows([('+','L’impôt se récupère',0.4),('−','Pas les intérêts',2.7)],600),'Une fois le prêt remboursé')
    PL(7,bgv()+lab('Au-delà de',540,540,0.1,48,OFF)+B('10 000 £',780,0.6,210)+flash(0.6,0.4),'Toi aussi, tu peux être imposé')
    PL(8,PH('GHER',36854029,ch('FAIS LE POINT',430,0.1,BEIGE,INK,62)),'Avant la fin de ton exercice','real')
elif K=='maria':
    HK='Vous vous êtes mariés à l’étranger ? Sans une démarche, vous n’avez pas tous vos droits de couple marié en France'
    HOOK(HK,FR(),'WEDD',15878589)
    PL(1,bgv()+badge('file-text',540,560,0.02,80)+ch('LA TRANSCRIPTION',780,1.0,BEIGE,INK,58),'Dans les registres français')
    PL(2,bgv()+lab('Sans transcription, un effet limité',540,540,0.05,46,OFF)+rows([('1','Entre vous deux',1.3),('2','Pour vos enfants',2.3)],620),'Mais pas pour l’administration')
    PL(3,bgv()+rows([('−','Revenu imposable commun',0.8),('−','Titre de séjour de l’époux',2.8)],600),'Ce qui vous manque en France')
    PL(4,bgv()+badge('landmark',540,540,0.02,80)+ch('CONSULAT DU LIEU DU MARIAGE',760,0.8,BEIGE,INK,44)+lab('pas de date limite',540,930,2.4,48),'Là où se fait la demande')
    PL(5,bgv()+badge('file-text',540,560,0.02,80)+ch('CERTIFICAT DE CAPACITÉ',780,1.9,BEIGE,INK,50)+lab('à demander avant le mariage',540,960,2.6,46),'Pas encore mariés ?')
    PL(6,bgv()+lab('Publication des bans',540,540,0.9,48,OFF)+B('10 JOURS',780,0.4,210)+flash(0.4,0.4),'Avant la cérémonie')
    PL(7,bgv()+badge('check',540,560,0.02,80)+ch('TOUJOURS POSSIBLE',780,1.9,BEIGE,INK,56),'Même sans ce certificat')
    PL(8,PH('RING',12669505,ch('CHERCHEZ LE FORMULAIRE',430,0.1,BEIGE,INK,50)),'Sur le site du consulat','real')
elif K=='rec6':
    HK='Tu as une LTD anglaise et tu repousses ta compta ? Sans registres comptables, tu risques 3 000 £ d’amende'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'PAPE',15616259)
    PL(1,bgv()+badge('user',540,560,0.02,80)+stamp('INTERDIT DE DIRIGER',540,820,0.9,RED,-6,66),'L’autre sanction possible')
    PL(2,bgv()+two('L’argent reçu','L’argent dépensé',0.8,1.8),'Tout doit laisser une trace')
    PL(3,bgv()+rows([('1','Factures et reçus',0.3),('2','Contrats',1.8),('3','Relevés bancaires',2.6)],560),'Les papiers à garder')
    PL(4,bgv()+B('6 ANS',720,0.9,290,BEIGE)+flash(0.9,0.4)+lab('après la fin de l’exercice',540,930,1.5,48),'La durée à respecter')
    PL(5,bgv()+badge('calendar',540,560,0.02,80)+ch('PLUS LONGTEMPS',780,0.2,RED,WHITE,60)+lab('déclaration envoyée en retard',540,960,1.4,46),'Une des exceptions')
    PL(6,bgv()+duo('store','Compte société','user','Compte perso',0.02,700,False)+lab('séparés',540,1020,1.4,56,BEIGE),'On ne mélange pas')
    PL(7,bgv()+badge('file-x',540,560,0.02,80)+ch('PRÉVIENS LE HMRC',780,1.3,BEIGE,INK,56),'Si tu as perdu des documents')
    PL(8,PH('BIND',34293526,ch('UN DOSSIER PAR MOIS',430,0.9,BEIGE,INK,54)),'Commence aujourd’hui','real')
elif K=='repri':
    HK='Tu rentres en France et ton logement est loué ? Tu ne peux pas le reprendre quand tu veux'
    HOOK(HK,FR(),'SUIT',7365328)
    PL(1,bgv()+badge('house',540,560,0.02,80)+ch('À LA FIN DU BAIL',780,3.0,BEIGE,INK,60),'Tu peux donner congé pour y habiter')
    PL(2,bgv()+lab('Logement vide',540,540,0.05,50,OFF)+B('6 MOIS',780,2.2,260,BEIGE)+flash(2.2,0.4),'La lettre doit arriver avant ce délai')
    PL(3,bgv()+lab('Logement meublé',540,540,0.05,50,OFF)+B('3 MOIS',780,0.9,260)+flash(0.9,0.4),'Au moins, là aussi')
    PL(4,bgv()+badge('mail',540,540,0.02,80)+stamp('PAS VALABLE',540,820,1.6,RED,-6,80),'Si la lettre arrive en retard')
    PL(5,bgv()+rows([('−','Un simple mail',0.1),('+','Lettre recommandée',2.4)],600),'La forme compte aussi')
    PL(6,bgv()+badge('shield-check',540,540,0.02,80)+ch('LOCATAIRE PROTÉGÉ',760,0.5,BEIGE,INK,56)+lab('plus de 65 ans et petits revenus',540,930,2.0,46),'Dans certains cas, il reste')
    PL(7,bgv()+lab('Faux motif : jusqu’à',540,540,0.1,48,OFF)+B('6 000 €',780,1.6,230,RED)+flash(1.6,0.4)+lab('d’amende',540,960,2.3,48),'Le risque pour le propriétaire')
    PL(8,PH('DOOR',7641991,ch('REGARDE LA FIN DU BAIL',430,0.2,BEIGE,INK,50)),'Avant de fixer ton retour','real')
elif K=='livre':
    HK='Tu es en micro-entreprise et tes factures sont en vrac ? Un registre est obligatoire. Et il se garde 10 ans'
    HOOK(HK,FR(),'CALC',7680692)
    PL(1,bgv()+ch('LE LIVRE DES RECETTES',740,0.1,BEIGE,INK,54),'Son nom à retenir')
    PL(2,bgv()+badge('calendar',540,560,0.02,80)+ch('CHAQUE ENCAISSEMENT',780,0.5,None,WHITE,54),'Dans l’ordre des dates')
    PL(3,bgv()+rows([('1','Le montant',0.05),('2','Le client',0.7),('3','Le moyen de paiement',1.2)],560),'Ce que tu notes à chaque fois')
    PL(4,bgv()+B('3 MOIS',740,0.5,250,BEIGE)+flash(0.5,0.4),'Le total à faire régulièrement')
    PL(5,bgv()+badge('store',540,560,0.02,80)+ch('REGISTRE DES ACHATS',780,1.3,BEIGE,INK,54),'En plus, si tu es commerçant')
    PL(6,bgv()+badge('file-text',540,540,0.02,80)+lab('Papier ou numérique',540,710,0.2,48,OFF)+ch('PAS DE MODIFICATION',800,2.2,RED,WHITE,52),'Une ligne enregistrée reste')
    PL(7,bgv()+lab('Faux registre : jusqu’à',540,520,0.1,48,OFF)+rows([('−','3 ans de prison',1.2),('−','45 000 € d’amende',2.2)],620),'Ne triche pas sur ce document')
    PL(8,PH('NOTE',4195411,ch('PRENDS LE MODÈLE OFFICIEL',430,0.2,BEIGE,INK,48)),'Et commence par ce mois-ci','real')
elif K=='ira3':
    HK='Tu vends ton logement en France parce que ton lieu de travail change ? Ta banque ne peut pas te facturer d’indemnités sur ton crédit'
    HOOK(HK,FR(),'SALE',8482526)
    PL(1,bgv()+badge('landmark',540,560,0.02,80)+ch('DES INDEMNITÉS',780,1.9,RED,WHITE,60),'Pour un crédit remboursé avant la fin')
    PL(2,bgv()+two('6 mois d’intérêts','3 % du capital restant',1.3,2.4),'Les deux limites de la loi')
    PL(3,bgv()+lab('200 000 € restants',540,540,0.8,48,OFF)+B('6 000 €',780,2.8,230,RED)+flash(2.8,0.4)+lab('avec la limite de 3 %',540,960,3.2,46),'Un exemple simple')
    PL(4,bgv()+lab('Tu vends car ton lieu de travail change',540,540,0.6,44,OFF)+B('0 €',780,2.9,320,BEIGE)+flash(2.9,0.4),'Là, rien à payer')
    PL(5,bgv()+badge('users',540,560,0.02,80)+ch('TON CONJOINT AUSSI',780,0.6,BEIGE,INK,56),'Son lieu de travail compte pareil')
    PL(6,bgv()+badge('file-x',540,560,0.02,80)+ch('LICENCIEMENT',780,0.8,BEIGE,INK,62),'La règle est la même')
    PL(7,bgv()+badge('mail',540,560,0.02,80)+ch('DEMANDE ÉCRITE',780,0.5,BEIGE,INK,60),'Explique pourquoi tu vends')
    PL(8,PH('MOVE',8962255,ch('DEMANDE À TA BANQUE',1130,0.2,BEIGE,INK,54)),'Avant de signer la vente','real')
elif K=='capi':
    HK='Ta société française a fait de grosses pertes ? Tu as peut-être 4 mois pour faire voter tes associés'
    HOOK(HK,FR(),'STRE',8297216)
    PL(1,bgv()+lab('Capitaux propres sous',540,540,0.5,48,OFF)+B('LA MOITIÉ',780,1.7,190,RED)+flash(1.7,0.4)+lab('du capital',540,950,2.3,50),'Le seuil à surveiller')
    PL(2,bgv()+two('Capital : 5 000 €','Capitaux propres : 2 000 €',0.6,2.6),'Un exemple où la règle joue')
    PL(3,bgv()+two('Fermer la société','Ou continuer',0.9,2.0),'Il faut voter')
    PL(4,bgv()+B('4 MOIS',700,0.6,260,BEIGE)+flash(0.6,0.4)+lab('après l’approbation des comptes',540,900,1.3,46),'Le délai pour le vote')
    PL(5,bgv()+lab('Si vous continuez',540,540,0.05,48,OFF)+B('2 ANS',780,1.0,290)+flash(1.0,0.4),'Pour redresser la situation')
    PL(6,bgv()+badge('gavel',540,540,0.02,80)+stamp('DISSOLUTION',540,820,2.0,RED,-6,80),'Un tribunal peut la décider')
    PL(7,bgv()+badge('user',540,560,0.02,80)+ch('DIRIGEANT RESPONSABLE',780,0.9,RED,WHITE,50),'C’est un risque pour toi aussi')
    PL(8,PH('BILA',6779214,ch('OUVRE TON DERNIER BILAN',430,0.2,BEIGE,INK,50)),'Ligne capitaux propres','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
