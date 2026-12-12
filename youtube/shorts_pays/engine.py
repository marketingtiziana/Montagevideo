"""Shorts 9:16 (1080x1920) au montage du short de référence :
- intervenante plein cadre, recadrages A / B / C alternés à chaque coupe (punch-in), coupes toutes les 1,2–3 s, poussée lente ;
- B-roll plein écran (cartes papier : téléphone, bloc-notes, contraste, mot fort, VS, frise) avec incrustation caméra arrondie en haut à droite ;
- sous-titres 1 à 3 mots : serif italique (Fraunces Italic) + mots-clés en CAPITALES grasses (Inter ExtraBold) avec pop ;
- son : voix traitée de la vidéo longue (mêmes coupes), musique lo-fi très basse, whoosh sur les coupes, pops, frappe clavier ;
- carton final : la vidéo complète sur la chaîne.
usage : python3 engine.py s01_meilleur_pays [--stage cam,cards,audio,subs,compose] [--preview]
"""
import json, os, re, sys, subprocess, wave, numpy as np, cv2, copy
HERE = os.path.dirname(os.path.abspath(__file__)); V8 = os.path.join(os.path.dirname(HERE), 'v8_pays')
sys.path.insert(0, V8); sys.path.insert(0, HERE)
from manifest import SHORTS, TITLE
import cards as CD
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/s0806'
MEZZ, VOICE = os.environ.get('SP_MEZZ', S + '/mezz.mp4'), os.environ.get('SP_VOICE', S + '/voice_proc.wav')
RENDER = os.path.join(V8, 'assets', 'render.js')
BUILD, OUT = os.path.join(HERE, 'build'), os.path.join(HERE, 'output')
FPS, W, Hh, SR = 25, 1080, 1920, 48000
CTA_DUR = 0.0          # la référence se termine sur la caméra (pas de carton final)
GRADE = ("curves=master='0/0.015 0.2/0.19 0.5/0.505 0.8/0.81 0.93/0.905 1/0.94',"
         "colorbalance=rs=-0.01:bs=0.01:rh=-0.012:bh=0.008,eq=saturation=1.03:contrast=1.02")
# recadrages verticaux dans l'image 1920x1080 (visage x≈960) : (largeur, x, y), hauteur = largeur·16/9
FRAMES = {'A': (606, 657, 0), 'B': (520, 700, 0), 'C': (450, 735, 14)}
ORDER = ['A', 'C', 'B', 'A', 'B', 'C']
PIP = (788, 58, 238, 317)          # x, y, l, h : ≈ 22 % de la largeur, 3 % du haut, 5 % du bord droit (référence)          # x, y, l, h de l'incrustation caméra pendant les cartes
SUB_Y_CAM, SUB_Y_CARD = 1330, 470      # caméra : poitrine (hors visage, hors zone d'interface) ; cartes : sous l'incrustation
import hook as HK

# ------------------------------------------------------------------ découpage
def segments(a, b, skip=()):
    edl = json.load(open(os.path.join(V8, 'build', 'edl.json')))
    out = []
    for s, e in edl:
        parts = [(max(s, a), min(e, b))]
        for x, y in skip:
            nxt = []
            for p, q in parts:
                if y <= p or x >= q: nxt.append((p, q)); continue
                if p < x: nxt.append((p, x))
                if y < q: nxt.append((y, q))
            parts = nxt
        for s2, e2 in parts:
            if e2 - s2 > 0.2: out.append((round(s2 * FPS), round(e2 * FPS)))
    return out

def mapper(segs):
    starts, acc = [], 0
    for s, e in segs: starts.append(acc); acc += e - s
    def o(t):
        f = t * FPS
        for (s, e), st in zip(segs, starts):
            if f < s: return st / FPS
            if f < e: return (st + f - s) / FPS
        return acc / FPS
    def kept(t):
        f = t * FPS
        for (s, e), st in zip(segs, starts):
            if s <= f < e: return (st + f - s) / FPS
        return None
    return o, kept, acc

def load_words():
    return json.load(open(os.path.join(V8, 'words_flat.json')))

def picture_segments(segs, max_len=3.0, min_len=1.2):
    """Chaque plan de l'EDL est un plan image ; les plans > 3 s sont recoupés entre deux mots (de préférence après une ponctuation)."""
    W_ = load_words(); gaps = []
    for w in W_:
        g = round((w['e'] + 0.04) * FPS); p = w['w'].strip()[-1:] in ',.?!:;'
        gaps.append((g, p))
    out = []
    for s, e in segs:
        a = s
        while (e - a) > max_len * FPS:
            cand = [(g, p) for g, p in gaps if a + min_len * FPS <= g <= e - min_len * FPS and g - a <= max_len * FPS]
            if not cand: break
            target = a + 2.2 * FPS
            g = min(cand, key=lambda x: abs(x[0] - target) - (0.6 * FPS if x[1] else 0))[0]
            out.append((a, g)); a = g
        out.append((a, e))
    return out

# ------------------------------------------------------------------ cartes
def card_spans(sh, o):
    sp = []
    for c in sh['cards']:
        a, b = round(o(c['src'][0]) * FPS), round(o(c['src'][1]) * FPS)
        if sh.get('hook'): a = max(a, round(HK.HOOK * FPS))       # l'accroche d'ouverture passe d'abord
        sp.append((a, b))
    return sp

def to_local(x, o, t0):
    """Temps source (> 500 s) -> secondes de sortie relatives au début de la carte."""
    if isinstance(x, dict): return {k: (v if k == 'src' else to_local(v, o, t0)) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return type(x)(to_local(v, o, t0) for v in x)
    if isinstance(x, float) and x > 500: return round(o(x) - t0, 3)
    return x

def stage_cards(sh, o, total):
    d = os.path.join(BUILD, sh['id']); jobs = []
    allc = list(sh['cards']) + [dict(tpl='cta', title=TITLE)]
    spans = card_spans(sh, o) + [(total, total + round(CTA_DUR * FPS))]
    for k, (c, (a, b)) in enumerate(zip(allc, spans)):
        if b <= a: continue
        cd = os.path.join(d, f'card{k:02d}'); os.makedirs(cd, exist_ok=True)
        for f in os.listdir(cd):
            if f.endswith('.png'): os.remove(os.path.join(cd, f))
        loc = to_local(copy.deepcopy(c), o, a / FPS); loc['dur'] = (b - a) / FPS
        if loc.get('els'):                    # rien n'apparaît pendant la transition de sortie (0,5 s) : avance les derniers éléments
            lim = max(.3, min(loc['dur'] - 2.5, loc['dur'] * .6)); els = []
            for e in loc['els']:
                e = list(e); ti = 5 if e[0] in ('icon', 'text', 'arrow', 'circle', 'box', 'bubble', 'graph') else 4
                if isinstance(e[ti], (int, float)) and e[ti] > lim: e[ti] = round(lim - (e[ti] - lim) * .0, 3)
                els.append(tuple(e))
            loc['els'] = els
        open(os.path.join(cd, 'index.html'), 'w').write(CD.page(loc))
        jobs.append(['node', RENDER, os.path.join(cd, 'index.html'), cd, f'{(b - a) / FPS:.3f}', str(FPS)])
    if sh.get('hook'):
        hd = os.path.join(d, 'hook'); os.makedirs(hd, exist_ok=True)
        for f in os.listdir(hd):
            if f.endswith('.png'): os.remove(os.path.join(hd, f))
        open(os.path.join(hd, 'index.html'), 'w').write(HK.page(sh['hook']))
        jobs.append(['node', RENDER, os.path.join(hd, 'index.html'), hd, f'{HK.HOOK:.3f}', str(FPS)])
    env = dict(os.environ, VW='1080', VH='1920'); run = []
    for j in jobs:
        run.append(subprocess.Popen(j, env=env))
        while sum(p.poll() is None for p in run) >= 3:
            run[[p.poll() is None for p in run].index(True)].wait()
    for p in run: p.wait()
    return spans

# ------------------------------------------------------------------ caméra
def stage_cam(sh, psegs):
    d = os.path.join(BUILD, sh['id']); os.makedirs(d, exist_ok=True); parts = []
    prev = None
    for i, (s, e) in enumerate(psegs):
        fr = ORDER[i % len(ORDER)]
        if fr == prev: fr = ORDER[(i + 1) % len(ORDER)]
        prev = fr; w, x, y = FRAMES[fr]; h = round(w * 16 / 9)
        out = os.path.join(d, f'c{i:03d}.mp4'); parts.append(out)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{s / FPS:.4f}', '-i', MEZZ, '-frames:v', str(e - s), '-an',
                        '-vf', f'crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,{GRADE},format=yuv420p',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-r', str(FPS), out], check=True)
    lst = os.path.join(d, 'cam_list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(d, 'cam.mp4')], check=True)
    for p in parts: os.remove(p)

# ------------------------------------------------------------------ son
def read_wav(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def write_wav(p, x):
    y = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())

def groove(n, seed=11, bpm=104):
    """Fond musical original, rythmé mais léger : kick feutré quatre temps, charleston à contretemps, clap doux,
    arpège pluck en doubles-croches et basse ronde sur Am9 – Fmaj7 – C6/9 – G6."""
    rng = np.random.default_rng(seed); out = np.zeros(n + 4 * SR, np.float32)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12); beat = 60 / bpm; s16 = beat / 4
    prog = [[57, 60, 64, 67, 71], [53, 57, 60, 64, 67], [48, 52, 55, 57, 62], [55, 59, 62, 64, 69]]
    def add(x, t):
        i = int(t * SR)
        if 0 <= i < len(out): out[i:i + len(x)] += x[:len(out) - i]
    def tone(f, dur, g, dec, h=.35):
        k = int(dur * SR); t = np.arange(k) / SR
        env = (1 - np.exp(-t * 400)) * np.exp(-t * dec)
        return (g * env * (np.sin(2 * np.pi * f * t) + h * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t))).astype(np.float32)
    def kick():
        k = int(.3 * SR); t = np.arange(k) / SR; f = 48 + 90 * np.exp(-t * 38)
        return (.55 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)).astype(np.float32)
    def noise(dur, g, dec, hp=True):
        k = int(dur * SR); x = rng.standard_normal(k).astype(np.float32)
        if hp: x = np.diff(x, prepend=0)
        return (g * x * np.exp(-np.arange(k) / SR * dec)).astype(np.float32)
    pads = [[tone(hz(m), beat * 4.1, .026, .5, .2) for m in ch] for ch in prog]
    t, bar = 0.0, 0
    while t < n / SR + 1:
        ch = prog[bar % 4]
        for x in pads[bar % 4]: add(x, t)
        for b in range(4):
            tb = t + b * beat
            add(kick(), tb)
            add(noise(.05, .07, 80), tb + beat / 2)                    # charleston contretemps
            add(noise(.03, .035, 120), tb + beat / 4 * 3)
            if b in (1, 3): add(noise(.16, .05, 22, False) * .8, tb)    # clap doux
            add(tone(hz(ch[0] - 24), beat * .9, .06, 5, .8), tb + (0 if b % 2 == 0 else beat / 2))   # basse
        arp = [0, 2, 1, 3, 2, 4, 3, 1]
        for i_ in range(16):
            if (i_ * 7 + bar) % 5 == 0: continue                         # respirations dans l'arpège
            m = ch[arp[i_ % 8]] + 12
            add(tone(hz(m), s16 * 1.6, .04 * (1.2 if i_ % 4 == 0 else .8), 14), t + i_ * s16)
        t += 4 * beat; bar += 1
    out = out[:n]
    out = np.convolve(out, np.ones(3, np.float32) / 3, 'same')
    return (out * 1.3).astype(np.float32)

def ambient(n, seed=3, bpm=84):
    """Fond sonore discret et « corporate » original : nappe chaude tenue, piano feutré clairsemé,
    pulsation douce en croches (pas de batterie, pas de claps), sur Fmaj9 – Am7 – Dm9 – Bbmaj7."""
    rng = np.random.default_rng(seed); out = np.zeros(n + 6 * SR, np.float32)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12); beat = 60 / bpm
    prog = [[53, 60, 64, 67, 69], [57, 60, 64, 67, 72], [50, 57, 60, 64, 65], [46, 53, 57, 62, 65]]
    def add(x, t):
        i = int(t * SR)
        if 0 <= i < len(out): out[i:i + len(x)] += x[:len(out) - i]
    def pad(f, dur, g):
        k = int(dur * SR); t = np.arange(k) / SR
        env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.0)
        det = sum(np.sin(2 * np.pi * f * (1 + d) * t + rng.uniform(0, 6)) for d in (-.003, 0, .003)) / 3
        return (g * env * (det + .15 * np.sin(4 * np.pi * f * t))).astype(np.float32)
    def piano(f, dur, g):
        k = int(dur * SR); t = np.arange(k) / SR
        env = (1 - np.exp(-t * 300)) * np.exp(-t * 2.2)
        return (g * env * (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t) * np.exp(-t * 6))).astype(np.float32)
    def pulse(f, g):
        k = int(beat / 2 * .9 * SR); t = np.arange(k) / SR
        return (g * np.sin(2 * np.pi * f * t) * (1 - np.exp(-t * 200)) * np.exp(-t * 9)).astype(np.float32)
    t, bar = 0.0, 0
    while t < n / SR + 1:
        ch = prog[bar % 4]; L = 4 * beat
        for j, m in enumerate(ch[1:]): add(pad(hz(m), L + 1.0, .022), t - .5)
        for i_ in range(8): add(pulse(hz(ch[0] - 12), .05 * (1 if i_ % 2 == 0 else .6)), t + i_ * beat / 2)
        mel = [ch[4] + 12, ch[2] + 12, ch[3] + 12]
        for k_, b in enumerate((0, 1.5, 3) if bar % 2 == 0 else (0, 2)):
            add(piano(hz(mel[k_ % 3]), beat * 2.5, .035), t + b * beat)
        t += L; bar += 1
    out = out[:n]
    out = np.convolve(out, np.ones(6, np.float32) / 6, 'same')          # doux, sans aigus agressifs
    return out.astype(np.float32)

def lofi(n, seed=5, bpm=78):
    """Boucle lo-fi originale très douce : accords de piano électrique feutrés, kick et charley étouffés, craquements de vinyle."""
    import mix as M
    rng = np.random.default_rng(seed); out = np.zeros(n + 4 * SR, np.float32)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12); beat = 60 / bpm
    prog = [[50, 57, 60, 64, 65], [55, 62, 65, 69, 72], [48, 55, 59, 62, 64], [53, 60, 64, 67, 69]]   # Dm9 G13 Cmaj9 Fmaj9
    def ep(f, dur, g):
        k = int(dur * SR); t = np.arange(k) / SR
        env = (1 - np.exp(-t * 90)) * np.exp(-t * 1.6)
        trem = 1 + .12 * np.sin(2 * np.pi * 4.2 * t)
        return (g * env * trem * (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4))).astype(np.float32)
    def add(x, t):
        i = int(t * SR)
        if i < len(out): out[i:i + len(x)] += x[:len(out) - i]
    def kick():
        k = int(.35 * SR); t = np.arange(k) / SR; f = 50 + 70 * np.exp(-t * 30)
        return (.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)).astype(np.float32)
    def hat():
        k = int(.06 * SR); x = rng.standard_normal(k).astype(np.float32); x = np.diff(x, prepend=0)
        return (.05 * x * np.exp(-np.arange(k) / SR * 70)).astype(np.float32)
    t, bar = 0.0, 0
    while t < n / SR + 1:
        ch = prog[bar % 4]
        for j, m in enumerate(ch): add(ep(hz(m), beat * 4.2, .03 / (1 + .3 * j)), t + .012 * j)
        add(ep(hz(ch[0] - 12), beat * 3.8, .05), t)
        for b in range(4):
            tb = t + b * beat
            if b in (0, 2) or (b == 3 and bar % 2): add(kick(), tb + (beat / 2 if b == 3 else 0))
            for h in range(2): add(hat() * (1 if h == 0 else .6), tb + h * beat / 2 + (.035 if h else 0))
        t += 4 * beat; bar += 1
    out = out[:n]
    out = np.convolve(out, np.ones(8, np.float32) / 8, 'same')          # étouffé
    crackle = np.zeros(n, np.float32); idx = rng.integers(0, n, n // 2400); crackle[idx] = rng.standard_normal(len(idx)) * .05
    hiss = np.convolve(rng.standard_normal(n).astype(np.float32), np.ones(30) / 30, 'same') * .004
    return (out * 1.4 + crackle + hiss).astype(np.float32)

def click(seed):
    rng = np.random.default_rng(seed); k = int(.025 * SR)
    x = rng.standard_normal(k).astype(np.float32); x = np.diff(x, prepend=0)
    return (x * np.exp(-np.arange(k) / SR * 260) * .10).astype(np.float32)

def scribble(dur, seed):
    """Bruit de feutre sur papier : bruit filtré, modulé par des traits irréguliers (8–14 Hz)."""
    rng = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n).astype(np.float32)
    x = x - np.convolve(x, np.ones(6) / 6, 'same')                    # passe-haut
    x = np.convolve(x, np.ones(3) / 3, 'same')
    f = rng.uniform(8, 14); am = (.55 + .45 * np.abs(np.sin(np.pi * f * t + rng.uniform(0, 3)))) ** 2
    env = np.minimum(1, t / .03) * np.minimum(1, (dur - t) / .06)
    return (x * am * env * .045).astype(np.float32)

def stage_audio(sh, segs, psegs, o, total, spans, events):
    import mix as M
    d = os.path.join(BUILD, sh['id']); n = int((total / FPS + CTA_DUR) * SR)
    v = read_wav(VOICE); out = np.zeros(n + SR, np.float32)
    fade = int(.008 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32); pos = 0
    for s, e in segs:
        seg = v[int(s / FPS * SR):int(e / FPS * SR)].copy(); seg[:fade] *= ramp; seg[-fade:] *= ramp[::-1]
        out[pos:pos + len(seg)] += seg; pos += len(seg)
    write_wav(os.path.join(d, 'voice.wav'), out[:n])
    mus = ambient(n)
    # calibrage : fond ~17 dB sous la voix parlée (avant ducking léger), audible sur téléphone sans gêner la voix
    vb = out[:n][:len(out[:n]) // 4800 * 4800].reshape(-1, 4800); vr = np.sqrt((vb ** 2).mean(1)); vs = vr[vr > np.percentile(vr, 40)].mean()
    cs = np.cumsum(np.concatenate([[0], mus])); K = 401                  # passe-haut doux (~100 Hz) : pas de grave qui couvre la voix
    lp = (cs[K:] - cs[:-K]) / K; lp = np.concatenate([np.full(K // 2, lp[0]), lp, np.full(len(mus) - len(lp) - K // 2, lp[-1])])
    mus = (mus - lp).astype(np.float32)
    mus *= vs * 10 ** (-17 / 20) / max(1e-6, np.sqrt((mus ** 2).mean()))
    mus[:SR // 3] *= np.linspace(0, 1, SR // 3); mus[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
    sfx = np.zeros(n + 2 * SR, np.float32)
    def put(x, t, g):
        k = int(max(0, t) * SR); sfx[k:k + len(x)] += (x * g)[:len(sfx) - k]
    cuts, acc = [], 0
    for s, e in psegs: acc += e - s; cuts.append(acc / FPS)
    in_card = lambda t: any(a / FPS - .05 <= t < b / FPS for a, b in spans)
    for i, t in enumerate(cuts[:-1]):
        if not in_card(t): pass  # sans son de transition
    for i, (a, b) in enumerate(spans):
        if b <= a: continue
        pass  # sans son de transition : put(M.whoosh(.5, seed=i), a / FPS - .08, .45)                                # entrée de carte
        if i < len(spans) - 1: pass  # sans son de transition
    if sh.get('hook'): pass  # sans son de transition   # sortie
    for ev in events:
        t, kind = ev[0], ev[1]
        if kind == 'draw': put(scribble(ev[2], int(t * 100)), t, 1.0)
        elif kind == 'pop': pass                                                    # plus de « bip » sur les apparitions
        elif kind == 'key': put(click(int(t * 1000)), t, 1.0)
    write_wav(os.path.join(d, 'music.wav'), mus); write_wav(os.path.join(d, 'sfx.wav'), sfx[:n])
    fc = ("[0:a]asplit=2[v][vk];[1:a][vk]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=600[md];"
          "[v][md][2:a]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.0:LRA=9")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(d, 'voice.wav'), '-i', os.path.join(d, 'music.wav'),
                    '-i', os.path.join(d, 'sfx.wav'), '-filter_complex', fc, '-ar', str(SR), os.path.join(d, 'mix.wav')], check=True)

def card_events(sh, o, spans):
    """Instants (sortie) des pops d'éléments et des frappes clavier, pour le bruitage."""
    ev = []
    for c, (a, b) in zip(sh['cards'], spans):
        loc = to_local(copy.deepcopy(c), o, a / FPS); t0 = a / FPS
        if c['tpl'] == 'sketch':
            import sketch
            ev += sketch.events(loc, t0)
        elif c['tpl'] == 'note':
            for it in loc['items']:
                ev.append((t0 + it[1], 'pop'))
                txt = re.sub(r'\*', '', it[0])
                for i, ch in enumerate(txt):
                    if ch != ' ' and i % 2 == 0: ev.append((t0 + it[1] + .18 + i / 34, 'key'))
        elif c['tpl'] in ('chat',):
            ev += [(t0 + m[1], 'pop') for m in loc['msgs']]
        elif c['tpl'] == 'notifs':
            ev += [(t0 + m[3], 'pop') for m in loc['notifs']]
        elif c['tpl'] == 'contrast':
            ev += [(t0 + loc['a'][2] + .25, 'pop'), (t0 + loc['b'][2] + .25, 'pop')]
        elif c['tpl'] == 'word':
            ev += [(t0 + loc.get('t', 0) + .15, 'pop')]
        elif c['tpl'] == 'vs':
            ev += [(t0 + r[1], 'pop') for side in ('l', 'r') for r in loc[side]['rows']]
        elif c['tpl'] == 'timeline':
            ev += [(t0 + e[2], 'pop') for e in loc['events']]
    return ev

# ------------------------------------------------------------------ sous-titres
EXTRA_FIX = [(r"aujourd on", "aujourd'hui, on"), (r"s'expatrier C'est", "s'expatrier ? C'est"),
             (r"parce que meilleur pays", "parce que le meilleur pays"), (r"vraie vie\?", "vraie vie."),
             (r"internationale'il est au milieu de tensions? proche", "internationale ou est-ce qu'il est au milieu de tension ? Un pays proche"),
]
EXTRA_POST = [(r"disruption minimal\b(?!e)", "disruption minimale"),
              (r"crypto, salaires évidemment", "crypto, si tu en as, évidemment"),          # audio : « si tu en as »
              (r"tes actifs Trois :", "tes actifs ? Trois :"), (r"intégré le modèle", "intégré dans le modèle"),
              (r"pays \? est-ce que c'est une promotion", "pays ? Ou est-ce que c'est une promotion"),
              (r"banques locales Est-ce", "banques locales sont saines ? Est-ce"),
              (r"parcours du combattant le contrôle", "parcours du combattant ? Ensuite, le contrôle"),
              (r"tous les deux ans Regarde", "tous les deux ans ? Regarde"), (r"en cours de le refera", "en cours de partie le refera"),
              (r"personne ne Être", "personne ne fait : être"), (r"moins\. la Malaisie", "moins. La Malaisie"),
              (r"nature, quatre vies", "nature, cadre de vie"), (r"n'existe pas, Il existe", "n'existe pas. Il existe"), (r"fragile et le met", "fragile, elle le met")]
def norm(w): return re.sub(r"[«»,.?!:;…\"]", '', w).lower().replace('’', "'")

def chunks(ws, kws):
    kwl = [k.lower().split() for k in kws]
    tag = [None] * len(ws)
    for g, k in enumerate(kwl):
        for i in range(len(ws) - len(k) + 1):
            if all(norm(ws[i + j]['t']) == k[j] for j in range(len(k))) and all(tag[i + j] is None for j in range(len(k))):
                for j in range(len(k)): tag[i + j] = (g, i)
    out, cur = [], []
    def flush():
        nonlocal cur
        if cur: out.append(dict(ws=cur, kw=False)); cur = []
    i = 0
    while i < len(ws):
        if tag[i] is not None:
            flush(); g, st = tag[i]; L = len(kwl[g])
            out.append(dict(ws=ws[i:i + L], kw=True)); i += L; continue
        w = ws[i]
        if cur and (len(cur) >= 3 or sum(len(x['t']) + 1 for x in cur) + len(w['t']) > 17): flush()
        cur.append(w)
        if w['t'][-1:] in ',.?!:;': flush()
        i += 1
    flush()
    for k, c in enumerate(out):
        c['s'] = c['ws'][0]['s']
        nxt = out[k + 1]['ws'][0]['s'] if k + 1 < len(out) else None
        end = c['ws'][-1]['e'] + .3
        c['e'] = min(nxt, max(end, c['ws'][-1]['e'] + .05)) if nxt is not None and nxt - c['ws'][-1]['e'] < .6 else end
        txt = ' '.join(x['t'] for x in c['ws'])
        txt = re.sub(r'[,.;:]+$', '', txt).replace(' ?', ' ?').replace(' !', ' !')
        c['txt'] = txt
    return out

from functools import lru_cache
@lru_cache(None)
def FONT_I(sz):
    from PIL import ImageFont
    return ImageFont.truetype('/root/.fonts/Fraunces-Italic-Medium.ttf', sz)

def ass_col(hexc, a='00'):
    h = hexc.lstrip('#'); return f'&H{a}{h[4:6]}{h[2:4]}{h[0:2]}'.upper()

from PIL import ImageFont
_PF = {}
def scrap_lines(SB, a_, b_, y, txt, first, seed):
    """Mot clé sur un bout de papier déchiré (dessin ASS) : ombre nette, papier ivoire, italique anthracite.
    Entrée : le papier se plaque d'un coup sec (zoom 135 % -> 100 %, rotation qui se pose), puis les lettres montent."""
    fs = 92
    if fs not in _PF: _PF[fs] = ImageFont.truetype('/root/.fonts/PlayfairI.ttf', fs)
    tw = _PF[fs].getlength(txt) * .74          # largeur rendue par libass ≈ 0,74 × mesure PIL
    if tw > 880: fs = int(fs * 880 / tw); tw = 880
    w, h = tw + 70, fs * 1.2
    rng = np.random.default_rng(seed * 7 + len(txt))
    top = [(x_, rng.uniform(0, 7)) for x_ in np.arange(0, w + 1, 24)]
    bot = [(x_, h - rng.uniform(0, 7)) for x_ in np.arange(w, -1, -24)]
    pts = top + [(w, h * .5)] + bot + [(0, h * .5)]
    path = 'm ' + ' l '.join(f'{x_:.0f} {y_:.0f}' for x_, y_ in pts)
    rt = float(rng.uniform(-3, 1.5))
    an = (r'\fscx108\fscy108\frz%.1f\alpha&HFF&\t(0,120,\alpha&H00&)\t(0,260,0.6,\fscx100\fscy100\frz%.1f)' % (rt - 3, rt)) if first else r'\frz%.1f' % rt
    T0, T1 = SB.ts_ass(a_), SB.ts_ass(b_)
    out = [f"Dialogue: 2,{T0},{T1},C,,0,0,0,,{{\\an5\\pos({540 + 7},{y + 11}){an}\\bord0\\shad0\\1c&H000000&\\1a&HA0&\\blur4\\p1}}{path}",
           f"Dialogue: 3,{T0},{T1},C,,0,0,0,,{{\\an5\\pos(540,{y}){an}\\bord0\\shad0\\1c&HF3F9FD&\\p1}}{path}"]
    body = ''.join((ch if ch == ' ' else (r'{\alpha&HFF&\t(%d,%d,\alpha&H00&)}' % (90 + i * 14, 210 + i * 14) if first else '') + ch)
                   for i, ch in enumerate(txt))
    out.append(f"Dialogue: 4,{T0},{T1},KP,,0,0,0,,{{\\an5\\pos(540,{y + 4}){an}\\fs{fs}}}{body}")
    return out

def stage_subs(sh, o, kept, total, spans, cards):
    import subs as SB
    SB.FIX[:0] = EXTRA_FIX; SB.FIX += EXTRA_POST
    W_ = [w for w in SB.load_words() if not any(x <= (w['s'] + w['e']) / 2 < y for x, y in sh.get('skip', ()))]
    ws = SB.words_of(SB.apply_fixes(SB.stream(W_, sh['src'][0], sh['src'][1], kept)))
    if ws: ws[0]['t'] = ws[0]['t'][:1].upper() + ws[0]['t'][1:]
    for p_, w_ in zip(ws, ws[1:]):          # temps toujours croissants (les mots insérés par correction peuvent hériter d'un temps décalé)
        if w_['s'] < p_['e']: w_['s'] = p_['e']; w_['e'] = max(w_['e'], w_['s'] + .05)
    cs = chunks(ws, sh.get('kw', []))
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Playfair Italic,84,&H00E4EDF3,&H00FFFFFF,&H50000000,&H80000000,0,0,0,0,100,100,0,0,1,0,3,5,70,70,0,1
Style: K,Playfair Italic,100,&H008CA8E0,&H00FFFFFF,&H50000000,&H80000000,0,0,0,0,100,100,1,0,1,0,3,5,60,60,0,1
Style: P,Playfair Italic,80,&H0019191A,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,70,70,0,1
Style: KP,Playfair Italic,92,&H0019191A,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,1,0,1,0,0,5,60,60,0,1
Style: Q,Playfair Italic,96,&H0019191A,&H00FFFFFF,&HFF000000,&HFF000000,0,0,0,0,100,100,1,0,1,0,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def card_at(t):
        for c, (a, b) in zip(cards, spans):          # mi-transition : le style bascule quand la carte domine l'écran
            if (a + (6 if a > 0 else 0)) / FPS - .02 <= t < (b - (6 if b < total else 0)) / FPS: return c
        return None
    lines, srt = [], []
    h0 = HK.HOOK if sh.get('hook') else 0.0
    bounds = sorted({(a + (6 if a > 0 else 0)) / FPS for a, b in spans if b > a} | {(b - (6 if b < total else 0)) / FPS for a, b in spans if b > a})
    for i, c in enumerate(cs):
        e = min(c['e'], total / FPS - .02)
        if e <= c['s']: continue
        srt.append((max(0, c['s']), e, ' '.join(x['t'] for x in c['ws'])))
        s0 = max(c['s'], h0, 0)                       # pas de sous-titre sous l'accroche d'ouverture
        if e - s0 < .12: continue
        # découpe aux bords des cartes : style et position suivent toujours ce qui est à l'écran
        cutp = [s0] + [x for x in bounds if s0 < x < e] + [e]
        for k in range(len(cutp) - 1):
            a_, b_ = cutp[k], cutp[k + 1]
            if b_ - a_ < .12: continue
            cd = card_at(a_ + .01)
            on_paper = cd is not None and not cd.get('dark')
            st = ('Q' if c['kw'] else 'P') if on_paper else ('K' if c['kw'] else 'C')
            y = SUB_Y_CARD if cd is not None else SUB_Y_CAM
            if c['kw']:
                lines.extend(scrap_lines(SB, a_, b_, y, c['txt'], k == 0, len(lines)))
                continue
            pop = r'\fscx92\fscy92\t(0,100,\fscx100\fscy100)' if k == 0 else ''
            lines.append(f"Dialogue: 1,{SB.ts_ass(a_)},{SB.ts_ass(b_)},{st},,0,0,0,,{{\\an5\\pos(540,{y}){pop}}}{c['txt']}")
    d = os.path.join(BUILD, sh['id'])
    open(os.path.join(d, 'subs.ass'), 'w').write(head + '\n'.join(lines) + '\n')
    os.makedirs(os.path.join(OUT, 'subtitles'), exist_ok=True)
    with open(os.path.join(OUT, 'subtitles', sh['id'] + '.srt'), 'w') as f:
        for k, (a, b, t) in enumerate(srt, 1): f.write(f"{k}\n{SB.ts_srt(a)} --> {SB.ts_srt(b)}\n{t}\n\n")

# ------------------------------------------------------------------ assemblage
def rounded_mask(w, h, r):
    m = np.zeros((h, w), np.uint8); cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
    for cx, cy in ((r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)): cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return m.astype(np.float32)[:, :, None] / 255

def ease5(x):
    x = min(1.0, max(0.0, x)); return 16 * x ** 5 if x < .5 else 1 - (-2 * x + 2) ** 5 / 2
def lerp(a, b, t): return a + (b - a) * t
IVORY = np.array([228, 237, 243], np.float32)        # #F3EDE4 en BGR
def place_cam(base, cam, x, y, w, h, r, bw, ch):
    """Colle l'image caméra (haut de cadre recadré à ch px) dans un rectangle arrondi bordé d'ivoire."""
    x, y, w, h = int(round(x)), int(round(y)), max(4, int(round(w))), max(4, int(round(h)))
    if w >= W and h >= Hh and x <= 0 and y <= 0: return cam.astype(np.float32)
    pic = cv2.resize(cam[0:int(round(ch))], (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    def paste(img, m, X, Y):
        x0, y0 = max(0, X), max(0, Y); x1, y1 = min(W, X + img.shape[1]), min(Hh, Y + img.shape[0])
        if x1 <= x0 or y1 <= y0: return
        sl = (slice(y0 - Y, y1 - Y), slice(x0 - X, x1 - X))
        base[y0:y1, x0:x1] = img[sl] * m[sl] + base[y0:y1, x0:x1] * (1 - m[sl])
    bwi = int(round(bw))
    if bwi > 0:
        ow, oh = w + 2 * bwi, h + 2 * bwi
        paste(np.broadcast_to(IVORY, (oh, ow, 3)), rounded_mask(ow, oh, max(1, int(r + bwi))), x - bwi, y - bwi)
    paste(pic, rounded_mask(w, h, max(1, int(r))) if r >= 1 else np.ones((h, w, 1), np.float32), x, y)
    return base

def make_leak(seed=3):
    """Halo lumineux chaud (« light leak ») : bande 2W de larges taches floues beige/ivoire, à glisser pendant les transitions."""
    rng = np.random.default_rng(seed); L = np.zeros((Hh // 4, W // 2, 3), np.float32)
    cols = [(140, 168, 224), (190, 215, 245), (110, 150, 235)]
    for i in range(7):
        c = cols[i % 3]; cx, cy = rng.integers(0, W // 2), rng.integers(0, Hh // 4); r = rng.integers(60, 150)
        blob = np.zeros(L.shape[:2], np.float32); cv2.circle(blob, (int(cx), int(cy)), int(r), 1.0, -1)
        blob = cv2.GaussianBlur(blob, (0, 0), r * .8)[:, :, None]; L += blob * np.array(c, np.float32) / 255
    return cv2.resize(np.clip(L, 0, 1), (2 * W, Hh), interpolation=cv2.INTER_CUBIC)
def screen(img, leak, p, amt):
    """Fusion « écran » du halo, qui traverse l'image de gauche à droite selon p (0→1)."""
    if amt <= 0: return img
    x0 = int((1 - p) * W); lk = leak[:, x0:x0 + W] * amt
    f = img.astype(np.float32) / 255
    return (255 * (1 - (1 - f) * (1 - lk))).clip(0, 255).astype(np.uint8)

BROLL_DIR = os.path.join(HERE, 'assets', 'broll')
def grade(img):
    """Étalonnage B-roll vers la palette : saturation réduite, léger réchauffement, contraste doux."""
    f = img.astype(np.float32)
    g = f.mean(2, keepdims=True); f = g + (f - g) * .72
    f = f * np.array([.95, 1.0, 1.04], np.float32)
    f = 18 + f * .93
    return f.clip(0, 255).astype(np.uint8)

class Broll:
    """Plans d'illustration (manifest : broll=[(t0, t1, fichier, 'full'|'pip')]) : plein écran ou polaroïd incrusté.
    Entrée / sortie en fondu enchaîné doux (flou qui se dissipe + léger dézoom), sans flash."""
    TB = 6
    def __init__(self, sh, o, spans):
        self.items = []
        for t0, t1, name, mode in sh.get('broll', ()):
            a, b = (round(t0 * FPS), round(t1 * FPS)) if t0 < 500 else (round(o(t0) * FPS), round(o(t1) * FPS))   # < 500 : secondes de sortie
            for ca, cb in spans:                      # jamais sur une carte : on garde 5 images d'écart
                if a < ca <= b + 12: b = min(b, ca - 12)
                if ca <= a < cb + 12: a = max(a, cb + 12)
            if sh.get('hook'): a = max(a, round(HK.HOOK * FPS))     # l'accroche s'affiche sur le visage
            if b - a >= 62: self.items.append([a, b, name, mode, None, False])
        for p_, n_ in zip(self.items, self.items[1:]):              # plans qui se suivent : fondu direct de l'un à l'autre
            if n_[0] - p_[1] <= 8 and p_[3] == n_[3] == 'full': p_[1] = n_[0] + self.TB; p_[5] = True
        self.pip = (30, 150, 270, 360)
    def frame(self, it, f):
        if it[4] is None: it[4] = cv2.VideoCapture(os.path.join(BROLL_DIR, it[2] + '.mp4'))
        ok, img = it[4].read()
        if not ok:
            it[4].set(cv2.CAP_PROP_POS_FRAMES, 0); ok, img = it[4].read()
        return grade(img)
    def apply(self, f, frame):
        for it in self.items:
            a, b, name, mode, _, hold = it
            if not (a <= f < b): continue
            img = self.frame(it, f)
            n = f - a; t_in = ease5((n + 1) / self.TB); t_out = 1.0 if hold else ease5((b - f) / self.TB); t = min(t_in, t_out)
            z = 1.0 + .06 * (n / max(1, b - a))            # poussée lente
            M = np.float32([[z, 0, 540 * (1 - z)], [0, z, 960 * (1 - z)]])
            img = cv2.warpAffine(img, M, (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            if mode == 'full':
                if t < 1: frame = (img.astype(np.float32) * t + frame.astype(np.float32) * (1 - t)).astype(np.uint8)
                else: frame = img
            else:                                           # incrustation polaroïd fixe, en fondu (pas de rotation animée)
                x, y, w, h = self.pip; bw = 12
                pic = cv2.resize(img[160:1760], (w, h), interpolation=cv2.INTER_AREA)
                card = np.empty((h + 2 * bw, w + 2 * bw, 3), np.uint8); card[:] = (228, 237, 243); card[bw:bw + h, bw:bw + w] = pic
                R = cv2.getRotationMatrix2D(((w + 2 * bw) / 2, (h + 2 * bw) / 2), -3.0, 1.0)
                R[0, 2] += x + w / 2 - (w + 2 * bw) / 2; R[1, 2] += y + h / 2 - (h + 2 * bw) / 2
                warped = cv2.warpAffine(card, R, (W, Hh), flags=cv2.INTER_LINEAR)
                m = cv2.warpAffine(np.ones(card.shape[:2], np.float32), R, (W, Hh), flags=cv2.INTER_LINEAR)[:, :, None]
                shd = cv2.GaussianBlur(np.roll(m[:, :, 0], (14, 8), (0, 1)), (0, 0), 14)[:, :, None] * .35 * t
                fr = frame.astype(np.float32) * (1 - shd)
                frame = (warped.astype(np.float32) * m * t + fr * (1 - m * t)).astype(np.uint8)
        return frame

def stage_compose(sh, o, psegs, total, spans, preview=False):
    d = os.path.join(BUILD, sh['id'])
    starts, acc = [], 0
    for s, e in psegs: starts.append(acc); acc += e - s
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(d, 'cam.mp4'), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    os.makedirs(os.path.join(OUT, 'shorts'), exist_ok=True)
    outf = os.path.join(OUT, 'shorts', f"{sh['id']}.mp4")
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                            '-i', os.path.join(d, 'mix.wav'), '-vf', f"ass='{os.path.join(d, 'subs.ass')}'", '-map', '0:v', '-map', '1:a',
                            '-c:v', 'libx264', '-preset', 'faster' if preview else 'medium', '-crf', '22' if preview else '18', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', outf], stdin=subprocess.PIPE)
    px, py, pw, ph = PIP; mask = rounded_mask(pw, ph, 22); bmask = rounded_mask(pw + 6, ph + 6, 24)
    shadow = cv2.GaussianBlur(np.pad(bmask[:, :, 0], 40), (0, 0), 12)[:, :, None] * .2
    n_total = total + round(CTA_DUR * FPS); last = None; fsz = W * Hh * 3
    broll = Broll(sh, o, spans); last_card = None; bgcap = {}
    for f in range(n_total):
        if f < total:
            buf = dec.stdout.read(fsz)
            cam = np.frombuffer(buf, np.uint8).reshape(Hh, W, 3) if len(buf) == fsz else last
        else: cam = last
        last = cam
        k = max(i for i, st in enumerate(starts) if st <= min(f, total - 1))
        seg_len = (starts[k + 1] if k + 1 < len(starts) else total) - starts[k]
        u = (min(f, total - 1) - starts[k]) / max(12, seg_len)
        z = 1.0 + 0.02 * u                                     # poussée lente, sans à-coup aux coupes
        M = np.float32([[z, 0, 540 * (1 - z)], [0, z, 700 * (1 - z)]])
        frame = cv2.warpAffine(cam, M, (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        frame = broll.apply(f, frame)
        ci = next((i for i, (a, b) in enumerate(spans) if a <= f < b), None)
        if ci is not None:
            a, b = spans[ci]
            png = os.path.join(d, f'card{ci:02d}', f'f{min(f - a, b - a - 1):04d}.png')
            card = cv2.imread(png, cv2.IMREAD_UNCHANGED)
            cdef = sh['cards'][ci] if ci < len(sh['cards']) else {}
            if card.shape[2] == 4:
                if cdef.get('bg'):
                    if ci not in bgcap: bgcap[ci] = cv2.VideoCapture(os.path.join(BROLL_DIR, cdef['bg'] + '.mp4'))
                    ok, bimg = bgcap[ci].read()
                    if not ok: bgcap[ci].set(cv2.CAP_PROP_POS_FRAMES, 0); ok, bimg = bgcap[ci].read()
                    bimg = cv2.resize(bimg, (W, Hh)) if bimg.shape[:2] != (Hh, W) else bimg
                    zb = 1.0 + .05 * (f - a) / max(1, b - a)
                    bimg = cv2.warpAffine(bimg, np.float32([[zb, 0, 540 * (1 - zb)], [0, zb, 960 * (1 - zb)]]), (W, Hh), borderMode=cv2.BORDER_REFLECT)
                    base = grade(bimg).astype(np.float32) * .5 + np.float32([26, 25, 25]) * .5 * 0
                    al = card[:, :, 3:4].astype(np.float32) / 255
                    card = (card[:, :, :3] * al + base * (1 - al)).astype(np.uint8)
                else: card = card[:, :, :3]
            # fondu enchaîné court (6 images) ; la caméra est déjà dans sa fenêtre en haut à droite
            cf = card.astype(np.float32)
            sh_ = shadow; y0, x0 = py - 3 - 40 + 8, px - 3 - 40; hh_, ww_ = sh_.shape[:2]
            cf[max(0, y0):y0 + hh_, max(0, x0):x0 + ww_] *= (1 - sh_[max(0, -y0):, max(0, -x0):][:Hh - max(0, y0), :W - max(0, x0)])
            comp = place_cam(cf, frame, px, py, pw, ph, 22, 3, 1440)
            TF = 6
            adj_prev = ci > 0 and spans[ci - 1][1] == a
            adj_next = ci + 1 < len(spans) and spans[ci + 1][0] == b and spans[ci + 1][1] > b
            k_in, k_out = f - a, b - 1 - f
            src = last_card if (adj_prev and last_card is not None) else frame.astype(np.float32)
            if k_in < TF and a > 0: t_ = ease5((k_in + 1) / (TF + 1)); comp = comp * t_ + src * (1 - t_)
            elif k_out < TF and b < total and not adj_next: t_ = ease5((k_out + 1) / (TF + 1)); comp = comp * t_ + frame.astype(np.float32) * (1 - t_)
            if k_in >= TF or a == 0: last_card = comp
            frame = comp.clip(0, 255).astype(np.uint8)
        if sh.get('hook') and f < round(HK.HOOK * FPS):
            hp = os.path.join(d, 'hook', f'f{f:04d}.png')
            ov = cv2.imread(hp, cv2.IMREAD_UNCHANGED) if os.path.exists(hp) else None
            if ov is not None and ov.shape[2] == 4:
                al = ov[:, :, 3:4].astype(np.float32) / 255
                frame = (ov[:, :, :3] * al + frame.astype(np.float32) * (1 - al)).astype(np.uint8)
        enc.stdin.write(np.ascontiguousarray(frame).tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()
    return outf

def run(sid, stages, preview=False):
    sh = next(s for s in SHORTS if s['id'] == sid)
    segs = segments(*sh['src'], sh.get('skip', ())); o, kept, total = mapper(segs)
    psegs = picture_segments(segs, max_len=999.0)
    os.makedirs(os.path.join(BUILD, sid), exist_ok=True)
    spans = card_spans(sh, o) + [(total, total + round(CTA_DUR * FPS))]
    print(sid, f'{total / FPS:.1f}s + CTA', len(psegs), 'plans', len(sh['cards']), 'cartes', flush=True)
    if 'cam' in stages: stage_cam(sh, psegs)
    if 'cards' in stages: stage_cards(sh, o, total)
    if 'audio' in stages: stage_audio(sh, segs, psegs, o, total, spans, card_events(sh, o, spans))
    if 'subs' in stages: stage_subs(sh, o, kept, total, spans, sh['cards'] + [dict(tpl='cta')])
    if 'compose' in stages: print('OK', stage_compose(sh, o, psegs, total, spans, preview), flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    st = a[a.index('--stage') + 1].split(',') if '--stage' in a else ['cam', 'cards', 'audio', 'subs', 'compose']
    for sid in ([s['id'] for s in SHORTS] if a[0] == 'all' else a[0].split(',')): run(sid, st, '--preview' in a)
