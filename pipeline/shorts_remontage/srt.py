from render import *
def tc(t): m=round(t*1000);return f"{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}"
import sys
for i in range(1,15):
    p=plan(i);c=chunks(p);L=[]
    for k,x in enumerate(c):
        e=min(x[-1][2]+.45,c[k+1][0][1] if k+1<len(c) else p['dur']);L.append(f"{k+1}\n{tc(x[0][1])} --> {tc(e)}\n{' '.join(w[0] for w in x)}\n")
    open(f"{sys.argv[1]}/{i:02d}_{p['slug']}.srt",'w').write('\n'.join(L))
