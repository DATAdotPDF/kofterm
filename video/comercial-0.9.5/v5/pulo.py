import subprocess,numpy as np
w,h=160,90; b=subprocess.run(['ffmpeg','-v','error','-framerate','30','-i','v5/f/%04d.jpg','-vf',f'scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(b,np.uint8).reshape(-1,h,w).astype(float); d1=abs(a[1:]-a[:-1]).mean((1,2)); d2=abs(a[2:]-a[:-2]).mean((1,2)); r=np.minimum(d1[:-1],d1[1:])/(d2+.6)
print(len(a),'quadros; solitarios:',[(int(i)+1,round(float(r[i]),1)) for i in np.where((r>1.5)&(np.minimum(d1[:-1],d1[1:])>1.5))[0]]); print('escuros',[int(i) for i in np.where(a.mean((1,2))<8)[0]][:20]); print('repetidos em sequencia',int((d1<.001).sum()))
