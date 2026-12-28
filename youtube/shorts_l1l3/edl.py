"""Shorts tirés des vidéos longues du rush 08/07 (mêmes coupes que les montages longs, réglage V5)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
RANGES = [(35.7, 742.2), (835.4, 1613.6), (1619.1, 2386.6)]
START, END = RANGES[0][0], RANGES[-1][1]
DROPS = [
    (1159.50, 1160.12, "reprise « Sauf que, sauf que » : on garde la 2e"),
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
    (1390.36, 1396.78, "reprise « présente-nous… »"),
    (1430.20, 1432.90, "reprise « est-ce que tu connais, là »"),
    (1483.15, 1486.90, "faux départ « Et le deuxième étape »"),
    (1544.30, 1556.45, "« C'est ennuyeux… » + première prise « voici ton plan d'action pour les 90 »"),

    (1731.45, 1733.36, "toux (main devant la bouche) après « Porte à sens unique. »"),
    (1760.40, 1775.00, "première prise de « La règle : décision réversible, 24 heures »"),
    (1792.45, 1803.20, "non sourcé : « ces outils éliminent 80 % de tes hésitations »"),
    (1857.30, 1863.60, "lapsus « d'impôts inévitables » (reprise juste après)"),
    (1898.70, 1903.35, "faux départ « pour toute décision que tu repousses de plus »"),
    (1940.60, 1946.90, "non sourcé : « sous stress, 95 % du poids aux conséquences immédiates »"),
    (2042.90, 2051.20, "première prise de l'appel à l'abonnement"),
    (2093.65, 2096.60, "« Chaque décision rouvre le débat en entier » ×2"),
    (2109.90, 2111.40, "« C'est épuisant » ×2"),
    (2113.55, 2115.60, "faux départ « La solution… »"),
    (2233.95, 2235.25, "« C'est troublant d'efficacité » ×2"),
    (2266.05, 2271.45, "généralisation : « les études… disent toutes la même chose » (source nuancée à l'écran)"),
]
# mots prononcés très bas (sous le seuil de silence) : plages toujours gardées
KEEPS = []
# V2 : on ne raccourcit que les vrais silences, et différemment selon qu'on est entre deux phrases ou au milieu
GAP_SENT, KEEP_SENT = 0.50, 0.38   # V5 : rythme naturel      # entre deux phrases : pause > 0,30 s ramenée à 0,24 s
GAP_MID, KEEP_MID = 0.38, 0.26        # au milieu d'une phrase : pause > 0,24 s ramenée à 0,18 s
MIN_SEG = 0.35                         # pas de fragment plus court que 0,35 s
def _gapmax(a,b):
    E=energy(); return E[int(a/0.02):max(int(a/0.02)+1,int(b/0.02))].max()
def silences():
    out=[]
    for l in open(os.path.join(HERE,'silences_energy.txt')):
        a,b=map(float,l.split())
        # deux silences séparés par un souffle de moins de 0,2 s = un seul blanc
        if out and a-out[-1][1]<0.2 and _gapmax(out[-1][1],a)<-32: out[-1]=(out[-1][0],b)   # V4 : pas si l'écart contient un mot bas
        else: out.append((a,b))
    # V5 : on ne garde du blanc que son cœur vraiment muet (< -48 dB) : les fins de mots basses (s, e muet, souffle de fin) restent
    E=energy(); ref=[]
    for a,b in out:
        i,j=int(a/0.02),int(b/0.02)
        while i<j and E[i]>-48: i+=1
        while j>i and E[j-1]>-48: j-=1
        if (j-i)*0.02>=0.15: ref.append((i*0.02,j*0.02))
    return ref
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
        src = os.environ.get('V7_A16K', '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/r0708/a16k.wav')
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
def word_cores(W):
    """Partie « sonore » de chaque mot transcrit (début du mot + durée plausible, plafonnée : un mot « étiré » sur un blanc ne compte pas)."""
    out=[]
    for w in W:
        n=len(re.sub(r"[^\w]","",w['w']))
        if n==0: continue
        a,b=w['s']-0.02, min(w['e'], w['s']+max(0.22, 0.075*n))+0.03
        if _gapmax(a,b)>-34: out.append((a,b))       # seulement si un son de voix est vraiment là
    return out
def split_by_cores(a,b,C):
    parts=[(a,b)]
    for cs,ce in C:
        if ce<=a or cs>=b: continue
        nxt=[]
        for x,y in parts:
            if ce<=x or cs>=y: nxt.append((x,y)); continue
            if x<cs: nxt.append((x,cs))
            if ce<y: nxt.append((ce,y))
        parts=nxt
    return parts
def build():
    W=words()
    segs=[tuple(r) for r in RANGES]
    for a,b,_ in drops_snapped(): segs=subtract(segs,a,b)
    CORES=[]   # V4 : la fusion corrigée des silences suffit (word_cores gardé pour diagnostic)
    for a0,b0 in silences():
      for a,b in split_by_cores(a0,b0,CORES):      # V4 : jamais de coupe dans un mot transcrit (mots prononcés bas)
        sent=sentence_end_before(a,W)
        gap,keep=(GAP_SENT,KEEP_SENT) if sent else (GAP_MID,KEEP_MID)
        if b-a<=gap: continue
        tail=max(0.14, keep*0.55); head=max(0.10, keep-tail)        # marge après le dernier son / avant le suivant
        ca,cb=a+tail,b-head
        if cb-ca<0.12: continue
        trial=subtract(segs,ca,cb)
        # plan trop court créé par la coupe : on l'absorbe s'il est muet, sinon on refuse la coupe
        new=[(s,e) for s,e in trial if e-s<MIN_SEG and not any(abs(s-x)<1e-6 and abs(e-y)<1e-6 for x,y in segs)]
        if new:
            E=energy()
            if any(E[int(s/0.02):max(int(s/0.02)+1,int(e/0.02))].max()>-38 for s,e in new):
                # V4 : au lieu de renoncer (blanc entier gardé), on décale la coupe pour laisser au fragment sonore sa durée minimale
                for s,e in new:
                    if abs(e-ca)<1e-3: ca=s+MIN_SEG+0.01
                    if abs(s-cb)<1e-3: cb=e-MIN_SEG-0.01
                if cb-ca<0.12: continue
                trial=subtract(segs,ca,cb)
                new=[(s,e) for s,e in trial if e-s<MIN_SEG and not any(abs(s-x)<1e-6 and abs(e-y)<1e-6 for x,y in segs)]
                if any(E[int(s/0.02):max(int(s/0.02)+1,int(e/0.02))].max()>-38 for s,e in new): continue
            for s,e in new: trial=subtract(trial,s-1e-4,e+1e-4)
        segs=trial
    segs=[(s,e) for s,e in segs if e-s>0.25]
    segs=trim_joins(segs,W,CORES)
    for a,b in KEEPS:
        segs=sorted(segs+[(a,b)]); m=[]
        for s,e in segs:
            if m and s<=m[-1][1]+0.04: m[-1]=(m[-1][0],max(m[-1][1],e))
            else: m.append((s,e))
        segs=m
    return [(round(s,3),round(e,3)) for s,e in segs if e-s>0.25]
def _quiet(i):
    E=energy(); return E[max(0,min(len(E)-1,i))] < -48
def trim_joins(segs,W,CORES=()):
    """V3 : aux raccords, la fin muette du plan A + le début muet du plan B s'additionnent : on plafonne le total."""
    out=[list(x) for x in segs]
    for k in range(len(out)-1):
        a,b=out[k],out[k+1]
        if b[0]-a[1]<0.02: continue
        sent=sentence_end_before(a[1],W)
        keep=KEEP_SENT if sent else KEEP_MID
        i=int(a[1]/0.02)-1; t=0
        while t<40 and _quiet(i-t): t+=1
        j=int(b[0]/0.02); h=0
        while h<40 and _quiet(j+h): h+=1
        tail,head=t*0.02,h*0.02
        if tail+head<=keep+0.04: continue
        kt=min(tail,max(0.14,keep*0.55)); kh=min(head,max(0.10,keep-kt))
        na=a[1]-(tail-kt); nb=b[0]+(head-kh)
        for cs,ce in CORES:                          # V4 : on ne rogne pas un mot prononcé bas
            if cs<a[1] and ce>na: na=max(na,min(ce,a[1]))
            if ce>b[0] and cs<nb: nb=min(nb,max(cs,b[0]))
        if na-a[0]>=MIN_SEG: a[1]=round(na,3)
        if b[1]-nb>=MIN_SEG: b[0]=round(nb,3)
    return [tuple(x) for x in out]
if __name__=='__main__':
    segs=build()
    tot=sum(e-s for s,e in segs)
    os.makedirs(os.path.join(HERE,'build'),exist_ok=True); json.dump(segs,open(os.path.join(HERE,'build','edl.json'),'w'))
    print(len(segs),'segments, durée',f"{tot//60:.0f}:{tot%60:04.1f}")
    import statistics; print('médiane seg',statistics.median(e-s for s,e in segs))
