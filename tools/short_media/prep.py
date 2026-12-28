import json,sys
from PIL import Image
S=sys.argv[1]; G=S+'/gfx/'
# ---------- bandes 1000x880 ----------
def band(src,box,out,scale_src=1):
    im=Image.open(G+src).convert('RGB'); b=[int(v*scale_src) for v in box]
    im.crop(b).resize((1000,880),Image.LANCZOS).save(G+out,quality=90)
band('eurlex.jpg',(150,520,1050,1312),'b_eurlex.jpg',2)
band('impots.jpg',(80,380,1000,1190),'b_impots.jpg',2)
k=200/72
band('cdc-003.jpg',(20,330,560,805),'b_cdc.jpg',k)
band('carf-1.jpg',(40,150,560,607.6),'b_carf.jpg',k)
im=Image.open(S+'/assets/berlaymont.jpg').convert('RGB'); print('berl',im.size)
# ---------- cartes ----------
C=json.load(open(S+'/countries.json'))
EU=['Austria','Belgium','Bulgaria','Croatia','Cyprus','Czechia','Denmark','Estonia','Finland','France','Germany','Greece','Hungary','Ireland','Italy','Latvia','Lithuania','Luxembourg','Malta','Netherlands','Poland','Portugal','Romania','Slovakia','Slovenia','Spain','Sweden']
miss=[n for n in EU if n not in C]; print('EU missing',miss)
# Europe: bbox lon -10..32, lat 26..74 -> 1080x1920 frame
def eu_xy(lon,lat): return ((lon+10)/42*1080,(74-lat)/48*1920)
def rings(g):
    if g['type']=='Polygon': return g['coordinates']
    return [r for p in g['coordinates'] for r in p]
def simplify(pts,tol=1.6):
    out=[pts[0]]
    for p in pts[1:]:
        if abs(p[0]-out[-1][0])+abs(p[1]-out[-1][1])>=tol: out.append(p)
    return out
paths=[]
for n in EU:
    ds=[]
    for r in rings(C[n]['g']):
        pts=[eu_xy(*q) for q in r if -14<q[0]<36 and 26<q[1]<74]   # pas d'outre-mer
        if len(pts)<4: continue
        pts=simplify(pts)
        if len(pts)<4: continue
        xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
        if (max(xs)-min(xs))*(max(ys)-min(ys))<40: continue
        ds.append('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+' Z')
    lon,lat=C[n]['c']; paths.append(dict(n=n,d=' '.join(ds),cx=eu_xy(lon,lat)[0]))
paths.sort(key=lambda p:p['cx'])
# Monde : lon -170..180, lat -56..78 -> 5016x1920
def w_xy(lon,lat): return ((lon+170)/350*5016,(78-lat)/134*1920)
J={2027:"Austria,Belgium,Brazil,Bulgaria,Cayman Islands,Chile,Colombia,Croatia,Czechia,Denmark,Estonia,Faroe Islands,Finland,France,Germany,Greece,Guernsey,Hungary,Iceland,Indonesia,Ireland,Isle of Man,Italy,Japan,Jersey,Kazakhstan,Korea,Latvia,Liechtenstein,Lithuania,Luxembourg,Malta,Netherlands,New Zealand,Norway,Poland,Portugal,Romania,San Marino,Slovak Republic,Slovenia,South Africa,Spain,Sweden,Uganda,United Kingdom",
2028:"Australia,Bahamas,Bahrain,Barbados,Belize,Bermuda,British Virgin Islands,Canada,Costa Rica,Cyprus,Gibraltar,Hong Kong,Israel,Kenya,Malaysia,Mauritius,Mongolia,Nigeria,Panama,Philippines,Saint Vincent and the Grenadines,Seychelles,Singapore,Switzerland,Thailand,Türkiye,United Arab Emirates,Viet Nam",
2029:"Argentina,Armenia,Azerbaijan,Mexico,United States"}
ALIAS={'Cayman Islands':'Cayman Is.','Faroe Islands':'Faeroe Is.','Korea':'South Korea','Slovak Republic':'Slovakia','Bahamas':'Bahamas','British Virgin Islands':'British Virgin Is.','Hong Kong':'Hong Kong','Saint Vincent and the Grenadines':'St. Vin. and Gren.','Türkiye':'Turkey','Viet Nam':'Vietnam','United States':'United States of America'}
MAN={'Gibraltar':(-5.35,36.14),'Guernsey':(-2.58,49.45),'Jersey':(-2.13,49.21),'San Marino':(12.46,43.94),'Bermuda':(-64.75,32.3),'Liechtenstein':(9.55,47.16),'Isle of Man':(-4.53,54.23),'Malta':(14.4,35.9),'Faroe Islands':(-6.9,62.0),'Cayman Islands':(-81.2,19.3),'British Virgin Islands':(-64.6,18.4),'Hong Kong':(114.17,22.32),'Saint Vincent and the Grenadines':(-61.2,13.25),'Seychelles':(55.45,-4.62),'Mauritius':(57.55,-20.25),'Singapore':(103.82,1.35),'Bahrain':(50.55,26.07),'Barbados':(-59.55,13.17)}
dots=[];nf=[]
for y,s in J.items():
    for n in s.split(','):
        if n in MAN: lon,lat=MAN[n]
        else:
            k2=ALIAS.get(n,n)
            if k2 not in C: nf.append(n); continue
            lon,lat=C[k2]['c']
        x,yy=w_xy(lon,lat); dots.append(dict(n=n,y=y,x=round(x,1),py=round(yy,1),lon=lon))
print('not found',nf,'dots',len(dots))
json.dump(dict(eu=paths,dots=dots,uae=w_xy(54.3,23.9)),open(G+'geo_data.json','w'))
