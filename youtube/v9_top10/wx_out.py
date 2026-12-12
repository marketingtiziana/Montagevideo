"""Transcription mot à mot de la voix MONTÉE (temps de sortie) pour des sous-titres exacts. usage: wx_out.py voice.wav out.json"""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m = WhisperModel('medium', compute_type='int8', cpu_threads=4)
P = ("Les 10 meilleurs pays pour s'expatrier. Monténégro, Panama, l'île Maurice, Géorgie, Bulgarie, Andorre, Malte, Thaïlande, Dubaï, Chypre. "
     "Fiscalité territoriale, flat tax, non-dom, exit tax, substance, visa DTV, statut Small Business, solopreneur.")
seg, _ = m.transcribe(x, language='fr', initial_prompt=P, word_timestamps=True, condition_on_previous_text=True, vad_filter=False, beam_size=5)
W = []
for s in seg:
    for w in s.words: W.append(dict(w=w.word, s=round(w.start, 3), e=round(w.end, 3), p=round(w.probability, 3)))
    print(round(s.start, 1), s.text, flush=True)
json.dump(W, open(sys.argv[2], 'w'), ensure_ascii=False)
