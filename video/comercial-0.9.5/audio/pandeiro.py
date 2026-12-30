# tapa de pandeiro sintetizado: couro grave + estalo + platinelas
import numpy as np,wave
R=48000; n=int(.42*R); t=np.arange(n)/R; g=np.random.default_rng(7)
couro=np.sin(2*np.pi*(118*t+38*(1-np.exp(-t*34))/34*2))*np.exp(-t*20)*.8
w=g.standard_normal(n); w=np.convolve(w,[1,-1],'same'); estalo=w*np.exp(-t*150)*.45
plat=sum(np.sin(2*np.pi*f*t+g.random()*6.3) for f in (5230,6170,7340,8210,9480,10650))*.05*(np.exp(-t*17)+.5*np.exp(-((t-.055)/.012)**2))+w*np.exp(-t*24)*.06
s=couro+estalo+plat; s*=np.minimum(1,t*2500)*np.minimum(1,(t[-1]-t)/.05); s=s/abs(s).max()*.85
with wave.open('audio/sfx/pandeiro.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes((s*32767).astype('<i2').tobytes())
