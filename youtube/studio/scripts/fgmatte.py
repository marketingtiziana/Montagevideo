# subject matte for frame 212: RVM warmed on 200..212, + luminance difference vs clean window plate bold2, + desk/mic below desk top
import cv2, numpy as np, onnxruntime as ort
S='/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
sess=ort.InferenceSession(S+'bg/rvm.onnx',providers=['CPUExecutionProvider'])
rec=[np.zeros((1,1,1,1),np.float32)]*4
def matte(fr,dr):
    global rec
    src=(fr[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None]
    o=sess.run(None,{'src':src,'r1i':rec[0],'r2i':rec[1],'r3i':rec[2],'r4i':rec[3],'downsample_ratio':np.array([dr],np.float32)})
    rec=o[2:6]; return o[1][0,0]
c=cv2.VideoCapture(S+'yt/raw15.mov')
for i in range(213):
    ok,f=c.read()
    if i>=190: a=matte(f,.5)
cv2.imwrite(S+'studio/a_rvm.png',(a*255).astype(np.uint8))
