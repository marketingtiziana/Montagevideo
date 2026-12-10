"""Contrôle : retranscrit la voix montée de chaque short (whisper) et l'affiche face au texte des sous-titres."""
import sys, os, subprocess, numpy as np, re
from faster_whisper import WhisperModel
m = WhisperModel('medium', compute_type='int8', cpu_threads=4)
P = "Fiscalité, expatriation, Malaisie, Thaïlande, Dubaï, Kuala Lumpur, flat tax, contrôle des capitaux, résidence fiscale, Costa Rica."
for sid in sys.argv[1:]:
    w = f'build/{sid}/voice.wav'
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', w, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    seg, _ = m.transcribe(x, language='fr', initial_prompt=P, condition_on_previous_text=False)
    wh = ' '.join(s.text.strip() for s in seg)
    srt = open(f'output/subtitles/{sid}.srt').read()
    sub = ' '.join(l for l in srt.splitlines() if l and '-->' not in l and not l.strip().isdigit())
    print(f'### {sid}\nWHISPER: {wh}\nSUBS   : {sub}\n', flush=True)
