import sys,subprocess,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from plan import *
cv2.setNumThreads(1)
W,H=1080,1920;HK=3.2;CW,CH=1920,1080
GEO={'W':(1080,300),'W2':(960,300),'M':(840,235),'C':(700,235)}
_f={}
def font(s,w=900):
    if (s,w) not in _f:
        f=ImageFont.truetype('fonts/Inter.ttf',s);ax=f.get_variation_axes();f.set_variation_by_axes([w if b'eight' in a['name'] else min(32,a['maximum']) for a in ax]);_f[s,w]=f
    return _f[s,w]
def chunks(p):
    fort={nz(x) for z in p['fort'] for x in z.split()};fp=[[nz(x) for x in z.split()] for z in p['fort']]
    ws=p['words'];T=[nz(w[0]) for w in ws];big=[None]*len(ws);n=0
    for q in fp:
        for k in range(len(ws)):
            if T[k:k+len(q)]==q and not any(big[k:k+len(q)]):
                n+=1
                for j in range(k,k+len(q)): big[j]=n
    out=[];cur=[]
    st={round(g['o'],3) for g in p['segs'] if g['new']}
    LINK={'de','la','le','les','des','un','une','a','et','que','qui','en','est','cest','tu','il','ils','on','ne','ou','dans','par','ton','ta','ma','mon','sa','ce','du','pour','sur','si','je','y','dun','plus','pas','au','son','ses','se','te','me','mais','quand','quil','quon','elle','tas','jai','ces'}
    n=len(ws);end=lambda k:ws[k][1] if k<n else p['dur']
    for q in set(big)-{None}:          # mot fort trop bref : reste en style normal
        z=[k for k in range(n) if big[k]==q]
        if end(z[-1]+1)-ws[z[0]][1]<.42: big=[None if v==q else v for v in big]
    best=[(0,None)]+[None]*n
    for j in range(1,n+1):
        o=[]
        for i_ in range(max(0,j-5),j):
            if best[i_] is None: continue
            c=ws[i_:j];L=sum(len(x[0])+1 for x in c)-1;B={big[k] for k in range(i_,j)}
            if len(B)>1 or L>30 and len(c)>1: continue
            if None not in B and ((i_ and big[i_-1] in B) or (j<n and big[j] in B)): continue
            if any(c[0][1]<o_-.06 and c[-1][1]>=o_-.06 for o_ in st): continue
            d_=end(j)-c[0][1];v=.8+max(0,L-22)*.4+max(0,.55-d_)*14+max(0,d_-1.5)*2
            if None not in B: v=0
            for x in c[:-1]: v+=9 if x[0][-1] in '.?…' else 2.5 if x[0][-1]==',' else 0
            for x,y in zip(c,c[1:]): v+=max(0,y[1]-x[1]-.7)*4
            if ws[j-1][0][-1] not in ',.?…' and j<n: v+=2.2 if T[j-1] in LINK else .9
            o.append((best[i_][0]+v,i_))
        if o: best[j]=min(o)
    x=n
    while x: y=best[x][1];out.append([ws[k]+[big[k]] for k in range(y,x)]);x=y
    return out[::-1]
def txt(w,last): 
    w=w.replace('…','')
    return w.rstrip('.,') 
def shadowed(size,draw):
    m=Image.new('L',size,0);draw(ImageDraw.Draw(m),255);return m
def layout(c):
    big=bool(c[0][3]);s=150 if big else 84;mw=940
    ws=[x[0] for x in c[:-1]]+[txt(c[-1][0],0)]
    while True:
        f=font(s);sp=f.getlength(' ')*.95;lines=[[]];x=0
        for k,w in enumerate(ws):
            l=f.getlength(w)
            if x and x+l>mw: lines.append([]);x=0
            lines[-1].append((k,x,l));x+=l+sp
        if len(lines)<=2 and all(L[-1][1]+L[-1][2]<=mw for L in lines): break
        s-=4
    if len(lines)==2 and len(ws)>2:   # équilibre des deux lignes
        best=None
        for j in range(1,len(ws)):
            A_=f.getlength(' '.join(ws[:j]));B_=f.getlength(' '.join(ws[j:]))
            if max(A_,B_)<=mw and (best is None or max(A_,B_)<best[0]): best=(max(A_,B_),j)
        if best:
            lines=[]
            for r in (range(0,best[1]),range(best[1],len(ws))):
                x=0;L=[]
                for k in r: l=f.getlength(ws[k]);L.append((k,x,l));x+=l+sp
                lines.append(L)
    lh=int(s*1.12);y0=1330-lh*len(lines)//2;pos=[]
    for r,L in enumerate(lines):
        tw=L[-1][1]+L[-1][2]
        for k,x,l in L: pos.append((k,(W-tw)/2+x,y0+r*lh+lh/2))
    return f,ws,pos,big,(y0-30,y0+lh*len(lines)+40)
def sub(c,n):
    f,ws,pos,big,(a,b)=layout(c);m=Image.new('L',(W,b-a),0);d=ImageDraw.Draw(m)
    for k,x,y in pos:
        d.text((x,y-a),ws[k],font=f,fill=255 if k<n or big else 105,anchor='lm')
    sh=np.asarray(m.resize((W//4,(b-a)//4)).filter(ImageFilter.GaussianBlur(4)).resize((W,b-a),Image.BILINEAR)).astype('f')/255
    s2=np.roll(np.asarray(m.filter(ImageFilter.GaussianBlur(4))).astype('f')/255,4,0)
    return a,np.asarray(m).astype('f')/255,np.maximum(np.clip(sh*1.15,0,1)*.62,s2*.6),((169,159,255) if big else (255,255,255))
def hookimg(h):
    s=74
    while max(font(s).getlength(x) for x in h)>860: s-=2
    f=font(s);lh=int(s*1.2);w=int(max(f.getlength(x) for x in h))+96;hh=lh*2+64
    k=2;im=Image.new('L',(w*k,hh*k),0);ImageDraw.Draw(im).rounded_rectangle((0,0,w*k-1,hh*k-1),34*k,fill=255);box=im.resize((w,hh),Image.LANCZOS)
    t=Image.new('RGB',(w,hh),(255,255,255));d=ImageDraw.Draw(t)
    for r,x in enumerate(h): d.text((w/2,32+lh*r+lh/2),x,font=f,fill=(13,8,46),anchor='mm')
    return np.asarray(t).astype('f'),np.asarray(box).astype('f')/255
def comp(fr,y,x,rgb,al):
    h,w=al.shape;R=fr[y:y+h,x:x+w];R[:]=(R*(1-al[...,None])+np.asarray(rgb,'f')*al[...,None]+.5).astype('u1')
def suivi(i,p):                 # plans où le visage s'écarte trop du centre : le cadre le suit
    fc=np.array(FACES[i]);T=np.arange(0,fc[-1,0]+1,.1);x=np.interp(T,fc[:,0],fc[:,1]+fc[:,3]/2)
    k=np.exp(-.5*(np.arange(-12,13)*.1/.3)**2);x=np.convolve(np.pad(x,12,'edge'),k/k.sum(),'valid')
    path=lambda t:float(np.interp(t,T,x))
    for s in p['shots']:
        w=GEO[s['f']][0]*W/H;m=0
        for g in p['segs']:
            a=max(g['o'],s['o']);b=min(g['o']+g['e']-g['s'],s['e'])
            if b-a>.05: m=max(m,*(abs(path(t)-s['cx'])/w for t in np.arange(a,b,.1)+g['s']-g['o']))
        s['path']=path if m>.13 else None
def render(i,out,stills=None):
    p=plan(i);suivi(i,p);N=round(p['dur']*FPS);ch=chunks(p);hk=hookimg(p['hook']);cache={}
    ev=[]
    for q,c in enumerate(ch):
        for n,w in enumerate(c): ev.append((w[1] if n or q else 0,q,n+1))
    if not stills:
        enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',f'tmp/{i}.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    k=0
    for s in p['shots']:
        nf=round((s['e']-s['o'])*FPS)
        # frontières de segments à l'intérieur du plan : un flux par morceau
        parts=[];t=s['o']
        for g in p['segs']:
            a=max(g['o'],s['o']);b=min(g['o']+g['e']-g['s'],s['e'])
            if b-a>.02: parts.append((g['s']+a-g['o'],round((b-a)*FPS)))
        fr_i=0;gh,dy=GEO[s['f']]
        for src,n in parts:
            idx=[j for j in range(n) if stills is None or (k+j) in stills]
            if stills is not None and not idx: k+=n;fr_i+=n;continue
            dec=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-threads','1','-ss',f'{src:.4f}','-i',f'rush/{i}.mp4','-t',f'{n/FPS+.1:.3f}','-an','-vf',f'fps=30,scale=in_color_matrix=bt709,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
            buf=None
            for j in range(n):
                r=dec.stdout.read(CW*CH*3)
                if len(r)==CW*CH*3: buf=np.frombuffer(r,'u1').reshape(CH,CW,3)
                if stills is None or k in stills:
                    u=fr_i/max(nf-1,1);h=gh*(1-.045*u);w=h*W/H
                    # le visage reste au même endroit pendant la poussée
                    y0=min(max(s['cy']-dy*h/gh,0),CH-h);cx=s['path'](src+j/FPS) if s['path'] else s['cx'];x0=min(max(cx-w/2,0),CW-w);z=h/H
                    f=cv2.warpAffine(buf,np.array([[1/z,0,-x0/z],[0,1/z,-y0/z]]),(W,H),flags=cv2.INTER_CUBIC if z<1 else cv2.INTER_LINEAR)
                    if z<.85: f=cv2.addWeighted(f,1.35,cv2.GaussianBlur(f,(0,0),1.6),-.35,0)
                    t=k/FPS;e=[v for v in ev if v[0]<=t+.02][-1]
                    c=ch[e[1]];nx=ch[e[1]+1][0][1] if e[1]+1<len(ch) else 9e9
                    if t<c[-1][2]+.45 or nx-t<.2:
                        if e[1:] not in cache: cache.clear();cache[e[1:]]=sub(c,e[2])
                        y,al,sh,col=cache[e[1:]];comp(f,y,0,(8,5,30),sh);comp(f,y,0,col,al)
                    if t<HK:
                        o=min(1,(k+1)/2 if t<.3 else 1,(HK-t)/.2);hh,hw=hk[1].shape;comp(f,1010-hh//2,(W-hw)//2,hk[0],hk[1]*o)
                    f[0:9]=(f[0:9]*.55).astype('u1');f[0:9,:round(W*(k+1)/N)]=(91,75,255)
                    if stills is None: enc.stdin.write(f.tobytes())
                    else: Image.fromarray(f).save(f'tmp/s{i}_{k:04d}.jpg',quality=88)
                k+=1;fr_i+=1
            dec.stdout.close();dec.terminate();dec.wait()
    if stills is None: enc.stdin.close();assert enc.wait()==0
    print(i,k,N,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='st':
        i=sys.argv[2];render(i,None,set(int(float(x)*30) for x in sys.argv[3].split(',')))
    elif sys.argv[1]=='ch':
        for i in EDL: print(i,' / '.join(('*' if c[0][3] else '')+' '.join(txt(x[0],0) for x in c)+f'({c[-1][2]-c[0][1]:.1f})' for c in chunks(plan(i))))
    else:
        from pathlib import Path
        for i in sys.argv[1:]: render(i,f"out/{i}_{EDL[i]['slug']}.mp4")
