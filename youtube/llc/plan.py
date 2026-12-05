"""Timeline de sortie de la vidéo LLC : la narration est déjà assemblée (tts.py), donc temps source = temps de sortie.
Les clips « title » et « end » marquent le carton titre et l'écran de fin (pour les graphismes et le mix)."""
import json, os
from timeline import FPS, HERE

def fr(t): return int(round(t * FPS))

def _lines():
    return json.load(open(os.path.join(HERE, 'build', 'lines.json')))

def build_clips():
    L = _lines(); t0, t1 = L['title']; e0, e1 = L['end']
    clips = [dict(kind='src', s_f=0, e_f=fr(t0), o_f=0),
             dict(kind='title', n_f=fr(t1) - fr(t0), o_f=fr(t0)),
             dict(kind='src', s_f=fr(t1), e_f=fr(e0), o_f=fr(t1)),
             dict(kind='end', n_f=fr(e1) - fr(e0), o_f=fr(e0))]
    return clips, fr(e1)

def src2out(t, clips=None): return t
def src2out_near(t, clips=None, forward=True): return t

if __name__ == '__main__':
    c, n = build_clips(); print('durée', f"{n / FPS // 60:.0f}:{n / FPS % 60:05.2f}")
