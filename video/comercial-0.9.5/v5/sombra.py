# sombra redonda no chao (estilo N64): projeta a posicao do KOFI na tela -> v5/sombra.js
import json,math
E=json.load(open('v5/poses.json')); C=(0,-12.4,3.0); d=(0,12.4,-.7); n=math.hypot(*d); fy,fz=d[1]/n,d[2]/n; F=1920*40/36; W=2.0
def P(x,y,z): Y,Z=y-C[1],z-C[2]; p=Y*fy+Z*fz; return 960+F*x/p,540-F*(-Y*fz+Z*fy)/p
S=[]
for q in E:
    x,y,z=q['x'],q['y'],max(0,q['z']); r=W*.86*q['am']**-.5*(1-.35*min(1,z/2.5)); a,b=P(x,y,0),P(x+r,y,0); c,e=P(x,y-.25-r*.95,0),P(x,y+r*.95,0)
    S.append([round(a[0]),round((c[1]+e[1])/2),round(b[0]-a[0]),round((c[1]-e[1])/2),round(.88*(1-.6*min(1,z/2.5)),2)])
open('v5/sombra.js','w').write('const SB='+json.dumps(S,separators=(',',':'))); print(len(S),S[1236],S[2040],S[2920])
