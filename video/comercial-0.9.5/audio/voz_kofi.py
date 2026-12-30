# Voz do KOFI, versao 3. Vem de silabas da nossa propria locucao (nenhum som de jogo).
# Timbre fixo de bichinho (formantes mais agudos) e altura livre: cada silaba tem vogal propria e uma curva de tom com intencao
# (pergunta sobe, ironia desce e volta, susto pula, risada desce em degraus). Tecnica: PSOLA.
import wave,json,numpy as np,os
R=22050; rng=np.random.RandomState(4); os.makedirs('audio/kofi',exist_ok=True); BASE=292; TIMBRE=1.42
P='_'   # (vogal, duracao, tom no inicio, meio e fim em semitons, volume)
FR=dict(uepa=[('e',.13,3,6,8,.9),('a',.26,13,11,2,1.2)], eita=[('e',.25,12,13,9,1.2),('a',.20,5,3,-1,.9)], ue=[('u',.12,-1,0,1,.8),('e',.32,2,8,14,1.1)], hmm=[('u',.46,1,-5,1,.9)],
 aham=[('a',.15,3,2,0,.9),(P,.03),('u',.32,-4,1,7,1.1)], opa=[('o',.12,2,4,5,.9),('a',.24,10,9,2,1.2)], ai=[('a',.13,9,6,0,1)], ui=[('i',.12,13,10,4,1)],
 soisso=[('o',.17,1,1,0,.9),('i',.15,4,5,5,.9),('u',.34,0,5,12,1.1)], risada=[('a',.10,11,11,10,1),(P,.04),('a',.10,9,9,8,1),(P,.04),('a',.10,7,7,6,1),(P,.04),('a',.10,5,5,4,.9),(P,.05),('e',.20,8,5,0,.9)],
 gratis=[('a',.11,3,4,5,.9),('e',.11,6,7,7,1),('i',.10,9,10,10,1),('a',.34,15,13,3,1.3),(P,.07),('e',.09,9,9,8,.9),(P,.03),('e',.09,7,7,6,.9),(P,.03),('e',.13,5,4,1,.8)],
 voce=[('o',.14,-1,0,1,.9),('e',.28,7,10,5,1.2),(P,.06),('i',.30,11,8,-2,1.1)], ae=[('a',.20,3,6,8,1),('e',.46,13,14,5,1.3)], valeu=[('a',.13,3,4,5,.9),('e',.25,10,9,4,1.2),('u',.24,1,-1,-5,.9)],
 tchau=[('a',.13,1,2,4,.9),('o',.13,6,7,7,1),('i',.11,10,10,9,1),('a',.15,4,3,2,.9),(P,.09),('e',.12,7,8,10,1),('a',.42,15,14,1,1.3)])
FR['teste']=FR['ue']+[(P,.25)]+FR['aham']+[(P,.25)]+FR['gratis']+[(P,.25)]+FR['voce']
FR['explica']=[('o',.17,4,8,6,1.1),(P,.06),('i',.09,3,4,5,.9),('o',.11,6,7,6,1),('a',.10,4,3,3,.9),('i',.15,8,10,11,1.1),(P,.10),('e',.12,2,4,6,1),('a',.10,7,8,7,1),('i',.16,11,9,5,1),(P,.05),('o',.26,8,13,9,1.2)]
def le(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768; return x,w.getframerate()
x0,r0=le('audio/voz.wav'); x=np.interp(np.arange(0,len(x0),r0/R),np.arange(len(x0)),x0)
def f0(s,lo=130,hi=420):
    s=(s-s.mean())*np.hanning(len(s)); a=np.fft.irfft(abs(np.fft.rfft(s,8*len(s)))**2); a/=a[0]+1e-9; i,j=int(R/hi),int(R/lo); k=i+a[i:j].argmax(); return R/k,a[k]
def formantes(s):
    y=s-s.mean(); d=2; y=np.convolve(y,np.hanning(9)/np.hanning(9).sum(),'same')[::d]; fs=R/d; y=np.append(y[0],y[1:]-.95*y[:-1])*np.hamming(len(y)); n=12; r=np.correlate(y,y,'full')[len(y)-1:len(y)+n]; A=np.array([[r[abs(i-j)] for j in range(n)] for i in range(n)])+np.eye(n)*r[0]*1e-4
    z=np.roots(np.append(1,-np.linalg.solve(A,r[1:]))); z=z[np.imag(z)>0]; f=np.angle(z)*fs/2/np.pi; b=-np.log(abs(z))*fs/np.pi; f=np.sort(f[(f>220)&(b<500)]); return f[:2] if len(f)>1 else np.array([0,0])
h=int(.01*R); e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); e=np.convolve(e,np.ones(3)/3,'same'); C=[]
for i in range(10,len(e)-16):
    if e[i]==e[i-5:i+6].max() and e[i]>.07:
        a=i-9+e[i-9:i].argmin(); b=i+1+e[i+1:i+15].argmin(); m=x[(i-2)*h:(i+3)*h]; f,c=f0(m)
        if c>.72 and b-a>=9: C.append((a,b,i,f,c,*formantes(m)))
ALVO=dict(a=(760,1350),e=(530,1950),i=(320,2350),o=(540,950),u=(360,800)); BK={}
for v,(A,Bf) in ALVO.items():
    q=sorted(C,key=lambda c:abs(np.log2((c[5]+1)/A))*1.3+abs(np.log2((c[6]+1)/Bf))+(1-c[4])*1.5+.02*abs(c[1]-c[0]-17)); BK[v]=q[:3]; print(v,[(round(c[2]*.01,2),int(c[5]),int(c[6]),int(c[3])) for c in q[:3]])
def grao(c):   # recorta, muda o timbre e marca os pulsos da voz
    a,b,i,f,_,_,_=c; s=x[a*h:b*h]; s=np.interp(np.arange(0,len(s),TIMBRE),np.arange(len(s)),s); per=R/(f*TIMBRE); k=int((i-a)*h/TIMBRE); w=int(per*.6); k=k-w+abs(s[max(0,k-w):k+w]).argmax() if k>w else k; M=[k]
    for sg in (1,-1):
        q=k
        while 1:
            c0=int(q+sg*per); g=int(per*.22)
            if c0-g<int(per) or c0+g>len(s)-int(per): break
            q=c0-g+(s[c0-g:c0+g]*np.sign(s[k])).argmax(); M.append(q)
    return s,np.array(sorted(M)),per
G={v:[grao(c) for c in cs] for v,cs in BK.items()}; uso={v:0 for v in G}
def silaba(v,d,t0,t1,t2,vol):
    s,M,per=G[v][uso[v]%len(G[v])]; uso[v]+=1; n=int(d*R); y=np.zeros(n+400); k=np.linspace(0,1,n); st=np.where(k<.5,t0+(t1-t0)*np.sin(np.pi*k),t1+(t2-t1)*(1-np.cos(np.pi*(k-.5)))); F=BASE*2**(st/12)*(1+.012*np.sin(2*np.pi*6.5*np.arange(n)/R)*(k>.35))
    p=0.
    while p<n-1:
        i=int(p); alvo=M[0]+(M[-1]-M[0])*min(1,(i/n)**.9); m=M[abs(M-alvo).argmin()]; T=R/F[i]; w=int(min(per,max(T,per*.75))); g=s[max(0,m-w):m+w]; j=i-(m-max(0,m-w)); 
        if len(g)==2*w and j>=0 and j+2*w<len(y): y[j:j+2*w]+=g*np.hanning(2*w)
        p+=T*(1+.012*rng.randn())
    y=y[:n]; c=s[:max(1,M[0])]; u=min(len(c),n//3)               # ataque: a consoante original
    if u>40: y[:u]+=c[-u:]*np.linspace(.2,1,u)*.9
    en=np.minimum(1,np.arange(n)/(.010*R))*np.minimum(1,(n-np.arange(n))/(.045*R))*(.8+.2*np.sin(np.pi*k)); y*=en; return y/(np.sqrt((y**2).mean())+1e-9)*.13*vol
def caixa(o):
    X=np.fft.rfft(o); f=np.fft.rfftfreq(len(o),1/R); g=1/(1+(190/np.maximum(f,1))**4)*(1+.7*np.exp(-((f-620)/200)**2)+.8*np.exp(-((f-2600)/900)**2))/(1+(f/6800)**8); o=np.fft.irfft(X*g,len(o)); return np.tanh(1.5*o/abs(o).max())
SIL={}
for nome,fr in FR.items():
    t=0; ps=[]; SIL[nome]=[]
    for q in fr:
        if q[0]==P: t+=q[1]; continue
        ps.append((t,silaba(*q))); SIL[nome].append([round(t,3),q[1],q[5]]); t+=q[1]*.96
    o=np.zeros(int((t+.08)*R)); [o.__setitem__(slice(int(a*R),int(a*R)+len(y)),o[int(a*R):int(a*R)+len(y)]+y) for a,y in ps]; o=caixa(o); o=o/abs(o).max()*.8
    w=wave.open(f'audio/kofi/{nome}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
    if nome in('ue','aham','risada','voce','gratis'):   # confere se a altura que saiu e a que pedi
        z=[]; k=0
        for q in fr:
            if q[0]==P: continue
            a,_,_=SIL[nome][k]; k+=1; c=int((a+q[1]*.5)*R); g=o[c-420:c+420]; z.append((q[0],round(BASE*2**(q[3]/12)),round(f0(g,180,900)[0])))
        print(nome,round(t,2),'pedido/medido',z)
json.dump(SIL,open('audio/kofi/silabas.json','w'))
