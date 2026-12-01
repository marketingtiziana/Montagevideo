"""Liste des coupes, vidéo 6 « Comment lire une convention fiscale ? » : temps locaux (t=0 <=> 1:21:10 du rush)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
START, END = 30.10, 909.60          # après la lecture du titre du script → « Ciao ! »
# reprises / faux départs retirés : (début, fin, raison)
DROPS = [
    (130.80, 134.22, "1re prise « notre ami Julien pourrait être imposé sur ses soins »"),
    (120.25, 122.42, "« entre deux pays, entre deux pays » ×2 (V2)"),
    (165.98, 169.72, "« catégories de revenus, catégorie de revenus » ×2"),
    (264.70, 265.74, "« tu ne peux pas, tu ne peux rien »"),
    (296.55, 299.62, "« les tie-breaker rules » ×2 (V2)"),
    (318.10, 322.50, "« On est… où est… on passe au deuxième » (reprise)"),
    (368.85, 370.18, "« Étape 1. Étape 1 réglée » ×2"),
    (381.92, 386.98, "« Étape 2. Et c'est le réflexe que je veux… » ×2"),
    (406.30, 407.32, "« lire une con… lire une convention » (V2)"),
    (615.65, 619.42, "« Étape 3, la dernière » ×2"),
    (634.60, 637.78, "1re prise « Ton état de résidence renonce à l'impôt »"),
    (733.65, 735.38, "« elle acte progr… elle acte proprement »"),
    (869.47, 875.95, "« des revenus qui trans… » : reprise de la phrase du CTA"),
    (899.25, 902.78, "1re prise « Les conventions fiscales décident de la facture »"),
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
def build():
    W=words()
    segs=[(START,END)]
    for a,b,_ in DROPS: segs=subtract(segs,a,b)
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
