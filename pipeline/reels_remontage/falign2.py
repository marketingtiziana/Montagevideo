# aligne chaque mot transcrit sur le son : asr_NN.json -> ref.json + fa.json
import re,json,sys,glob
src=open('../shorts_remontage/falign.py').read()
REF={}
for i in (sys.argv[1:] or [f'{k:02d}' for k in range(2,17)]):
    L=[]
    for s,e,t in json.load(open(f'tmp/asr_{i}.json')):
        t=t.replace('’',"'").replace('\u00a0',' ').replace(' %','%');t=re.sub(r'\s+([?!:;])',r'\1',t)
        for w in t.split():
            if re.search(r'\w',w): L.append(dict(w=w,c0=s-.2,c1=e+.2,ok=False,t0=s))
    REF[i]=L
json.dump(REF,open(f'tmp/ref_{sys.argv[1]}.json','w'),ensure_ascii=False)
src=src.replace("a,_=sf.read('a16s.wav',dtype='float32');SR=16000","SR=16000").replace("for i,R in REF.items():","for i,R in REF.items():\n    a,_=sf.read(f'tmp/a16s_{i}.wav',dtype='float32')",1)
src=src.replace("s=min(w['c0'] for w in R)-.6","s=max(0,min(w['c0'] for w in R)-.6)").replace("+-1.5","").replace("['c0']-1.5","['c0']-.5").replace("['c1']+1.5","['c1']+.5")
from num2words import num2words
def say(w): return re.sub(r'\d+(,\d+)?',lambda m:num2words(m[0].replace(',','.'),lang='fr').replace(' ',''),w)
src=src.replace("w='▁'+w","w='▁'+say(w)").replace(".replace('80','quatre-vingt')",'')
src=src[:src.index("d=[w['a']-r['t0']")]
src=src.replace("REF=json.load(open('ref.json'))",'').replace("open('fa.json','w')","open(f'tmp/fa_{sys.argv[1]}.json','w')").replace("D+'model.onnx'","D+'model.onnx',(lambda o:(setattr(o,'intra_op_num_threads',1),o)[1])(ort.SessionOptions())")
src=src.replace("lp=S.run(None,{'audio_signal':X[None],'length':np.array([X.shape[1]])})[0][0]","lp=logp(X)")
def logp(X):                   # par fenêtres de 32 s, 4 s de marge de chaque côté
    o=[];n=X.shape[1];st=3200;mg=400
    for k in range(0,n,st):
        a=max(0,k-mg);x=X[:,a:min(n,k+st+mg)]
        y=S.run(None,{'audio_signal':x[None],'length':np.array([x.shape[1]])})[0][0]
        o.append(y[(k-a)//8:(k-a)//8+st//8] if k+st<n else y[(k-a)//8:])
    return np.concatenate(o)
exec(src)
