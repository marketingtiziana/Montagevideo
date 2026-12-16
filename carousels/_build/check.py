import sys
from PIL import Image
f=sys.argv[1]; o=sys.argv[2]
im=Image.open(f); W,H=im.size
bg=Image.new('RGBA',im.size,(225,168,139,255)); bg.alpha_composite(im)
full=bg.convert('RGB').resize((W//6,H//6))
# zoom crop around head/hair edges
bb=im.getchannel('A').getbbox()
crop=bg.crop((bb[0],bb[1],bb[0]+(bb[2]-bb[0]),bb[1]+int((bb[2]-bb[0])*0.9))).convert('RGB')
crop.thumbnail((900,900))
sheet=Image.new('RGB',(full.width+crop.width,max(full.height,crop.height)),'white')
sheet.paste(full,(0,0)); sheet.paste(crop,(full.width,0)); sheet.save(o)
