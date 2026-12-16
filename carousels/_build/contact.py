import sys,glob
from PIL import Image,ImageDraw,ImageFont
d=sys.argv[1]; out=sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 4
fs=sorted(glob.glob(d+'/slide-*.png')); W,H=432,540; g=16
s=Image.new('RGB',(cols*W+(cols+1)*g,((len(fs)+cols-1)//cols)*(H+g)+g),(255,255,255))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS); s.paste(im,(g+(i%cols)*(W+g),g+(i//cols)*(H+g)))
s.save(out)
