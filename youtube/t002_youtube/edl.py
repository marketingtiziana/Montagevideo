"""Version YouTube éducative du rush T002 (330_0421, son 260612-T002 calé : vidéo = audio - 3,396 s).
Mêmes coupes que la liste maîtresse (../shorts_t002/edl.py) ; on ne garde que les plages éducatives :
pas de section commerciale (offre, session stratégique, calendrier). Appel à l'action : « Commentez DIAGNOSTIC »."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
RANGES = [(44.80, 1569.45), (2158.50, 2353.90), (2354.25, 2370.70), (2392.85, 2401.00)]
START, END = RANGES[0][0], RANGES[-1][1]
DROPS = [
    (224.28, 226.60, "reprise « À la fin, je vais vous… » (on garde « à la fin, je vous indiquerai »)"),
    (1321.42, 1321.80, "« eh ben, en fait, » (tic de langage)"),
    (1337.70, 1338.06, "« ben, » (tic de langage)"),
    (1066.40, 1067.94, "faux départ « Vous, vous voyez, »"),
    (1322.56, 1324.70, "« Troisièmement » (la numérotation n'a plus lieu d'être, la signature étant coupée)"),
    (1508.14, 1508.62, "« peut » en double"),
    (1499.16, 1501.44, "« admet qu’un contribuable » ×2 : on garde la seconde prise"),
    (1556.80, 1558.15, "« la signature, » (point coupé car non sourcé)"),
    (669.36, 672.60, "reprise « le volet administratif »"),
    (785.05, 790.40, "reprise « Parce qu'en quelques minutes, Marc a compris trois choses »"),
    (357.55, 361.30, "reprise « Si le manquement persiste après l'annification »"),
    (1634.50, 1637.42, "faux départ « où est-il dans une la… » : on garde « Où est-il dans l'association… »"),
    (854.25, 855.94, "reprise « décompr… le mot, » : on garde « … le mot IRS »"),
    (1662.50, 1665.68, "« pas une estimation, » ×2 : on garde « pas une estimation à la louche »"),
    (1680.15, 1681.80, "faux départ « Voici ce que… »"),
    (1810.15, 1813.90, "1re prise « nous vous donnons aussi la marche à suivre côté, »"),
    (1829.70, 1831.04, "« la façon, » avant « deux façons »"),
    (2130.95, 2135.92, "faux départs « construit déjà une partie de ce que… de ce qui… enclenche des… » : on garde la dernière prise"),
    (975.92, 976.30, "« ben, » (tic de langage)"),
    # --- propres à la VSL (partie commerciale) ---
    (1739.75, 1741.00, "inexact : « agréé par l'IRS » (un CPA est agréé par un État ; l'IRS délivre le PTIN)"),
    (1785.30, 1792.30, "reprise « et une signature derrière, lui » (on garde la 2e prise)"),
    (1849.90, 1851.35, "« celui qui ne, »"),
    (1889.20, 1903.15, "reprise « Alors laissez-moi vous… ce que je vous propose »"),
    (2054.70, 2058.60, "« ce n'est pas c'est de ne pas le prendre » ×2"),
    (2109.90, 2112.00, "« Ce que je veux dire, »"),
    (107.25, 108.45, "« vous perdriez, »"),
    (1194.00, 1204.85, "généralisation non nuancée : « toutes les LLC… réalisent une transaction déclarable »"),
    (29.00, 44.70, "première prise de l'accroche"),
    (191.40, 199.95, "reprise « Et je peux déjà vous dire direct… »"),
    (213.20, 216.00, "faux départ « Et enfin, ce qui… »"),
    (289.62, 291.30, "« appelle une non ? »"),
    (367.50, 368.42, "inexact : « par mois » (règle : par période de 30 jours, après 90 jours suivant la notification)"),
    (374.00, 390.70, "calcul non vérifiable « peut tripler par trimestre » + reprise"),
    (413.60, 423.80, "invérifiable : « vos processeurs de paiement transmettent vos flux financiers »"),
    (482.00, 483.90, "« avec une majoritie »"),
    (487.80, 491.75, "répétition « qui peut atteindre 80 % »"),
    (500.70, 505.85, "reprise « En réalité, ils sont exposés à deux côtés »"),
    (520.20, 522.30, "reprise « Maintenant, je vous dis pas ça… »"),
    (694.30, 701.30, "non sourcé : « une démarche que 9 entrepreneurs sur 10 prennent pour un gage de conformité »"),
    (841.80, 843.75, "lapsus : « un formulaire 2047 »"),
    (861.00, 866.30, "reprise « et dans ce fossé, des milliers de marques »"),
    (945.30, 947.10, "« et c'est exactement » ×2"),
    (955.40, 959.05, "reprise « Parce qu'en fait l'IRS, lui, ne mesure pas »"),
    (928.74, 929.92, "bégaiement « Vous, vous, vous mesurez » : on garde un « vous »"),
    (1130.40, 1133.70, "bégaiement « le registre d'agent, donc le le le le registre d'agent » : on garde le 2e"),
    (1289.90, 1307.70, "non sourcé : « signature électronique standard rejetée… traité comme non déposé » + « Deuxièmement »"),
    (1323.70, 1324.90, "« Troisièmement » (la liste passe à deux points)"),
    (1412.20, 1414.10, "non sourcé : « il avait signé électroniquement »"),
    (1425.90, 1431.40, "non sourcé : « Sauf que sa signature n'était pas valable pour ce type d'entité et »"),
    (1510.10, 1513.80, "reprise « demander les pénalités de retard »"),
    (1577.20, 1579.25, "« et comment on assure »"),
    (2019.90, 2020.75, "inexact : « chaque mois »"),
    (2265.80, 2269.40, "invérifiable : « Stripe et PayPal transmettent vos flux »"),
    (2314.10, 2316.30, "« Et la dernière ? » ×2"),
    (2359.30, 2360.75, "« si vous êtes reconnus » ×2"),
    (836.92, 840.00, "« et qui n'ont aucune idée » ×2"),
    (852.05, 854.45, "« mais qui haussent les épaules » ×2"),
    (2103.10, 2104.65, "lapsus « elle ne nous enverrait pas »"),
    (731.45, 737.80, "toux (main devant la bouche) après « Le silence parfait. »"),
    (898.00, 899.55, "bruit de bouche après « maintenant. » (blanc de 2 s)"),
    (2379.20, 2380.85, "faux départ « Réservez… »"),
]
# mots prononcés très bas (sous le seuil de silence) : plages toujours gardées
KEEPS = [(109.25, 109.62), (549.18, 549.50), (1321.78, 1322.45), (2400.02, 2401.00)]   # « temps », « elle se perd », « C'est ça le problème »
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
