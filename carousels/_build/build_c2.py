import sys;sys.path.insert(0,'/tmp/claude-0/s/098873126789/scratchpad/scripts')
from kit import *; from screens import *; from slides import *
N='\u00a0'
D=S+'/c2'; os.makedirs(D,exist_ok=True)
OUT='/home/user/Montagevideo/carousels/02-pays-aucun-sens'; os.makedirs(OUT,exist_ok=True)
only=sys.argv[1:]
pw,ph,pd=SCREEN_SIZES['phoneL']; iw,ih,idp=SCREEN_SIZES['ipadL']; mw,mh,md=SCREEN_SIZES['macL']

def P(html,top,z=20,size=30,w=900,extra=''):
    return f'<div class="L" style="top:{top}px;left:{(1080-w)//2}px;width:{w}px;text-align:center;font-family:Inter;font-weight:400;font-size:{size}px;line-height:1.42;color:#393e48;text-wrap:balance;z-index:{z};{extra}">{html}</div>'
pe=lambda t:f'<span class="pe">{t}</span>'
cards=lambda title,items:page_css()+f"""<div class="art" style="padding:40px 60px"><div class="kick">Expatriation</div><h1 style="font-size:50px;margin-bottom:26px">{title}</h1><div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">"""+''.join(f'<div style="background:#f6f1ea;border-radius:16px;padding:22px 24px;font-size:24px;font-weight:600;color:#1a1a1a"><span style="display:block;width:28px;height:4px;background:#e1a88b;border-radius:2px;margin-bottom:12px"></span>{x}</div>' for x in items)+'</div></div>'
scr=[
 dict(html=chat_phone([('u',f"Où créer ma société{N}?"),('a',f"Voici les pays les plus souvent cités, classés selon plusieurs critères…")]),out=D+'/s2.png',w=pw,h=ph,dpr=pd),
 dict(html=chat_phone([('u',f"Dans quel pays créer ma société{N}?"),('a',f"Plusieurs options reviennent souvent{N}:<br>• Option A{N}: fiscalité attractive<br>• Option B{N}: création rapide<br>• Option C{N}: coûts réduits")]),out=D+'/s3.png',w=pw,h=ph,dpr=pd),
 dict(html=notes_ipad('Mon activité',['Où sont mes clients','Comment je facture','D’où je travaille','Mes projets'],checked=()),out=D+'/s4.png',w=iw,h=ih,dpr=idp),
 dict(html=safari('Journal · Madame Caci',['Notre vie là-bas'],cards('Notre vie là-bas',['Famille','Scolarité','Logement','Santé'])),out=D+'/s5.png',w=mw,h=mh,dpr=md),
 dict(html=reminders_phone('Ma vie réelle',[('Où je vis',''),('Où je travaille',''),('Où sont mes intérêts','')],sub=''),out=D+'/s6.png',w=pw,h=ph,dpr=pd),
 dict(html=safari('Journal · Madame Caci',['Choisir son pays'],page_css()+f"""<div class="art" style="padding:44px 60px"><div class="kick">Expatriation</div><h1 style="font-size:58px">Le bon pays{N}? Celui qui colle à votre vie.</h1><p style="font-size:21px">Activité, famille, projets{N}: le choix part de vous, pas d’un classement.</p></div>"""),out=D+'/s7.png',w=mw,h=mh,dpr=md),
 dict(html=booking_phone(),out=D+'/s8.png',w=pw,h=ph,dpr=pd),
]
if not only or 'screens' in only:
    render(scr)
    device('iphone_stand',[((580,600),D+'/s2.png')],D+'/d2.png',cutout=True)
    device('iphone_stand',[((580,600),D+'/s3.png')],D+'/d3.png',cutout=True)
    device('ipad',[((450,580),D+'/s4.png')],D+'/d4.png',cutout=True)
    device('imac',[((580,500),D+'/s5.png')],D+'/d5.png',cutout=True)
    device('iphone_stand',[((580,600),D+'/s6.png')],D+'/d6.png',cutout=True)
    device('macbook',[((450,470),D+'/s7.png')],D+'/d7.png',cutout=True)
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
sl[1]=page('vig', woman('h19',600,110,1260,z=10,fade=86)+
  TL(f'Pourquoi<br>l’IA vous<br>propose<br>des pays<br>qui n’ont<br>aucun sens<br>pour vous{N}?',64,250,84))
sl[2]=page('vigc', SC('Entendu en appel',100)+
  T(f'«{N}Elle m’a sorti<br>des pays qui n’avaient<br>{pe("aucun sens")} pour moi.{N}»',145,80)+
  SC('— un entrepreneur, en pleine réflexion sur son départ',430,extra='font-size:13px;color:#8a7f75')+
  P(f'Une question simple, «{N}où créer ma société{N}?{N}», et en retour un classement de pays, comme dans un comparatif.',490)+
  dimg(2,540,640,690,rot=-4),2)
sl[3]=page('vigc', T(f'L’IA compare<br>dans l’{pe("absolu.")}',70,130,z=3)+
  P(f'Elle classe les pays sur des critères généraux. Elle ne sait ni ce que vous faites, ni comment vous vivez, ni avec qui vous partez.',345)+
  woman('h16',440,550,840,z=10,fade=74)+
  dimg(3,240,525,560,z=25,rot=-5)+
  BR('un classement,<br>pas un conseil',50,1150)+arrow('swoop',115,1070,w=90,rot=-40),3)
sl[4]=page('vigc', T(f'Votre activité<br>{pe("change tout.")}',90,130)+
  P(f'Où sont vos clients, comment vous facturez, d’où vous travaillez{N}: ces réponses pèsent plus lourd qu’un classement.',370)+
  dimg(4,560,520,700),4)
sl[5]=page('vigc', T(f'Votre vie,<br>{pe("aussi.")}',80,140,z=3)+
  P(f'Famille, scolarité, logement, santé{N}: un pays peut tout cocher sur le papier et ne pas vous convenir au quotidien.',375)+
  dimg(5,330,640,520,z=4)+woman('h14',540,520,900,z=10,fade=72),5)
sl[6]=page('vigc', T(f'Et là où vous<br>vivrez {pe("vraiment.")}',80,125,z=3)+
  P(f'Où vous passez votre temps, où se trouvent vos intérêts{N}: votre vie réelle compte autant que l’adresse de la société.',345)+
  woman('h20',470,500,920,z=10,fade=68)+
  dimg(6,230,540,500,z=25,rot=-6)+
  BR('ce que l’IA<br>ne voit pas',60,1130)+arrow('swoop',110,1050,w=90,rot=-40),6)
sl[7]=page('vigc', SC('En une phrase',110)+
  T(f'Le bon pays<br>n’est pas le {pe("meilleur.")}<br>C’est le {pe("vôtre.")}',155,92)+
  P(f'Il se choisit à partir de votre activité, de votre vie et de vos projets. Pas d’un classement.',475)+
  dimg(7,540,640,600,z=8),7)
sl[8]=page('vigc', T('Appel<br>diagnostic',80,150,z=3)+
  SC('lien en bio',360,extra='color:#1a1a1a')+
  P(f'On part de votre activité, de votre vie et de vos projets, avant de parler de pays.',410)+
  woman('h18',400,520,900,z=10,fade=70)+
  dimg(8,230,560,500,z=25,rot=-5),8)
jobs=[dict(html=sl[i],out=f'{OUT}/slide-{i:02d}.png',w=1080,h=1350,dpr=1) for i in sl if (not only or str(i) in only or 'screens' in only)]
render(jobs)
