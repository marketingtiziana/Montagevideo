# Briques en plus pour les shorts actu 3
import math
def eu(lon,lat):
    ppx=60; ppy=60/0.69; LT=46.5+1920/ppy
    return (-84+(lon+14)*ppx*0.5782, -300+(LT-lat)*ppy*0.5782)
def mapE(dur,inner,z=1.06): return mapf(dur,inner,z)
# planisphère : carte 3990x1680 affichée à l'échelle 0.5 ; focus = pixel carte à placer au centre x=540
def world(dur,layers,focus=(1853,324),y0=540,sc=0.5,inner='',lay_at=None,z=1.05):
    x=540-focus[0]*sc; w,h=int(3990*sc),int(1680*sc)
    s=(f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" origin="center" motion={{{{timeline:{{from:{{scale:1}},to:{{scale:{z}}},duration:{dur-0.05:.2f},easing:"linear"}}}}}}>'
       f'<media file={{WB}} x={{{x:.0f}}} y={{{y0}}} width={{{w}}} height={{{h}}} fit="fill" />')
    for i,L in enumerate(layers):
        a=(lay_at or [0]*len(layers))[i]
        s+=(f'<frame x={{0}} y={{0}} width={{{W}}} height={{{H}}} layout="none" animate={{[{{property:"opacity",from:0,to:1,at:{a:.3f},duration:0.35}}]}}>'
            f'<media file={{{L}}} x={{{x:.0f}}} y={{{y0}}} width={{{w}}} height={{{h}}} fit="fill" /></frame>') if a>0 else f'<media file={{{L}}} x={{{x:.0f}}} y={{{y0}}} width={{{w}}} height={{{h}}} fit="fill" />'
    return s+inner+'</frame>'
def wpt(p,focus,y0=540,sc=0.5): return (540+(p[0]-focus[0])*sc, y0+p[1]*sc)
def pin(cx,cy,at,label,color=WHITE,up=True):
    cx,cy=int(cx),int(cy); fs=34; t=tw(label,fs,900); w=int(t+40); h=fs+28
    ly=cy-h-36 if up else cy+30
    return (f'<rect x={{{cx-11}}} y={{{cy-11}}} width={{22}} height={{22}} radius={{11}} fill="{color}" />'+pulse(cx,cy,at,60)
            +f'<frame x={{{cx-w//2}}} y={{{ly}}} width={{{w}}} height={{{h}}} layout="none" at={{{at:.3f}}} motion={{{{enter:{{from:{{opacity:0,y:12}},duration:0.25}}}}}}>'
            f'<rect x={{0}} y={{0}} width={{{w}}} height={{{h}}} radius={{{h//2}}} fill="rgba(15,10,19,0.9)" strokeColor="rgba(169,159,255,0.5)" strokeWidth={{2}} />'
            +txt(label,20,capy(h/2,fs),fs,900,WHITE)+'</frame>')
def people(n,at,y0=392):
    g=''
    for i in range(100):
        r,c=divmod(i,10); x=150+c*80; y=y0+r*82
        g+=ico('user-round',x,y,62,'rgba(241,241,243,0.22)')
        if i<n: g+=(f'<frame x={{{x}}} y={{{y}}} width={{62}} height={{62}} layout="none" animate={{[{{property:"opacity",from:0,to:1,at:{at+i*0.03:.3f},duration:0.1}}]}}>'+ico('user-round',0,0,62,BEIGE,2.6)+'</frame>')
    return g
def gauge(pct,at,label,y=700,color=VIOLET):
    BX,BW,BH=90,900,96
    return (lab(label,540,y-100,0.0,44,OFF)+f'<rect x={{{BX}}} y={{{y}}} width={{{BW}}} height={{{BH}}} radius={{{BH//2}}} fill="rgba(241,241,243,0.14)" />'
            +wipe(BX,y,int(BW*pct/100),BH,color,at,0.6,BH//2))
def arrow(x,y,at,w=200):
    return rev(x,y-40,w,80,dpath(f'M0 40 L{w-20} 40 M{w-48} 14 L{w-18} 40 L{w-48} 66',w,80,BEIGE,8,False),at,0.4,'x',-1)
def lines_to_plans(L,end):
    st=[0.0]+[l[0]-0.05 for l in L[1:]]; return list(zip(st,st[1:]+[end]))
