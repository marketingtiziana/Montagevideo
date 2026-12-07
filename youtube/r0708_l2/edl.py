"""L2 « 5 choses pour développer n'importe quelle entreprise en 90 jours » — rush 08/07 (T001), temps = mezz.
Coupes : reprises, phrases tronquées, et statistiques non sourcées (30 à 100 %, 5 à 7 fois, 10 à 20 %, 60-70 % / 1-3 %, 90 %)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
RANGES = [(835.4, 1613.6)]
START, END = RANGES[0][0], RANGES[-1][1]
DROPS = [
    (1159.50, 1160.12, "reprise « Sauf que, sauf que » : on garde la 2e"),
    (1524.90, 1525.70, "raclement de gorge (bouche fermée) avant « La croissance sans structure »"),
    (1220.86, 1222.56, "reprise « 50 messages » ×2"),
    (1288.32, 1290.86, "reprise « jour 45 à 60 » ×2 (+ faux départ « jour de »)"),
    (1410.50, 1411.74, "reprise « cycle de » ×2"),
    (1226.30, 1227.22, "blanc après « un contenu par jour »"),
    (851.80, 863.35, "première prise « pas cinq ans, pas un jour… le travail avec des »"),
    (840.90, 846.84, "« durée » (lecture du script) + « 90 jours » redit juste après « en 90 jours »"),
    (889.20, 892.65, "lapsus « ton plan des 80 prochains »"),
    (1041.65, 1044.80, "non sourcé : « pas de 10 %, de 30 % à 100 % »"),
    (1079.55, 1082.78, "non sourcé : « en pratique tu en perds beaucoup moins »"),
    (1123.60, 1132.20, "promesse non vérifiable « le marché ne bronche pas » + fin de phrase inaudible"),
    (1202.36, 1204.90, "reprise « format comme une vidéo »"),
    (1233.25, 1266.90, "métaphore du puits inaudible + non sourcé « devant 90 % des entrepreneurs »"),
    (1275.80, 1282.90, "« La suite est la plus rentable » ×3"),
    (1296.60, 1303.10, "non sourcé : « acquérir un client coûte 5 à 7 fois plus cher » + « Et pourtant »"),
    (1338.60, 1342.20, "reprise « où ils en sont, ce qui a changé pour eux »"),
    (1344.40, 1351.70, "non sourcé : « Statistiquement, 10 à 20 % »"),
    (1354.20, 1358.15, "reprise « Ton client a acheté ton offre principale »"),
    (1363.30, 1374.90, "non sourcé : « probabilité d'achat de 60 à 70 %, prospect froid 1 à 3 % »"),
    (1380.60, 1381.40, "« mou »"),
    (1382.70, 1384.72, "reprise « tu connais une personne qui a exactement » : on garde la 2e"),
    (1390.36, 1396.78, "reprise « présente-nous… »"),
    (1430.20, 1432.90, "reprise « est-ce que tu connais, là »"),
    (1483.15, 1486.90, "faux départ « Et le deuxième étape »"),
    (1544.30, 1556.45, "« C'est ennuyeux… » + première prise « voici ton plan d'action pour les 90 »"),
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
