"""QC d'une vidéo finale : répétitions, bégaiements, blancs.
usage: python3 -I qc_final.py video.mp4 [model]
"""
import sys, subprocess, numpy as np, re
from faster_whisper import WhisperModel
V = sys.argv[1]; M = sys.argv[2] if len(sys.argv) > 2 else 'medium'
a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', V, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
m = WhisperModel(M, compute_type='int8', cpu_threads=2)
seg, _ = m.transcribe(a, language='fr', word_timestamps=True, condition_on_previous_text=False, vad_filter=False)
W = [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]
norm = lambda s: re.sub(r"[^\wà-ÿ']", '', s.lower())
ts = lambda t: f"{int(t // 60)}:{t % 60:05.2f}"
OK2 = {'nous', 'vous', 'très', 'non', 'oui', 'bien'}
print(f"== {V}\n{len(W)} mots")
print("\n-- RÉPÉTITIONS --")
n = [norm(w[2]) for w in W]
for i in range(1, len(W)):
    if n[i] and n[i] == n[i - 1] and n[i] not in OK2:
        print(f"{ts(W[i - 1][0])}  mot doublé « {W[i-1][2]} {W[i][2]} »  …{' '.join(x[2] for x in W[max(0,i-5):i+5])}…")
for k in (2, 3, 4, 5):
    for i in range(len(W) - 2 * k + 1):
        g1, g2 = n[i:i + k], n[i + k:i + 2 * k]
        if g1 == g2 and all(g1) and len(''.join(g1)) > 5:
            print(f"{ts(W[i][0])}  groupe répété ({k} mots) « {' '.join(x[2] for x in W[i:i+2*k])} »")
    # reprise proche (même groupe de k mots dans les 12 mots suivants)
for i in range(len(W) - 3):
    g = n[i:i + 3]
    if not all(g) or len(''.join(g)) < 9: continue
    for j in range(i + 3, min(len(W) - 3, i + 14)):
        if n[j:j + 3] == g:
            print(f"{ts(W[i][0])}  reprise « {' '.join(x[2] for x in W[i:j+3])} »"); break
print("\n-- BLANCS (> 0,7 s entre deux mots) --")
for i in range(1, len(W)):
    g = W[i][0] - W[i - 1][1]
    if g > 0.7: print(f"{ts(W[i-1][1])}  blanc {g:.2f} s  « …{W[i-1][2]} | {W[i][2]}… »")
print("\n-- TEXTE --")
print(' '.join(x[2] for x in W))
