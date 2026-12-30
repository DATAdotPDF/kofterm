# efeitos do rascunho sobre a guia
import subprocess,sys
VIRA=(10.25,13.45,17.60,23.45,44.35,46.85,56.42,63.30,74.95)      # a placa gira
L=[(2.80,'baque',-9),(5.72,'baque',-7),(.9,'ronco',-9),(3.9,'ronco',-11),(6.9,'ronco',-9),(8.42,'plim',-3),(8.46,'boing',-6),(9.10,'baque',-8),*[(t-.02,'vuum',-10) for t in VIRA],*[(t+.17,'pandeiro',-10) for t in VIRA],
*[(19.5+.22*i,'moeda',-15) for i in range(6)],(22.30,'cofre',-1),(22.42,'boing',-9),(27.40,'baque',-1),(27.44,'vuum',-6),(28.95,'tecla',-8),(29.05,'tecla',-8),(33.0,'pop',-13),(36.05,'enter',1),(36.3,'plim',-9),
*[(41.17+.225*i,('baque','pop','boing')[i%3],-11) for i in range(16)],(47.80,'k_explica',0),*[(49.0+.062*i,'tecla',-14) for i in range(20)],(51.1,'pop',-9),(54.1,'pop',-9),(56.64,'carimbo',-5),(57.75,'pop',-6),(58.75,'carimbo',-5),(59.35,'pop',-6),(60.2,'plim',-9),
(63.6,'ronco',-16),(66.02,'boing',-5),(66.15,'caixa',0),(68.42,'baque',-12),(68.93,'baque',-12),(69.66,'baque',-12),(70.91,'pop',-6),(71.36,'pop',-6),(71.81,'pop',-6),(72.62,'boing',-10),(73.05,'baque',-7),(73.10,'carimbo',-1),(73.55,'sobra',-9),(73.87,'sobra',-8),(74.14,'pisca',-3),
(76.32,'boing',-8),(76.85,'enter',0),(76.87,'baque',-5),(77.0,'progresso',-10),(77.72,'baque',-10),(79.35,'pop',-6),(79.6,'plim',-6),
(81.62,'baque',-3),(81.64,'vuum',-8),*[(82.5+.07*i,'tecla',-13) for i in range(7)],*[(83.55+.065*i,'tecla',-13) for i in range(15)],(83.95,'pop',-7),(85.0,'plim',-8),(88.37,'baque',-3),(88.39,'vuum',-8),*[(88.95+.047*i,'tecla',-14) for i in range(28)],(90.55,'enter',-7),(90.7,'pop',-6),(92.32,'vuum',-8),(92.76,'carimbo',-5),
(95.30,'vuum',-9),(95.95,'carimbo',-3),(96.6,'pop',-7),*[(97.15+i*240/210,'carimbo',-3) for i in range(3)],(102.45,'sobra',-10),(102.77,'pisca',-4)]
MERG=[(14.25,16.95),(24.30,26.20),(29.00,34.10),(51.30,55.10),(57.00,60.10),(70.32,74.30),(78.05,80.75),(82.30,86.30),(93.10,94.70)]
for a,b in MERG: L+=[(a-.24,'sobe',-11),(a+.09,'pandeiro',-7),(a+.40,'baque',-15),(b-.05,'vuum',-7),(b+.46,'pandeiro',-12)]     # ida: sobe, bate e assenta; volta: vento e assenta
N=sorted({x[1] for x in L}); e=[]; fc=[]; o=[]
for n in N: e+=['-i',f'audio/sfx/{n}.wav']
for i,n in enumerate(N):
    u=[x for x in L if x[1]==n]; fc.append(f'[{i+1}:a]aresample=48000,asplit={len(u)}'+''.join(f'[a{i}_{k}]' for k in range(len(u))))
    for k,(t,_,g) in enumerate(u): fc.append(f'[a{i}_{k}]volume={g-10}dB,adelay={int(max(0,t)*1000)}:all=1[b{i}_{k}]'); o.append(f'[b{i}_{k}]')
fc.append('[0:a]aresample=48000[g];[g]'+''.join(o)+f'amix=inputs={len(o)+1}:normalize=0:duration=first,alimiter=limit=0.7:level=false[z]')
open('v5/fx_f.txt','w').write(';'.join(fc)); subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-t','103.74','-i','anullsrc=r=48000:cl=stereo',*e,'-/filter_complex','v5/fx_f.txt','-map','[z]','-c:a','pcm_s24le','audio/efeitos_v5.wav'],check=True); print(len(L),'efeitos')
