# Monta a versao aprovada na mesma linha do tempo "Comercial 0.9.5 v1": cenas separadas, voz, musica e efeitos em faixas proprias.
import sys,os,subprocess
sys.path.append(r'C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules'); os.environ.setdefault('RESOLVE_SCRIPT_LIB',r'C:\Program Files\Blackmagic Design\fusionscript.dll')
D=os.path.dirname(os.path.abspath(__file__)); FIM=3112
C=[('Acorda',0),('Abre num piscar',10.25),('Nova formula',13.45),('Cofre',17.60),('Sua senha',23.45),('Enter',27.42),('Aguenta o tranco',44.35),('Explica',46.85),('Offline e KOF',56.42),('Preco',63.30),('Ingredientes',70.16),('Baixe',74.95),('Use',81.62),('Devolva',88.37),('Final',95.30)]
Q=[round(t*30) for _,t in C]+[FIM]; os.makedirs(D+r'\clipes5',exist_ok=True)
def clipe(k):
    f=f'{D}\\clipes5\\{k+1:02d}_{C[k][0].replace(" ","_")}.mov'
    subprocess.run(['ffmpeg','-v','error','-y','-start_number',str(Q[k]),'-framerate','30','-i',f'{D}\\v5\\f\\%04d.jpg','-frames:v',str(Q[k+1]-Q[k]),'-c:v','dnxhd','-profile:v','dnxhr_hq','-pix_fmt','yuv422p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f],check=True); return f
if '--clipes' in sys.argv:
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as e: print(len(list(e.map(clipe,range(len(C))))),'clipes'); sys.exit()
cl=[f'{D}\\clipes5\\{k+1:02d}_{n.replace(" ","_")}.mov' for k,(n,_) in enumerate(C)]
import DaVinciResolveScript as d
r=d.scriptapp('Resolve'); m=r.GetProjectManager(); p=m.GetCurrentProject()
if p.GetName()!='KofTerm 0.9.5 - Nova Formula': print('outro projeto aberto:',p.GetName(),'- parei'); sys.exit(1)
t=[p.GetTimelineByIndex(i) for i in range(1,p.GetTimelineCount()+1)]; t=[x for x in t if x.GetName()=='Comercial 0.9.5 v1'][0]; p.SetCurrentTimeline(t); mp=p.GetMediaPool(); z=t.GetStartFrame()
ve=[c for k in('video','audio') for n in range(1,t.GetTrackCount(k)+1) for c in t.GetItemListInTrack(k,n)]; print('retirados',len(ve),t.DeleteClips(ve,False) if ve else ''); [t.DeleteMarkerAtFrame(f) for f in list(t.GetMarkers())]
pasta=next((f for f in mp.GetRootFolder().GetSubFolderList() if f.GetName()=='Comercial v5 aprovado'),None) or mp.AddSubFolder(mp.GetRootFolder(),'Comercial v5 aprovado'); mp.SetCurrentFolder(pasta)
AU=['voz_final_v5.wav','musica_final_v5.wav','efeitos_final_v5.wav']; tem={i.GetName():i for i in pasta.GetClipList()}; falta=[f for f in cl+[D+'\\audio\\'+a for a in AU] if os.path.basename(f) not in tem]
for i in (mp.ImportMedia(falta) if falta else []): tem[i.GetName()]=i
ok=mp.AppendToTimeline([dict(mediaPoolItem=tem[os.path.basename(f)],startFrame=0,endFrame=Q[k+1]-Q[k],recordFrame=z+Q[k],trackIndex=1,mediaType=1) for k,f in enumerate(cl)]); print('video',len(ok or []))
for k,a in enumerate(AU): print(a,bool(mp.AppendToTimeline([dict(mediaPoolItem=tem[a],startFrame=0,endFrame=FIM,recordFrame=z,trackIndex=k+1,mediaType=2)])))
for k,(n,_) in enumerate(C): t.AddMarker(Q[k],'Yellow',f'{k+1}. {n}','',1)
m.SaveProject(); c=t.GetItemListInTrack('video',1); print('clipes',len(c),'fim',t.GetEndFrame()-z,'esperado',FIM,'buracos',[i for i in range(len(c)-1) if c[i].GetEnd()!=c[i+1].GetStart()],'audio',[[(x.GetName(),x.GetDuration()) for x in t.GetItemListInTrack('audio',n)] for n in(1,2,3)])
