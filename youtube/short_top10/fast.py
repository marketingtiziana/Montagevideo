#!/usr/bin/env python3
"""Version « rythme rapide » d'un short déjà rendu.

1. raccourcit les respirations restantes dans la voix (pauses > MAXP ramenées à KEEP) ;
2. accélère l'ensemble (voix en time-stretch Rubber Band R3 : hauteur et timbre conservés) ;
3. la musique n'est pas accélérée : elle est simplement recalée sur la nouvelle durée.
Usage : python3 fast.py sh01_malte [vitesse=1.2]
"""
import os, re, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, SR = 25, 48000
MAXP, KEEP = 0.10, 0.06            # pause max tolérée / pause conservée (s)

def rd(p):
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def wr(p, a):
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', p],
                   input=a.astype(np.float32).tobytes(), check=True)

def keeps(voice, nframes):
    """Intervalles (en images) à garder : on retire le milieu des silences trop longs."""
    hop = SR // FPS                                      # analyse image par image
    n = min(nframes, len(voice) // hop)
    rms = np.sqrt((voice[:n * hop].reshape(n, hop) ** 2).mean(1))
    db = 20 * np.log10(rms + 1e-9)
    thr = np.percentile(db[db > -80], 70) - 18          # 18 dB sous le niveau de parole
    sil = db < thr
    cut, i = [], 0
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]: j += 1
            if (j - i) / FPS > MAXP and i > 0 and j < n:
                k = round(KEEP * FPS / 2)
                if j - k > i + k: cut.append((i + k, j - k))
            i = j
        else: i += 1
    out, pos = [], 0
    for a, b in cut:
        out.append((pos, a)); pos = b
    out.append((pos, nframes))
    return [(a, b) for a, b in out if b > a]

def srt_map(src, dst, ks, speed):
    def m(t):
        f = t * FPS; acc = 0
        for a, b in ks:
            if f < a: return acc / FPS / speed
            if f <= b: return (acc + f - a) / FPS / speed
            acc += b - a
        return acc / FPS / speed
    def ts(s):
        h, r = divmod(s, 3600); mi, se = divmod(r, 60)
        return f'{int(h):02d}:{int(mi):02d}:{int(se):02d},{int(round((se % 1) * 1000)) % 1000:03d}'
    def p(x):
        h, mi, s = x.replace(',', '.').split(':'); return int(h) * 3600 + int(mi) * 60 + float(s)
    txt = open(src, encoding='utf-8').read()
    txt = re.sub(r'(\d\d:\d\d:\d\d,\d\d\d) --> (\d\d:\d\d:\d\d,\d\d\d)', lambda g: f'{ts(m(p(g[1])))} --> {ts(m(p(g[2])))}', txt)
    open(dst, 'w', encoding='utf-8').write(txt)

def main(sid, speed):
    b = os.path.join(HERE, 'build', sid); out = os.path.join(HERE, 'output')
    src = os.path.join(out, sid + '.mp4')
    nfr = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                              'stream=nb_read_packets', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    voice = rd(os.path.join(b, 'voice.wav')); music = rd(os.path.join(b, 'music.wav'))
    ks = keeps(voice, nfr)
    kept = sum(e - a for a, e in ks)
    print(f'{sid}: {nfr / FPS:.1f}s -> pauses resserrées {kept / FPS:.1f}s ({len(ks) - 1} coupes) -> x{speed} = {kept / FPS / speed:.1f}s')
    # voix recoupée (fondus 15 ms), puis time-stretch Rubber Band R3 (moteur « fine », le plus propre sur la voix)
    hop = SR // FPS; f = int(.015 * SR); r = np.linspace(0, 1, f, dtype=np.float32); vv = []
    for a, e in ks:
        s = voice[a * hop:e * hop].copy()
        if len(s) > 2 * f: s[:f] *= r; s[-f:] *= r[::-1]
        vv.append(s)
    tmp = os.path.join(b, 'fast'); os.makedirs(tmp, exist_ok=True)
    wr(os.path.join(tmp, 'v_cut.wav'), np.concatenate(vv))
    subprocess.run(['rubberband', '-3', '-q', '-T', str(speed), os.path.join(tmp, 'v_cut.wav'), os.path.join(tmp, 'v_st.wav')], check=True)
    dur = kept / FPS / speed; n = int(dur * SR)
    inputs = ['-i', os.path.join(tmp, 'v_st.wav'), '-i', os.path.join(tmp, 'm.wav')]; mixin = '[v][md]'; ni = 2
    sf = os.path.join(b, 'sfx.wav')
    if os.path.exists(sf):                                 # bruitages : mêmes coupes, même accélération
        x = rd(sf); wr(os.path.join(tmp, 'sfx_cut.wav'), np.concatenate([x[a * hop:e * hop] for a, e in ks]))
        subprocess.run(['rubberband', '-3', '-q', '-T', str(speed), os.path.join(tmp, 'sfx_cut.wav'), os.path.join(tmp, 'sfx_st.wav')], check=True)
        inputs += ['-i', os.path.join(tmp, 'sfx_st.wav')]; mixin = '[v][md][2:a]'; ni = 3
    m = music[:n].copy(); m[-2 * SR:] *= np.linspace(1, 0, 2 * SR); wr(os.path.join(tmp, 'm.wav'), m)
    fc = (f"[0:a]apad,atrim=0:{dur:.3f},asplit=2[v][vk];"
          "[1:a][vk]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=600[md];"
          f"{mixin}amix=inputs={ni}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.0:LRA=9")
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inputs,
                    '-filter_complex', fc, '-ar', str(SR), os.path.join(tmp, 'mix.wav')], check=True)
    # image : on garde les mêmes intervalles, puis accélération et rééchantillonnage à 25 i/s
    sel = '+'.join(f'between(n,{a},{e - 1})' for a, e in ks)
    vf = f"select='{sel}',setpts=N/({FPS}*{speed})/TB,fps={FPS}"
    dst = os.path.join(out, sid + '_rapide.mp4')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', src, '-i', os.path.join(tmp, 'mix.wav'),
                    '-filter_complex', f'[0:v]{vf}[v]', '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium',
                    '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', f'{dur:.3f}',
                    '-movflags', '+faststart', dst], check=True)
    srt_map(os.path.join(out, 'subtitles', sid + '.srt'), os.path.join(out, 'subtitles', sid + '_rapide.srt'), ks, speed)
    print('OK', dst)

if __name__ == '__main__':
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1.2)
