"""Liste des coupes, vidéo 7 « LLC sans vente : vous devez peut-être déjà 25 000 $ » : temps du rush 330_0424 (son T005 calé à +1,723 s)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
START, END = 49.50, 571.62          # 2e prise « Si vous avez une LLC américaine… » → « … dans votre dossier. »
DROPS = [
    (63.25, 66.70, "« Aujourd'hui, pendant que vous regardez cette vidéo » ×2"),
    (129.00, 131.60, "« Je suis là pour que… je suis là pour vous montrer »"),
    (153.10, 158.40, "« en 5 minutes sans panique gratuite » ×2"),
    (192.45, 195.30, "« comme une corporation » ×2"),
    (313.50, 315.70, "« n'est juste fausse, n'est pas juste fausse »"),
    (327.30, 331.90, "« ok mais moi j'ai déjà fait remplir » ×2"),
    (382.95, 401.85, "affirmation non sourcée : « l'IRS rejette les signatures électroniques… traité comme jamais déposé » (voir VERIFICATIONS.md)"),
    (442.20, 446.85, "« ce qui, je vous le donne en mille » ×2"),
    (449.92, 454.50, "« traité comme un dépôt, comme un défaut de dépôt »"),
    (267.60, 270.40, "« dès sa première année. Dès sa première année d'existence »"),
    (488.12, 490.90, "« ce n'est pas le même, ce n'est pas la même chose »"),
    (546.95, 549.78, "« Le lien est juste en dessous » ×2"),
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
        src = os.environ.get('V7_A16K', '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/proj2/v7/a16k.wav')
        a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-af', 'highpass=f=90', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
        n = len(a) // 320
        _E = 20 * np.log10(np.sqrt((a[:n * 320].reshape(n, 320) ** 2).mean(1)) + 1e-9)
    return _E
def snap(t, lo, hi):
    """Point le plus calme dans [t+lo, t+hi] (début de la tranche la plus basse)."""
    e = energy(); i0, i1 = int((t + lo) / 0.02), int((t + hi) / 0.02)
    k = min(range(i0, i1 + 1), key=lambda i: e[i]); return round(k * 0.02, 3) if e[k] < -40 else t
def drops_snapped():
    return [(snap(a, -0.15, 0.25), snap(b, -0.30, 0.06), r) for a, b, r in DROPS]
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
