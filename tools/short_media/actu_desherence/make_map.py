# Fond de carte Europe aux couleurs Fynovates (contours Natural Earth 1:50m, domaine public).
# Source : https://github.com/nvkelso/natural-earth-vector (geojson/ne_50m_admin_0_countries.geojson)
# Usage : python3 make_map.py ne50.geojson europe.png
import json, sys
from PIL import Image, ImageDraw

src, out = sys.argv[1], sys.argv[2]
g = json.load(open(src))
W, H = 2160, 3840
L0, L1 = -14, 22                      # longitudes visibles
ppx = W / (L1 - L0); ppy = ppx / 0.69  # correction de latitude (~46°)
LATC = 46.5; LATTOP = LATC + H / 2 / ppy

def P(lon, lat): return ((lon - L0) * ppx, (LATTOP - lat) * ppy)
def polys(geom): return [geom['coordinates']] if geom['type'] == 'Polygon' else geom['coordinates']

img = Image.new('RGB', (W, H), (13, 8, 46))            # navy #0D082E
d = ImageDraw.Draw(img, 'RGBA')
hl = {'FRA': (91, 75, 255, 255), 'ESP': (40, 32, 110, 255)}  # France en violet #5B4BFF
for f in g['features']:
    iso = f['properties'].get('ADM0_A3')
    for poly in polys(f['geometry']):
        d.polygon([P(*c[:2]) for c in poly[0]], fill=hl.get(iso, (27, 20, 78, 255)))
for f in g['features']:
    for poly in polys(f['geometry']):
        pts = [P(*c[:2]) for c in poly[0]]
        d.line(pts + [pts[0]], fill=(169, 159, 255, 110), width=3)  # frontières lavande
img.save(out)
