"""Shorts 9:16 tirés de la vidéo motion design « LLC : le piège de la mode » (voix de synthèse).
Mise en page : titre du Short en haut, vidéo 16:9 pleine largeur au centre (sous-titres d'origine incrustés), carton CTA à la fin.
Les passages sont des répliques entières du script vérifié (llc/script.py, sources : llc/livrables/SOURCES_ET_VERIFICATIONS.md).
usage : python3 make_shorts.py [id ...]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
LLC = os.path.join(HERE, '..', 'llc')
SRC = os.path.join(LLC, 'build', 'media', 'LLC_le_piege_de_la_mode_1080p.mp4')
MUSIC = os.path.join(LLC, 'build', 'media', 'music.wav')
S = '/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad'
L = {l['id']: l for l in json.load(open(os.path.join(LLC, 'build', 'lines.json')))['lines']}
SHORTS = [
 dict(id="llc_01", kicker="LLC", title="Le piège de la mode", lines=[("S01", "S03"), ("S08", "S13")],
      cta=("Commente", "LLC", "pour savoir si une LLC colle à ta situation")),
 dict(id="llc_02", kicker="LLC", title="Créer une société n'est pas déménager", lines=[("S19", "S22")],
      cta=("Commente", "LLC", "pour faire le point sur ta résidence")),
 dict(id="llc_03", kicker="LLC · Résidence fiscale", title="Même LLC, résultats différents", lines=[("S24", "S28"), ("S36", "S36")],
      cta=("Commente", "LLC", "pour savoir ce qu'elle donne dans ton cas")),
 dict(id="llc_04", kicker="LLC", title="7 erreurs qui coûtent cher", lines=[("S38", "S45")],
      cta=("Commente", "LLC", "pour éviter ces erreurs")),
 dict(id="llc_05", kicker="Avant de créer une LLC", title="Les 7 questions à te poser", lines=[("S47", "S56")],
      cta=("Commente", "LLC", "pour faire analyser ta situation")),
]
CTA = 4.2
def bg(sh, d):
    css = open('/home/user/Montagevideo/youtube/reels_0708/shorts/build/cta_reel_01/index.html').read().split('</style>')[0]
    h = css + """
.k{font:600 26px/1 var(--wide);letter-spacing:.16em;text-transform:uppercase;color:var(--acc2)}
.t{font:800 70px/1.05 var(--serif);letter-spacing:-.02em;margin-top:22px}
</style></head><body><div class="bg"></div><div class="grid"></div>
<img src="/home/user/Montagevideo/youtube/v5/assets/brand/icon_white_knockout.png" style="position:absolute;left:500px;top:120px;width:80px">
<div style="position:absolute;left:70px;width:940px;top:250px;text-align:center"><div class="k">%s</div><div class="t">%s</div></div>
<div style="position:absolute;left:0;width:1080px;top:1300px;text-align:center;font:600 24px var(--wide);letter-spacing:.18em;color:rgba(255,255,255,.55)">FYNOVATES</div>
<script>window.READY=true;</script></body></html>""" % (sh['kicker'], sh['title'])
    os.makedirs(d, exist_ok=True); open(os.path.join(d, 'index.html'), 'w').write(h)
    subprocess.run(['node', os.path.join(HERE, '..', 'shorts_t002', 'assets', 'render.js'), os.path.join(d, 'index.html'), d, '0.04', '25'], check=True, env=dict(os.environ, VW='1080', VH='1920'))
    return os.path.join(d, 'f0000.png')
def build(sh):
    B = os.path.join(HERE, 'build', sh['id']); os.makedirs(os.path.join(HERE, 'output'), exist_ok=True)
    png = bg(sh, os.path.join(B, 'bg'))
    cta_d = os.path.join(B, 'cta')
    if not os.path.exists(os.path.join(cta_d, 'f0100.png')):
        subprocess.run(['python3', S + '/mkcta.py', cta_d, *sh['cta']], check=True)
    parts = [(round(L[a]['s'] - 0.35, 2), round(L[b]['e'] + 0.45, 2)) for a, b in sh['lines']]
    fc, ins = [], ['-loop', '1', '-framerate', '25', '-i', png]
    for i, (a, b) in enumerate(parts):
        ins += ['-ss', str(a), '-t', str(b - a), '-i', SRC]
        fc.append(f"[{i+1}:v]scale=1080:608,setsar=1,fps=25,fade=in:st=0:d=0.15,fade=out:st={b-a-0.15:.2f}:d=0.15[v{i}];[{i+1}:a]afade=in:d=0.05,afade=out:st={b-a-0.12:.2f}:d=0.12[a{i}]")
    n = len(parts); dur = sum(b - a for a, b in parts)
    fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vv][aout]")
    fc.append(f"[0:v]format=yuv420p[bgc];[bgc][vv]overlay=0:620:eof_action=endall[vout]")
    enc = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '25', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']
    main = os.path.join(B, 'main.mp4'); cta = os.path.join(B, 'cta.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ";".join(fc), '-map', '[vout]', '-map', '[aout]', '-t', f'{dur:.2f}', *enc, main], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '25', '-i', os.path.join(cta_d, 'f%04d.png'), '-ss', str(parts[-1][1]), '-t', str(CTA), '-i', MUSIC,
                    '-filter_complex', f"[1:a]volume=0.6,afade=out:st={CTA-1.2}:d=1.2[a]", '-map', '0:v', '-map', '[a]', '-t', str(CTA), *enc, cta], check=True)
    lst = os.path.join(B, 'list.txt'); open(lst, 'w').write(f"file '{main}'\nfile '{cta}'\n")
    out = os.path.join(HERE, 'output', sh['id'] + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out], check=True)
    print(sh['id'], f"{dur + CTA:.1f}s", out)
if __name__ == '__main__':
    ids = sys.argv[1:]
    for sh in SHORTS:
        if not ids or sh['id'] in ids: build(sh)
