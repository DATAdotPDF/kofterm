import subprocess,numpy as np
def px(a,n,vf):
    b=subprocess.run(['ffmpeg','-v','error',*a,'-vf',vf+'format=rgb24','-frames:v','1','-f','rawvideo','-'],capture_output=True).stdout; return np.frombuffer(b,np.uint8).reshape(1080,1920,3)
P={'amarelo':(200,200),'azul raio':(1000,1000),'faixa verde':(300,1070),'faixa azul':(1700,1070)}
n=2395
o=px(['-i',f'v5/f/{n}.jpg'],n,''); 
for nome,f in (('final','final/kofterm_0.9.5_nova_formula.mp4'),('leve','final/kofterm_0.9.5_nova_formula_leve.mp4')):
    e=px(['-ss',f'{(n+.2)/30:.4f}','-i',f],n,'scale=in_color_matrix=bt709:in_range=tv:out_range=pc,'); print(nome,{k:(tuple(map(int,o[y,x])),tuple(map(int,e[y,x]))) for k,(x,y) in P.items()},'dif media',round(float(abs(o.astype(int)-e).mean()),2))
