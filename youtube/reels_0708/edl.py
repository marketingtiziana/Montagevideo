"""11 réels R1–R11 (rush 08/07, T001, de 10:00 à la fin). Temps = mezz (son 260708-T001 − 3 s ; caméras 1 et 2 calées dessus).
Coupes : numéros « Réel X » dits à l'oral (décalés), reprises, faux départs, et toute affirmation non sourcée ou inexacte
(fact-check : scratchpad/r0708b/factcheck.md)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
RANGES = [(609.0, 720.3), (721.5, 853.9), (861.2, 1053.9), (1061.7, 1196.3), (1197.6, 1328.2), (1333.4, 1475.95),
          (1493.3, 1664.3), (1707.8, 1914.9), (1920.4, 2066.4), (2078.45, 2241.9), (2248.45, 2440.75)]
START, END = RANGES[0][0], RANGES[-1][1]
DROPS = [
    (2210.70, 2212.76, "R10 faux départ « et à la seconde, il tue, »"),
    (1201.90, 1208.80, "R5 faux départ « T'as montré, t'as montré une… Oh ! »"),
    (2111.30, 2114.08, "R10 faux départ « Mais erreur, c'est là que tout se… »"),
    (2191.70, 2194.58, "R10 reprise « et c'est ça qui prend les revendeurs » ×2"),
    # R1 substance
    (623.15, 623.90, "inexact : « en 30 minutes » (immatriculation : 24 h environ)"),
    (676.45, 685.80, "blanc + bribe hors sujet"),
    (687.45, 690.30, "inexact : « comme si elle avait toujours été française » (délai de reprise : 3 à 10 ans)"),
    (704.90, 709.80, "faux départ « Nous, on… »"),
    # R2 OnlyFans
    (779.95, 787.75, "1re prise « tu peux voir disparaître quasiment la moitié de ce… »"),
    (809.30, 824.50, "2e prise « Et c'est là qu'il faut réfléchir… » + blanc"),
    (834.00, 852.26, "« voilà, voilà » hors champ + blanc + 1re prise « si tu veux savoir comment, comm… »"),
    (852.78, 853.30, "R2 « comment, comment » : on garde un « comment »"),
    # R3 poker
    (864.22, 869.55, "non sourçable : « ton adresse vaut littéralement des dizaines de milliers d'euros par an »"),
    (873.90, 879.60, "lapsus « donc c'est quasiment imposable » + blanc"),
    (880.90, 883.10, "« mais pas du tout, c'est » (inachevé)"),
    (888.90, 897.30, "faux départ « Parce qu'un amateur qui gagne de l'argent en temps… »"),
    (927.50, 943.90, "1re prise « D'autres te taxent… même… » + « Même quoi ? »"),
    (947.20, 950.30, "à nuancer : « même gain… tu gardes tout ou tu laisses la moitié »"),
    (956.50, 986.60, "1re prise « L'écart entre un pays qui te taxe… »"),
    (1022.80, 1036.40, "1re prise « Et c'est exactement ça qui se réfléchit en amont… »"),
    # R4 TVA
    (1100.30, 1102.20, "faux départ « Donc quand tu »"),
    (1118.88, 1152.78, "1re prise « …facturé la mauvaise TVA… » + blanc"),
    # R5 YouTube faceless
    (1211.90, 1213.95, "« t'écris les ou tu le fais écrire » (bafouillage)"),
    (1223.45, 1224.62, "à nuancer : « depuis l'Irlande » (on garde « du revenu étranger »)"),
    (1274.00, 1275.82, "« Où se passe vraiment ? » ×2"),
    # R6 cadeaux des marques
    (1375.20, 1377.36, "« Donc le fait, » (bafouillage)"),
    (1402.80, 1410.38, "faux départs « Et là arrive le piège… »"),
    (1436.80, 1438.65, "lapsus « Pas l'impôt sur le salaire, »"),
    (1447.40, 1460.10, "1re prise de la conclusion"),
    # R7 sugar dating
    (1501.80, 1507.10, "faux départ « Et le pire, c'est le même impôt classique. »"),
    (1569.55, 1570.10, "inexact : « jusqu'à » (taux fixe de 60 %)"),
    (1629.80, 1640.90, "FAUX : « le fisc se fiche de comment t'as gagné l'argent… combien est rentré »"),
    # R8 prop firm
    (1716.80, 1723.30, "non sourcé : « c'est là que 90 % des traders se plantent »"),
    (1738.55, 1739.30, "obsolète : « à 30 % » (PFU 31,4 % depuis 2026)"),
    (1745.00, 1747.28, "« c'est l'erreur que peut te coûter très cher » ×2"),
    (1756.20, 1757.80, "« L'argent sur ton compte, » ×2"),
    (1797.85, 1802.30, "lapsus inversé : « c'est le fruit d'un investissement »"),
    (1834.75, 1836.10, "obsolète : « T'avais prévu 30 % »"),
    (1862.60, 1870.30, "« Ça, c'est, c'est, » (bégaiement)"),
    (1901.40, 1902.10, "« faits, » (bafouillage)"),
    # R9 Fiverr / Upwork
    (1978.00, 1981.90, "inexact : « dès le premier euro, c'est une activité professionnelle »"),
    # R10 sneakers
    (2160.50, 2161.90, "trop absolu : « dès la première revente »"),
    # R11 agence pub
    (2276.90, 2279.80, "« sur ton compte, tant qu'est-ce que c'est 50 000 » (bafouillage)"),
    (2317.30, 2318.30, "à nuancer : « ta TVA explose » (vrai seulement pour des clients français ou particuliers)"),
    (2351.40, 2354.00, "inexact : « et qui doit gérer 20 TVA »"),
    (2380.00, 2384.70, "1re prise « Si c'est toi qui gère les campagnes des clients »"),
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
