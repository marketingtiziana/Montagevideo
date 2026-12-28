# Assemble les lignes de voix (silences resserrés à 0,15 s) et écrit les temps de chaque ligne. Usage : python3 asm10.py <dossier> <clé ...>
import subprocess,numpy as np,json,glob,sys
D=sys.argv[1];SR=48000
def rd(f):
    x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
    i=np.nonzero(np.abs(x)>10**(-42/20))[0]; return x[max(0,i[0]-240):i[-1]+1440]
for k in sys.argv[2:]:
    out=[np.zeros(int(0.1*SR),np.float32)];t=0.1;L=[]
    for n,f in enumerate(sorted(glob.glob(f"{D}/{k}/s*.mp3"))):
        if n: out.append(np.zeros(int(0.15*SR),np.float32)); t+=0.15
        x=rd(f); L.append([round(t,3),round(t+len(x)/SR,3)]); out.append(x); t+=len(x)/SR
    y=np.concatenate(out)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","pcm_s24le",f"{D}/voix_{k}.wav"],input=y.tobytes())
    json.dump(L,open(f"{D}/lines_{k}.json","w")); print(k,round(t,2),L)
