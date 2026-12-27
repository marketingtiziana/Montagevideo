import json,re,unicodedata,wave,numpy as np
nz=lambda s:re.sub(r'[^a-z0-9%]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe')).encode('ascii','ignore').decode())
REF=json.load(open('ref.json'));EDL=json.load(open('edl.json'));FACES=json.load(open('faces.json'))
w_=wave.open('a48.wav');SR=48000;A=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).reshape(-1,2)
H=240;m=A.mean(1)/32768;n=len(m)//H;E=10*np.log10(np.convolve((m[:n*H].reshape(n,H)**2).mean(1),np.ones(5)/5,'same')+1e-9)
FA=json.load(open('fa.json'))
for k in REF:
    f=FA[k]
    for j,(r,x) in enumerate(zip(REF[k],f)): r['a']=x['a'];r['b']=min(x['b'],x['a']+.1+.085*len(r['w']))
def corr(i,seq,new):        # mots mal transcrits, corrigés à l'écoute
    R=REF[i];k=next(k for k in range(len(R)) if [x['w'] for x in R[k:k+len(seq)]]==seq)
    for x,w in zip(R[k:k+len(seq)],new): x['w']=w
    REF[i]=[x for x in R if x['w']]
corr('13',['choix','de','faire','avancer'],['choix,','','faut','avancer.'])
corr('11',["j'en",'ai','un','burn-out,'],["j'ai",'fait','un','burn-out,'])
SIL=-44
def onset(a,pb):            # début : silence ou creux juste avant le mot
    lo=int(max(pb+.05,a-.30)/.005);hi=max(int((a+.01)/.005),lo+4)
    for k in range(hi,lo,-1):
        if E[k-6:k].max()<SIL: return max(k-8,lo)*.005
    q=E[lo:hi]+4*np.abs(np.arange(lo,hi)*.005-(a-.09))/.1;return (lo+int(q.argmin()))*.005
def offset(b,na):           # fin : silence ou creux juste après le mot
    lo=int((b+.06)/.005);hi=max(int(min(na-.01,b+.36)/.005),lo+4)
    for k in range(lo,hi):
        if E[k:k+6].max()<SIL: return min(k+12,hi)*.005
    q=E[lo:hi]+(4*np.abs(np.arange(lo,hi)*.005-(na-.09))/.1 if na-b<.36 else 0);return (lo+int(q.argmin()))*.005
def pause(b,na):            # silence le plus long entre deux mots
    q=E[int(b/.005):int(na/.005)]<SIL;c=m=0
    for v in q: c=c+1 if v else 0;m=max(m,c)
    return m*.005
FPS=25;FIX={'mariée':'marié','coeur':'cœur,','gouffre':'gouffre,','avancer':"avancer.",'compte':'compte.','mais':'mais'}
DISP={4:[("tu n'es pas","t'es||pas"),("ce n'est pas","c'est||pas"),("ne veut","|veut")],5:[("Ce n'est pas","C'est||pas")],
 8:[("ce n'est pas que","c'est||pas|que"),("dis la réponse,","donne|la|réponse,"),("ce n'est pas moi","c'est||pas|moi"),("tu as l'impression","t'as||l'impression")],
 9:[("tu as un","t'as||un"),("ce n'est pas","c'est||pas"),("tu arrives","t'arrives|")],
 11:[("tu as le nez","t'as||le|nez"),("tu n'as pas","t'as||pas"),("j'ai fait un burn-out,","j'en ai|fait|un,|burn-out,")]}
def plan(i):
    d=EDL[str(i)];R=REF[str(i)];T=[nz(w['w']) for w in R];segs=[];cuts=[]
    for pi,p in enumerate(d['p']):
        q=[nz(x) for x in p.replace(' %','%').replace(' ?','?').split() if nz(x)]
        k=next((k for k in range(len(R)) if T[k:k+len(q)]==q),None)
        if k is None: raise SystemExit(f'{i}: introuvable: {p}')
        ws=R[k:k+len(q)];ctx=lambda x:R[x] if 0<=x<len(R) else None
        grp=[[k]]
        for x in range(k+1,k+len(q)):
            if pause(R[x-1]['b'],R[x]['a'])>.26: grp.append([x])
            else: grp[-1].append(x)
        for g in grp:
            a,b=R[g[0]],R[g[-1]];pv,nx=ctx(g[0]-1),ctx(g[-1]+1)
            s=onset(a['a'],pv['b'] if pv else 0);s={(12,'à'):948.41}.get((i,a['w']),s);e=offset(b['b'],nx['a'] if nx else 9e9)
            e={(14,'gens.'):1041.73}.get((i,b['w']),e)   # la voix de Joana commence juste après
            cuts.append((i,b['w'],round(E[int(s/.005)],0),round(E[int(e/.005)],0)))
            segs.append(dict(s=s,e=e,new=g is grp[0],w=[(FIX.get(R[x]['w'],R[x]['w']),R[x]['a']-.05,(R[x+1]['a']-.05) if x<g[-1] else e) for x in g]))
    # calage images
    t=0;words=[]
    for g in segs:
        nf=max(1,round((g['e']-g['s'])*FPS));g['e']=g['s']+nf/FPS;g['o']=t
        for w,a,b in g['w']: words.append([w,round(t+max(a-g['s'],0),3),round(t+min(b,g['e'])-g['s'],3)])
        
        t+=nf/FPS
    for a_,b_ in DISP.get(i,[]):   # sous-titres au mot près, contractions comprises
        a_=a_.split();b_=b_.split('|');k=next(k for k in range(len(words)) if [w[0] for w in words[k:k+len(a_)]]==a_)
        new=[]
        for w,t_ in zip(words[k:k+len(a_)],b_):
            if t_: new.append([t_,w[1],w[2]])
            elif new: new[-1][2]=w[2]
            else: words[k-1][2]=w[2]
        words[k:k+len(a_)]=new
    # plans : programmation dynamique sur les points de coupe possibles
    cand={0:0.};nw=[]
    for g in segs:
        fr=round(g['o']*FPS);nw.append((fr,g['new']))
        for j,(w,a,b) in enumerate(g['w'][1:],1):
            f_=round((g['o']+a-g['s'])*FPS);cand.setdefault(f_,.4 if g['w'][j-1][0][-1] in ',.?' else 1.8)
    for fr,n_ in nw: cand[fr]=-3. if n_ else -1.
    end=round(t*FPS);pts=sorted(cand)+[end];cand[end]=0;best={0:(0,None)}
    for j,x in enumerate(pts[1:],1):
        o=[]
        for y in pts[:j]:
            d_=(x-y)/FPS
            if y in best and d_>=1.5 and d_<=6: o.append((best[y][0]+cand[x]+max(0,1.9-d_)*3+max(0,d_-3.6)*1.6+.5,y))
        if o: best[x]=min(o)
    if end not in best: raise SystemExit(f'plans {i}')
    q=[];x=end
    while x is not None: q.append(x);x=best[x][1]
    q=q[::-1];shots=[];HK=3.2;seq=['C','M','C','W2'];si=0
    for x,y in zip(q,q[1:]):
        if x/FPS<HK-.4: f='W' if len(shots)%2==0 else 'W2'
        else: f=seq[si%4];si+=1
        shots.append(dict(o=x/FPS,e=y/FPS,f=f))
    jumps=[(fr/FPS,n_) for fr,n_ in nw if fr not in q]
    fc=np.array([z for z in FACES[i-1]])
    for s in shots:
        g=max((g for g in segs if g['o']<=s['o']+1e-6),key=lambda g:g['o']);s['src']=g['s']+s['o']-g['o']
        q=fc[(fc[:,0]>=s['src']-.6)&(fc[:,0]<=s['src']+s['e']-s['o']+.6)]
        q=q if len(q) else fc;s['cx']=float(np.median(q[:,1]+q[:,3]/2));s['cy']=float(np.median(q[:,2]+q[:,4]/2))
    return dict(i=i,segs=segs,shots=shots,words=words,dur=t,cuts=cuts,jumps=jumps,**{k:d[k] for k in('slug','hook','fort')})
if __name__=='__main__':
    for i in range(1,15):
        p=plan(i);print(i,f"{p['dur']:.1f}s",'segs',len(p['segs']),'plans',' '.join(f"{s['f']}{s['e']-s['o']:.1f}" for s in p['shots']),'| sauts',[(round(a,1),b) for a,b in p['jumps']],'| coupes>-38dB:',[c[1:] for c in p['cuts'] if max(c[2],c[3])>-38])
