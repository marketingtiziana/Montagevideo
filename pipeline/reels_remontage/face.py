import cv2,subprocess,numpy as np,json
# visage de Tiziana, 2 i/s, moitié gauche à 960x1080
from concurrent.futures import ThreadPoolExecutor
def run(se):
    i=se;s=0;W,H=960,540
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',f'rush/{i}.mp4','-vf',f'fps=2,scale={W}:{H}:flags=area','-pix_fmt','bgr24','-f','rawvideo','-threads','1','-'],stdout=subprocess.PIPE)
    d=cv2.FaceDetectorYN.create('models/yunet.onnx','',(W,H),0.6);o=[];k=0
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        _,f=d.detect(np.frombuffer(b,np.uint8).reshape(H,W,3))
        if f is not None:
            f=max(f,key=lambda x:x[2]);o.append([s+k/2,*(float(v*2) for v in f[:4])])
        k+=1
    return o
cv2.setNumThreads(1)
import os
I=[k for k in sorted(json.load(open('ref.json')))]
with ThreadPoolExecutor(4) as x: res=dict(zip(I,x.map(run,I)))
json.dump(res,open('faces.json','w'))
for i,r in res.items():
    a=np.array(r);print(i,len(a),'cx',np.round(np.percentile(a[:,1]+a[:,3]/2,[2,50,98])),'cy',np.round(np.percentile(a[:,2]+a[:,4]/2,[2,50,98])),'h',np.median(a[:,4]).round())
