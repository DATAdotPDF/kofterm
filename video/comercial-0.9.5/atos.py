# DIRECAO DO KOFI, versao 4. Ele e OBSERVADOR: o fato acontece, o olhar vai primeiro, o corpo vem depois (envergar, torcer, recuar, chegar perto).
# Os olhos sao presos ao corpo e as duas palpebras fazem sempre a mesma coisa. Quase nao fala.
# O filme e um passeio continuo para a DIREITA: no fim da cena ele sai pulando com a camera, e chega pulando na seguinte.
import json,math,os
import grade
D=os.path.dirname(os.path.abspath(__file__)); FPS=30; TP=10; PASSO_CAM=20.0; PX=172.0; LADO=-3.6      # 10 quadros de viagem para cada lado do corte
FALAS={'13':[(4.35,'tchau',0)]}
SEM_ENTRADA=SEM_SAIDA=set(map(str,range(1,14))); LUGAR={'3':-2.2}
EM=dict(normal=(.04,.06,0,1),alegre=(.02,.30,0,1.06),susto=(0,0,0,.66),desconfiado=(.40,.22,0,.96),bravo=(.34,.10,-14,.94),sono=(.97,.10,0,1),curioso=(0,.08,4,1.12),orgulho=(.26,.32,3,1.03),triste=(.20,.04,14,1.12))
cl=lambda x,a=0,b=1:max(a,min(b,x)); sm=lambda x:(lambda t:t*t*(3-2*t))(cl(x)); el=lambda t,f,d:0 if t<0 else math.exp(-d*t)*math.cos(2*math.pi*f*t)
# o = ponto da tela para onde ele olha (px) ou 'cam'. lado>0 enverga para a direita. torce = torcao do corpo.
R=dict(o=(1700,420),yaw=36,frente=5,lado=5,torce=0,am=1,em='alegre')                # correndo com a camera
P=lambda t,o=None,**k:(t,dict(k,**({'o':o} if o else {})))
# Poucas poses, cada uma com uma ideia so, e tempo parado nela (estudo da referencia: ataque rapido, volta lenta, corpo num arco unico).
# Poucas poses, cada uma com uma ideia so. Nos planos de reacao ele olha para a DIREITA (onde a cartela acabou de aparecer) e so depois reage.
DIR=(1750,430)
ATOS={
'1':dict(ch=[P(0,'cam',em='susto',am=1.12),P(.43,em='sono',am=.92,frente=4),P(1.05,'cam',em='normal',am=1,frente=0),P(1.75,'cam',em='alegre',am=1.05,frente=-4)],pulos=[(1.95,.36,.32)]),
'2':dict(ch=[P(0,(900,900),em='sono',am=.86,frente=8,lado=11,yaw=6),P(2.44,'cam',em='susto',yaw=0,lado=-6,frente=-10,am=1.12),P(2.92,'cam',em='alegre',lado=0,frente=0,am=1.04)],pulos=[(2.46,.36,.55)],ronca=2.4),
'3':dict(ch=[P(0,(760,170),em='curioso',yaw=8,lado=-5,frente=-6),P(1.00,(1000,250),yaw=18,lado=2),P(1.45,(1330,560),yaw=26,lado=14,frente=6),P(2.68,(1330,560),em='susto',lado=-15,frente=-7,am=1.06),P(3.12,'cam',em='alegre',yaw=6,lado=0,frente=2,am=1)]),
'5':dict(ch=[P(0,'cam',em='normal'),P(.55,(960,-80),em='susto',lado=0,frente=-10),P(.98,(500,200),em='bravo',lado=-16,torce=12,frente=6,am=.88),P(1.75,(1400,200),lado=16,torce=-12,am=.86),P(2.45,(960,120),lado=0,torce=0,frente=10,am=.82),P(2.92,'cam',em='orgulho',frente=-4,am=1.09)]),
'8':dict(ch=[P(0,'cam',em='curioso',yaw=4),P(.50,DIR,em='desconfiado',yaw=22,lado=13,frente=7),P(3.30,DIR,em='susto',yaw=20,lado=-14,frente=-9,am=1.10),P(3.78,'cam',em='alegre',yaw=4,lado=0,frente=0,am=1.04)],pulos=[(3.86,.34,.38)]),
'9':dict(ch=[P(0,DIR,em='curioso',yaw=20,lado=10,frente=4),P(3.66,'cam',em='susto',yaw=2,lado=0,frente=-5,am=1.05),P(4.02,'cam',em='alegre',frente=10)]),
'10':dict(ch=[P(0,DIR,em='curioso',yaw=24,lado=13,frente=6),P(5.42,DIR,em='alegre',yaw=16,lado=0,frente=-6,am=1.06),P(6.05,'cam',yaw=2,am=1)],pulos=[(5.50,.36,.50)]),
'11':dict(ch=[P(0,(1700,520),em='curioso',yaw=24,lado=14,frente=8),P(6.02,'cam',em='orgulho',yaw=2,lado=0,frente=0,am=1.04)],sim=[(6.12,.6)]),
'13':dict(ch=[P(0,DIR,em='alegre',yaw=16,lado=4),P(.80,(960,60),yaw=0,lado=0,frente=-8,am=1.03),P(1.90,(420,920),em='curioso',yaw=-16,lado=-11,frente=5),P(2.50,(960,940),yaw=0,lado=0,frente=11,am=.95),P(3.10,(1500,900),yaw=18,lado=11,frente=5,am=1),P(4.10,'cam',em='alegre',yaw=0,lado=0,frente=0,am=1.05)],bate=(4.9,6.9))}
SIL=json.load(open(D+'/audio/kofi/silabas.json')); BT=60/105.5
def camx(c,f):   # viagem da camera: acelera ate o corte e desacelera depois dele. O mundo se repete a cada 40, entao o corte some
    N=grade.QUADROS[c]
    if c not in SEM_ENTRADA and f<TP: return -PASSO_CAM*(1-f/TP)**3
    if c not in SEM_SAIDA and f>N-TP: return PASSO_CAM*((f-(N-TP))/TP)**3
    return 0.
def corre(c,f):  # 0 a 1: quanto ele esta pulando junto com a viagem
    N=grade.QUADROS[c]; a=0 if c in SEM_ENTRADA else 1-sm((f-6)/9); b=0 if c in SEM_SAIDA else sm((f-(N-15))/6); return max(a,b)
def lugar(c,f): return LUGAR.get(c,0.)
MOLA=dict(yaw=(8.5,.86),frente=(8,.70),lado=(7.6,.68),torce=(7.5,.70),am=(11,.55),lx=(30,1.0),ly=(30,1.0))
def ensaia(c):   # calcula a cena inteira com molas: nada comeca nem para de repente
    a=ATOS[c]; N=grade.QUADROS[c]; ch=a['ch']; ini=dict(R) if c not in SEM_ENTRADA else dict(yaw=0,frente=0,lado=0,torce=0,am=1,em='normal',o='cam')
    alvo=dict(ini,**({} if c not in SEM_ENTRADA else ch[0][1])); 
    if c not in SEM_ENTRADA: pass
    est={k:[0.,0.] for k in MOLA}; est['am'][0]=1.; alvo=dict(dict(yaw=0,frente=0,lado=0,torce=0,am=1,em='normal',o='cam'),**ch[0][1])
    for k in('yaw','frente','lado','torce','am'): est[k][0]=alvo[k]
    em=list(EM[alvo['em']]); fila=list(ch if c not in SEM_ENTRADA else ch[1:]); out=[]; ult=0.; pis=[]; prim=True; t_sai=(N-15)/FPS if c not in SEM_SAIDA else 1e9
    for f in range(N):
        t=f/FPS
        while fila and fila[0][0]<=t+1e-6 and t<t_sai:
            k=fila.pop(0)[1]
            if 'o' in k and k.get('em')!='susto' and alvo['o']!=k['o'] and t-ult>1.5 and alvo['em']!='sono' and k.get('em')!='sono':
                o1,o2=[(960,480) if q=='cam' else q for q in(alvo['o'],k['o'])]
                if abs(o1[0]-o2[0])+abs(o1[1]-o2[1])>330: pis.append(t); ult=t
            alvo.update(k)
        if t>=t_sai: alvo.update(R)
        if t-ult>2.9 and alvo['em'] not in('susto','sono') and t<t_sai-.3: pis.append(t); ult=t
        x=lugar(c,f); kx=960+x*PX; yaw=est['yaw'][0]
        if alvo['o']=='cam': lx,ly=-yaw/42,.05
        else: lx=(alvo['o'][0]-kx)/900-yaw/62; ly=(390-alvo['o'][1])/560
        tg=dict(alvo,lx=cl(lx,-.95,.95),ly=cl(ly,-.8,.8)); atraso=.09
        for k,(w,z) in MOLA.items():
            if alvo['em']=='susto' and k in('lado','frente','am'): w,z=w*2.0,.72        # susto: chega rapido ao extremo e segura
            for _ in range(4): p,v=est[k]; v+=(w*w*(tg[k]-p)-2*z*w*v)/120; est[k]=[p+v/120,v]
        em=[m+(n-m)*.36 for m,n in zip(em,EM[alvo['em']])]; am=est['am'][0]+.014*math.sin(2*math.pi*t/1.7); z=0
        vira=abs(est['yaw'][1])+abs(est['lado'][1])*1.5; am-=min(.07,vira*.00045)                     # encolhe um pouco enquanto vira
        for t0,d,h in a.get('pulos',[]):
            u=t-t0
            if -.22<u<0: am*=1-.26*sm((u+.22)/.15)*(1 if u<-.05 else -u/.05)
            if 0<=u<d: q=u/d; z+=4*h*q*(1-q); am*=1.02+.12*abs(1-2*q)**1.4
            if d<=u<d+.7: am*=1-.20*el(u-d,2.3,6.5)
        if c=='1': 
            if t<.42: z=8.5*(1-(t/.42)**2); am=1.16
            else: am-=.34*el(t-.42,2.3,5.5)
        if 'ronca' in a and t<a['ronca']: am+=.055*math.sin(t*2.7); est['lado'][0]+=.012*math.sin(t*2.7)
        if 'bate' in a: b0,b1=a['bate']; q=sm((t-b0)/.3)*sm((b1-t)/.3); am+=q*.055*math.cos(2*math.pi*(grade.INI[int(c)-1]+t)/BT)
        fr=est['frente'][0]; vivo=(1-corre(c,f)); balanco=vivo*1.6*math.sin(2*math.pi*t/2.9+int(c)); fr+=vivo*1.1*math.sin(2*math.pi*t/2.1+1)      # peso do corpo trocando devagar
        for t0,d in a.get('sim',[]): u=(t-t0)/d; fr+=8*math.sin(2*math.pi*u*2)*math.sin(math.pi*u) if 0<u<1 else 0
        r=corre(c,f)
        if r>0:   # pulinho de corrida, com a mesma fase dos dois lados do corte
            q=((grade.Q[int(c)-1]+f)%9)/9; z+=r*.62*max(0,math.sin(math.pi*cl((q-.12)/.76))); am*=1+r*(-.17*math.exp(-((q if q<.5 else 1-q)/.10)**2)+.07*math.sin(math.pi*q))
        for t0,n,_ in FALAS.get(c,[]):
            for s0,d,g in SIL[n]:
                u=(t-t0-s0)/d
                if 0<=u<1: am+=g*.09*math.sin(math.pi*u)
        pc=max([0]+[1-abs(t-q-.075)/.085 for q in pis if q-.01<=t<=q+.16]); pc=sm(pc)
        out.append(dict(x=x,y=0,z=z,yaw=est['yaw'][0],frente=fr,lado=est['lado'][0]+balanco,torce=est['torce'][0],am=cl(am,.62,1.30),olhar=(est['lx'][0],est['ly'][0]),olho=1.0,pU=em[0],pL=em[1],tilt=em[2],pup=em[3],pisca=pc))
    return out
