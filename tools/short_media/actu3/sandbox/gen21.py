# Shorts actu du 02/01/2027. Usage : python3 gen21.py /home/user/a3 <clé>
# Temps des plans tirés de lines_<clé>.json (asm21.py). Photos Pexels recadrées en media/px<id>_n.jpg.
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
if K=='auto80':
    HK='Tu veux te lancer comme indépendant en Espagne ? La première année, tu peux payer 80 € de cotisations par mois'
    HOOK(HK,EUMAP([(-3.7,40.4)]),'CAFE',31046577)
    PL(1,bgv()+badge('user-check',540,540,0.02,80)+ch('AUTÓNOMO',760,0.9,BEIGE,INK,70),'Le nom espagnol de l’indépendant')
    PL(2,bgv()+B('12 MOIS',740,0.8,230,BEIGE)+flash(0.8,0.4)+lab('80 € par mois, confirmé pour 2027',540,930,3.2,46),'La durée du tarif réduit')
    PL(3,bgv()+lab('Le total par mois en 2026',540,540,2.6,48,OFF)+B('88,64 €',780,4.0,230,BEIGE)+flash(4.0,0.4),'Avec la petite cotisation retraite')
    PL(4,bgv()+B('2 ANS',740,2.2,290)+flash(2.2,0.4)+lab('sans être indépendant en Espagne',540,950,2.5,44),'La condition à remplir')
    PL(5,bgv()+B('3 ANS',740,0.1,290,RED)+flash(0.1,0.3),'Si tu as déjà profité de ce tarif')
    PL(6,bgv()+lab('Sous le salaire minimum espagnol',540,540,0.3,46,OFF)+B('+ 12 MOIS',780,2.5,190,BEIGE)+flash(2.5,0.4),'La prolongation, sur demande')
    PL(7,bgv()+rows([('+','Cotisations : incluses',0.6),('−','Impôts : à part',2.4),('−','TVA : à part',3.1)],580),'Ce que couvre ce tarif')
    PL(8,PH('TERR',5720999,ch('DEMANDE CE TARIF',430,0.1,BEIGE,INK,58)),'Au moment de ton inscription','real')
elif K=='uknum':
    HK='Tu es indépendant au Royaume-Uni, ou tu y loues un logement ? À partir d’avril 2027, ta déclaration peut changer'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'LOND',30021788)
    PL(1,bgv()+badge('monitor',540,540,0.02,80)+ch('COMPTABILITÉ NUMÉRIQUE',760,1.0,BEIGE,INK,50)+lab('avec un logiciel compatible',540,930,2.4,48),'Ce que veut le fisc britannique')
    PL(2,bgv()+lab('Obligatoire le 6 avril 2027',540,540,0.1,48,OFF)+B('30 000 £',780,3.0,220,RED)+flash(3.0,0.4)+lab('de recettes : au-dessus, c’est obligatoire',540,960,3.4,42),'La nouvelle limite')
    PL(3,bgv()+rows([('+','Ton activité',3.7),('+','Tes loyers',3.2)],600)+lab('Avant d’enlever tes frais',540,500,0.8,48,OFF),'Tout s’additionne')
    PL(4,bgv()+badge('calendar',540,540,0.02,80)+ch('AVRIL 2025 À AVRIL 2026',760,1.4,BEIGE,INK,52),'L’année regardée par le fisc')
    PL(5,bgv()+lab('Depuis avril 2026',540,540,2.0,48,OFF)+B('50 000 £',780,0.3,220)+flash(0.3,0.4),'Au-dessus, c’est déjà obligatoire')
    PL(6,bgv()+lab('En avril 2028',540,540,0.1,48,OFF)+B('20 000 £',780,1.7,220,BEIGE)+flash(1.7,0.4),'La limite descend encore')
    PL(7,bgv()+badge('mail',540,540,0.02,80)+stamp('PAS DE LETTRE',540,820,0.4,RED,-6,80),'C’est quand même à toi de vérifier')
    PL(8,PH('RECU',5900133,ch('ADDITIONNE TES RECETTES',430,0.1,BEIGE,INK,48)),'Et choisis ton logiciel avant avril','real')
elif K=='nonco':
    HK='Tu quittes ton emploi pour te mettre à ton compte ? Une clause de ton contrat peut te l’interdire'
    HOOK(HK,bgv()+badge('file-text',540,420,0.0,90),'BOXO',9301823)
    PL(1,bgv()+badge('ban',540,540,0.02,80)+ch('NON-CONCURRENCE',760,0.5,RED,WHITE,60)+lab('après la fin du contrat',540,930,2.0,48),'Le nom de cette clause')
    PL(2,bgv()+B('4',700,1.5,420,BEIGE)+flash(1.5,0.4)+lab('conditions à respecter',540,960,1.7,50),'Pour être valable')
    PL(3,bgv()+two('Une durée limitée','Une zone géographique',0.3,1.7),'Les 2 premières conditions')
    PL(4,bgv()+rows([('3','Une activité précise',0.3),('4','De l’argent pour toi',2.2)],600),'Les 2 autres conditions')
    PL(5,bgv()+badge('file-x',540,540,0.02,80)+stamp('PAS VALABLE',540,820,1.5,RED,-6,90),'S’il manque une seule condition')
    PL(6,bgv()+badge('coins',540,540,0.02,80)+ch('PAS PAYÉ ?',760,1.0,RED,WHITE,62)+lab('tu n’es plus obligé de la respecter',540,930,2.0,44),'Si ton ancien employeur ne verse rien')
    PL(7,bgv()+badge('gavel',540,540,0.02,80)+ch('DOMMAGES ET INTÉRÊTS',760,3.1,RED,WHITE,52),'Le risque, si la clause est valable')
    PL(8,PH('SIGN',8730982,ch('RELIS TON CONTRAT',430,0.1,BEIGE,INK,58)),'Avant de créer ton entreprise','real')
elif K=='detax':
    HK='Tu vis hors de l’Union européenne, et tu fais du shopping en France ? Tu peux te faire rembourser la TVA'
    HOOK(HK,FR(),'SHOP',4489397)
    PL(1,bgv()+ch('LA DÉTAXE',480,0.4,BEIGE,INK,70)+rows([('+','Français à Dubaï',2.5),('+','Français à Londres',3.1)],680),'La nationalité française ne bloque pas')
    PL(2,bgv()+lab('Plus de',540,540,0.1,50,OFF)+B('100 €',780,0.5,320,BEIGE)+flash(0.5,0.4)+lab('même magasin, 3 jours maximum',540,970,1.5,46),'Le montant de tes achats')
    PL(3,bgv()+B('6 MOIS',740,0.5,270)+flash(0.5,0.3),'Ton séjour doit durer moins longtemps')
    PL(4,bgv()+two('Ton passeport','Une preuve de résidence',0.6,1.6),'À montrer au magasin')
    PL(5,bgv()+badge('receipt',540,540,0.02,80)+ch('UN BORDEREAU',760,0.6,BEIGE,INK,62)+lab('le vendeur peut refuser la détaxe',540,930,1.8,46),'Le papier qui compte')
    PL(6,bgv()+rows([('1','Valider le bordereau',0.8),('2','Enregistrer les valises',1.9)],600),'À l’aéroport, dans cet ordre')
    PL(7,bgv()+badge('plane',540,540,0.02,80)+stamp('PAS DE DÉTAXE',540,820,3.0,RED,-6,80),'Si tu quittes l’UE pour de bon')
    PL(8,PH('AERO',10028387,ch('GARDE TES ACHATS AVEC TOI',430,0.1,BEIGE,INK,46)),'La douane peut demander à les voir','real')
elif K=='presc':
    HK='Un client ne t’a jamais payé en France ? Après un certain temps, tu ne peux plus aller au tribunal'
    HOOK(HK,FR(),'PAPI',6919748)
    PL(1,bgv()+badge('calendar-x',540,540,0.02,80)+ch('LA PRESCRIPTION',760,0.4,BEIGE,INK,60),'Le nom de cette limite')
    PL(2,bgv()+lab('Client particulier',540,540,0.3,50,OFF)+B('2 ANS',780,1.5,300,RED)+flash(1.5,0.4),'Le délai pour agir')
    PL(3,bgv()+lab('Commerçant ou société commerciale',540,540,0.5,46,OFF)+B('5 ANS',780,3.0,300,BEIGE)+flash(3.0,0.4),'En général, le délai est plus long')
    PL(4,bgv()+badge('gavel',540,540,0.02,80)+stamp('TROP TARD',540,820,0.9,RED,-6,90),'Plus d’action en justice')
    PL(5,bgv()+badge('landmark',540,540,0.02,80)+ch('C’EST LA LOI',760,0.6,BEIGE,INK,62),'Même si ta facture est juste')
    PL(6,bgv()+badge('mail',540,540,0.02,80)+ch('MISE EN DEMEURE',760,0.6,BEIGE,INK,58)+lab('en lettre recommandée',540,930,1.5,48),'Le premier pas')
    PL(7,bgv()+rows([('1','Mise en demeure',0.1),('2','Tribunal',1.4)],600),'S’il ne paie toujours pas')
    PL(8,PH('FACT',8872719,ch('SORS TES IMPAYÉS',430,0.1,BEIGE,INK,58)),'Regarde d’abord les plus anciens','real')
elif K=='uk60j':
    HK='Tu as quitté le Royaume-Uni, et tu y vends un logement ? Tu as 60 jours pour prévenir le fisc britannique'
    HOOK(HK,EUMAP([(-0.12,51.5)]),'BRIK',3639504)
    PL(1,bgv()+badge('key',540,540,0.02,80)+ch('VENTE TERMINÉE',760,0.7,BEIGE,INK,60),'Le délai commence ce jour-là')
    PL(2,bgv()+lab('Impôt à payer',540,540,0.3,48,OFF)+B('0 £',780,2.1,300,BEIGE)+flash(2.1,0.4),'Tu dois quand même déclarer')
    PL(3,bgv()+badge('coins',540,540,0.02,80)+ch('VENTE À PERTE',760,0.2,RED,WHITE,62),'C’est pareil')
    PL(4,bgv()+rows([('1','Un terrain',0.6),('2','Un bureau',1.3),('3','Un magasin',1.9)],560),'Aussi concernés')
    PL(5,bgv()+lab('Déclarer et payer',540,540,0.2,50,OFF)+B('60 JOURS',780,1.3,220,RED)+flash(1.3,0.4),'Le même délai pour les deux')
    PL(6,bgv()+rows([('−','Des intérêts',0.7),('−','Une pénalité',1.3)],600),'Ce que tu risques en retard')
    PL(7,bgv()+duo('user','Ta part','user','Sa part',0.3,arrowed=False),'Deux propriétaires, deux déclarations')
    PL(8,PH('RUEB',10571326,ch('PRÉPARE TES PAPIERS',430,0.1,BEIGE,INK,54)),'Prix d’achat, frais et travaux','real')
elif K=='conge':
    HK='Tu es salarié en France et tu veux créer ton entreprise ? Tu peux partir 1 an, et retrouver ton emploi après'
    HOOK(HK,FR(),'PENS',4872062)
    PL(1,bgv()+badge('store',540,540,0.02,80)+ch('CONGÉ POUR CRÉATION',760,0.3,BEIGE,INK,54)+lab('d’entreprise',540,930,1.1,50),'Le nom à retenir')
    PL(2,bgv()+B('24 MOIS',740,0.3,220,BEIGE)+flash(0.3,0.4)+lab('d’ancienneté',540,920,1.0,50),'La condition à remplir')
    PL(3,bgv()+two('1 an au maximum','Renouvelable 1 fois',0.2,1.7),'La durée du congé')
    PL(4,bgv()+B('2 MOIS',740,1.0,260)+flash(1.0,0.4)+lab('avant ton départ, au moins',540,930,1.4,48),'Garde une preuve de ta demande')
    PL(5,bgv()+lab('Pas de réponse sous 30 jours',540,560,0.3,48,OFF)+stamp('ACCEPTÉ',540,800,2.5,'#2FBF71',-6,110),'Le silence vaut accord')
    PL(6,bgv()+rows([('1','Repousser de 6 mois',0.5),('2','Refuser, dans certains cas',2.3)],600),'Ce que ton employeur peut faire')
    PL(7,bgv()+badge('wallet',540,540,0.02,80)+ch('PAS DE SALAIRE',760,0.9,RED,WHITE,62)+lab('possible aussi à temps partiel',540,930,2.3,48),'Pendant ce congé')
    PL(8,PH('OPEN',20185381,ch('LIS TA CONVENTION COLLECTIVE',430,0.9,BEIGE,INK,44)),'Avant de démissionner','real')
elif K=='passp':
    HK='Tu perds ton passeport à l’étranger ? Même si tu le retrouves après, tu ne pourras plus voyager avec'
    HOOK(HK,world(2.4,[],wp(20,30),200,0.5),'SACV',16340997)
    PL(1,bgv()+badge('id-card',540,540,0.02,80)+stamp('ANNULÉ',540,820,1.6,RED,-6,110),'Et signalé au niveau international')
    PL(2,bgv()+badge('shield-check',540,540,0.02,80)+ch('D’ABORD LA POLICE',760,0.8,BEIGE,INK,60),'Si on te l’a volé')
    PL(3,bgv()+badge('landmark',540,540,0.02,80)+ch('AMBASSADE OU CONSULAT',760,0.5,BEIGE,INK,52),'La deuxième étape')
    PL(4,bgv()+badge('plane',540,540,0.02,80)+ch('LAISSEZ-PASSER',760,2.0,BEIGE,INK,62)+lab('un seul trajet, vers la France',540,930,2.8,46),'Pour rentrer vite')
    PL(5,bgv()+lab('Passeport temporaire',540,540,1.8,50,OFF)+B('1 AN',780,3.1,320,BEIGE)+flash(3.1,0.4),'Pour aller dans un autre pays')
    PL(6,bgv()+rows([('1','Ton identité',2.4),('2','Ta nationalité',3.3)],600)+lab('Rien n’est automatique',540,500,0.2,50,OFF),'Ce que le consulat vérifie')
    PL(7,PH('PHOT',6863088,ch('SCANNE TON PASSEPORT',430,0.7,BEIGE,INK,52)),'Avant de partir','real')
    PL(8,bgv()+badge('mail',540,540,0.02,80)+ch('ENVOIE-TOI LA COPIE',760,0.1,BEIGE,INK,56),'Tu gagneras du temps')
elif K=='marqu':
    HK='Tu as créé ta société en France et tu penses que son nom est protégé ? Une marque, ça se dépose à part'
    HOOK(HK,FR(),'SKET',24357551)
    PL(1,bgv()+B('INPI',740,0.5,320,BEIGE)+flash(0.5,0.4)+lab('l’organisme français des marques',540,950,1.0,46),'C’est là que ça se passe')
    PL(2,bgv()+B('190 €',740,0.6,300)+flash(0.6,0.4)+lab('pour une catégorie',540,940,2.2,50),'Le prix du dépôt')
    PL(3,bgv()+B('+ 40 €',740,0.2,270,RED)+flash(0.2,0.3),'Pour chaque catégorie en plus')
    PL(4,bgv()+B('10 ANS',740,0.9,270,BEIGE)+flash(0.9,0.4)+lab('renouvelable',540,930,1.6,50),'La durée de protection')
    PL(5,bgv()+badge('search',540,540,0.02,80)+ch('LE NOM EST LIBRE ?',760,0.7,BEIGE,INK,56)+lab('base gratuite en ligne',540,930,2.6,48),'À vérifier avant de payer')
    PL(6,bgv()+B('2 MOIS',740,1.2,260,RED)+flash(1.2,0.4)+lab('pour s’y opposer',540,930,1.8,50),'Après la publication')
    PL(7,bgv()+badge('file-text',540,540,0.02,80)+stamp('PLUS D’AJOUT',540,820,2.6,RED,-6,80),'Choisis bien tes catégories')
    PL(8,PH('ORDI',37739898,ch('CHERCHE TON NOM',430,0.1,BEIGE,INK,60)),'Dans la base de l’INPI, dès aujourd’hui','real')
elif K=='assur':
    HK='Tu as un crédit immobilier en France ? Tu peux changer d’assurance quand tu veux, même des années après'
    HOOK(HK,FR(),'MAIS',8962278)
    PL(1,bgv()+two('En cas de décès','En cas d’invalidité',1.3,2.1),'Ce que couvre l’assurance, par exemple')
    PL(2,bgv()+badge('landmark',540,540,0.02,80)+stamp('PAS OBLIGÉ',540,820,0.3,RED,-6,90),'De garder celle de ta banque')
    PL(3,bgv()+badge('shield-check',540,540,0.02,80)+ch('GARANTIES ÉQUIVALENTES',760,2.0,BEIGE,INK,50)+lab('au minimum',540,930,2.6,48),'La condition à remplir')
    PL(4,bgv()+badge('file-text',540,540,0.02,80)+ch('REFUS EXPLIQUÉ',760,1.9,BEIGE,INK,60),'La banque doit dire pourquoi')
    PL(5,bgv()+B('10 JOURS',740,0.8,220,BEIGE)+flash(0.8,0.4)+lab('ouvrés',540,920,1.2,50),'Pour modifier ton contrat')
    PL(6,bgv()+rows([('1','200 000 € ou moins',0.7),('2','Remboursés avant 60 ans',2.2)],560)+ch('PAS DE QUESTIONNAIRE',920,4.0,BEIGE,INK,50),'La règle sur la santé')
    PL(7,bgv()+badge('ban',540,540,0.02,80)+ch('ATTENDS L’ACCORD',760,1.7,RED,WHITE,58),'Avant d’arrêter l’ancienne assurance')
    PL(8,PH('CALC',20500268,ch('DEMANDE UN AUTRE DEVIS',430,1.4,BEIGE,INK,50)),'Compare le prix de ton assurance','real')
P.append((END,END+3.2,endcard(),'end','END'))
write('edit_'+K,MED)
json.dump(sorted(set([0.3]+[round(b,3) for b in BOOMS])),open('/home/user/a3/booms_'+K+'.json','w')); print('booms',len(BOOMS)+1)
