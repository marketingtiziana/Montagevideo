"""Planche de feed + posts allégés pour le workspace (workspace/public/da-palettes/pNN/) et planche par proposition
dans plaquette-D-toutes-palettes/pNN/planche-feed.jpg. Usage : python3 export-allpal-web.py"""
import json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
A = sys.argv[1:] or ['allpal.json', 'plaquette-D-toutes-palettes', 'da-palettes']
SRC = os.path.join(HERE, '..', A[1])
WEB = os.path.join(HERE, '..', '..', '..', 'workspace', 'public', A[2])
pals = json.load(open(os.path.join(HERE, A[0])))
TW, TH, G = 270, 360, 3
for p in pals:
    d = os.path.join(SRC, p['id'])
    if not os.path.exists(os.path.join(d, 'post-12.jpg')):
        print('manque', p['id']); continue
    posts = [Image.open(os.path.join(d, f'post-{i:02d}.jpg')).convert('RGB') for i in range(1, 13)]
    posts = [im.crop((0, (im.height - 1440) // 2, 1080, (im.height - 1440) // 2 + 1440)) if im.height > 1440 else im for im in posts]
    board = Image.new('RGB', (3 * TW + 2 * G, 4 * TH + 3 * G), 'white')
    big = Image.new('RGB', (3 * 540 + 2 * G, 4 * 720 + 3 * G), 'white')
    for i, im in enumerate(posts):
        board.paste(im.resize((TW, TH), Image.LANCZOS), ((i % 3) * (TW + G), (i // 3) * (TH + G)))
        big.paste(im.resize((540, 720), Image.LANCZOS), ((i % 3) * (540 + G), (i // 3) * (720 + G)))
    big.save(os.path.join(d, 'planche-feed.jpg'), quality=84)
    w = os.path.join(WEB, p['id']); os.makedirs(w, exist_ok=True)
    board.save(os.path.join(w, 'board.jpg'), quality=80, optimize=True, progressive=True)
    for i in (1, 2, 7, 9):
        posts[i - 1].resize((540, 720), Image.LANCZOS).save(os.path.join(w, f'post-{i:02d}.jpg'), quality=80, optimize=True, progressive=True)
print('ok', len(pals))
