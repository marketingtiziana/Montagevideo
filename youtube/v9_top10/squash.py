"""Compresse une séquence PNG rendue en WebP (qualité 92, alpha conservé), en gardant les liens durs des images fixes."""
import os, sys, cv2
d = sys.argv[1]; seen = {}
for f in sorted(os.listdir(d)):
    if not f.endswith('.png'): continue
    p = os.path.join(d, f); w = p[:-4] + '.webp'; ino = os.stat(p).st_ino
    if os.path.exists(w): os.remove(w)
    if ino in seen: os.link(seen[ino], w)
    else:
        cv2.imwrite(w, cv2.imread(p, cv2.IMREAD_UNCHANGED), [cv2.IMWRITE_WEBP_QUALITY, 92]); seen[ino] = w
    os.remove(p)
