"""Horodatage mot à mot de la voix off (faster-whisper) puis alignement sur le texte exact du script."""
import json, os, sys, wave, difflib, re, numpy as np
from faster_whisper import WhisperModel
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, 'build', 'lines.json')))
wf = wave.open(os.path.join(HERE, 'build', 'voice16k.wav')); a = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel(sys.argv[1] if len(sys.argv) > 1 else 'small', device='cpu', compute_type='int8', cpu_threads=3)
norm = lambda t: re.sub(r"[^a-z0-9àâäçéèêëîïôöùûüœ]", "", t.lower())
out = []
for ln in L['lines']:
    s, e = ln['s'], ln['e']
    seg = a[int(max(0, s - 0.1) * 16000):int((e + 0.15) * 16000)]
    hyp = [(w.word.strip(), s - 0.1 + w.start, s - 0.1 + w.end) for sg in m.transcribe(seg, language='fr', word_timestamps=True, beam_size=3, condition_on_previous_text=False)[0] for w in sg.words]
    ref = ln['text'].replace('« ', '').replace(' »', '').split()
    A = [norm(x) for x in ref]; B = [norm(x[0]) for x in hyp]
    times = [None] * len(ref)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): times[i1 + k] = (hyp[j1 + k][1], hyp[j1 + k][2])
        elif j2 > j1:   # remplacement : répartir la fenêtre des mots reconnus
            t0, t1 = hyp[j1][1], hyp[j2 - 1][2]
            for k in range(i2 - i1): times[i1 + k] = (t0 + (t1 - t0) * k / (i2 - i1), t0 + (t1 - t0) * (k + 1) / (i2 - i1))
    # trous : interpolation entre voisins (ou bornes de la réplique)
    for k in range(len(ref)):
        if times[k] is None:
            p = next((times[j][1] for j in range(k - 1, -1, -1) if times[j]), s); n = next((times[j][0] for j in range(k + 1, len(ref)) if times[j]), e)
            times[k] = (p, max(p + .05, n))
    for w, (t0, t1) in zip(ln['text'].split(), times):
        out.append(dict(w=' ' + w, s=round(t0, 3), e=round(t1, 3), p=1.0, line=ln['id']))
    print(ln['id'], len(ref), sum(1 for x in A if x in B), flush=True)
json.dump(out, open(os.path.join(HERE, 'words_flat.json'), 'w'), ensure_ascii=False)
