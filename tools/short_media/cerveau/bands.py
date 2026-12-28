from PIL import Image,ImageDraw
import json,sys
# name: (src, crop x0,y0 (w=1500,h=1320), highlight rects in IMAGE coords)
SPEC={
 'A_eur':('cap/eur14.jpg',600,960,[(1780,1604,2080,1644),(650,1644,892,1684)]),
 'B_suf':('cap/b_suffit.jpg',620,960,[(644,1596,2012,1644)]),
 'B_abs':('cap/b_absolu.jpg',620,860,[(644,1476,2112,1524),(644,1524,744,1572)]),
 'C_tva':('cap/tva_seuil.jpg',620,1000,[(1414,1594,2112,1642),(644,1642,1095,1690)]),
}
out={}
for k,(f,x0,y0,hl) in SPEC.items():
    im=Image.open(f).convert('RGB').crop((x0,y0,x0+1500,y0+1320)).resize((1000,880),Image.LANCZOS)
    im.save(f'b_{k}.jpg',quality=90)
    s=1000/1500; H=[(round((a-x0)*s),round((b-y0)*s),round((c-x0)*s),round((d-y0)*s)) for a,b,c,d in hl]
    out[k]=H
    v=im.copy(); dr=ImageDraw.Draw(v,'RGBA')
    for r in H: dr.rectangle(r,fill=(169,159,255,110))
    v.save(f'prev/chk_{k}.jpg')
json.dump(out,open('bands.json','w')); print(out)
