# Planisphère Natural Earth 1:50m (domaine public) + calques des vagues CARF (liste OCDE du 15/12/2026)
import json
from PIL import Image, ImageDraw
g=json.load(open('ne50.geojson'))
L0,L1,LT,LB,K=-130,155,72,-48,14
W,H=int((L1-L0)*K),int((LT-LB)*K)
def P(lon,lat): return ((lon-L0)*K,(LT-lat)*K)
def polys(geom): return [geom['coordinates']] if geom['type']=='Polygon' else geom['coordinates']
W27="Austria, Belgium, Brazil, Bulgaria, Cayman Islands, Chile, Colombia, Croatia, Czechia, Denmark, Estonia, Faroe Islands, Finland, France, Germany, Greece, Guernsey, Hungary, Iceland, Indonesia, Ireland, Isle of Man, Italy, Japan, Jersey, Kazakhstan, Korea, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, New Zealand, Norway, Poland, Portugal, Romania, San Marino, Slovak Republic, Slovenia, South Africa, Spain, Sweden, Uganda, United Kingdom"
W28="Australia, Bahamas, Bahrain, Barbados, Belize, Bermuda, British Virgin Islands, Canada, Costa Rica, Cyprus, Gibraltar, Hong Kong (China), Israel, Kenya, Malaysia, Mauritius, Mongolia, Nigeria, Philippines, Saint Vincent and the Grenadines, Seychelles, Singapore, Switzerland, Thailand, Türkiye, United Arab Emirates, Viet Nam"
W29="Argentina, Armenia, Azerbaijan, Mexico, Panama, United States"
OV={'Czechia':'CZE','Korea':'KOR','Slovak Republic':'SVK','Hong Kong (China)':'HKG','Türkiye':'TUR','Viet Nam':'VNM','United States':'USA','United Kingdom':'GBR','Cyprus':'CYP','Faroe Islands':'FRO','Isle of Man':'IMN','Guernsey':'GGY','Jersey':'JEY','Cayman Islands':'CYM','British Virgin Islands':'VGB','Saint Vincent and the Grenadines':'VCT','Bahamas':'BHS','United Arab Emirates':'ARE','France':'FRA','Norway':'NOR','Gibraltar':'GIB'}
by={}
for f in g['features']:
    p=f['properties']
    for k in ('ADMIN','NAME','NAME_LONG'):
        by.setdefault(p.get(k),p['ADM0_A3'])
def codes(s):
    out=[];miss=[]
    for n in [x.strip() for x in s.split(',')]:
        c=OV.get(n) or by.get(n)
        (out if c else miss).append(c or n)
    return out,miss
waves={}
for k,s,col in (('27',W27,(91,75,255,255)),('28',W28,(169,159,255,255)),('29',W29,(241,241,243,255))):
    c,m=codes(s); waves[k]=(set(c),col); print(k,len(c),'manquants',m)
feats=[f for f in g['features']]
def draw(fill_fn,border,name):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im,'RGBA')
    for f in feats:
        col=fill_fn(f['properties']['ADM0_A3'])
        if not col: continue
        for poly in polys(f['geometry']): d.polygon([P(*c[:2]) for c in poly[0]],fill=col)
    if border:
        for f in feats:
            if fill_fn(f['properties']['ADM0_A3']) is None: continue
            for poly in polys(f['geometry']):
                pts=[P(*c[:2]) for c in poly[0]]; d.line(pts+[pts[0]],fill=(13,8,46,255) if border=='dark' else (169,159,255,110),width=3)
    im.save(name)
draw(lambda a:(27,20,78,255),'lav','media/world_base.png')
for k,(cs,col) in waves.items(): draw(lambda a,cs=cs,col=col: col if a in cs else None,'dark',f'media/world_{k}.png')
print(W,H)
# coordonnées de quelques villes (pour les épingles) en pixels de la carte
for n,(lo,la) in {'dubai':(55.27,25.2),'zurich':(8.54,47.37),'singapour':(103.82,1.35),'newyork':(-74,40.7),'paris':(2.35,48.86)}.items(): print(n,[round(v) for v in P(lo,la)])
