# guia de audio da versao 5: ChorinCarioca1 encurtada na parada do "voce!", narracao nos tempos do roteiro novo
import subprocess
P=4*60/105.; b=lambda k:1.58+P*k
M='../showreel/musica/KOFterm ChorinCarioca1.mp3'; V='../showreel/voz/Locucao_NovaFormula_291226.mp3'
F=[(0,3.95),(4.02,8.52),(8.54,12.42),(17.64,21.31),(21.32,25.49),(25.5,28.37),(28.38,33.17),(33.17,35.28),(35.3,38.05),(38.06,41.74),(41.74,45.7),(45.7,50.54),(50.54,52.55)]
T=[12.4,3.3,19.0,28.6,41.2,49.0,57.2,64.6,70.95,75.6,82.4,89.1,96.3]
ac=b(3); X=b(30); Z=b(32); Y=b(52); END=Z+149.45-Y
fc=[]; n=[]
for k,((a,c),t) in enumerate(zip(F,T)): fc.append(f'[1:a]atrim={a}:{c},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={c-a-.03:.3f}:d=0.03,adelay={int(t*1000)}:all=1[v{k}]'); n.append(f'[v{k}]')
fc.append(''.join(n)+f'amix=inputs=13:normalize=0,aresample=48000,apad=whole_dur={END},atrim=0:{END},asplit=2[voz][ch]')
fc.append(f"[0:a]atrim=0:{X},asetpts=PTS-STARTPTS,afade=t=out:st={X-.004}:d=0.004,asplit=2[m1][m2];[m1]volume='if(lt(t,{ac}),0,1)':eval=frame[a1];[m2]lowpass=f=380,volume='if(lt(t,{ac}),0.55,0)':eval=frame[a2];[0:a]atrim={Y}:149.45,asetpts=PTS-STARTPTS,afade=t=in:d=1.9:curve=hsin,adelay={int(Z*1000)}:all=1[a3];[2:a]volume=1.5,adelay={int(X*1000)}:all=1[a4]")
fc.append(f'[a1][a2][a3][a4]amix=inputs=4:normalize=0,volume=0.40,aresample=48000,apad=whole_dur={END},atrim=0:{END}[mu];[mu][ch]sidechaincompress=threshold=0.05:ratio=2.2:attack=25:release=420[mb];[mb][voz]amix=inputs=2:normalize=0,alimiter=limit=0.8:level=false[o]')
fc[-1]=fc[-1].split(';[mb][voz]')[0]; fc[-1]+=';[mb]anull[mus]'
subprocess.run(['ffmpeg','-v','error','-y','-i',M,'-i',V,'-i','audio/sfx/arranha.wav','-filter_complex',';'.join(fc),'-map','[voz]','-t',f'{END:.3f}','-ar','48000','-c:a','pcm_s24le','-ac','2','audio/voz_v5.wav','-map','[mus]','-t',f'{END:.3f}','-ar','48000','-c:a','pcm_s24le','-ac','2','audio/musica_v5.wav'],check=True)
