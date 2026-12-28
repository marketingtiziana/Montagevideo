import sys,subprocess,numpy as np,json
from faster_whisper import WhisperModel
m=WhisperModel("medium",compute_type="int8")
for d in sys.argv[1:]:
    a=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",d+"/voice_kael.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    segs,_=m.transcribe(np.frombuffer(a,np.float32),word_timestamps=True,language="fr")
    W=[dict(s=round(w.start,2),e=round(w.end,2),w=w.word.strip()) for s in segs for w in s.words]
    json.dump(W,open(d+"/voice_words.json","w"),ensure_ascii=False)
    print("==",d); print(" ".join(f"{w['w']}@{w['s']}" for w in W))
