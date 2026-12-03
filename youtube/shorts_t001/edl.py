"""Liste des coupes des 5 Shorts scriptés (rush 330_0420, son T001 calé : vidéo = audio + 4,375 s).
Les coupes ne s'appliquent qu'à l'intérieur des plages des Shorts (voir shorts/manifest.py)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
START, END = 0.0, 918.0
DROPS = [
    (79.40, 88.60, "non sourcé : « 60 % des entrepreneurs avec une LLC l'ignorent »"),
    (180.55, 182.80, "inexact : « et par mois » (la règle : par période de 30 jours après 90 jours)"),
    (293.95, 296.55, "« sans aucune alarme, sans qu'aucune alarme ne sonne »"),
    (319.85, 323.05, "« donc mon pays ne le saura jamais » ×2"),
    (326.50, 330.45, "non vérifiable : « votre processeur de paiement transmet vos flux »"),
    (363.85, 366.70, "« à Ogden dans l'Utah » ×2"),
    (452.95, 454.40, "« Et si, et c'est vous »"),
    (465.60, 468.75, "reprise : « L'obligation de déposer le formulaire 54… »"),
    (663.88, 667.75, "« substances essentielles incomplètes, de substantiellement incomplètes »"),
    (199.25, 200.78, "« Alors, alors »"),
    (706.85, 713.25, "« Et si je vous parie… » ×2"),
    (749.00, 754.45, "« Aux yeux de l'IRS, votre dossier n'a aucun responsable » ×2"),
    (850.80, 854.40, "reprise : « Une vérification de quelques minutes que… »"),
    (763.60, 782.15, "non sourcé : « l'IRS rejette les signatures électroniques… jamais déposé » + « Deuxième piège, l'adresse »"),
]
# V2 : on ne raccourcit que les vrais silences, et différemment selon qu'on est entre deux phrases ou au milieu
GAP_SENT, KEEP_SENT = 0.30, 0.24      # entre deux phrases : pause > 0,30 s ramenée à 0,24 s
GAP_MID, KEEP_MID = 0.24, 0.18        # au milieu d'une phrase : pause > 0,24 s ramenée à 0,18 s
MIN_SEG = 0.35                         # pas de fragment plus court que 0,35 s
def silences():
    out=[]
    for l in open(os.path.join(HERE,'silences_energy.txt')):
        a,b=map(float,l.split()); out.append((a,b))
    return out
def words():
    return json.load(open(os.path.join(HERE,'words_flat.json')))
def sentence_end_before(t, W):
    prev=[w for w in W if w['e']<=t+0.05]
    return bool(prev) and prev[-1]['w'].strip()[-1:] in '.?!'
def subtract(segs, a, b):
    n=[]
    for s,e in segs:
        if b<=s or a>=e: n.append((s,e)); continue
        if s<a: n.append((s,a))
        if b<e: n.append((b,e))
    return n
_E = None
def energy():
    """Énergie par tranches de 20 ms (voix filtrée > 90 Hz), pour caler les coupes sur les creux."""
    global _E
    if _E is None:
        import subprocess, numpy as np
        src = os.environ.get('V7_A16K', '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/proj2/s1/a16k.wav')
        a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-af', 'highpass=f=90', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
        n = len(a) // 320
        _E = 20 * np.log10(np.sqrt((a[:n * 320].reshape(n, 320) ** 2).mean(1)) + 1e-9)
    return _E
def snap(t, lo, hi):
    """Point le plus calme dans [t+lo, t+hi] (début de la tranche la plus basse)."""
    e = energy(); i0, i1 = int((t + lo) / 0.02), int((t + hi) / 0.02)
    k = min(range(i0, i1 + 1), key=lambda i: e[i]); return round(k * 0.02, 3) if e[k] < -40 else t
def drops_snapped():
    out = []
    for a, b, r in DROPS:
        a, b = snap(a, -0.15, 0.25), snap(b, -0.30, 0.06)
        # une pause collée à la coupe (à moins de 0,35 s) ne serait jamais compressée : on l'absorbe dans la coupe
        for sa, sb in silences():
            if sa < a and sb >= a - 0.35 and sb - sa > 0.2: a = min(a, sa + 0.12)
            if sb > b and sa <= b + 0.35 and sb - sa > 0.2: b = max(b, sb - 0.12)
        out.append((a, b, r))
    return out
def build():
    W=words()
    segs=[(START,END)]
    for a,b,_ in drops_snapped(): segs=subtract(segs,a,b)
    for a,b in silences():
        sent=sentence_end_before(a,W)
        gap,keep=(GAP_SENT,KEEP_SENT) if sent else (GAP_MID,KEEP_MID)
        if b-a<=gap: continue
        tail=max(0.10, keep*0.5); head=max(0.08, keep-tail)        # marge après le dernier son / avant le suivant
        ca,cb=a+tail,b-head
        if cb-ca<0.12: continue
        trial=subtract(segs,ca,cb)
        # refuser une coupe qui créerait un plan trop court
        if any(e-s<MIN_SEG for s,e in trial if not any(abs(s-x)<1e-6 and abs(e-y)<1e-6 for x,y in segs)): continue
        segs=trial
    return [(round(s,3),round(e,3)) for s,e in segs if e-s>0.25]
if __name__=='__main__':
    segs=build()
    tot=sum(e-s for s,e in segs)
    os.makedirs(os.path.join(HERE,'build'),exist_ok=True); json.dump(segs,open(os.path.join(HERE,'build','edl.json'),'w'))
    print(len(segs),'segments, durée',f"{tot//60:.0f}:{tot%60:04.1f}")
    import statistics; print('médiane seg',statistics.median(e-s for s,e in segs))
