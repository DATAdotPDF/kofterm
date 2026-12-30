import wave,numpy as np
for n in ('pandeiro','sobe','vuum','carimbo','baque'):
    w=wave.open(f'audio/sfx/{n}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float); a=a.reshape(-1,w.getnchannels())[:,0]; R=w.getframerate(); k=int(R*.01); e=np.sqrt(np.convolve(a*a,np.ones(k)/k,'same')); print(n,'dura %.2f'%(len(a)/R),'pico %.3f s'%(e.argmax()/R))
