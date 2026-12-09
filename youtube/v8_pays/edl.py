"""Liste des coupes, « Comment choisir ton pays d'expatriation en 2027 » : temps locaux (t=0 <=> 0:14:30 du rush C028L001_260806BZ)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
START, END = 957.45, 1863.6          # « Tiziana, c'est quoi le meilleur pays… » → « ciao ! »
DROPS = [
    (1002.05, 1012.80, "« en 2026 » (titre 2027) + reprise « Ton pays d'ex… euh »"),
    (1092.90, 1097.22, "« pas de passif conflictuel » (à nuancer : mer de Chine) + « un risque de disruption » ×2"),
    (1102.38, 1105.95, "« changent tous les jours ? » : on garde « tous les deux ans »"),
    (1155.10, 1162.15, "lecture du titre « Deuxième critère, la stabilité vaut plus que le taux »"),
    (1200.78, 1205.45, "« les règles se durcissent, les règles se durciront » ×3"),
    (1287.60, 1294.95, "lecture du titre « Trois, la banque et la monnaie »"),
    (1367.40, 1372.15, "« Vivre dans un pays à monnaie stable » (lapsus, reprise)"),
    (1411.45, 1413.40, "« On y reviendra, c'est… mais » ×2"),
    (1415.30, 1423.90, "lecture du titre « Critère 4, le visa… »"),
    (1441.84, 1442.12, "« bon, »"),
    (1479.05, 1480.85, "« avec de la substance » ×2"),
    (1543.60, 1560.25, "lecture du titre « Critère 5, le coût de la vie »"),
    (1722.65, 1727.10, "« Et tu remarques que le classement final dépend d'une véritable… » (reprise)"),
    (1740.98, 1741.52, "« sécurité, » Costa Rica (16,7 homicides / 100 000 hab. en 2025)"),
    (1760.55, 1764.60, "« il existe un meilleur pays pour ton activité » ×2"),
    (1267.18, 1269.30, "« dans le modèle d’éco… » reprise"),
    (1338.40, 1339.20, "« ensuite » ×2"),
    (1390.25, 1391.20, "« et la monnaie » ×2"),
    (1337.62, 1338.55, "silence après « combattant ? »"),
    (1674.85, 1683.90, "reprise « Dernier point, qu’on oublie toujours, à 30 ans… »"),
    (1061.90, 1065.40, "reprise « où est-ce qu’il est, »"),
    (1067.65, 1069.68, "reprise « Un pays proche d… »"),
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
        src = os.environ.get('V6_A16K', '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/s0806/a16k.wav')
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
