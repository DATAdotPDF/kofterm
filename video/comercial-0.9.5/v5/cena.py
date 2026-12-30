# VERSAO 5: uma tomada so, 1:44. KOFI e a placa dividem o quadro. Tempos em segundos sobre a guia de audio.
import json,math,os,sys
FPS=30; END=103.74; NQ=round(END*FPS); PX=172.; CAM=12.4
EM=dict(normal=(.04,.06,0,1),alegre=(.02,.30,0,1.06),susto=(0,0,0,.66),desconfiado=(.40,.22,0,.96),bravo=(.34,.10,-14,.94),sono=(.97,.10,0,1),curioso=(0,.08,4,1.12),orgulho=(.26,.32,3,1.03),triste=(.20,.04,14,1.12),maroto=(.30,.36,4,1.08))
cl=lambda x,a=0,b=1:max(a,min(b,x)); sm=lambda x:(lambda t:t*t*(3-2*t))(cl(x)); el=lambda t,f,d:0 if t<0 else math.exp(-d*t)*math.cos(2*math.pi*f*t)
PL=(1277,455)      # centro da placa na tela
# REGRA: enquanto houver placa, yaw fica entre 6 e 34 (corpo voltado para o assunto, que esta a direita). O olhar so tem dois destinos: a tela ou quem assiste.
P=lambda t,o=None,**k:(t,dict(k,**({'o':o} if o else {})))
CH=[ # ---- 1 dormindo; a tela esbarra duas vezes; acende; "take"; disfarca para nos
P(0,(1000,800),em='sono',am=.84,frente=8,lado=8,yaw=12,ry=0),P(2.80,lado=-22,torce=-8,ry=-8),P(3.35,yaw=8,lado=10,torce=0,ry=0,am=.82),P(5.72,lado=-24,ry=-12,am=.90),P(6.20,lado=-6,yaw=8,ry=0,am=.80),
P(8.46,PL,em='susto',yaw=16,lado=-14,frente=-12,am=1.10,ry=-6),P(9.30,PL,em='curioso',yaw=28,lado=20,frente=6,am=1,ry=0),P(10.33,PL,em='susto',lado=-20,frente=-8,ry=-7),P(11.0,PL,em='curioso',lado=12,frente=3,ry=0),P(11.95,'cam',em='maroto',yaw=12,lado=4,frente=0,am=.98,ry=6),
P(13.52,PL,em='curioso',yaw=28,lado=16,ry=0),P(14.3,'cam',em='orgulho',yaw=10,lado=0,frente=-12,am=1.14),P(17.2,PL,em='curioso',yaw=24,lado=8,frente=0,am=1),
# ---- 2 senha: acompanha os asteriscos, espia o cofre, porta no nariz, olha para nos
P(17.85,(1000,250),yaw=26,lado=10,frente=-4),P(18.75,(1050,240),lado=-6,frente=-8,am=1.10),P(19.55,(1230,540),yaw=30,lado=16,frente=8,am=1),P(20.75,(1260,540),lado=27,frente=13,am=1.08,ry=6),P(22.36,(1260,530),em='susto',lado=-26,frente=-14,am=.90,ry=-10),
P(23.00,'cam',em='desconfiado',yaw=14,lado=2,frente=0,am=1.02,ry=0),P(23.50,PL,em='alegre',yaw=26,lado=14),P(24.05,'cam',em='maroto',yaw=12,lado=4,ry=5),
# ---- 3 empurrao: arma, bate; a placa vira; espera o Enter
P(26.70,(1000,560),em='bravo',yaw=32,lado=-24,frente=-6,am=.80,ry=-10),P(27.40,(1000,560),lado=30,frente=6,am=1.10,ry=9),P(27.78,PL,em='susto',lado=-20,frente=-8,ry=-6),P(28.45,(1150,330),em='curioso',yaw=28,lado=16,frente=4,ry=0,am=1),
P(34.45,'cam',em='maroto',yaw=14,lado=4,ry=6),P(35.05,(960,660),em='curioso',yaw=30,lado=26,frente=14,am=.90,ry=0),P(36.10,(960,640),em='susto',lado=-24,frente=-12,am=1.10,ry=-8),P(36.85,(1450,420),em='alegre',yaw=26,lado=14,frente=2,am=1,ry=0),P(38.2,'cam',em='orgulho',yaw=12,lado=4,frente=-6,am=1.06),P(39.4,(1450,420),em='curioso',yaw=26,lado=12,frente=0,am=1),
# ---- 4 tranco: se encolhe, e jogado de um lado para o outro, achata, explode para cima
P(40.50,(900,150),em='susto',yaw=20,lado=-10,frente=-12),P(41.20,(800,200),em='bravo',lado=-28,torce=16,frente=8,am=.84,ry=-13),P(41.85,(800,200),lado=28,torce=-16,am=.82,ry=12),P(42.50,(800,200),lado=-27,torce=16,am=.80,ry=-12),P(43.15,(800,200),lado=26,torce=-16,am=.80,ry=11),P(43.70,(760,150),lado=0,torce=0,frente=12,am=.62,ry=0),
P(44.55,PL,em='orgulho',yaw=16,frente=-12,am=1.24),P(45.45,'cam',em='maroto',yaw=12,lado=4,frente=2,am=.98,ry=7),
# ---- 5 explica: chega perto da tela, fala para nos, aponta com o corpo, confere se entendemos
P(47.05,PL,em='curioso',yaw=28,lado=16,ry=0,am=1),P(47.80,'cam',em='alegre',yaw=12,lado=6,frente=4,am=1.05),P(48.35,(1150,300),em='curioso',yaw=32,lado=28,frente=6,ry=7),P(48.85,'cam',em='alegre',yaw=12,lado=4,frente=2,ry=0),P(49.45,(1250,300),em='curioso',yaw=32,lado=26,frente=4,ry=6),P(50.15,(1350,480),lado=22,frente=10,ry=4),P(50.80,'cam',em='orgulho',yaw=12,lado=2,frente=-6,ry=0,am=1.08),
P(55.60,PL,em='alegre',yaw=24,lado=10,frente=0,am=1),
# ---- 6 offline e KOF: presta atencao, depois exibe a bandeirinha
P(56.60,PL,em='curioso',yaw=28,lado=16,frente=3),P(60.30,'cam',em='alegre',yaw=12,lado=0,frente=-8,am=1.10),P(61.35,PL,em='orgulho',yaw=24,lado=10,frente=-4,am=1.04),P(61.95,'cam',em='alegre',yaw=10,lado=0,frente=-6,am=1.08),
# ---- 7 preco: selo rola, ele recua, cutuca com a quina, "take", festa
P(63.45,PL,em='curioso',yaw=26,lado=12,am=1,frente=0),P(64.0,(1500,780),lado=18,frente=6),P(64.65,(850,780),em='desconfiado',yaw=30,lado=-22,frente=-6,ry=-9),P(65.30,(800,780),lado=18,frente=12,ry=0),P(65.68,(800,780),em='bravo',lado=-22,ry=-10,am=.86),P(66.00,(800,780),lado=28,frente=8,ry=12,am=1.02),P(66.25,PL,em='susto',yaw=24,lado=-22,frente=-14,am=1.14,ry=-8),P(67.10,PL,em='curioso',lado=25,frente=8,am=1,ry=0),P(67.85,'cam',em='alegre',yaw=12,lado=0,frente=-6,am=1.06),
# ---- 8 ingredientes em tela cheia: ele so entra no "voce": aponta com o corpo, ergue as palpebras duas vezes e pisca
P(70.18,PL,em='susto',yaw=22,lado=-10,frente=-10,am=.92,ry=-7),P(72.40,(1270,800),em='alegre',yaw=26,lado=-12,frente=0,am=1,ry=0),P(73.02,(1270,800),em='alegre',yaw=32,lado=27,frente=2,ry=9,am=1.04),P(73.46,'cam',em='maroto',yaw=8,lado=12,frente=6,ry=6,am=1.02),
# ---- 9 baixe: mira, agacha, pula no botao, volta para o lugar, e so entao a camera entra
P(74.75,PL,em='alegre',yaw=24,lado=10,frente=0,am=1,ry=0),P(75.55,(1467,470),em='curioso',yaw=30,lado=20,frente=4),P(76.05,(1467,470),em='bravo',lado=-20,am=.70,ry=-9,yaw=28),P(76.42,(1467,760),em='alegre',yaw=10,lado=0,am=.88,ry=0,frente=0),P(77.70,(1400,640),em='alegre',yaw=28,lado=18,frente=4),P(81.1,'cam',em='orgulho',yaw=12,lado=2,frente=-6,am=1.05),
# ---- 10 use: bate de lado na placa; depois acha graca
P(81.38,(1000,500),em='bravo',yaw=28,lado=-20,am=.84,ry=-9,frente=0),P(81.62,PL,em='alegre',yaw=30,lado=26,am=1.04,ry=9),P(82.05,(1150,320),em='curioso',yaw=28,lado=16,ry=0,am=1),P(86.70,PL,em='alegre',yaw=22,lado=-8,frente=-12),P(87.35,'cam',em='maroto',yaw=12,lado=4,frente=0,ry=6),
# ---- 11 devolva: bate; pega o cartaozinho, estranha, devolve com um empurrao
P(88.12,(1000,500),em='bravo',yaw=28,lado=-20,am=.84,ry=-9),P(88.37,PL,em='alegre',yaw=30,lado=26,am=1.04,ry=9),P(88.85,(1150,360),em='curioso',yaw=28,lado=16,ry=0,am=1),P(90.92,(720,560),em='susto',lado=-20,frente=-10,ry=-7),P(91.45,(700,600),em='desconfiado',yaw=24,lado=8,frente=14,ry=0),P(91.98,(720,600),em='alegre',yaw=30,lado=-24,am=.84,ry=-10,frente=0),P(92.28,(1100,600),lado=29,am=1.06,ry=11),P(92.75,'cam',em='orgulho',yaw=10,lado=0,frente=-8,am=1.10,ry=0),
# ---- 12 final: vai para o centro, dança para nos com a bandeirinha, piscadela
P(95.35,'cam',em='alegre',yaw=16,lado=8,frente=0,am=1),P(96.05,(960,150),yaw=0,lado=0,frente=-13,am=1.05),P(96.75,'cam',em='alegre',yaw=0,lado=0,frente=0,am=1),P(100.1,'cam',em='alegre',yaw=0),P(102.05,'cam',em='maroto',yaw=8,lado=6,frente=4,am=1.05,ry=7)]
X0=(-1.55,0)
MOV=[('desliza',2.80,3.10,-1.85,0,0),('desliza',5.72,6.05,-2.25,0,0),('pula',8.60,9.10,-3.70,0,1.5),('anda',9.6,10.0,-3.45,0,.25),('pula',10.36,10.72,-3.85,0,.35),('pula',14.6,14.95,-3.75,0,.45),
('anda',19.2,20.4,-2.75,0,.38),('pula',22.38,22.82,-3.95,0,.8),('anda',26.2,26.65,-3.60,0,.25),('desliza',27.18,27.44,-2.55,0,0),('pula',27.74,28.20,-3.85,0,.55),('pula',36.12,36.48,-3.95,0,.45),('anda',37.4,37.9,-3.75,0,.25),
('pula',44.50,44.95,-3.75,0,.9),('anda',47.15,47.6,-3.10,0,.25),('anda',55.9,56.3,-3.75,0,.22),
('pula',64.62,64.95,-4.0,0,.3),('anda',65.1,65.45,-3.45,0,.2),('pula',66.24,66.68,-4.0,0,.8),('gira',67.88,68.42,-3.8,0,.95),('pula',68.55,68.93,-3.7,0,.7),('gira',69.12,69.66,-3.75,0,.95),
('desliza',71.6,71.7,-6.6,-3.2,0),('pula',72.62,73.05,-2.72,-3.2,.9),('pula',74.78,75.25,-3.75,0,.7),('pula',76.30,76.85,2.80,-.3,1.5),('gira',77.12,77.72,-3.75,0,1.0),
('desliza',81.52,81.68,-2.85,0,0),('pula',81.78,82.12,-3.75,0,.4),('desliza',88.27,88.43,-2.85,0,0),('pula',88.53,88.87,-3.75,0,.4),
('pula',90.94,91.25,-4.05,0,.35),('anda',91.5,91.9,-3.65,0,.2),('desliza',92.26,92.50,-3.0,0,0),('pula',92.62,92.98,-3.75,0,.5),('anda',95.45,96.5,0,2.6,.55),('gira',100.05,100.6,0,2.6,.9)]
MOV=[(a,b,c,(x+.42 if x<-1.5 and y>-3 else x),y,h) for a,b,c,x,y,h in MOV]; X0=(X0[0]+.42,0)      # mais espaco para ele recuar sem sair do quadro
ALT={('pula',76.30):(0,1.62),('gira',77.12):(1.62,0)}
PULSO=[(31.6,.12),(31.9,.12),(86.80,.11),(87.0,.11),(87.2,.10)]
try: PULSO+=[(47.80+a,.05+.09*v) for a,_,v in json.load(open('audio/kofi/silabas.json'))['explica']]      # o corpo pulsa a cada silaba da explicacao
except Exception: print('sem silabas da explicacao')
SAMBA=[(15.0,17.1),(60.7,63.1),(80.9,81.2),(98.0,102.0)]; BATE=[(89.5,90.6)]; SIM=[(55.7,.7),(38.5,.6)]; RONCO=8.3
# a musica contagia: quica na batida (como os objetos vivos da referencia). Calma = cenas em que a acao pede o corpo livre
QUICA=[(9.4,70.05,.62),(75.1,103.2,.62)]; CALMA=[(10.2,10.8),(20.5,23.2),(26.6,28.5),(34.9,37.0),(40.4,45.1),(63.5,67.7),(75.5,78.0),(81.3,82.1),(88.0,88.9),(90.8,92.9),(102.0,103.8)]
BANDEIRA=[(60.15,63.15),(97.0,103.7)]; ERGUE=[73.55,73.87,102.45]; PISCADELA=[(74.12,.36),(102.75,.34)]
MOLA=dict(yaw=(12,.72),frente=(11.5,.56),lado=(11.5,.52),torce=(11,.52),am=(15,.46),ry=(11,.55),rx=(11,.6),lx=(30,1.),ly=(30,1.))
def lugar(t):
    x,y=X0; z=0.; am=1.; base=0.
    for tp,a,b,x1,y1,h in MOV:
        if t<a-.2: break
        b0,b1=ALT.get((tp,a),(base,0. if (tp,a) not in ALT else 0.)); d=b-a; u=(t-a)/d
        if u<0:
            if tp in('pula','gira'): am*=1-.32*sm((t-a+.2)/.13)
            continue
        if u<1:
            if tp in('pula','gira'): x+=(x1-x)*u; y+=(y1-y)*u; z=b0+(b1-b0)*u+4*h*u*(1-u); am*=1.0+.24*abs(1-2*u)**1.3-.05*(1-abs(1-2*u))
            elif tp=='desliza': k=1-(1-u)**3; x+=(x1-x)*k; y+=(y1-y)*k; z=base
            else:
                n=max(1,round(d/(.30 if tp=='anda' else .20))); k=sm(u) if tp=='fininho' else u; x+=(x1-x)*k; y+=(y1-y)*k; q=(u*n)%1; z=h*4*q*(1-q); am*=1+(.10*math.sin(math.pi*q)-.18*math.exp(-(min(q,1-q)/.12)**2))*(1 if tp=='anda' else .4)
            return x,y,z,am
        x,y=x1,y1; base=b1; z=base
        if tp in('pula','gira','anda') and t-b<.8: am*=1-(.34 if tp!='anda' else .20)*el(t-b,2.6,6.0)
    return x,y,z,am
# trocas de olhar com quem assiste: ele ve, olha para nos, volta para a cena
RELANCE=[(9.95,.40),(18.30,.42),(21.80,.42),(26.35,.32),(28.15,.35),(28.65,.35),(35.62,.36),(37.45,.45),(46.6,.40),(56.75,.25),(64.35,.36),(65.40,.24),(67.40,.40),(75.35,.18),(77.80,.30),(82.05,.25),(87.0,.2),(89.6,.5),(91.62,.34)]
# expressoes com as palpebras: feliz (a de baixo sobe), dor (aperta tudo), tonto (o olhar roda)
EXPR=[(5.72,5.95,'dor'),(12.6,13.2,'feliz'),(16.2,17.1,'feliz'),(22.38,22.70,'dor'),(27.42,27.70,'dor'),(37.05,38.1,'feliz'),(41.22,41.62,'dor'),(41.88,42.28,'dor'),(42.54,42.92,'dor'),(43.18,43.60,'dor'),(43.70,44.46,'tonto'),(55.6,56.4,'feliz'),(60.5,61.3,'feliz'),(62.2,63.1,'feliz'),(68.0,69.75,'feliz'),(76.85,77.6,'feliz'),(86.78,87.32,'feliz'),(92.42,92.85,'feliz'),(98.4,99.4,'feliz'),(100.1,101.6,'feliz')]
CAMP=(0.,-12.4,3.0)
def ponto(o,x,y): return CAMP if o=='cam' else ((o[0]-960)/PX,-3.2,2.3+(540-o[1])/PX)
CORPO=('yaw','frente','lado','torce','am','ry')
def ensaia():
    """Principios aplicados (medidos na referencia): preparacao para o lado contrario, chegada rapida que passa do ponto e segura,
    olhar primeiro, topo do corpo atrasado em relacao a base, e um 'take' (encolhe, estica) em todo susto."""
    alvo=dict(dict(yaw=0,frente=0,lado=0,torce=0,am=1,ry=0,rx=0,em='normal',o='cam'),**CH[0][1]); est={k:[float(alvo.get(k,0)),0.] for k in MOLA}; em=list(EM[alvo['em']]); fila=CH[1:]; out=[]; pis=[]; ult=0.; ts=-9
    xa=X0[0]; olha=list(ponto(CH[0][1]['o'],0,0)); arr=[0.,0.]; qb=0.; fe=0.; gy=[alvo['yaw'],0.]; roda=0.; vista=alvo['o']
    for f in range(NQ):
        t=f/FPS
        while fila and fila[0][0]<=t+1e-6:
            k=fila.pop(0)[1]
            if k.get('em')=='susto': ts=t
            if 'o' in k and k.get('em')!='susto' and k['o']!=alvo['o'] and t-ult>1.6 and alvo['em']!='sono': pis.append(t); ult=t
            alvo.update(k)
        if t-ult>3.1 and alvo['em'] not in('susto','sono') : pis.append(t); ult=t
        prox=fila[0] if fila else None; vista=alvo['o']; pre=dict(alvo)
        if prox:
            falta=prox[0]-t
            if 0<falta<.10 and 'o' in prox[1] and prox[1].get('em')!='susto': vista=prox[1]['o']                 # os olhos vao antes
            if 0<falta<.17 and prox[1].get('em')!='susto':                                                       # preparacao
                for k in CORPO:
                    if k in prox[1]: d=prox[1][k]-alvo[k]; pre[k]=alvo[k]-(.30*d if k!='am' else .45*d)
        for a_,d_ in RELANCE:
            if a_<=t<a_+d_: vista='cam'; pre['yaw']=pre['yaw']*.45; pre['lado']=pre['lado']*.6
        x,y,z,ma=lugar(t); e=CAM/(CAM+y); kx=960+x*PX*e; ky=395-z*PX*e; vx=(x-xa)*FPS; xa=x
        if vista=='cam': lx,ly=-est['yaw'][0]/40,.05
        else: lx=(vista[0]-kx)/850-est['yaw'][0]/62; ly=(ky-vista[1])/520
        tg=dict(pre,lx=cl(lx,-.95,.95),ly=cl(ly,-.85,.85)); u=t-ts
        for k,(w,zt) in MOLA.items():
            if 0<=u<.45 and k in('lado','frente','ry'): w,zt=w*1.9,.62
            for _ in range(4): p,v=est[k]; v+=(w*w*(tg[k]-p)-2*zt*w*v)/120; est[k]=[p+v/120,v]
        for _ in range(4):
            p,v=arr; v+=(13.*13*(cl(-vx*4.2,-26,26)-p)-2*.30*13*v)/120; arr=[p+v/120,v]                          # topo arrasta e depois passa do ponto
            p,v=gy; v+=(7.5*7.5*(est['yaw'][0]-p)-2*.75*7.5*v)/120; gy=[p+v/120,v]                               # a base gira depois do topo
        alvo3=ponto(vista,x,y); olha=[p+(q-p)*.62 for p,q in zip(olha,alvo3)]
        em=[m+(n-m)*.40 for m,n in zip(em,EM[alvo['em']])]; am=est['am'][0]*ma+.018*math.sin(2*math.pi*t/1.7); olho=1.
        if 0<=u<.9: am*=1-.30*math.sin(math.pi*cl(u/.13))*(u<.13)+(.30*math.exp(-6.5*(u-.13))*math.cos(2*math.pi*2.4*(u-.13)) if u>=.13 else 0); olho=1+.13*math.exp(-4.5*max(0,u-.10))*sm(u/.10)
        if t<RONCO: s_=math.sin(t*2.7); am+=.075*s_; est['frente'][0]+=.05*s_
        for t0,g in PULSO: am-=g*math.sin(math.pi*cl((t-t0)/.24))
        ry=est['ry'][0]+1.8*math.sin(2*math.pi*t/3.3); yaw=gy[0]; lado=est['lado'][0]+arr[0]*math.cos(math.radians(yaw))+1.8*math.sin(2*math.pi*t/2.9); fr=est['frente'][0]+1.5*math.sin(2*math.pi*t/2.1+1); tor=est['torce'][0]+(est['yaw'][0]-gy[0])*.75
        for a,b in SAMBA:                  # ginga: a caixa samba trocando de quina, uma por batida, com o corpo respondendo atrasado
            q=sm((t-a)/.25)*sm((b-t)/.25)
            if q>0: b_=(t-.44)*1.75; ry+=q*13*math.sin(math.pi*b_); lado-=q*12*math.sin(math.pi*(b_-.22)); yaw+=q*(8 if t<95.3 else 15)*math.sin(math.pi*b_/2); am+=q*.09*math.cos(2*math.pi*b_); z+=q*.16*abs(math.sin(math.pi*b_))
        for a,b in BATE: q=sm((t-a)/.3)*sm((b-t)/.3); am+=q*.07*math.cos(2*math.pi*(t-.44)*1.75)
        for tp,a,b,*_ in MOV:
            if tp=='gira' and t>=a: roda_=360*sm((t-a)/(b-a)); yaw-=roda_ if t<b else 0
            if tp=='anda' and a<=t<b: n=max(1,round((b-a)/.30)); ry+=11*math.sin(math.pi*(t-a)/(b-a)*n)            # anda gingando de quina em quina
        for t0,d in SIM: w_=(t-t0)/d; fr+=12*math.sin(4*math.pi*w_)*math.sin(math.pi*w_) if 0<w_<1 else 0
        for a,b,g in QUICA:                # quique na batida: amassa ao tocar o chao, estica no ar, troca de quina
            q=sm((t-a)/.4)*sm((b-t)/.3)*g*min([1]+[cl(1-sm((t-c0+.25)/.25)*sm((c1-t+.25)/.25)) for c0,c1 in CALMA])*(0 if any(a_-.12<t<b_+.05 for _,a_,b_,*_r in MOV) else 1)
            qb+=(q-qb)*.35
            if qb>.01: b_=(t-1.58)*1.75; u_=b_%1; z+=qb*.42*4*u_*(1-u_); am*=1+qb*(-.24*math.exp(-(min(u_,1-u_)/.13)**2)+.10*math.sin(math.pi*u_)); ry+=qb*5.5*math.sin(math.pi*b_); lado-=qb*5*math.sin(math.pi*(b_-.25))
        if t<95.3 and not any(tp=='gira' and a<=t<b for tp,a,b,*_ in MOV): yaw=max(2.,min(36.,yaw))      # nunca de costas para o assunto
        ex=next((n for a,b,n in EXPR if a<=t<b),''); pU,pL,ti,pu=em
        if ex=='feliz': fe+=(1-fe)*.45
        else: fe*=.6
        pL=pL+(.52-pL)*fe; pU*=1-.7*fe; olho_er=sum(math.sin(math.pi*cl((t-q)/.26)) for q in ERGUE); pU=pU*(1-olho_er)+(.0)*olho_er; olho+=.10*olho_er; z+=.0
        pD=max([0]+[sm((t-q)/.07)*sm((q+d-t)/.09) for q,d in PISCADELA]); band=max(sm((t-a)/.22)*sm((b-t)/.20) for a,b in BANDEIRA)
        pc=sm(max([0]+[1-abs(t-q-.075)/.085 for q in pis[-2:]]))
        out.append(dict(x=x,y=y,z=z,yaw=yaw,frente=cl(fr,-24,26),lado=cl(lado,-38 if x>-2.6 else -27,38),torce=cl(tor,-34,34),ry=cl(ry,-22,22),am=cl(am,.52,1.42),olhar=(est['lx'][0],est['ly'][0]),olho=olho,pU=pU,pL=pL,tilt=ti,pup=pu,pisca=max(pc if pD<.05 else 0,.93 if ex=='dor' else 0),pD=pD,alvo=olha,band=band,**({'tonto':t*11} if ex=='tonto' else {})))
    return out
if __name__=='__main__':
    E=ensaia(); json.dump(E,open(os.path.dirname(os.path.abspath(__file__))+'/poses.json','w')); print(len(E),'quadros; x %.1f a %.1f; lado %.0f a %.0f; am %.2f a %.2f'%(min(e['x'] for e in E),max(e['x'] for e in E),min(e['lado'] for e in E),max(e['lado'] for e in E),min(e['am'] for e in E),max(e['am'] for e in E)))
    print('ordem ok' if all(a[0]<=b[0] for a,b in zip(CH,CH[1:])) and all(a[2]<=b[1]+1e-6 for a,b in zip(MOV,MOV[1:])) else 'ORDEM ERRADA')
