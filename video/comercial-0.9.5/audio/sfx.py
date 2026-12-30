# efeitos sonoros originais, sintetizados (sem amostras de terceiros). 44,1 kHz mono
import math,random,array,wave,os
R=44100; os.makedirs('audio/sfx',exist_ok=True); random.seed(5); sin=math.sin; P2=2*math.pi
def salva(n,x,g=.8):
    m=max(1e-6,max(abs(v) for v in x)); a=array.array('h',[int(max(-1,min(1,v/m*g))*32767) for v in x]); w=wave.open(f'audio/sfx/{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(a.tobytes()); w.close()
def tom(d,f,amp,forma=sin):
    ph=0;o=[]
    for i in range(int(d*R)): t=i/R; ph+=P2*f(t)/R; o.append(forma(ph)*amp(t))
    return o
def ruido(d,amp,corte):
    y=0;o=[]
    for i in range(int(d*R)): t=i/R; c=corte(t); y+=c*(random.uniform(-1,1)-y); o.append(y*amp(t))
    return o
def soma(*ps):
    n=max(int(t*R)+len(x) for t,x,_ in ps); o=[0.]*n
    for t,x,g in ps:
        k=int(t*R)
        for i,v in enumerate(x): o[k+i]+=v*g
    return o
tri=lambda p:2/math.pi*math.asin(sin(p)); qd=lambda p:.6 if sin(p)>0 else -.6; e=math.exp
salva('baque',soma((0,tom(.4,lambda t:150*e(-t*14)+45,lambda t:e(-t*11)),1),(0,ruido(.12,lambda t:e(-t*40),lambda t:.25),.7)))
salva('boing',tom(.55,lambda t:210+230*t+60*sin(P2*13*t)*e(-t*3),lambda t:e(-t*6)*min(1,t*200),tri))
salva('pop',tom(.09,lambda t:420+5200*t,lambda t:e(-t*32)*min(1,t*400)))
salva('vuum',ruido(.34,lambda t:sin(math.pi*min(1,t/.34))**2,lambda t:.04+.35*sin(math.pi*min(1,t/.34))))
salva('carimbo',soma((0,tom(.25,lambda t:120*e(-t*20)+50,lambda t:e(-t*16)),1),(0,ruido(.09,lambda t:e(-t*55),lambda t:.5),.9),(.03,ruido(.18,lambda t:e(-t*22),lambda t:.12),.5)))
salva('plim',soma((0,tom(.6,lambda t:1318.5,lambda t:e(-t*7),tri),.8),(.07,tom(.7,lambda t:1975.5,lambda t:e(-t*6),tri),1)))
salva('moeda',soma((0,tom(.09,lambda t:987.8,lambda t:1-t*4,qd),.6),(.08,tom(.5,lambda t:1318.5,lambda t:e(-t*7),qd),.6)))
salva('caixa',soma((0,ruido(.05,lambda t:e(-t*70),lambda t:.7),.8),(.05,ruido(.06,lambda t:e(-t*60),lambda t:.6),.7),*[(.12,tom(.9,(lambda f:lambda t:f)(f),lambda t:e(-t*4.5)),.5) for f in (2093,2637,3136,4186)]))
salva('cofre',soma((0,tom(.5,lambda t:92,lambda t:e(-t*9)),1),(0,ruido(.1,lambda t:e(-t*45),lambda t:.35),1),*[(0,tom(.8,(lambda f:lambda t:f)(f),lambda t:e(-t*7)),.16) for f in (430,713,1110)],*[(.16+.05*k,ruido(.02,lambda t:e(-t*220),lambda t:.8),.5) for k in range(6)]))
salva('tecla',soma((0,ruido(.03,lambda t:e(-t*160),lambda t:.6),1),(.0,tom(.05,lambda t:190,lambda t:e(-t*70)),.6)),.5)
salva('enter',soma((0,ruido(.05,lambda t:e(-t*90),lambda t:.45),1),(0,tom(.18,lambda t:105,lambda t:e(-t*24)),1.1),(.1,ruido(.03,lambda t:e(-t*150),lambda t:.6),.45)))
salva('ronco',soma((0,tom(.9,lambda t:62+10*sin(P2*1.1*t),lambda t:sin(math.pi*min(1,t/.9))**2*(.6+.4*sin(P2*24*t)),tri),1),(1.05,ruido(.7,lambda t:sin(math.pi*min(1,t/.7))**2,lambda t:.05),1.4)),.6)
salva('risco',soma((0,ruido(.32,lambda t:e(-t*5),lambda t:.15+.6*abs(sin(P2*6*t))),1),(0,tom(.32,lambda t:1500-3800*t+500*sin(P2*17*t),lambda t:e(-t*6),tri),.5)))
salva('grilo',[v*(1 if (i/R)%.5<.22 else 0) for i,v in enumerate(tom(1.6,lambda t:4300,lambda t:.5+.5*sin(P2*32*t)))],.25)
def fala(sil,b=1.0):  # voz do KOFI: silabas sem sentido, com dois formantes
    ps=[];t0=0
    for d,f0,f1,F1,F2 in sil:
        x=[];ph=0;y1=y2=z1=z2=0
        for i in range(int(d*R)):
            t=i/R;k=t/d; f=(f0+(f1-f0)*k)*b*(1+.03*sin(P2*9*t)); ph=(ph+f/R)%1; ex=1-2*ph; a=min(1,t*70)*min(1,(d-t)*30); s=0
            for q,(F,B,g) in enumerate(((F1,110,1),(F2,160,.7))):
                r_=e(-math.pi*B/R); c=2*r_*math.cos(P2*F*1.15/R)
                if q==0: v=ex+c*y1-r_*r_*y2; y2,y1=y1,v; s+=g*v*(1-r_)*2
                else: v=ex+c*z1-r_*r_*z2; z2,z1=z1,v; s+=g*v*(1-r_)*2
            x.append(s*a)
        ps.append((t0,x,1)); t0+=d+.035
    return soma(*ps)
A,E_,I,O,U_=(800,1250),(520,1900),(330,2350),(480,900),(340,760)
salva('kofi_oi',fala([(.12,240,330,*O),(.2,340,420,*I)]),.75); salva('kofi_oba',fala([(.1,260,320,*O),(.24,380,300,*A)]),.75); salva('kofi_hein',fala([(.26,230,430,*E_)]),.7); salva('kofi_ue',fala([(.1,300,260,*U_),(.28,280,460,*E_)]),.75)
salva('kofi_uau',fala([(.12,260,380,*U_),(.2,420,430,*A),(.16,400,280,*U_)]),.75); salva('kofi_ai',fala([(.07,420,380,*A),(.07,380,330,*I)]),.6); salva('kofi_eba',fala([(.1,320,400,*E_),(.1,420,460,*A),(.1,360,440,*E_),(.28,460,340,*A)]),.8)
print(sorted(os.listdir('audio/sfx')))
# sons das transicoes
salva('crt',soma((0,tom(.32,lambda t:2600*e(-t*13)+70,lambda t:e(-t*8),tri),.7),(0,ruido(.10,lambda t:e(-t*40),lambda t:.6),.6),(.24,tom(.10,lambda t:60,lambda t:e(-t*30)),1)))
salva('win95',soma(*[(.032*k,ruido(.018,lambda t:e(-t*260),lambda t:.7),.5) for k in range(8)],(.28,tom(.5,lambda t:659.3,lambda t:e(-t*6),tri),.5),(.28,tom(.5,lambda t:987.8,lambda t:e(-t*6),tri),.5)))
salva('sobe',soma((0,ruido(.34,lambda t:(t/.34)**2,lambda t:.05+.5*(t/.34)),1),(0,tom(.34,lambda t:180+900*(t/.34)**2,lambda t:.25*(t/.34)**2,tri),1)))
salva('pulinhos',soma(*[(.17*k,tom(.13,(lambda b:lambda t:b+1500*t)(260+70*k),lambda t:e(-t*20)*min(1,t*300),tri),.8) for k in range(4)]))
salva('progresso',soma(*[(.045*k,tom(.04,(lambda f:lambda t:f)(330*2**(k/12)),lambda t:e(-t*30),qd),.5) for k in range(18)]))
