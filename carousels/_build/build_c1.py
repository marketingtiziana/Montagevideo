import sys;sys.path.insert(0,'/tmp/claude-0/s/098873126789/scratchpad/scripts')
from kit import *; from screens import *; from slides import *
N='\u00a0'
D=S+'/c1'; os.makedirs(D,exist_ok=True)
OUT='/home/user/Montagevideo/carousels/01-creer-societe-simple'; os.makedirs(OUT,exist_ok=True)
only=sys.argv[1:]
pw,ph,pd=SCREEN_SIZES['phoneL']; iw,ih,idp=SCREEN_SIZES['ipadL']; mw,mh,md=SCREEN_SIZES['macL']
scr=[
 dict(html=chat_phone([('u',f"Créer ma société à l’étranger, c’est simple{N}?"),('a',f"Oui, c’est tout à fait faisable{N}!")]),out=D+'/s2.png',w=pw,h=ph,dpr=pd),
 dict(html=calendar_mac("Ma société",[(0,0,3,'Comptes','#f3d9cb'),(2,3,3,'Déclarations','#e1a88b'),(4,1,3,'Conformité','#e9e2d9')]),out=D+'/s3.png',w=mw,h=mh,dpr=md),
 dict(html=notes_ipad('Comptes du mois',['Relevés bancaires','Factures','Justificatifs','Cohérence'],checked=(0,1)),out=D+'/s4.png',w=iw,h=ih,dpr=idp),
 dict(html=safari('Journal · Madame Caci',['Déclarations'],page_css()+f'''<div class="art" style="padding:40px 60px"><div class="kick">Expatriation</div><h1 style="font-size:54px">Société à l’étranger{N}: et vos déclarations{N}?</h1><p style="font-size:20px">Côté société, et parfois côté personnel, là où vous vivez.</p></div>'''),out=D+'/s5.png',w=mw,h=mh,dpr=md),
 dict(html=reminders_phone('Chaque année',[('Comptes annuels',''),('Déclarations',''),('Mises à jour','')],sub=''),out=D+'/s6.png',w=pw,h=ph,dpr=pd),
 dict(html=chat_phone([('u',f"Et pour la faire tenir dans le temps{N}?")],typing=True),out=D+'/s7.png',w=pw,h=ph,dpr=pd),
 dict(html=booking_phone(),out=D+'/s8.png',w=pw,h=ph,dpr=pd),
]
if not only or 'screens' in only:
    render(scr)
    device('iphone_stand',[((580,600),D+'/s2.png')],D+'/d2.png',cutout=True)
    device('imac',[((580,500),D+'/s3.png')],D+'/d3.png',cutout=True)
    device('ipad',[((450,580),D+'/s4.png')],D+'/d4.png',cutout=True)
    device('macbook',[((450,470),D+'/s5.png')],D+'/d5.png',cutout=True)
    device('iphone_stand',[((580,600),D+'/s6.png')],D+'/d6.png',cutout=True)
    device('iphone_stand',[((580,600),D+'/s7.png')],D+'/d7.png',cutout=True)
    device('iphone_stand',[((580,600),D+'/s8.png')],D+'/d8.png',cutout=True)
    for i in range(2,9):
        im=Image.open(f'{D}/d{i}.png'); im.crop(im.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox()).save(f'{D}/d{i}c.png')
def dimg(i,cx,top,height,z=8,rot=0):
    w,h=Image.open(f'{D}/d{i}c.png').size; width=height*w/h
    return f'<img class="L dev" src="file://{D}/d{i}c.png" style="left:{cx-width/2:.0f}px;top:{top}px;height:{height}px;z-index:{z};transform:rotate({rot}deg)">'
def T(html,top,size,z=20,extra=''):
    return f'<div class="L t c" style="top:{top}px;font-size:{size}px;z-index:{z};{extra}">{html}</div>'
def SC(txt,top,z=20,extra=''):
    return f'<div class="L sc c" style="top:{top}px;z-index:{z};{extra}">{txt}</div>'
def BR(html,left,top,z=30,extra=''):
    return f'<div class="L br" style="left:{left}px;top:{top}px;z-index:{z};{extra}">{html}</div>'
glow='text-shadow:0 0 34px rgba(242,237,227,.6)'
sl={}
def TL(html,left,top,size,z=3,extra=''):
    return f'<div class="L t" style="left:{left}px;top:{top}px;font-size:{size}px;z-index:{z};{extra}">{html}</div>'
sl[1]=page('vig', woman('w04',650,150,1240,z=10,fade=82)+
  TL(f'Pourquoi<br>ChatGPT vous<br>dit que créer<br>votre société<br>à l’étranger<br>est simple{N}?',64,330,82))
sl[2]=page('vigc', SC('Entendu en appel',120)+
  T(f'«{N}J’ai regardé,<br>ça a l’air simple,<br>ChatGPT me dit que<br><span class="pe">c’est faisable.</span>{N}»',165,80)+
  SC('— un entrepreneur, avant de se lancer',490,extra='font-size:13px;color:#8a7f75')+
  dimg(2,540,570,750,rot=-4)+
  BR('ce que<br>tout le monde<br>aimerait entendre',740,860)+arrow('left',610,830,w=120,rot=-15),2)
sl[3]=page('vigc', T(f'Créer n’est<br>que le <span class="pe">début.</span>',80,140,z=3)+
  SC('ensuite : comptes, déclarations, conformité',365)+
  dimg(3,290,820,440,z=4)+woman('w11',560,430,1080,z=10,fade=66),3)
sl[4]=page('vigc', T(f'Ensuite,<br>les <span class="pe">comptes.</span>',110,140)+
  SC('chaque mois, tout doit rester cohérent',400)+
  dimg(4,560,470,820)+
  BR('le vrai<br>travail',70,1080)+arrow('swoop',150,960,w=120,rot=-20),4)
sl[5]=page('vigc', T(f'Puis, les<br><span class="pe">déclarations.</span>',110,130)+
  SC('dans le pays de la société… et parfois là où vous vivez',390,extra='font-size:14px')+
  dimg(5,540,520,640),5)
sl[6]=page('vigc', T(f'Et tenir<br>dans le <span class="pe">temps.</span>',80,135,z=3)+
  SC('année après année, pas seulement au départ',355)+
  woman('w10',430,420,1060,z=10,fade=60)+
  dimg(6,220,540,500,z=25,rot=-6)+
  BR('la partie<br>qu’on oublie',70,1130)+arrow('swoop',110,1050,w=90,rot=-40),6)
sl[7]=page('vigc', SC('En une phrase',120)+
  T(f'L’IA répond à<br>«{N}comment <span class="pe">créer</span>{N}».<br>Pas à «{N}comment<br><span class="pe">tenir</span>{N}».',170,104)+
  dimg(7,540,700,820,z=8),7)
sl[8]=page('vigc', T('Appel<br>diagnostic',80,150,z=3)+
  SC('lien en bio',360,extra='color:#1a1a1a')+
  woman('w16',380,420,1100,z=10,fade=54)+
  dimg(8,220,540,500,z=25,rot=-5)+
  BR('on part de<br>votre situation',60,1140)+arrow('swoop',110,1060,w=90,rot=-40),8)
jobs=[dict(html=sl[i],out=f'{OUT}/slide-{i:02d}.png',w=1080,h=1350,dpr=1) for i in sl if (not only or str(i) in only or 'screens' in only)]
render(jobs)
