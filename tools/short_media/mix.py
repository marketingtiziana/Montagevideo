import json,subprocess,numpy as np,sys
S=sys.argv[1]; SR=48000; T=68.0; N=int(T*SR)
def rd(f,ss=0,t=None):
    cmd=['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-i',f]+(['-t',str(t)] if t else [])+['-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).copy()
v=rd(S+'/voice_kael.wav'); voice=np.zeros(N,np.float32); voice[:len(v)]=v[:N]
C=json.load(open(S+'/gfx/cues.json'))
rms=lambda x: np.sqrt(np.mean(x**2)+1e-12)
act=np.abs(voice)>0.01
vr=rms(voice[act]); vdb=20*np.log10(vr)
def clip(name,dur,fade=0.03):
    x=rd(S+f'/sfx/{name}.mp3',0,dur); i=np.argmax(np.abs(x)>0.02); x=x[max(0,i-48):][:int(dur*SR)]
    f=int(fade*SR); x[-f:]*=np.linspace(1,0,f); return x
SFX={'tick':clip('tick',0.14),'pop':clip('pop',0.55,0.25),'stamp':clip('stamp',0.24),'whoosh':clip('whoosh',0.9,0.2)}
for k,x in SFX.items():  # niveau : 12 dB sous la voix (RMS sur la partie active)
    a=np.abs(x)>0.05*np.abs(x).max(); SFX[k]=x*(10**((vdb-12-20*np.log10(rms(x[a])))/20))
ev=[('tick',C['s1']),('tick',C['p1b']),('whoosh',C['s2']-0.35),('pop',C['p2fig']),('tick',C['s3']),('tick',C['p3b']),
    ('tick',C['p4r2']),('tick',C['p4r3']),('tick',C['p5a']),('tick',C['p5b']),('tick',C['p6a']),('tick',C['p6b']),
    ('tick',C['p7a1']-0.25),('tick',C['p7a2']),('whoosh',C['s7']-0.35),('pop',C['p7fig']),('whoosh',C['p7oecd']-0.5),
    ('tick',C['s8']),('tick',C['p8b']),('tick',C['rap1']),('tick',C['rap2']),('stamp',C['p8c1']),('tick',C['p8c2']),('pop',C['p8d']),
    ('tick',C['p9a']),('tick',C['p9b']),('tick',C['p10a']),('tick',C['p10b']),('tick',C['p11a']),('stamp',C['p11s']),('pop',C['p11b']),
    ('tick',C['p12a']),('tick',C['p12b']),('whoosh',65.0-0.4)]
ev.sort(key=lambda e:e[1]); sfx=np.zeros(N,np.float32); last_end=-1; kept=[]
for k,t in ev:
    x=SFX[k]; a=int(t*SR)
    if t<last_end: print('SKIP overlap',k,t); continue
    sfx[a:a+len(x)]+=x[:N-a]; last_end=t+len(x)/SR; kept.append((k,round(t,2)))
# musique : 22 dB sous la voix pendant la parole, ducking +6 dB dans les silences, plus présente sur la carte de fin
m=rd(S+'/sfx/music.mp3',0,T+1)[:N]; m=np.pad(m,(0,N-len(m)))
mr=rms(m[:int(60*SR)]); m*=10**((vdb-22-20*np.log10(mr))/20)
env=np.convolve(act.astype(np.float32),np.ones(int(0.25*SR))/(0.25*SR),'same')
g=np.where(env>0.02,1.0,10**(6/20)).astype(np.float32)
g=np.convolve(g,np.ones(int(0.3*SR))/(0.3*SR),'same').astype(np.float32)
end=int(65.0*SR); g[end:]=np.linspace(g[end],10**(10/20),N-end)
fo=int(1.2*SR); g[-fo:]*=np.linspace(1,0,fo); g[:int(0.3*SR)]*=np.linspace(0,1,int(0.3*SR))
mus=m*g
mix=voice+sfx+mus
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2','-c:a','pcm_s24le',S+'/mix_raw.wav'],input=mix.astype(np.float32).tobytes())
json.dump(dict(sfx=kept,voice_db=float(vdb)),open(S+'/mix_info.json','w'))
print('events',len(kept),'voice rms dB',round(vdb,1))
