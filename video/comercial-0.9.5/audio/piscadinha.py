# sons do rascunho 4: piscadinha (dois sininhos que sobem) e o estalo das sobrancelhas
import numpy as np,wave
R=48000
def grava(n,s):
    s=s/abs(s).max()*.8
    with wave.open(f'audio/sfx/{n}.wav','wb') as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes((s*32767).astype('<i2').tobytes())
def sino(f,d,k): t=np.arange(int(d*R))/R; return (np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*18)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*40))*np.exp(-t*k)*np.minimum(1,t*1500)
s=np.zeros(int(.62*R)); a=sino(1568,.30,16); b=sino(2349,.52,9); s[:len(a)]+=a*.7; i=int(.075*R); s[i:i+len(b)]+=b; s*=np.minimum(1,(len(s)-np.arange(len(s)))/2400); grava('pisca',s)
t=np.arange(int(.13*R))/R; f=420+900*(t/.13)**.7; grava('sobra',np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*t/.13)**.8)
