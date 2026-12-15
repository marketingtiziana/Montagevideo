import json,subprocess,numpy as np,sys
D,K,T,END=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
SX='/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/short/sfx'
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
SFX={'pop':clip('pop',0.55,0.25),'stamp':clip('stamp',0.24),'whoosh':clip('whoosh',0.9,0.2)}
for k,x in SFX.items():
    a=np.abs(x)>0.05*np.abs(x).max(); SFX[k]=x*(10**((vdb-12-20*np.log10(rms(x[a])))/20))
plans=json.load(open(D+f'/edit_{K}_plans.json'))
EV={'a':[('stamp',1.04),('pop',6.96),('stamp',29.42),('stamp',34.98),('pop',48.12)],
    'b':[('pop',5.16),('stamp',27.92),('stamp',37.7)],
    'c':[('stamp',5.36),('pop',20.42),('stamp',32.16),('pop',36.12),('pop',46.48)]}[K]
ev=[('whoosh',p['t0']-0.35) for p in plans[1:]]+EV
ev.sort(key=lambda e:e[1]); sfx=np.zeros(N,np.float32); last=-1; kept=[]
for k,t in ev:
    x=SFX[k]; a=int(t*SR)
    if t<last: continue
    sfx[a:a+len(x)]+=x[:N-a]; last=t+len(x)/SR; kept.append((k,round(t,2)))
m=rd(SX+'/music.mp3',0,T+1)[:N]; m=np.pad(m,(0,N-len(m)))
m*=10**((vdb-22-20*np.log10(rms(m[:int(50*SR)])))/20)
env=np.convolve(act.astype(np.float32),np.ones(int(0.25*SR))/(0.25*SR),'same')
g=np.where(env>0.02,1.0,10**(6/20)).astype(np.float32)
g=np.convolve(g,np.ones(int(0.3*SR))/(0.3*SR),'same').astype(np.float32)
e=int(END*SR); g[e:]=np.linspace(g[e],10**(10/20),N-e)
fo=int(1.2*SR); g[-fo:]*=np.linspace(1,0,fo); g[:int(0.3*SR)]*=np.linspace(0,1,int(0.3*SR))
mix=voice+sfx+m*g
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2','-c:a','pcm_s24le',D+'/mix_raw.wav'],input=mix.astype(np.float32).tobytes())
print(K,'events',len(kept),'voice dB',round(vdb,1))
