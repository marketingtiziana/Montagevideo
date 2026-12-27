import sys,glob,subprocess,numpy as np,soundfile as sf,sherpa_onnx
from plan import *
VID=len(sys.argv)>1
if 1:
    z='models/sherpa-onnx-whisper-turbo/turbo-'
    R=sherpa_onnx.OfflineRecognizer.from_whisper(z+'encoder.int8.onnx',z+'decoder.int8.onnx',z+'tokens.txt',language='fr',num_threads=4)
    for i in (map(int,sys.argv[2:]) if VID else range(1,15)):
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',glob.glob(f'out/{i:02d}_*.mp4')[0] if VID else f'tmp/{i}.wav','-ac','1','-ar','16000',f'tmp/{i}_16.wav']);x,_=sf.read(f'tmp/{i}_16.wav',dtype='float32');x=np.concatenate([np.zeros(12800,'f'),x,np.zeros(12800,'f')])
        s=R.create_stream();s.set_option('max_tokens_per_second','12');s.accept_waveform(16000,x);R.decode_stream(s)
        print(f'\n{i} ENT:',s.result.text,'\n   ATT:',' | '.join(EDL[str(i)]['p']))
