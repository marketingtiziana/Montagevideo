import sys,json,numpy as np,soundfile as sf,sherpa_onnx
z='models/sherpa-onnx-whisper-turbo/turbo-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(z+'encoder.int8.onnx',z+'decoder.int8.onnx',z+'tokens.txt',language='fr',num_threads=1)
SR=16000
for i in sys.argv[1:]:
    a,_=sf.read(f'tmp/rush_{i}.wav',dtype='float32');H=160;n=len(a)//H
    E=10*np.log10(np.convolve((a[:n*H].reshape(n,H)**2).mean(1),np.ones(5)/5,'same')+1e-10)
    th=np.percentile(E,8)+ (np.percentile(E,90)-np.percentile(E,8))*.3
    v=E>th;seg=[];k=0
    while k<n:
        if v[k]:
            j=k;last=k
            while j<n and j-last<35:
                if v[j]:last=j
                j+=1
            if last-k>8: seg.append([k/100,last/100])
            k=j
        else:k+=1
    ch=[]
    for s,e in seg:
        if ch and e-ch[-1][0]<13 and s-ch[-1][1]<1.2: ch[-1][1]=e
        else: ch.append([s,e])
    out=[]
    for s,e in ch:
        ps=[(s,e)]
        while ps[-1][1]-ps[-1][0]>22:
            s0,e0=ps.pop();q=int((s0+10)*100);m=q+int(E[q:int(min(s0+20,e0-2)*100)].argmin());ps+=[(s0,m/100),(m/100,e0)]
        for p,q in ps:
            x=a[max(0,int((p-.15)*SR)):int((q+.2)*SR)];st=R.create_stream();st.set_option('max_tokens_per_second','12');st.accept_waveform(SR,np.concatenate([np.zeros(8000,'f'),x,np.zeros(12800,'f')]));R.decode_stream(st)
            out.append([round(p,2),round(q,2),st.result.text.strip()])
    json.dump(out,open(f'tmp/asr_{i}.json','w'),ensure_ascii=False)
    print('##',i,flush=True)
    for o in out: print(*o,flush=True)
