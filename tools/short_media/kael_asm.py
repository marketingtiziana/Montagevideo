import subprocess,numpy as np,json,glob,sys
D=sys.argv[1];SR=48000
def rd(f):
    a=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(a,np.float32); e=np.abs(x)>10**(-45/20); i=np.nonzero(e)[0]
    return x[max(0,i[0]-480):i[-1]+2400]
P={7:0.6,8:0.5,9:0.5,12:0.55}  # pause avant la ligne (index 1-based)
out=[np.zeros(int(0.15*SR),np.float32)];t=0.15;lines=[]
for k,f in enumerate(sorted(glob.glob(D+"/s*.mp3")),1):
    if k>1:
        p=P.get(k,0.32); out.append(np.zeros(int(p*SR),np.float32)); t+=p
    x=rd(f); lines.append(dict(i=k,start=round(t,3),end=round(t+len(x)/SR,3))); out.append(x); t+=len(x)/SR
out.append(np.zeros(int(0.3*SR),np.float32))
y=np.concatenate(out)
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","pcm_s24le",D+"/../voice_kael.wav"],input=y.tobytes())
json.dump(lines,open(D+"/../voice_lines.json","w"),indent=1)
print(f"total {len(y)/SR:.2f}s"); [print(l) for l in lines]
