"""L1 « Les 6 comportements des 1 % » — rush 08/07 (T001), temps = mezz (audio − 2430 s, caméras calées).
Coupes : reprises, faux départs, et toute statistique non sourcée (5 % vs 45 %, « 90 % de tes décisions », « 40 % de leur argent »)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
RANGES = [(35.7, 742.2)]
START, END = RANGES[0][0], RANGES[-1][1]
DROPS = [
    (39.60, 45.90, "non sourcé : « des clients qui payent 5 % … toi tu en payes 45 »"),
    (61.68, 81.90, "première prise « Dans cette vidéo… comportements précis »"),
    (81.75, 86.95, "reprise « Dans cette vidéo, je te donne les six que j'ai… »"),
    (451.30, 454.70, "blanc de 3,5 s après « il explose ! »"),
    (592.25, 596.02, "toux (main devant la bouche) + premier « 6. » ; on garde le second « 6. »"),
    (270.00, 280.40, "non sourcé : « 40 % de leur argent »"),
    (304.40, 308.70, "non sourcé : « 90 % de tes décisions sont des portes à double sens »"),
    (383.80, 386.66, "reprise « la version que personne ne t'enseigne »"),
    (421.70, 424.70, "faux départ « Un entrepreneur qui passe à… »"),
    (568.10, 573.85, "« Voilà le vrai prix de la gratuité » ×3"),
    (547.60, 550.40, "reprise « les 197 erreurs »"),
    (600.20, 600.98, "« 1 % » isolé"),
    (644.95, 648.45, "inexact : « ton salaire, tu ne peux rien en faire fiscalement »"),
    (723.80, 728.15, "faux départ de l'appel à l'action"),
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
        src = os.environ.get('V7_A16K', '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/proj2/t2/a16k.wav')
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

# V3 : blancs restants (souffle, bruit de bouche au-dessus du seuil de silence) : toute pause > 0,7 s entre deux mots
# est ramenée à ~0,4 s, sauf s'il y a de la parole dedans (garde-fou sur l'énergie)
WGAP, WTAIL, WHEAD, WMAXDB = 0.70, 0.24, 0.16, -30
def word_gaps(segs, W):
    E = energy()
    for i in range(1, len(W)):
        a, b = W[i - 1]['e'] + WTAIL, W[i]['s'] - WHEAD
        if W[i]['s'] - W[i - 1]['e'] <= WGAP or b - a < 0.15: continue
        if not any(s <= a and b <= e for s, e in segs):
            # la pause chevauche une coupe existante : on ne retaille que la partie gardée
            pass
        seg = E[int(a / 0.02):int(b / 0.02) + 1]
        if len(seg) and seg.max() > WMAXDB: continue
        segs = subtract(segs, a, b)
    return segs
def build():
    W=words()
    segs=[tuple(r) for r in RANGES]
    for a,b,_ in drops_snapped(): segs=subtract(segs,a,b)
    for a,b in silences():
        sent=sentence_end_before(a,W)
        gap,keep=(GAP_SENT,KEEP_SENT) if sent else (GAP_MID,KEEP_MID)
        if b-a<=gap: continue
        tail=max(0.20, keep*0.8); head=max(0.08, keep-tail)        # marge après le dernier son / avant le suivant
        ca,cb=a+tail,b-head
        if cb-ca<0.12: continue
        trial=subtract(segs,ca,cb)
        # plan trop court créé par la coupe : on l'absorbe s'il est muet, sinon on refuse la coupe
        new=[(s,e) for s,e in trial if e-s<MIN_SEG and not any(abs(s-x)<1e-6 and abs(e-y)<1e-6 for x,y in segs)]
        if new:
            E=energy()
            if any(E[int(s/0.02):max(int(s/0.02)+1,int(e/0.02))].max()>-38 for s,e in new): continue
            for s,e in new: trial=subtract(trial,s-1e-4,e+1e-4)
        segs=trial
    segs=word_gaps(segs,W)
    return [(round(s,3),round(e,3)) for s,e in segs if e-s>0.25]
if __name__=='__main__':
    segs=build()
    tot=sum(e-s for s,e in segs)
    os.makedirs(os.path.join(HERE,'build'),exist_ok=True); json.dump(segs,open(os.path.join(HERE,'build','edl.json'),'w'))
    print(len(segs),'segments, durée',f"{tot//60:.0f}:{tot%60:04.1f}")
    import statistics; print('médiane seg',statistics.median(e-s for s,e in segs))
