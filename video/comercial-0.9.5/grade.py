# tempos do comercial, em batidas de 105,5 BPM. BAIXE, USE, DEVOLVA e o final tem 12 batidas para dar tempo de ler.
B=60/105.5; BAT=[8]*9+[12]*4; FIM=.45
INI=[sum(BAT[:k])*B for k in range(14)]; INI[13]+=FIM; END=INI[13]; Q=[round(x*30) for x in INI]; QUADROS={str(k+1):Q[k+1]-Q[k] for k in range(13)}
# Montagem do Tabajara: p = praia (KOFI na cena, observando e reagindo), c = cartela. Tempos em batidas, corte seco.
PLANOS={'1':[(0,5,'p'),(5,8,'c')],'2':[(0,6,'p'),(6,8,'c')],'3':[(0,6,'p'),(6,8,'c')],'4':[(0,8,'c')],'5':[(0,6,'p'),(6,8,'c')],'6':[(0,8,'c')],'7':[(0,8,'c')],
 '8':[(0,3,'p'),(3,6,'c'),(6,8,'p')],'9':[(0,6,'c'),(6,8,'p')],'10':[(0,9,'c'),(9,12,'p')],'11':[(0,10,'c'),(10,12,'p')],'12':[(0,12,'c')],'13':[(0,12.9,'p')]}
def quadros(c,k): return [f for i,(a,b,t) in enumerate(PLANOS[c]) if t==k for f in range(round(a*B*30),QUADROS[c] if i==len(PLANOS[c])-1 else round(b*B*30))]
if __name__=='__main__':
    import json; json.dump(dict(quadros=QUADROS,ini=INI,planos={c:[(round(a*B*30),min(QUADROS[c],round(b*B*30)) if i<len(v)-1 else QUADROS[c],t) for i,(a,b,t) in enumerate(v)] for c,v in PLANOS.items()}),open('grade.json','w')); print(round(END,2),QUADROS)
