import sys,numpy as np,wave,subprocess,json,re
from plan import *
def mk(i):
    p=plan(i);A=__import__('plan').A;N=round(p['dur']*SR);o=np.zeros((N,2),'f');F=int(.008*SR)
    for g in p['segs']:
        a=int(round(g['s']*SR));L=round((g['e']-g['s'])*SR);x=A[a:a+L].astype('f')/32768;r=np.ones(L,'f');r[:F]=np.linspace(0,1,F);r[-F:]=np.linspace(1,0,F)
        k=round(g['o']*SR);z=min(L,N-k);o[k:k+z]=(x*r[:,None])[:z]
    f=f'tmp/{i}.f32';o.tofile(f);b=['ffmpeg','-nostdin','-hide_banner','-y','-f','f32le','-ar','48000','-ac','2','-i',f]
    t=subprocess.run(b+['-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',t)[-1])
    g=-14-I
    for _ in range(2):
        subprocess.run(b+['-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000','-c:a','pcm_s16le',f'tmp/{i}.wav'],check=True,capture_output=True)
        t=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',f'tmp/{i}.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
        I2=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',t)[-1]);pk=re.findall(r'Peak:\s+(-?[\d.]+)',t)[-1]
        if abs(I2+14)<.3:break
        g+=-14-I2
    return i,p['dur'],I2,pk
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    for r in ProcessPoolExecutor(4).map(mk,sys.argv[1:] or list(EDL)): print(r)
