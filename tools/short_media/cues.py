import json,subprocess,numpy as np,sys
S=sys.argv[1]; SR=16000
x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',S+'/voice_kael.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
hop=160; e=np.array([np.sqrt(np.mean(x[i:i+320]**2)+1e-12) for i in range(0,len(x)-320,hop)]); db=20*np.log10(e)
def onset(t):
    # premier passage au-dessus de -38 dB précédé d'un creux, dans [t-0.25, t+0.15]
    a=int((t-0.25)*100); b=int((t+0.15)*100); a=max(a,1)
    for k in range(a,b):
        if db[k]>-38 and db[k-1]<=-38: return round(k/100,2)
    return round(t,2)
W=json.load(open(S+'/voice_words.json'))
L=json.load(open(S+'/voice_lines.json'))
def wt(word,near):
    c=[w for w in W if w['w'].lower().strip("'.,?").startswith(word.lower()) and abs(w['s']-near)<1.0]
    assert c,(word,near); return c[0]['s']
C={}
spec={'p1b':('renseigne',1.28),'p2fig':('1er',4.08),'p2eu':('règle',6.56),'p2leg':('Union',7.40),'p3b':('collecte',9.96),'p3hl':('nom',10.58),
'p4r2':('numéro',12.24),'p4r3':('dates',13.62),'p5a':('crypto',15.98),'p5b':('total',17.26),'bar1':('achats',17.88),'bar2':('vente',18.64),'bar3':('échange',19.36),'bar4':('transfert',20.12),
'p6a':('France',21.06),'p6b':('15',23.12),'p7a1':('pays',25.48),'p7a2':('échangent',26.50),'p7fig':('79',28.86),'p7uae':('Emirats',32.30),'p7oecd':('pour',33.62),
'p8b':('Sans',37.44),'rap1':('deux',39.10),'rap2':('rappels',39.26),'p8c1':('bloquer',40.72),'p8c2':('Au',41.98),'p8d':('60',42.80),
'p9a':('entrepreneur',43.96),'p9b':('montants',46.88),'p10a':('particulier',49.62),'p10b':('31',51.82),'p11a':('compte',55.46),'p11s':('non',57.10),'p11b':('750',58.36),'p12a':('Vos',61.06),'p12b':('même',63.94)}
for k,(w,t) in spec.items(): C[k]=round(wt(w,t),2)
for l in L: C[f"s{l['i']}"]=onset(l['start']+0.05)
C['p12b']=onset(wt('la',63.78))
json.dump(C,open(S+'/gfx/cues.json','w'),indent=0); print(C)
