import numpy as np,onnxruntime as ort,json,glob,re,soundfile as sf
a,_=sf.read('a16s.wav',dtype='float32');SR=16000
REF=json.load(open('ref.json'))
D=glob.glob('models/nemoctc/*/')[0]
tok=[l.rstrip('\n').rsplit(' ',1)[0] for l in open(D+'tokens.txt')]
FR={tok[i]:i for i in range(1792,2048)};BL=2560
def mel():
    f=np.arange(257)*SR/512
    def h2m(h): h=np.asarray(h,float);return np.where(h<1000,h*3/200,15+np.log(np.maximum(h,1e-9)/1000)*27/np.log(6.4))
    def m2h(m): return np.where(m<15,m*200/3,1000*np.exp((m-15)*np.log(6.4)/27))
    p=m2h(np.linspace(h2m(0),h2m(8000),82));W=np.zeros((80,257))
    for i in range(80):
        W[i]=np.maximum(0,np.minimum((f-p[i])/(p[i+1]-p[i]),(p[i+2]-f)/(p[i+2]-p[i+1])))*2/(p[i+2]-p[i])
    return W
M=mel();win=np.zeros(512);win[56:456]=np.hanning(400)
def feat(x):
    x=np.append(x[0],x[1:]-.97*x[:-1]);x=np.pad(x,256);n=1+(len(x)-512)//160
    S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,512)[::160][:n]*win))**2
    L=np.log(S@M.T+2**-24).T;return ((L-L.mean(1,keepdims=True))/(L.std(1,keepdims=True,ddof=1)+1e-5)).astype('f')
def toks(w):
    w='▁'+w.replace('\u00a0','').replace('’',"'").replace('%','pourcent').replace('80','quatre-vingt');n=len(w);best=[(0,[])]+[None]*n
    for i in range(n):
        if best[i] is None:continue
        for j in range(i+1,min(n,i+12)+1):
            t=w[i:j]
            if t in FR: c=(best[i][0]+1,best[i][1]+[FR[t]])
            elif j==i+1: c=(best[i][0]+3,best[i][1])
            else: continue
            if best[j] is None or c[0]<best[j][0]:best[j]=c
    return best[n][1]
S=ort.InferenceSession(D+'model.onnx');out={}
for i,R in REF.items():
    # morceaux contigus du source
    s=min(w['c0'] for w in R)-.6;e=max(w['c1'] for w in R)+.6
    # ordre chronologique
    R=sorted(R,key=lambda w:w['c0']) if False else R
    lp=[];T0=[]
    step=40.;t=s;chunks=[]
    X=feat(a[int(s*1.6*SR):int(e*1.6*SR)]);lp=S.run(None,{'audio_signal':X[None],'length':np.array([X.shape[1]])})[0][0]
    g=lp.argmax(1);txt=''.join(tok[k] for k,p in zip(g,[-1,*g[:-1]]) if k!=BL and k!=p).replace('▁',' ')
    ids=[];wi=[]
    for k,w in enumerate(R):
        for x in toks(w['w']): ids.append(x);wi.append(k)
    n=len(ids);T=len(lp);L=2*n+1;em=np.empty((T,L));em[:,0::2]=lp[:,[BL]];em[:,1::2]=lp[:,ids]
    # contraint par les temps de sous-titres (+-1.5 s) ; blancs = saut libre des mots non repris
    tt=s+np.arange(T)*.05
    for j,(k,) in enumerate(zip(wi)):
        bad=(tt<R[k]['c0']-1.5)|(tt>R[k]['c1']+1.5);em[bad,2*j+1]-=50
    skip=np.maximum(lp.max(1),-1e9);em[:,0::2]=np.maximum(em[:,0::2],skip[:,None]-3)
    V=np.full(L,-1e18);V[0]=em[0,0];V[1]=em[0,1];B=np.zeros((T,L),np.int8)
    diff=np.array([j%2==1 and (j<3 or ids[j//2]!=ids[j//2-1]) for j in range(L)])
    for q in range(1,T):
        c1=np.r_[-1e18,V[:-1]];c2=np.where(diff,np.r_[-1e18,-1e18,V[:-2]],-1e18)
        C=np.stack([V,c1,c2]);b=C.argmax(0);V=C[b,np.arange(L)]+em[q];B[q]=b
    j=L-1 if V[-1]>V[-2] else L-2;path=[0]*T
    for q in range(T-1,-1,-1): path[q]=j;j-=int(B[q,j])
    F={}
    for q,j in enumerate(path):
        if j%2: F.setdefault(wi[j//2],[]).append((q,em[q,j]))
    o=[]
    for k,w in enumerate(R):
        fr=F.get(k,[]);o.append(dict(w=w['w'],a=round(s+fr[0][0]*.05,3),b=round(s+fr[-1][0]*.05,3),p=round(float(np.mean([v for _,v in fr])),2)) if fr else dict(w=w['w'],a=None,b=None,p=-99))
    out[i]=o;print(i,round(s,1),'faibles:',len([1 for w in o if w['p']<-6]),'/',len(o),[(w['w'],w['a'],w['p']) for w in o if w['p']<-6][:12]);print('  ',T,n,txt[:150])
json.dump(out,open('fa.json','w'),ensure_ascii=False)
d=[w['a']-r['t0'] for i in out for w,r in zip(out[i],REF[i]) if w['a'] and r['ok']]
print('écart fa-zipformer',np.percentile(d,[5,25,50,75,95]))
