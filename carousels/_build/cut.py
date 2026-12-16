import sys,time
from rembg import remove,new_session
from PIL import Image
model=sys.argv[1]; out=sys.argv[2]
s=new_session(model)
for f in sys.argv[3:]:
    t=time.time()
    im=Image.open(f).convert('RGB')
    r=remove(im,session=s,post_process_mask=False)
    name=f.split('/')[-1]
    r.save(f'{out}/{name}'); print(name,round(time.time()-t,1),flush=True)
