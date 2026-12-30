# blender -b --factory-startup -P filme.py -- CENA PASTA [quadros,separados | passo:N]
# Todas as cenas no mesmo mundo e na mesma camera. A viagem para a direita emenda uma cena na outra.
import os,sys
D=os.path.dirname(os.path.abspath(__file__)); t_=open(D+'/anim.py',encoding='utf-8').read(); exec(compile(t_[:t_.index('cam=camera(')].replace('PASSO=int(arg[2]) if len(arg)>2 else 1','PASSO=1'),'base','exec'))
K=K.k; rig=K.rig; N=grade.QUADROS[CENA]; E=atos.ensaia(CENA); TT=0
cam=camera((0,-12.4,3.0),(0,0,2.3),40); cr=ceu('B04A8A','1A1050'); GR=brasil90(); ceu_faixas()
sois[0].data.color=(.72,.66,1); sois[1].data.color=(1,.35,.75); bg.inputs[1].default_value=.32
kc=next(c for c in bpy.data.collections if c.name.startswith('KOFI') and 'formas' not in c.name); FOCO=[]
for rot,e,cor in (((52,0,-22),2.5,(1,.96,.92)),((58,0,150),2.4,(.35,.85,1))):
    l=bpy.data.lights.new('foco','SUN'); l.energy=e; l.color=cor; l.angle=.08; o=bpy.data.objects.new('foco',l); C.objects.link(o); o.rotation_euler=[G(x) for x in rot]; o.light_linking.receiver_collection=kc; FOCO.append((l,e))
l=bpy.data.lights.new('poca','SPOT'); l.energy=1500; l.spot_size=G(52); l.spot_blend=.7; l.color=(1,.9,.95); poca=bpy.data.objects.new('poca',l); C.objects.link(poca); poca.rotation_euler=(Vector((0,.6,0))-Vector((0,-3,10))).to_track_quat('-Z','Y').to_euler()
def luz(d,foco=1):   # d=1 crepusculo normal, d=0 luzes apagadas
    for s,(a,b) in zip(sois,((.22,.75),(.2,1.1))): s.data.energy=lp(a,b,d)
    for b_,e in ACESOS: b_.inputs['Emission Strength'].default_value=e*lp(.17,1,d)
    for l_,e in FOCO: l_.energy=e*lp(.16 if foco<1 else .92,1,d)
    poca.data.energy=lp(250 if foco<1 else 2100,1500,d)
extra=lambda t,f:None
if CENA=='2':
    zs=[txt('Z',.55+.18*i,liso('z','FFFFFF',.9),.05) for i in range(3)]; AC=2.42
    def extra(t,f):
        luz(sm((t-AC)/.10),0)
        for i,z in enumerate(zs): g=(t*.5+i/3)%1; z.location=(1.3+1.0*g,-.4,3.1+1.6*g) if .7<t<AC else (0,0,-30); z.rotation_euler=(G(90),G(14*math.sin(t*3+i)),0); z.scale=(.3+g,)*3
if CENA=='9':
    def extra(t,f): luz(0,1)
if CENA=='3':
    cz,ce,ou,es=liso('cz','8FA3C4',.16),liso('ce','6F86B4',.16),liso('ou','FFC928',.5),liso('es','1A2238',.05); X=2.15; FE=2.60
    for c in (((.14,1.7,2.3),(X-1.08,.2,1.15)),((.14,1.7,2.3),(X+1.08,.2,1.15)),((2.3,1.7,.14),(X,.2,.07)),((2.3,1.7,.14),(X,.2,2.23))): cubo(*c[0],cz,c[1])
    cubo(2.3,.1,2.3,es,(X,1.0,1.15)); dob=bpy.data.objects.new('dob',None); C.objects.link(dob); dob.location=(X+1.1,-.68,1.15); pt=cubo(2.2,.16,2.2,ce,(-1.1,0,0)); pt.parent=dob; ro=bpy.data.objects.new('ro',None); C.objects.link(ro); ro.parent=dob; ro.location=(-1.1,-.16,0)
    for a in range(3): b=cubo(1.05,.1,.12,ou); b.parent=ro; b.rotation_euler=(0,G(60*a),0)
    ast=[txt('*',1.0,ou,.07) for _ in range(6)]
    def extra(t,f):
        for i,o in enumerate(ast):
            g=cl((t-.60-.17*i)/.75); a=(-2.9+.42*i,-1.6,4.0+.05*math.sin(t*4+i)); b=(X-.5+.2*i,.35,.62); o.location=(lp(a[0],b[0],sm(g)),lp(a[1],b[1],sm(g)),lp(a[2],b[2],g*g)+.7*math.sin(math.pi*g)); o.rotation_euler=(G(90),G(300*g),0); o.scale=(lp(1,.8,g),)*3
        ab=1-sm((t-2.30)/(FE-2.30)); dob.rotation_euler=(0,0,G(118*ab+4*el(t-FE,4,9)*(t>FE))); ro.rotation_euler=(0,G(-300*sm((t-FE-.12)/.7)),0)
if CENA=='5':
    random.seed(3); pal=['ls -la','cd ..','ping','git push','sudo','grep','cat','ssh','nano','top','ip r','chmod','Ctrl+V','tar','curl']; ms=[liso('t%d'%i,h,.7) for i,h in enumerate(('FFFFFF','FFE23A','7BFFA8','FF7A6B'))]; esc=liso('jan','0D1020',.1); bar=liso('bar','C9D6F2',.5); I=[]
    for i in range(26):
        if i%3==2: o=cubo(1.15,.12,.8,esc); b=cubo(1.15,.14,.16,bar); b.parent=o; b.location=(0,0,.36); r=0
        else: o=txt(pal[(i*7)%15],.62,ms[i%4],.07); r=G(90)
        I.append((o,.42+i*.112,random.uniform(-.9,.9),random.uniform(-1,1),random.uniform(-160,160),r))
    def extra(t,f):
        for o,t0,x,s,g,r in I:
            u=t-t0; tc=.42; o.location=(0,0,-30)
            if u<0: continue
            if u<tc: o.location=(x*1.2,-.75,9.5-(9.5-3.2)*(u/tc)**1.4); w=0
            else: w=u-tc; o.location=(x*1.2+(3.2 if x>0 else -3.2)*(1+abs(s))*w,-.75-1.1*w,3.2+5.2*w-9.5*w*w)
            o.rotation_euler=(r+G(g*.6*w),G(g*w),0)
    for i,q in enumerate(E): t=i/FPS; q['am']=cl(q['am']-sum(.10*el(t-t0-.42,3.0,9) for _,t0,*_ in I if 0<t-t0-.42<.5),.62,1.3)
# enquadramento de cada plano: (camera, alvo, lente, quanto avanca por segundo)
CAM={'1':((0,-12.4,3.0),(0,0,2.3),40,.10),'2':((.7,-11.6,2.8),(.6,0,2.0),40,.16),'3':((0,-12.0,3.0),(0,0,2.05),40,.10),'5':((0,-12.0,2.5),(0,0,2.75),38,.10),'7':((0,-12.4,2.3),(0,0,1.75),50,0),
 '8':((.5,-9.6,2.7),(.35,0,2.2),42,.14),'9':((.1,-7.6,2.9),(0,0,2.55),44,.55),'10':((.3,-10.2,2.6),(.2,0,2.35),42,.12),'11':((.4,-9.0,2.7),(.3,0,2.35),42,.14),'13':((0,-16.6,3.0),(0,0,2.62),40,.10)}
def camera_em(f):
    a,b,le,v=CAM[CENA]; a,b=Vector(a),Vector(b); fs=[x for x in grade.quadros(CENA,'p')+grade.quadros(CENA,'d')]; k=0
    ini=max([x for x in fs if x<=f and x-1 not in fs] or [0]); a=a+(b-a).normalized()*v*(f-ini)/FPS; cam.location=a; cam.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler(); cam.data.lens=le
if CENA=='7':      # cartela: so o KOFI, recortado
    sc.render.film_transparent=True
    for g in GR.values():
        for o in g: o.hide_render=True
    poca.hide_render=True
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
sc.render.use_persistent_data=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA' if CENA=='7' else 'RGB'; sc.render.image_settings.compression=15; sc.render.motion_blur_shutter=.5
p_=bpy.context.preferences.addons['cycles'].preferences; p_.compute_device_type='OPTIX'; p_.get_devices()
for x in p_.devices: x.use=True
sc.cycles.device='GPU'; sc.cycles.denoiser='OPTIX'; os.makedirs(OUT,exist_ok=True)
base=[(o,o.location.x) for o in GR['longe']]; a3=arg[2] if len(arg)>2 else ''
FS=[int(x) for x in a3.split(',') if x] if ',' in a3 else (grade.quadros(CENA,'p')+grade.quadros(CENA,'d'))[::int(a3) if a3 else 1]
luz(1)
for f in FS:
    t=f/FPS; extra(t,f); camera_em(f); kofi_rig.pose(rig,**E[f]); cx=lambda g:atos.camx(CENA,g); mov=[(cam,0.),(rig,0.),(poca,E[f]['x'])]+base; poca.location=(0,-3,10); viaja=abs(cx(f-1)-cx(f+1))>1e-4; sc.render.use_motion_blur=viaja
    for o,b in mov:
        if o.animation_data and o is not rig: o.animation_data_clear()
        if o is rig and rig.animation_data: rig.animation_data.action=None
        if viaja:
            for q,g in ((0,f-1),(2,f+1)): o.location.x=b+cx(g); o.keyframe_insert('location',index=0,frame=q)
        o.location.x=b+cx(f)
    sc.frame_set(1); bpy.context.view_layer.update(); sc.render.filepath=f'{OUT}/{f:04d}.png'; bpy.ops.render.render(write_still=True)
print('PRONTO',CENA,len(FS))
