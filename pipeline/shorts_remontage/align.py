import sherpa_onnx,soundfile as sf,numpy as np,json,re,unicodedata,sys
from concurrent.futures import ThreadPoolExecutor
O='old/output/tiziana_shorts/';sr=16000;a,_=sf.read('a16.wav',dtype='float32')
rep=open(O+'editing_report.md').read();SEG={}
for b in re.split(r'\n### Short ',rep)[1:]:
    SEG[int(b[:2])]=[tuple(map(float,x)) for x in re.findall(r'([\d.]+)–([\d.]+) s',re.search(r'Morceaux gardés : (.*)',b)[1])]
z='models/sherpa-onnx-streaming-zipformer-fr-2023-04-14/';n='-epoch-29-avg-9-with-averaged-model.onnx'
def nz(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe')).encode('ascii','ignore').decode())
def tc(s): h,m,x=s.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(x)
def src(i,t):
    for p,q in SEG[i]:
        if t<=q-p+1e-3: return p+t
        t-=q-p
    return SEG[i][-1][1]
def hyp(i):
    R=sherpa_onnx.OnlineRecognizer.from_transducer(tokens=z+'tokens.txt',encoder=z+'encoder'+n,decoder=z+'decoder'+n,joiner=z+'joiner'+n,num_threads=1,decoding_method='modified_beam_search')
    s,e=SEG[i][0][0]-.3,SEG[i][-1][1]+.3
    st=R.create_stream();st.accept_waveform(sr,np.concatenate([np.zeros(4800,'f'),a[int(s*sr):int(e*sr)],np.zeros(16000,'f')]));st.input_finished()
    while R.is_ready(st): R.decode_stream(st)
    r=R.get_result_all(st) if hasattr(R,'get_result_all') else st.result
    return i,[(t,ts+s-.3) for t,ts in zip(r.tokens,r.timestamps)]
with ThreadPoolExecutor(4) as x: H=dict(x.map(hyp,SEG))
out={}
for i in SEG:
    ref=[]
    for b in re.split(r'\n\s*\n',open(O+f'short_{i:02d}/subtitles.srt').read().strip()):
        L=b.split('\n');t0,t1=[src(i,tc(v.strip())) for v in L[1].split('-->')]
        ws=' '.join(L[2:]).split()
        for w in ws:
            if not nz(w) and ref: ref[-1]['w']+='\u00a0'+w;continue
            ref.append(dict(w=w,c0=t0,c1=t1))
    # caractères horodatés
    hc=[];
    for k,(t,ts) in enumerate(H[i]):
        nx=H[i][k+1][1] if k+1<len(H[i]) else ts+.12
        c=nz(t);d=min(nx-ts,.05*max(len(c),1)+.04)
        hc+= [(ch,ts+d*j/len(c)) for j,ch in enumerate(c)]
    num={'9':'neuf','80':'quatrevingt','1':'un','2':'deux'}
    rc=[]
    for k,w in enumerate(ref):
        c=nz(w['w']);c=num.get(c,c);c+= 'pourcent' if '%' in w['w'] else '';rc+=[(ch,k) for ch in c]
    # DP global avec pénalité de temps (cue)
    N,M=len(rc),len(hc);ht=np.array([t for _,t in hc]);hs=np.array([ord(c) for c,_ in hc])
    D=np.zeros((N+1,M+1),'f');D[:,0]=-np.arange(N+1)*.6;D[0]=-np.arange(M+1)*.6;P=np.zeros((N+1,M+1),'i1')
    for x in range(1,N+1):
        w=ref[rc[x-1][1]];off=np.maximum(0,np.maximum(w['c0']-.5-ht,ht-w['c1']-.5))
        m=np.where(hs==ord(rc[x-1][0]),1.,-1.)-3*off
        dg=D[x-1,:-1]+m;up=D[x-1,1:]-.6
        best=np.maximum(dg,up);row=D[x];pr=P[x]
        for y in range(1,M+1):
            l=row[y-1]-.6
            if l>best[y-1]: row[y]=l;pr[y]=2
            else: row[y]=best[y-1];pr[y]=0 if dg[y-1]>=up[y-1] else 1
    x,y=N,M;hit={}
    while x and y:
        if P[x,y]==0:
            if rc[x-1][0]==hc[y-1][0]: hit.setdefault(rc[x-1][1],[]).append(hc[y-1][1])
            x-=1;y-=1
        elif P[x,y]==1:x-=1
        else:y-=1
    for k,w in enumerate(ref):
        h=hit.get(k,[]);w['ok']=len(h)>=max(1,.5*len(nz(w['w'])));
        if w['ok']: w['t0']=min(h)-.04;w['t1']=max(h)+.1
    k=0
    while k<len(ref):
        if ref[k]['ok']: k+=1;continue
        j=k
        while j<len(ref) and not ref[j]['ok'] and ref[j]['c0']==ref[k]['c0']: j+=1
        lo=max(ref[k-1]['t1'] if k else 0,ref[k]['c0']);hi=ref[j]['t0'] if j<len(ref) and ref[j]['ok'] else ref[k]['c1'];hi=max(min(hi,ref[k]['c1']+.3),lo+.05)
        L=[len(nz(w['w']))+1 for w in ref[k:j]];p=lo
        for w,l in zip(ref[k:j],L): w['t0']=p;p+=(hi-lo)*l/sum(L);w['t1']=p
        k=j
    out[i]=ref
    print(f'\n## {i}  anchored {np.mean([w["ok"] for w in ref]):.2f}')
    print(' '.join((f"<{w['t0']-ref[k-1]['t1']:.1f}> " if k and w['t0']-ref[k-1]['t1']>.35 else '')+w['w']+('' if w['ok'] else '~')+(f"[{k}|{w['t0']:.1f}]" if k%6==0 else '') for k,w in enumerate(ref)))
json.dump(out,open('ref.json','w'),ensure_ascii=False)
