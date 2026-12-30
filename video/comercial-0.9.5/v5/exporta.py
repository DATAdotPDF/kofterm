import sys,os,time
sys.path.append(r'C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules'); os.environ.setdefault('RESOLVE_SCRIPT_LIB',r'C:\Program Files\Blackmagic Design\fusionscript.dll')
import DaVinciResolveScript as d
r=d.scriptapp('Resolve'); p=r.GetProjectManager().GetCurrentProject(); t=p.GetCurrentTimeline(); print(p.GetName(),t.GetName(),'fila atual',len(p.GetRenderJobList()))
print('formato',p.SetCurrentRenderFormatAndCodec('mp4','H264') or p.SetCurrentRenderFormatAndCodec('mp4','H264_NVIDIA'),p.GetCurrentRenderFormatAndCodec())
print('ajustes',p.SetRenderSettings(dict(SelectAllFrames=True,TargetDir=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'final'),CustomName='kofterm_0.9.5_nova_formula',ExportVideo=True,ExportAudio=True,FormatWidth=1920,FormatHeight=1080,FrameRate=30.0,VideoQuality=16000,AudioCodec='aac',AudioSampleRate=48000,ColorSpaceTag='Rec.709',GammaTag='Rec.709')))
j=p.AddRenderJob(); print('trabalho',j); p.StartRendering([j]); a=time.time()
while p.IsRenderingInProgress() and time.time()-a<270: time.sleep(2)
print(p.GetRenderJobStatus(j)); r.GetProjectManager().SaveProject()
