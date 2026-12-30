# arranhao de disco feito com a propria musica: a agulha freia, volta, avanca e e arrancada
import wave,sys,numpy as np
w=wave.open('audio/ref/chorin48.wav'); R=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)/32768.; X=float(sys.argv[1]); d=.62; n=int(d*R); u=np.arange(n)/R
v=np.interp(u,[0,.05,.10,.17,.24,.31,.38,.46,.54,.62],[1,.2,-2.6,-3.2,-.4,2.9,2.2,-2.4,-.7,0]); p=X+np.cumsum(v)/R; i=np.clip(p*R,0,len(x)-2); k=i.astype(int); f=(i-k)[:,None]; y=x[k]*(1-f)+x[k+1]*f
rn=np.random.RandomState(2).randn(n); rn=np.convolve(rn,np.ones(3)/3,'same')-np.convolve(rn,np.ones(25)/25,'same'); g=np.minimum(1,abs(v)/2.6); y=y*(.35+.65*g[:,None])*1.25+(rn*g**1.5*.16)[:,None]; y*=(np.minimum(1,(d-u)/.05))[:,None]
q=int(.05*R); y[-q-int(.02*R):-int(.02*R)]+=(np.random.RandomState(3).randn(q)*np.exp(-np.arange(q)/(.008*R))*.35)[:,None]      # agulha saindo do disco
o=wave.open('audio/sfx/arranha.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(R); o.writeframes((np.clip(y/abs(y).max()*.85,-1,1)*32767).astype(np.int16).tobytes()); o.close(); print('arranhao',round(d,2),'s')
