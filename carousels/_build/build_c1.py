import sys;sys.path.insert(0,'/tmp/claude-0/s/098873126789/scratchpad/scripts')
from kit import *; from screens import *; from slides import *
N='\u00a0'
D=S+'/c1'; os.makedirs(D,exist_ok=True)
OUT='/home/user/Montagevideo/carousels/01-creer-societe-simple'; os.makedirs(OUT,exist_ok=True)
only=sys.argv[1:]
# ---------- screens ----------
pw,ph,pd=SCREEN_SIZES['phone']; iw,ih,idp=SCREEN_SIZES['ipad']; mw,mh,md=SCREEN_SIZES['mac']
scr=[
 dict(html=chat_phone([('day',"Aujourd’hui"),('u',f"Créer ma société à l’étranger, c’est simple{N}?"),('a',f"Oui, c’est tout à fait faisable{N}! Les grandes étapes{N}: choisir le pays, la forme juridique, puis immatriculer la société."),('u',f"Super, merci{N}!")]),out=D+'/s_chat2.png',w=pw,h=ph,dpr=pd),
 dict(html=calendar_mac(f"Ma société · une semaine ordinaire",[(0,0,2,'Saisie des factures','#f3d9cb'),(1,3,2,'Rapprochement bancaire','#e9e2d9'),(2,1,2,'Point comptable','#f3d9cb'),(3,4,2,'Justificatifs à transmettre','#e9e2d9'),(4,2,3,'Échéance déclarative','#e1a88b'),(1,6,2,'Relances clients','#f3d9cb'),(3,0,2,'Suivi de trésorerie','#e9e2d9')]),out=D+'/s_cal.png',w=mw,h=mh,dpr=md),
 dict(html=notes_ipad('Comptes du mois',['Relevés bancaires','Factures clients','Notes de frais','Justificatifs manquants','Cohérence avec l’activité réelle'],checked=(0,1)),out=D+'/s_notes.png',w=iw,h=ih,dpr=idp),
 dict(html=safari('Journal · Madame Caci',['Société à l’étranger : ce qu’il reste à déclarer','Nouvel onglet'],page_css()+f'''<div class="art" style="padding:44px 56px"><div class="kick">Expatriation · Fiscalité</div><h1>Société à l’étranger{N}: ce qu’il reste à déclarer</h1><p>Créer une structure ne remplace pas les obligations liées à votre situation personnelle.</p><p>Tout dépend de l’endroit où vous vivez, de votre activité et de la façon dont vous vous rémunérez.</p><div class="ph" style="width:92%"></div><div class="ph" style="width:85%"></div><div class="ph" style="width:88%"></div><div class="ph" style="width:60%"></div></div>'''),out=D+'/s_art.png',w=iw,h=ih,dpr=idp),
 dict(html=reminders_phone('Déclarations',[('Côté société','dans le pays de la structure'),('Côté personnel','là où je vis vraiment'),('Vérifier mes obligations','selon ma situation')],sub='3 rappels'),out=D+'/s_rem.png',w=pw,h=ph,dpr=pd),
 dict(html=safari('Mon espace · Madame Caci',['Ma structure, année après année','Nouvel onglet'],timeline_page('Ma structure, année après année','Suivi',[('Année 1',['Création','Compte professionnel','Premières factures']),('Année 2',['Comptes annuels','Déclarations','Mises à jour']),('Année 3',['Situation qui évolue','Contrôle de cohérence','Ajustements'])])),out=D+'/s_tl.png',w=mw,h=mh,dpr=md),
 dict(html=chat_phone([('u',f"Comment créer ma société à l’étranger{N}?"),('a',f"Voici les étapes principales{N}: choisir le pays, la forme juridique, déposer les statuts, ouvrir un compte."),('u',f"Et pour la faire tenir dans le temps, avec ma situation{N}?")],typing=True),out=D+'/s_chat7.png',w=pw,h=ph,dpr=pd),
 dict(html=booking_phone(),out=D+'/s_book.png',w=pw,h=ph,dpr=pd),
]
if not only or 'screens' in only:
    render(scr)
    device('iphone_hand',[((460,500),D+'/s_chat2.png')],D+'/d_hand.png')
    device('imac',[((580,500),D+'/s_cal.png')],D+'/d_imac.png',cutout=True)
    device('ipad',[((450,580),D+'/s_notes.png')],D+'/d_ipad.png')
    device('flatlay_clean',[((670,500),D+'/s_art.png'),((360,500),D+'/s_rem.png')],D+'/d_flat.png')
    device('macbook',[((450,470),D+'/s_tl.png')],D+'/d_mac.png',cutout=True)
    device('iphone_stand',[((580,600),D+'/s_chat7.png')],D+'/d_ph7.png',cutout=True)
    device('iphone_stand',[((580,600),D+'/s_book.png')],D+'/d_ph8.png',cutout=True)
    for f in ['d_imac','d_mac','d_ph7','d_ph8']:
        im=Image.open(f'{D}/{f}.png'); im.crop(im.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox()).save(f'{D}/{f}c.png')
def dsz(f):
    return Image.open(f'{D}/{f}').size
slides={}
# 1 COVER
slides[1]=page('glow',
 woman('w04',150,70,1500,z=5,fade=68)+
 f'''<div class="L t" style="left:0;right:0;top:600px;text-align:center;font-size:112px;z-index:20;text-shadow:0 0 40px rgba(242,237,227,.55)">Pourquoi ChatGPT<br>vous dit que créer<br>votre société<br>à l’étranger<br>est simple{N}?</div>''')
# 2 CONTEXTE
slides[2]=page('creamtop',
 f'''<div class="L sc" style="left:72px;top:96px">Entendu en appel</div>
 <div class="L rule" style="left:72px;top:134px;width:60px;opacity:.6"></div>
 <div class="L q" style="left:72px;top:165px;width:900px;font-size:44px">«{N}J’ai regardé, ça a l’air simple, <span class="pe" style="font-weight:500">ChatGPT me dit que c’est faisable.</span>{N}»</div>
 <div class="L sc" style="left:72px;top:330px;font-size:14px;color:#8a7f75">— un entrepreneur, avant de se lancer</div>'''+
 panel(D+'/d_hand.png',72,420,936,790,ox=50,oy=0,radius=4)+
 f'<div class="L br" style="left:110px;top:600px;z-index:30">sur le papier,<br>c’est vrai.</div>'+
 arrow('curve',250,700,w=150,rot=-10),2)
# 3 CRÉER N'EST QUE LE DÉBUT
iw_,ih_=dsz('d_imacc.png')
slides[3]=page('cream',
 f'''<div class="L t" style="left:72px;top:110px;font-size:138px;z-index:3">Créer n’est<br>que le <span class="pe">début.</span></div>
 <div class="L body" style="left:72px;top:420px;width:470px;z-index:12">Immatriculer la société, c’est une étape. La faire vivre, c’est un engagement dans la durée.</div>'''+
 img(D+'/d_imacc.png',40,690,width=640,z=8,cls='shadow')+
 woman('w11',615,250,1250,z=10),3)
# 4 COMPTES
slides[4]=page('peachup',
 f'''<div class="L t" style="left:72px;top:100px;font-size:150px">Ensuite,<br>les <span class="pe">comptes.</span></div>
 <div class="L body" style="left:72px;top:400px;width:600px">Banque, factures, justificatifs{N}: tout doit rester cohérent, mois après mois.</div>'''+
 panel(D+'/d_ipad.png',0,560,1080,790,ox=50,oy=40,z=4)+
 f'<div class="L br" style="left:745px;top:395px;z-index:30">le vrai travail<br>commence ici</div>'+
 arrow('down',800,490,w=110,rot=10,color='#1a1a1a'),4,light=True)
# 5 DECLARATIONS
slides[5]=page('cream',
 f'''<div class="L t" style="left:72px;top:100px;font-size:140px">Puis, les<br><span class="pe">déclarations.</span></div>
 <div class="L body" style="left:72px;top:390px;width:900px">Dans le pays de la société… et parfois aussi là où vous vivez.</div>'''+
 panel(D+'/d_flat.png',72,540,936,700,ox=60,oy=30,z=4,radius=4),5)
# 6 TENIR DANS LE TEMPS
slides[6]=page('nude',
 f'''<div class="L t" style="left:430px;top:110px;font-size:130px;z-index:3;text-align:right;width:580px">Et tenir<br>dans le<br><span class="pe">temps.</span></div>
 <div class="L body" style="left:560px;top:500px;width:450px;text-align:right;z-index:12">Une structure se juge année après année, pas seulement le jour de sa création.</div>'''+
 woman('w19',-60,140,1250,z=6)+
 img(D+'/d_macc.png',330,740,width=650,z=12,cls='shadow')+
 f'<div class="L br" style="left:800px;top:650px;z-index:30">la partie<br>qu’on oublie</div>'+
 arrow('down',830,740,w=100,rot=20),6,light=True)
# 7 SYNTHESE
pw7,ph7=dsz('d_ph7c.png')
slides[7]=page('peach',
 f'''<div class="L sc" style="left:72px;top:110px;color:#1a1a1a">En une phrase</div>
 <div class="L t" style="left:72px;top:170px;font-size:104px;width:640px;line-height:.95">L’IA répond à<br><span style="color:#fff">«{N}comment<br>créer{N}»</span>.<br>Pas à<br><span style="color:#fff">«{N}comment<br>tenir{N}»</span>.</div>
 <div class="L body" style="left:72px;top:860px;width:540px">Tenir dans le temps, ça se construit à partir de votre situation réelle.</div>'''+
 img(D+'/d_ph7c.png',640,220,height=1000,z=8,cls='shadow'),7)
# 8 CTA
slides[8]=page('glow',
 woman('w16',250,90,1450,z=5,fade=70)+
 f'''<div class="L t" style="left:0;right:0;top:560px;text-align:center;font-size:150px;z-index:20;text-shadow:0 0 40px rgba(242,237,227,.5)">Appel<br>diagnostic</div>
 <div class="L sc" style="left:0;right:0;top:845px;text-align:center;z-index:20;color:#1a1a1a">Appel diagnostic · lien en bio</div>'''+
 img(D+'/d_ph8c.png',80,860,height=380,z=25,cls='shadow')+
 f'<div class="L br" style="left:330px;top:1110px;z-index:30">votre situation,<br>pas une moyenne</div>'+
 arrow('left',235,1030,w=120),8)
jobs=[dict(html=slides[i],out=f'{OUT}/slide-{i:02d}.png',w=1080,h=1350,dpr=1) for i in slides if (not only or str(i) in only or 'screens' in only)]
render(jobs)
