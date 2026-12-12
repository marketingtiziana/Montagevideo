"""Transcription mot à mot (faster-whisper medium) de la voix traitée, vidéo A (temps locaux mezz)."""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
S='/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/s0806'
a, b, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',S+'/voice_proc.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m = WhisperModel('medium', compute_type='int8', cpu_threads=8)
P = "Les 10 meilleurs pays pour s'expatrier. Monténégro, Panama, Île Maurice, Géorgie, Bulgarie, Andorre, Malte, Thaïlande, Dubaï, Chypre. Fiscalité territoriale, flat tax, non-dom, exit tax, substance."
seg, _ = m.transcribe(x, language='fr', initial_prompt=P, word_timestamps=True, condition_on_previous_text=False, vad_filter=False)
W = []
for s in seg:
    for w in s.words: W.append(dict(w=w.word, s=round(w.start + a, 2), e=round(w.end + a, 2), p=round(w.probability, 3)))
    print(round(s.start + a, 1), s.text, flush=True)
json.dump(W, open(out, 'w'), ensure_ascii=False)
