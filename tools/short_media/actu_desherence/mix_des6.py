# Mix du short actu déshérence : voix + SFX + musique (ducking), d'après mix_ca.py
import json,subprocess,numpy as np
D='/home/user/des'; SX=D+'/sfx'; T=36.4; END=33.2; SR=48000; N=int(T*SR)
def rd(f,ss=0,t=None):
    cmd=['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-i',f]+(['-t',str(t)] if t else [])+['-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).copy()
v=rd(D+'/media/voix_tight.wav'); voice=np.zeros(N,np.float32); voice[:min(len(v),N)]=v[:N]
# on retire le mot « Expat » de la conclusion (30,42 à 30,86 s) ; celui du début est coupé au montage final (-0,6 s)
a,b=int(30.42*SR),int(30.86*SR); f=int(0.02*SR)
voice[a-f:a]*=np.linspace(1,0,f); voice[a:b]=0; voice[b:b+f]*=np.linspace(0,1,f)
rms=lambda x: np.sqrt(np.mean(x**2)+1e-12)
act=np.abs(voice)>0.01; vdb=20*np.log10(rms(voice[act]))
def clip(name,dur,fade=0.03):
    x=rd(SX+f'/{name}.mp3',0,dur); i=np.argmax(np.abs(x)>0.02); x=x[max(0,i-48):][:int(dur*SR)]
    f=int(fade*SR); x[-f:]*=np.linspace(1,0,f); return x
SFX={'boom':clip('boom_low',1.8,0.6),'whoosh':clip('swoosh_low',1.3,0.4)}
LV={'boom':-11,'whoosh':-21}
for k,x in SFX.items():
    a=np.abs(x)>0.05*np.abs(x).max(); SFX[k]=x*(10**((vdb+LV[k]-20*np.log10(rms(x[a])))/20))
plans=json.load(open(D+'/edit_des_plans.json'))
EV=[('boom',0.62),('boom',2.59),('boom',10.59),('boom',12.6),('boom',14.94),('boom',22.79),('boom',27.9)]
ev=sorted([('whoosh',max(0,p['t0']-0.3)) for p in plans[1:]]+EV,key=lambda e:e[1])
sfx=np.zeros(N,np.float32)
for k,t in ev:
    x=SFX[k]; a=int(t*SR); sfx[a:a+len(x)]+=x[:N-a]
# ambiance angoissante : drone sombre pulsé + pulsation cinématique en boucle (Epidemic Sound via Higgsfield)
dr=rd(SX+'/drone.mp3',0,T+1)[:N]; dr=np.pad(dr,(0,N-len(dr)))
pu=rd(SX+'/pulse.mp3'); pu=np.tile(pu,int(np.ceil(N/len(pu))))[:N]
dr*=10**((vdb-17-20*np.log10(rms(dr)))/20); pu*=10**((vdb-21-20*np.log10(rms(pu)))/20)
m=dr+pu; fi=int(0.6*SR); m[:fi]*=np.linspace(0.6,1,fi)
env=np.convolve(act.astype(np.float32),np.ones(int(0.25*SR))/(0.25*SR),'same')
g=np.where(env>0.02,1.0,10**(3/20)).astype(np.float32)
g=np.convolve(g,np.ones(int(0.3*SR))/(0.3*SR),'same').astype(np.float32)
e=int(END*SR); g[e:]=np.linspace(g[e],10**(8/20),N-e)
fo=int(1.2*SR); g[-fo:]*=np.linspace(1,0,fo)
mix=voice+sfx+m*g
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2','-c:a','pcm_s24le',D+'/mix_raw.wav'],input=mix.astype(np.float32).tobytes())
print('events',len(ev),'voice dB',round(vdb,1))
