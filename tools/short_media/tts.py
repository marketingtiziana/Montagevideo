import json,urllib.request,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lines
L=getattr(lines,sys.argv[1]); D=sys.argv[2]
ST=dict(stability=0.55,similarity_boost=0.75,style=0.1,use_speaker_boost=True)
for i,t in enumerate(L):
    o=f"{D}/s{i+1:02d}.mp3"
    if os.path.exists(o): continue
    b=dict(text=t,model_id="eleven_multilingual_v2",voice_settings=ST,previous_text=L[i-1] if i else None,next_text=L[i+1] if i+1<len(L) else None)
    r=urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/yG4Uc56cLYQyZFnWaYv2?output_format=mp3_44100_192",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","xi-api-key":"proxy-injected"})
    open(o,"wb").write(urllib.request.urlopen(r,timeout=120).read()); print(o,flush=True)
