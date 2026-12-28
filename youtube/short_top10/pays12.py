"""Les 12 shorts « Comment choisir ton pays d'expatriation en 2027 » (shorts_pays/manifest.py) remontés au style des shorts top 10 :
caméra plein écran, accroche sobre en écran partagé, cartes plein écran, sous-titres au centre, version rapide ×1,25.
Contenu repris tel quel (cartes, nuances, mots-clés déjà vérifiés) ; seules la mise en page et l'accroche changent."""
import os, sys, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); YT = os.path.dirname(HERE)
SP, V8 = os.path.join(YT, 'shorts_pays'), os.path.join(YT, 'v8_pays')
PAYS_BROLL = os.path.join(SP, 'assets', 'broll')
WORDS_V8 = os.path.join(V8, 'words_flat.json')

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
_man = _load('sp_manifest', os.path.join(SP, 'manifest.py'))
FPS = 25

def _segments(a, b):
    edl = json.load(open(os.path.join(V8, 'build', 'edl.json')))
    return [(max(s, a), min(e, b)) for s, e in edl if min(e, b) - max(s, a) > 0.2]

def _out2src(segs, t):
    acc = 0.0
    for s, e in segs:
        if t < acc + (e - s): return s + (t - acc)
        acc += e - s
    return segs[-1][1]

Y_IDX = {'icon': (3,), 'text': (3,), 'arrow': (2, 4), 'check': (2,), 'cross': (2,), 'circle': (2,), 'underline': (3,), 'strike': (3,),
         'box': (2,), 'graph': (2,), 'num': (3,), 'count': (4,)}
def _shift(els, dy):
    out = []
    for e in els:
        e = list(e)
        for i in Y_IDX.get(e[0], ()): e[i] = int(e[i] + dy)
        if e[0] == 'text' and len(e) > 6 and isinstance(e[6], dict) and e[6].get('color', '').startswith('#'):
            e[6] = dict(e[6], color='v')
        out.append(tuple(e))
    return out

def _card(c):
    ys = [e[i] for e in c['els'] for i in Y_IDX.get(e[0], ())]
    dy = 790 - (min(ys) + max(ys)) / 2 if ys else 0          # contenu recentré dans la zone utile (sous-titres en bas, à 1500)
    d = dict(tpl='sketch', src=c['src'], els=_shift(c['els'], dy))
    if c.get('dark') or c.get('bg'): d['dark'] = True
    if c.get('note'): d['note'] = c['note']
    return d

HOOK4 = {
 's01_meilleur_pays': ("Le « meilleur pays » ?<br>C'est la *mauvaise question*", 'beach_turquoise'),
 's02_stabilite_politique': ("Choisir ton pays :<br>le critère n°1, la *stabilité*", 'airport_wait'),
 's03_stabilite_juridique': ("Avant de partir, vérifie<br>si les *lois changent* souvent", 'writing_paper'),
 's04_perennite_fiscale': ("Un impôt bas ne suffit pas :<br>il doit *durer*", 'beach_coast'),
 's05_trois_questions': ("Fiscalité à l'étranger :<br>les *3 questions* à te poser", 'cash_plan'),
 's06_prison_doree': ("Banques et capitaux :<br>le piège de la *prison dorée*", 'eu_bills'),
 's07_taxe_cachee': ("Monnaie instable :<br>la *taxe cachée*", 'cash_plan'),
 's08_statut_resident': ("Ton visa : toléré<br>ou vraiment *installé* ?", 'sign_docs'),
 's09_passeport': ("Ce pays peut-il<br>devenir *le tien* ?", 'airport_bridge'),
 's10_ratio_cout': ("Coût de la vie :<br>regarde le *ratio*, pas le prix", 'grocery_timelapse'),
 's11_techniques_terrain': ("Comparer le coût de la vie :<br>2 techniques *de terrain*", 'grocery_aisle'),
 's12_le_meilleur_pays_toi': ("Le meilleur pays<br>dépend de *toi*", 'walk_sidewalk'),
}

def _size(txt):
    n = max(len(l.replace('*', '')) for l in txt.split('<br>'))
    return 64 if n <= 24 else max(52, int(64 * 24 / n))

SRC_END = {'s01_meilleur_pays': 986.4}                              # coupe « aujourd'hui on ne va pas faire un classement… » (renvoi à la vidéo longue)
NO_USD = {'cash_count': 'cash_plan', 'cash_desk': 'eu_bills'}       # plans de billets en dollars -> billets en euros
def _txt(els): return [tuple(x.replace('le classement dépend de', 'le meilleur pays dépend de') if isinstance(x, str) else x for x in e) for e in els]
PAYS = []
for s in _man.SHORTS:
    a, b = s['src']; b = SRC_END.get(s['id'], b); segs = _segments(a, b)
    txt, clip = HOOK4[s['id']]
    br = [(round(_out2src(segs, t0), 2), round(_out2src(segs, t1), 2), name) for t0, t1, name, _mode in s.get('broll', ()) if name != clip]
    br = [(t0, min(t1, b), NO_USD.get(n, n)) for t0, t1, n in br if t0 < b - 1]   # pas deux fois le plan de l'accroche
    PAYS.append(dict(id='p' + s['id'][1:], src=(a, b), hook_dur=3.4, longwords=False, words=WORDS_V8,
                     hook4=dict(text=txt, y=960, size=_size(txt)), hook_layer=dict(clip=clip, split=960),
                     kw=s.get('kw', []), fix='v8', cards=[dict(_card(c), els=_txt(_card(c)['els'])) for c in s['cards'] if c['src'][0] < b - 1], broll=br, pops=[]))
