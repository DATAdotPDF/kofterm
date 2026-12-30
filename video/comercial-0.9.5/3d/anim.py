# blender -b --factory-startup -P anim.py -- CENA PASTA [passo]   : renderiza a cena em 480x270, 30 fps
import bpy,sys,math,os,random
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,os.path.join(D,'..')]
import grade,atos
from mathutils import Vector,Euler
from kofi import *; from brasil90 import brasil90,ceu_faixas,ACESOS
arg=sys.argv[sys.argv.index('--')+1:]; CENA=arg[0]; OUT=arg[1]; PASSO=int(arg[2]) if len(arg)>2 else 1
FPS=30; S=8*60/105.5; BT=60/105.5; S=grade.QUADROS.get(CENA.lstrip('k'),136)/FPS; N=round(S*FPS)
if CENA in('idle','pula'): N=round(4*BT*FPS)
if CENA=='teste': N=round(5.2*FPS)
cl=lambda x,a=0,b=1:max(a,min(b,x)); sm=lambda x:(lambda t:t*t*(3-2*t))(cl(x)); lp=lambda a,b,t:a+(b-a)*t
def el(t,f=2.6,d=5): return 0 if t<0 else math.exp(-d*t)*math.cos(2*math.pi*f*t)      # mola
def pul(t,a,b): return 1 if a<=t<b else 0
def pisca(t,ts): return max([0]+[1-abs(t-x-.07)/.07 for x in ts if 0<=t-x<=.14])
def salto(t,t0,dur,h):   # agacha, estica e sobe, afina no ar, cai e achata inteiro
    u=t-t0
    if -.2<u<0: return 0,1-.26*math.sin(math.pi*.5*min(1,(u+.2)/.13))*(1 if u<-.05 else 1-(u+.05)/.05*.6)
    if 0<=u<dur: q=u/dur; return 4*h*q*(1-q),1.02+.18*abs(1-2*q)**1.3
    if u>=dur: return 0,1-.30*el(u-dur,2.5,6.5)
    return 0,1
def danca(t): z,am=kofi_rig.passo(t/BT); return dict(z=z,am=am,ant=0)
class Vivo:   # quem manda na pose e o atos.py; aqui so entra o atraso dos olhos
    def __init__(s,k): s.k=k; s.ant=None; s.oz=0; s.v=0
    def pose(s,**_):
        a=atos.ator(CENA,TT,kofi_rig.passo); topo=a['z']+2.7*a['am']
        if CENA=='1' and TT<.42: a['z']=9*(1-(TT/.42)**2); topo=2.7
        if CENA=='1' and TT>=.42: a['am']-=.36*el(TT-.42,2.4,6)
        if CENA=='5': a['am']=cl(a['am']+BATE[0],.66,1.2)
        if CENA=='corre': z,m=kofi_rig.passo(TT/.4+.2); a.update(z=z*1.6,am=m)
        if s.ant is not None: s.v+=-(topo-s.ant)*.42-s.oz*.42-s.v*.38; s.oz=max(-.10,min(.26,s.oz+s.v))
        s.ant=topo; s.k.pose(oz=s.oz,**a)
BATE=[0]
TT=0
bpy.ops.wm.read_factory_settings(use_empty=True); sc=cena((480,270),28); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','mascote')); import kofi_rig; from usa import Kofi as KofiRig; K=Vivo(KofiRig()); C=bpy.context.collection; F=bpy.data.fonts.load('C:/Windows/Fonts/ariblk.ttf')
# emocoes: (palpebra de cima, de baixo, inclinacao, pupila)
EM=dict(normal=(0,0,0,1),alegre=(.05,.42,0,1.05),susto=(0,0,0,.6),desconfiado=(.45,.24,0,.95),bravo=(.42,.05,-22,.9),sono=(.96,.12,0,1))
def emo(t,*passos):
    v=EM[passos[0][1]]
    for t0,n in passos[1:]: k=sm((t-t0)/.1); v=tuple(lp(a,b,k) for a,b in zip(v,EM[n]))
    return dict(pU=v[0],pL=v[1],tilt=v[2],pup=v[3])
bg=bpy.context.scene.world.node_tree.nodes['Background']; sois=[o for o in bpy.data.objects if o.type=='LIGHT']
def liso(n,h,em=.3):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*L(h),1); b.inputs['Emission Color'].default_value=(*L(h),1); b.inputs['Emission Strength'].default_value=em; b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0; return m
def obj(v,f,m,loc=(0,0,0)):
    me=bpy.data.meshes.new('o'); me.from_pydata(v,[],f); me.materials.append(m); o=bpy.data.objects.new('o',me); C.objects.link(o); o.location=loc; return o
def cubo(w,d,h,m,loc=(0,0,0)): return obj([(x*w/2,y*d/2,z*h/2) for z in(-1,1) for y in(-1,1) for x in(-1,1)],[(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6),(4,5,7,6),(0,2,3,1)],m,loc)
def txt(s,z,m,e=.08):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=F; c.size=z; c.extrude=e; c.resolution_u=2; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(m); o=bpy.data.objects.new('t',c); C.objects.link(o); return o
def raios(a,b,y=9,cz=2.2,n=22,r=45):
    out=[]
    for k,h in enumerate((a,b)):
        v=[];f=[]
        for i in range(n): t0=2*math.pi*(i+k*.5)/n;t1=t0+math.pi/n;j=len(v);v+=[(0,0,0),(r*math.cos(t0),0,r*math.sin(t0)),(r*math.cos(t1),0,r*math.sin(t1))];f.append((j,j+1,j+2))
        out.append(obj(v,f,liso('r%d'%k,h,.75),(0,y,cz)))
    return out
def ceu(a,b):
    t=bpy.context.scene.world.node_tree; g=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); cr=t.nodes.new('ShaderNodeValToRGB'); t.links.new(g.outputs['Generated'],sp.inputs[0]); t.links.new(sp.outputs[2],cr.inputs[0]); t.links.new(cr.outputs[0],bg.inputs[0]); cr.color_ramp.elements[0].color=(*L(a),1); cr.color_ramp.elements[1].position=.5; cr.color_ramp.elements[1].color=(*L(b),1); return cr
cam=camera((0,-11.8,3.3),(0,0,1.95),36); mira=lambda p,q:(setattr(cam,'location',p),setattr(cam,'rotation_euler',(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()))
if CENA in('1','2','3','5','13','teste'): cr=ceu('B04A8A','1A1050'); brasil90(); ceu_faixas(); sois[0].data.color=(.72,.66,1); sois[0].data.energy=.75; sois[1].data.color=(1,.35,.75); sois[1].data.energy=1.1; bg.inputs[1].default_value=.32
FOCO=[]
if CENA in('1','2','3','5','13','teste'):   # luz de palco so no KOFI, mais uma poca de luz no calcadao
    kc=next(c for c in bpy.data.collections if c.name.startswith('KOFI') and 'formas' not in c.name)
    for rot,e,cor,so in (((52,0,-22),2.5,(1,.96,.92),1),((58,0,150),2.6,(.35,.85,1),1)):
        l=bpy.data.lights.new('foco','SUN'); l.energy=e; l.color=cor; l.angle=.08; o=bpy.data.objects.new('foco',l); C.objects.link(o); o.rotation_euler=[G(x) for x in rot]; o.light_linking.receiver_collection=kc; FOCO.append((l,e))
    l=bpy.data.lights.new('poca','SPOT'); l.energy=1500; l.spot_size=G(52); l.spot_blend=.7; l.color=(1,.9,.95); o=bpy.data.objects.new('poca',l); C.objects.link(o); o.location=(0,-3,10); o.rotation_euler=(Vector((0,.6,0))-Vector((0,-3,10))).to_track_quat('-Z','Y').to_euler(); FOCO.append((l,1500))
if CENA=='1':
    def q(t):
        T=.42
        if t<T: K.pose(z=9*(1-(t/T)**2),am=1.25,torce=25*(1-t/T),**emo(0,(0,'susto')))
        else:
            u=t-T; z,am=salto(t,2.55,.5,.8); mao=sm((t-1.35)/.15)*(1-sm((t-2.35)/.12)); fe=sm((t-3.0)/.15)
            K.pose(z=z,am=am-.40*el(u,2.4,5),pisca=1 if u<.4 else pisca(t,(1.0,3.8)),olho=1+.08*fe,**emo(t,(0,'susto'),(1.3,'alegre'),(2.5,'susto'),(3.0,'alegre')),lado=-8*mao+4*math.sin(t*9)*mao,cD=mao*(.75+.45*math.sin(t*17)),cE=.35*fe,yaw=6*math.sin(t*2)*(1-fe),olhar=(.25*mao,.1+.3*fe),ant=0,frente=-5*fe)
        k=el(t-T,9,9) if t>T else 0; mira((.12*k,-11.8+.9*sm(t/S),3.3+.16*k),(0,0,1.95+.1*k))
if CENA=='2':
    zs=[txt('Z',.55+.18*i,liso('z','FFFFFF',.9),.05) for i in range(3)]; AC=2.42
    noite=[(L('14205A'),L('060A24')),(L('B04A8A'),L('1A1050'))]
    def q(t):
        d=sm((t-AC)/.18); u=t-AC; cr.color_ramp.elements[0].color=(*mix(noite[0][0],noite[1][0],d),1); cr.color_ramp.elements[1].color=(*mix(noite[0][1],noite[1][1],d),1)
        for s,(a,b) in zip(sois,((.3,.75),(.25,1.1))): s.data.energy=lp(a,b,d)
        for l_,e in FOCO: l_.energy=e*lp(.16,1,d)
        for b_,e in ACESOS: b_.inputs['Emission Strength'].default_value=e*lp(.22,1,d)
        for i,z in enumerate(zs): f=(t*.5+i/3)%1; z.location=(1.1+1.3*f,-.4,3.1+1.9*f) if t<AC else (0,0,-30); z.rotation_euler=(G(90),G(18*math.sin(t*3+i)),0); z.scale=(.3+f,)*3
        r=math.sin(t*2.6)
        if u<0: K.pose(x=-1.1,am=.84+.07*r,frente=6+2*r,**emo(0,(0,'sono')))
        else:
            h,am=salto(t,AC,.42,1.25); dd=danca(t) if u>1 else {}
            K.pose(**dict(dict(x=-1.1,z=h,am=am,pisca=pisca(t,(3.6,)),olho=1.05,**emo(t,(0,'susto'),(3.15,'alegre')),olhar=(.75*sm((u-.5)/.15),.1),ant=18*el(u,2,3),cE=.4*sm(u/.1)*(1-sm((u-.6)/.2)),cD=.4*sm(u/.1)*(1-sm((u-.6)/.2))),**dd))
        mira((.6,-12.2,3.2),(.6,0,2.0))
if CENA=='3':
    cz,ce,ou,es=liso('cz','8FA3C4'),liso('ce','5B6E93'),liso('ou','FFC928',.4),liso('es','1A2238',.05); X=2.15
    co=[cubo(.14,1.7,2.3,cz,(X-1.08,.2,1.15)),cubo(.14,1.7,2.3,cz,(X+1.08,.2,1.15)),cubo(2.3,1.7,.14,cz,(X,.2,.07)),cubo(2.3,1.7,.14,cz,(X,.2,2.23)),cubo(2.3,.1,2.3,es,(X,1.0,1.15))]
    dob=bpy.data.objects.new('dob',None); C.objects.link(dob); dob.location=(X+1.1,-.68,1.15); pt=cubo(2.2,.16,2.2,ce,(-1.1,0,0)); pt.parent=dob; ro=bpy.data.objects.new('ro',None); C.objects.link(ro); ro.parent=dob; ro.location=(-1.1,-.16,0)
    for a in range(3): b=cubo(1.05,.1,.12,ou); b.parent=ro; b.rotation_euler=(0,G(60*a),0)
    ca=txt('SENHA',.3,ou,.03); ca.parent=dob; ca.location=(-1.1,-.1,.8); ca.rotation_euler=(G(90),0,0)
    ast=[txt('*',1.0,ou,.07) for _ in range(6)]; FE=2.60
    def q(t):
        for i,o in enumerate(ast):
            f=cl((t-.35-.19*i)/.70); 
            if f<=0: o.location=(-1.9+.42*i-1.0,-1.6,3.9+.1*math.sin(t*5+i)-.0+(1-sm(t/.3))*5); s=1
            else: a=(-2.9+.42*i,-1.6,3.9); b=(X-.5+.2*i,.35,.62); o.location=(lp(a[0],b[0],sm(f)),lp(a[1],b[1],sm(f)),lp(a[2],b[2],f)+1.5*math.sin(math.pi*f)); s=lp(1,.8,f)
            o.rotation_euler=(G(90),G(300*f),0); o.scale=(s,)*3
        ab=1-sm((t-2.28)/(FE-2.28)); dob.rotation_euler=(0,0,G(118*ab+7*el(t-FE,5,9)*(t>FE))); ro.rotation_euler=(0,G(-420*sm((t-FE-.12)/.6)),0); k=el(t-FE,9,10) if t>FE else 0
        i=cl((t-.55)/2); z,am=salto(t,2.62,.4,.5); K.pose(x=-1.75,z=z,am=am,yaw=16*sm(t/.4),olhar=(lp(-.1,.95,i),lp(.75,-.15,i)),pisca=pisca(t,(.4,)),olho=1.05,**emo(t,(0,'normal'),(.7,'desconfiado'),(2.6,'susto'),(3.15,'alegre')),lado=lp(-3,9,sm((t-2.6)/.4))-4*k,cD=.8*sm((t-2.6)/.12)*(1-sm((t-3.2)/.25)),ant=10*math.sin(t*4)); mira((.2,-12.4+.6*sm(t/S),3.3+.12*k),(.2,0,1.85))
if CENA=='5':
    random.seed(3); pal=['ls -la','cd ..','ping','git push','sudo','grep','cat','ssh','nano','top','ip r','chmod','Ctrl+V','tar','curl']; ms=[liso('t%d'%i,h,.5) for i,h in enumerate(('FFFFFF','FFE23A','7BFFA8','FF7A6B'))]; esc=liso('jan','0D1020',.1); bar=liso('bar','C9D6F2',.4); I=[]
    for i in range(34):
        if i%3==2: o=cubo(1.15,.12,.8,esc); b=cubo(1.15,.14,.16,bar); b.parent=o; b.location=(0,0,.36); r=0
        else: o=txt(pal[(i*7)%15],.62,ms[i%4],.07); r=G(90)
        I.append((o,.05+i*.112,random.uniform(-.9,.9),random.uniform(-1,1),random.uniform(-200,200),r))
    def q(t):
        am=1;la=0
        for o,t0,x,s,g,r in I:
            u=t-t0; tc=.42
            if u<0: o.location=(0,0,-30); continue
            if u<tc: o.location=(x*1.2,-.75,9.5-(9.5-3.2)*(u/tc)**1.4); rt=0
            else: w=u-tc; o.location=(x*1.2+(3.2 if x>0 else -3.2)*(1+abs(s))*w,-.75-1.1*w,3.2+5.2*w-9.5*w*w); rt=w; e=el(w,3.2,8); am-=.17*e; la+=(-5 if x>0 else 5)*e
            o.rotation_euler=(r+G(g*.6*rt),G(g*rt),0)
        BATE[0]=am-1; f=0; K.pose(am=cl(am,.66,1.18)+.06*f,lado=cl(la,-13,13)+3*math.sin(t*7),frente=-4*f,**emo(t,(0,'normal'),(.4,'susto'),(.95,'bravo'),(4.0,'alegre')),olhar=(.5*math.sin(t*6),.45*(1-f)),olho=1.04,ant=18*math.sin(t*9),cE=.45*f,cD=.45*f); mira((0,-12.4,3.5),(0,0,2.25))
if CENA=='8':
    R=raios('12B254','00852F'); obj([(-40,-20,0),(40,-20,0),(40,9,0),(-40,9,0)],[(0,1,2,3)],liso('ch','06762E',.25)); B0=1.62
    def q(t):
        for o in R: o.rotation_euler=(0,G(t*9),0)
        z,am=salto(t,B0-.5,.5,1.3); gi=360*sm((t-B0+.5)/.5); fe=sm((t-B0)/.12); dd=danca(t); a=dict(x=-2.3,z=z,am=am,yaw=12-gi,olhar=(.8*fe,.2),olho=1.04,pisca=pisca(t,(.6,)),**emo(t,(0,'desconfiado'),(1.1,'susto'),(2.1,'alegre')),cE=.5*fe*(1-sm((t-2.6)/.3)),cD=.5*fe*(1-sm((t-2.6)/.3)),ant=dd['ant'])
        if t<1 or t>2.7: a.update(z=dd['z'],am=dd['am'],lado=0)
        K.pose(**a); mira((0,-12.4,2.9),(0,0,2.05))
if CENA=='9':
    raios('1B2140','0E1228'); obj([(-40,-20,0),(40,-20,0),(40,9,0),(-40,9,0)],[(0,1,2,3)],liso('ch','0B0F22',.1)); V=2.95
    def q(t):
        f=sm((t-V)/.1); d=sm((t-1.0)/.5); K.pose(x=-2.5,am=1+.02*math.sin(t*3)-.2*el(t-V,2.4,6)*(t>V),yaw=lp(6,20,d),lado=lp(0,7,d)*(1-f),frente=lp(0,8,d)*(1-f)-5*f,olhar=(lp(.05,.9,d)*(1-f)+.12*f,lp(0,-.15,d)*(1-f)+.05*f),pisca=pisca(t,(.35,.62)),olho=1+.08*f,**emo(t,(0,'normal'),(1.0,'desconfiado'),(V,'susto'),(V+.7,'alegre')),ant=lp(4*math.sin(t*2),35*el(t-V,2,3),f)); mira((0,-11.8+1.2*f*1,2.9),(0,0,2.0))
if CENA=='13':
    def q(t):
        d=danca(t); z,am=salto(t,.75,.5,.45); fe=sm((t-.7)/.1); a=dict(d,olhar=(.1,.15),olho=1.05,pisca=pisca(t,(2.3,)),**emo(t,(0,'alegre')),cE=.45*max(0,math.sin(math.pi*t/BT)),cD=.45*max(0,-math.sin(math.pi*t/BT)))
        if .6<t<1.7: a.update(z=z,am=am,lado=0,cE=.6*fe,cD=.6*fe,torce=0)
        a['pisca']=max(a['pisca'],0); K.pose(x=0,**a); mira((0,-18.2+.8*sm(t/S),3.0),(0,0,3.0))
if CENA=='teste':
    def q(t):
        d=danca(t) if t<3*BT else {}; z,am=salto(t,3.95,.5,1.0)
        if t>3.6: d=dict(z=z,am=am)
        K.pose(**dict(dict(yaw=8,olhar=(.15,.1),pisca=pisca(t,(1.8,3.6)),**emo(t,(0,'alegre'),(1.8,'normal'),(3.7,'alegre'))),**d)); mira((0,-12.6,3.3),(0,0,2.2))
if CENA[0]=='k' or CENA=='corre':
    sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=400
    if CENA=='corre': N=24
    def q(t): K.pose(); mira((0,-12.5,2.7),(0,0,2.0)); cam.data.lens=75
if CENA in('idle','pula'):
    sc.render.film_transparent=True
    def q(t):
        d=danca(t); K.pose(**dict(d,yaw=14,olhar=(.8,.15),pisca=pisca(t,(1.2,)),olho=1.03,pL=.3)); mira((0,-11,2.6),(0,0,1.95)); sc.render.resolution_x=300; sc.render.resolution_y=300; cam.data.lens=60
cam.data.lens={'1':43,'2':40,'3':39,'5':42,'8':41,'9':43,'13':37,'teste':39}.get(CENA,cam.data.lens)
sc.render.use_persistent_data=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA' if CENA in('idle','pula','corre') or CENA[0]=='k' else 'RGB'; sc.render.image_settings.compression=15
try:
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
    for x in p.devices: x.use=True
    sc.cycles.device='GPU'; sc.cycles.denoiser='OPTIX'
except Exception as e: print('CPU',e)
os.makedirs(OUT,exist_ok=True)
for f in range(0,N,PASSO): TT=f/FPS; q(TT); sc.render.filepath=f'{OUT}/{f:04d}.png'; bpy.ops.render.render(write_still=True)
print('PRONTO',CENA,N)
