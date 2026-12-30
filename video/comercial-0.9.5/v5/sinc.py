import subprocess,numpy as np
def le(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-map','0:a:0','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32)
a,b=le('v5/soma.wav'),le('final/kofterm_0.9.5_nova_formula.mp4'); n=min(len(a),len(b)); c=np.fft.irfft(np.fft.rfft(b[:n],2*n)*np.conj(np.fft.rfft(a[:n],2*n))); k=c.argmax(); k=k-2*n if k>n else k; print('atraso do audio %.1f ms'%(k/8))
