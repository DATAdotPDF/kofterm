# mesma regua da referencia: velocidade do topo do corpo (alturas por segundo), tempo quase parado, tempo rapido
import json,math,sys
def topo(q):
    h=2.7*q['am']; t=math.radians(q['lado']) or 1e-6; f=math.radians(q['frente']) or 1e-6; x=h/t*(1-math.cos(t)); z=h/t*math.sin(t); y=-z/f*(1-math.cos(f)); z=z/f*math.sin(f); r=math.radians(q.get('ry',0)); x,z=x*math.cos(r)+z*math.sin(r),z*math.cos(r)-x*math.sin(r); a=math.radians(q['yaw']); return q['x']+x*math.cos(a)-y*math.sin(a),q['y']+x*math.sin(a)+y*math.cos(a),q['z']+z
for n in sys.argv[1:]:
    E=json.load(open(n)); P=[topo(q) for q in E]; v=[math.dist(a,b)*30/2.7 for a,b in zip(P,P[1:])]; s=sorted(v); pk=s[int(.995*len(s))]; print('%-20s pico %.1f alturas/s | mediana %.2f | quase parado %d%% | rapido %d%% | corpo de %.2f a %.2f | inclina ate %d graus'%(n,pk,s[len(s)//2],100*sum(x<.15 for x in v)/len(v),100*sum(x>1.2 for x in v)/len(v),min(q['am'] for q in E),max(q['am'] for q in E),max(abs(q['lado'])+abs(q.get('ry',0)) for q in E)))
