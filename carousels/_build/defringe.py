import sys,numpy as np
from PIL import Image
from pymatting import estimate_foreground_ml
src,cut,out=sys.argv[1:4]
im=np.asarray(Image.open(src).convert('RGB')).astype(np.float64)/255
a=np.asarray(Image.open(cut).getchannel('A')).astype(np.float64)/255
# choke the alpha slightly to remove 1px background rim
a=np.clip((a-0.12)/0.88,0,1)
# downscale for speed
H,W=a.shape; s=0.5
ims=np.asarray(Image.fromarray((im*255).astype(np.uint8)).resize((int(W*s),int(H*s)),Image.LANCZOS)).astype(np.float64)/255
as_=np.asarray(Image.fromarray((a*255).astype(np.uint8)).resize((int(W*s),int(H*s)),Image.LANCZOS)).astype(np.float64)/255
fg=estimate_foreground_ml(ims,as_)
fgU=np.asarray(Image.fromarray((np.clip(fg,0,1)*255).astype(np.uint8)).resize((W,H),Image.LANCZOS)).astype(np.float64)/255
# keep original pixels where solid, decontaminated where semi-transparent
w=np.clip((a-0.85)/0.15,0,1)[...,None]
col=im*w+fgU*(1-w)
rgba=np.dstack([col,a]); Image.fromarray((rgba*255).round().astype(np.uint8),'RGBA').save(out)
