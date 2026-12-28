# Mix du short « Créer avant de partir » : voix + SFX (12 dB sous la voix) + musique (18 dB sous, ducking).
import json,subprocess,numpy as np,sys
D,PL,T,END=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
SX=sys.argv[5]
SR=48000; N=int(T*SR)
def rd(f,ss=0,t=None):
    cmd=['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-i',f]+(['-t',str(t)] if t else [])+['-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).copy()
v=rd(D+'/voice_kael.wav'); voice=np.zeros(N,np.float32); voice[:min(len(v),N)]=v[:N]
rms=lambda x: np.sqrt(np.mean(x**2)+1e-12)
act=np.abs(voice)>0.01; vdb=20*np.log10(rms(voice[act]))
def clip(name,dur,fade=0.03):
    x=rd(SX+f'/{name}.mp3',0,dur); i=np.argmax(np.abs(x)>0.02); x=x[max(0,i-48):][:int(dur*SR)]
    f=int(fade*SR); x[-f:]*=np.linspace(1,0,f); return x
SFX={'pop':clip('pop',0.55,0.25),'stamp':clip('stamp',0.24),'whoosh':clip('whoosh',0.9,0.2),'tick':clip('tick',0.12)}
LV={'pop':-12,'stamp':-10,'whoosh':-13,'tick':-14}
for k,x in SFX.items():
    a=np.abs(x)>0.05*np.abs(x).max(); SFX[k]=x*(10**((vdb+LV[k]-20*np.log10(rms(x[a])))/20))
plans=[p for p in json.load(open(PL)) if p['kind']!='cap']
EV=[('stamp',0.0),('stamp',5.62),('pop',7.82),('pop',8.58),('pop',9.46),('stamp',18.1),('stamp',25.9),
    ('tick',26.4),('tick',26.46),('tick',26.52),('tick',26.58),('tick',26.64),('stamp',26.7),('pop',27.06),
    ('pop',28.4),('pop',30.46),('pop',30.92),('pop',31.42)]
ev=sorted([('whoosh',max(0,p['t0']-0.3)) for p in plans[1:]]+EV,key=lambda e:e[1])
sfx=np.zeros(N,np.float32)
for k,t in ev:
    x=SFX[k]; a=int(t*SR); sfx[a:a+len(x)]+=x[:N-a]
m=rd(SX+'/music.mp3',0,T+1)[:N]; m=np.pad(m,(0,N-len(m)))
m*=10**((vdb-18-20*np.log10(rms(m[:int(40*SR)])))/20)
env=np.convolve(act.astype(np.float32),np.ones(int(0.25*SR))/(0.25*SR),'same')
g=np.where(env>0.02,1.0,10**(5/20)).astype(np.float32)
g=np.convolve(g,np.ones(int(0.3*SR))/(0.3*SR),'same').astype(np.float32)
e=int(END*SR); g[e:]=np.linspace(g[e],10**(8/20),N-e)
fo=int(1.2*SR); g[-fo:]*=np.linspace(1,0,fo)
mix=voice+sfx+m*g
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2','-c:a','pcm_s24le',D+'/mix_raw.wav'],input=mix.astype(np.float32).tobytes())
print('events',len(ev),'voice dB',round(vdb,1))
