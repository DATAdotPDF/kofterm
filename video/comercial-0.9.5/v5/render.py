# blender -b --factory-startup -P v5/render.py -- MODO PASTA INICIO FIM PASSO LARGURA AMOSTRAS   (MODO: kofi | fundo)
import os,sys,json
A=sys.argv[sys.argv.index('--')+1:]; MODO,OUT=A[0],A[1]; A5=[int(x) for x in A[2:]] if len(A)>2 else []
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); __file__=V+'/3d/filme.py'; sys.argv=sys.argv[:sys.argv.index('--')+1]+['1',OUT]
t=open(__file__,encoding='utf-8').read(); exec(compile(t[:t.index("extra=lambda t,f:None")],'mundo','exec'))
cam.location=(0,-12.4,3.0); cam.rotation_euler=(Vector((0,0,2.3))-Vector((0,-12.4,3.0))).to_track_quat('-Z','Y').to_euler(); cam.data.lens=40
import kofi_vida as KV, kofi_rig as KR
for o in [o for o in bpy.data.objects if o.name.startswith(('KOFI','forma_'))]: bpy.data.objects.remove(o)
rig=KR.monta(V+'/3d/rotulo_m.png'); BD=KV.bandeira(rig); kc=next(c for c in bpy.data.collections if c.name.startswith('KOFI') and 'formas' not in c.name and len(c.all_objects))
for o in bpy.data.objects:
    if o.name.startswith('foco'): o.light_linking.receiver_collection=kc
sc.render.use_persistent_data=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=15
p_=bpy.context.preferences.addons['cycles'].preferences; p_.compute_device_type='OPTIX'; p_.get_devices()
for x in p_.devices: x.use=True
sc.cycles.device='GPU'; sc.cycles.denoiser='OPTIX'; os.makedirs(OUT,exist_ok=True)
if MODO=='fundo':
    for o in [o for o in bpy.data.objects if o.name.startswith("KOFI")]: o.hide_render=True
    poca.hide_render=False; poca.location=(-1,-3,10); sc.render.resolution_x,sc.render.resolution_y=(1920,1080) if os.environ.get('GRANDE') else (960,540); sc.cycles.samples=160 if os.environ.get('GRANDE') else 96; sc.render.image_settings.color_mode='RGB'
    for n,d in (('normal',1),('escuro',0)): luz(d,0); sc.render.filepath=f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True)
else:
    for g in GR.values():
        for o in g: bpy.data.objects.remove(o)
    poca.data.energy=900; sc.render.use_persistent_data=bool(os.environ.get('PERS'))
    E=json.load(open(V+'/v5/poses.json')); a,b,s,L,am=A5; sc.render.film_transparent=True; sc.render.resolution_x,sc.render.resolution_y=L,L*9//16; sc.cycles.samples=am; sc.render.image_settings.color_mode='RGBA'
    for f in (range(a,min(b,len(E)),s) if not os.environ.get('SO') else [int(x) for x in os.environ['SO'].split(',')]):
        if os.environ.get('CONTINUA') and os.path.exists(f'{OUT}/{f:04d}.png'): continue
        t=f/30; q=E[f]; e=sm((t-8.42)/.12)*1
        for l_,en in FOCO: l_.energy=en*lp(.18,1,e)
        for s_,(m0,m1) in zip(sois,((.22,.75),(.2,1.1))): s_.data.energy=lp(m0,m1,e)
        kofi_rig.pose(rig,**q); KV.olhar(rig,q['alvo'],q.get('tonto')); KV.agita(BD,t,q.get('band',0)); poca.location=(q['x'],-3+q['y'],10); bpy.context.view_layer.update(); sc.render.filepath=f'{OUT}/{f:04d}.png'
        if os.environ.get('RECORTE'):      # so a area do KOFI (com folga para curvar, pular e levar a bandeirinha)
            from bpy_extras.object_utils import world_to_camera_view as w2c
            X_,Y_,Z_=q['x'],q['y'],q['z']; pp=[w2c(sc,cam,Vector((X_+a_,Y_-1.2,Z_+c_))) for a_ in (-3.1,3.1) for c_ in (-.6,5.6)]; R_=sc.render; R_.use_border=True; R_.use_crop_to_border=False
            R_.border_min_x=max(0,min(v.x for v in pp)); R_.border_max_x=min(1,max(max(v.x for v in pp),.02)); R_.border_min_y=max(0,min(v.y for v in pp)); R_.border_max_y=min(1,max(v.y for v in pp))
        bpy.ops.render.render(write_still=True)
print('PRONTO',MODO)
