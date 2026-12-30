# Mascote do KofTerm: pecas separadas em cada junta, cor por vertice suave (gouraud), textura pequena so no rotulo. Arte propria.
import bpy,sys,math,os
from mathutils import Vector,Matrix,Euler
D=os.path.dirname(os.path.abspath(__file__)); C=None
L=lambda h:tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)); mix=lambda a,b,t:tuple(x+(y-x)*max(0,min(1,t)) for x,y in zip(a,b)); G=math.radians
def emi(n,tex=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0
    if tex: a=t.nodes.new('ShaderNodeTexImage'); a.image=tex
    else: a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='c'
    t.links.new(a.outputs[0],b.inputs['Base Color']); t.links.new(a.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.3; return m
class Mascote:
    def __init__(s,loc=(0,0,0),pose='oi'):
        s.V=bpy.data.materials.get('v') or emi('v'); im=bpy.data.images.get('rot96')
        if not im: im=bpy.data.images.load(D+'/rotulo_m.png'); im.name='rot96'; im.scale(128,160)
        s.T=bpy.data.materials.get('t') or emi('t',im); s.r=s.no('raiz',None,loc); s.monta(); getattr(s,pose)()
    def no(s,n,p,loc=(0,0,0)):
        o=bpy.data.objects.new(n,None); bpy.context.collection.objects.link(o); o.location=loc; o.parent=p; return o
    def peca(s,v,f,cor,p,loc=(0,0,0),rot=(0,0,0),mat=None,uv=None,sm=True):
        me=bpy.data.meshes.new('p'); me.from_pydata(v,[],f); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER')
        for l in me.loops: ca.data[l.index].color=(*cor(Vector(v[l.vertex_index])),1)
        if uv:
            u=me.uv_layers.new()
            for l in me.loops: u.data[l.index].uv=uv[l.vertex_index]
        me.materials.append(mat or s.V)
        for q in me.polygons: q.use_smooth=sm
        o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); o.parent=p; o.location=loc; o.rotation_euler=rot; return o
    def bola(s,r,cor,p,loc=(0,0,0),e=(1,1,1),seg=8,an=6,rot=(0,0,0)):
        v=[(0,0,r*e[2])]+[(r*math.sin(math.pi*j/an)*math.cos(2*math.pi*i/seg)*e[0],r*math.sin(math.pi*j/an)*math.sin(2*math.pi*i/seg)*e[1],r*math.cos(math.pi*j/an)*e[2]) for j in range(1,an) for i in range(seg)]+[(0,0,-r*e[2])]; n=len(v)-1
        f=[(0,1+i,1+(i+1)%seg) for i in range(seg)]+[(1+j*seg+i,1+(j+1)*seg+i,1+(j+1)*seg+(i+1)%seg,1+j*seg+(i+1)%seg) for j in range(an-2) for i in range(seg)]+[(n,n-seg+(i+1)%seg,n-seg+i) for i in range(seg)]
        return s.peca(v,f,cor,p,loc,rot)
    def tubo(s,r0,r1,h,cor,p,n=7):
        v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in ((r0,0),(r1,-h)) for i in range(n)]
        return s.peca(v,[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],cor,p)
    def monta(s):
        w,d,h=2.3,.95,2.9; s.w,s.d,s.h=w,d,h; s.corpo=s.no('corpo',s.r,(0,0,.62)); A,B=L('0B1E86'),L('3A6BFF')
        # caixa abaulada: 4x6 na frente
        X,Z=4,6; inf=lambda x,z:(x*w/2*(1+.05*math.sin(math.pi*z)),(1+.05*math.cos(x*math.pi/2)),z*h)
        for lado in (-1,1):
            v=[];uv=[]
            for j in range(Z+1):
                for i in range(X+1):
                    x=-1+2*i/X; z=j/Z; q=inf(x,z); v.append((q[0],lado*d/2*(1+.22*math.cos(x*math.pi/2)*math.sin(math.pi*z)),q[2])); uv.append((i/X,z))
            f=[(j*(X+1)+i,j*(X+1)+i+1,(j+1)*(X+1)+i+1,(j+1)*(X+1)+i) for j in range(Z) for i in range(X)]
            s.peca(v,f if lado<0 else [q[::-1] for q in f],lambda q:mix(A,B,q.z/h),s.corpo,mat=s.T if lado<0 else None,uv=uv)
        for x in (-1,1):
            v=[(inf(x,j/Z)[0],y*d/2,j/Z*h) for j in range(Z+1) for y in (-1,1)]; f=[(2*j,2*j+1,2*j+3,2*j+2) for j in range(Z)]; s.peca(v,f,lambda q:mix(A,B,q.z/h*.8),s.corpo)
        v=[(-1+2*i/X,y) for i in range(X+1) for y in (-1,1)]; s.peca([(a*w/2,y*d/2,h) for a,y in v],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(X)],lambda q:L('5C86FF'),s.corpo)
        # olhos juntos, meio dentro da caixa, com palpebra propria
        s.olho=[];s.palp=[]
        for k in (-1,1):
            o=s.no('olho',s.corpo,(k*.37,-d/2+.06,h+.1)); s.bola(.46,lambda q:mix(L('C9D6F2'),(1,1,1),q.z+.6),o,e=(.84,.62,1.12),seg=10,an=8); pu=s.no('pupila',o,(-k*.05,-.225,.02)); s.bola(.2,lambda q:L('0A0C18'),pu,e=(.8,.42,1.2)); s.bola(.065,lambda q:(1,1,1),pu,(.05,-.08,.1)); s.olho.append(pu)
            pa=s.bola(.5,lambda q:mix(L('1B3FC4'),L('5C86FF'),q.z+.4),o,e=(.86,.66,1.12),seg=10,an=8); pa.scale=(0,0,0); s.palp.append(pa)
        # cursor piscando no topo, como uma antena
        s.ant=s.no('antena',s.corpo,(0,.18,h)); c=s.tubo(.045,.045,-.45,lambda q:L('22C55E'),s.ant); s.peca([(x*.13,y*.07,z) for z in (.42,.92) for y in (-1,1) for x in (-1,1)],[(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6),(4,5,7,6),(0,2,3,1)],lambda q:mix(L('159A45'),L('6BFF9C'),(q.z-.4)*2),s.ant,sm=False)
        am=lambda q:mix(L('E08A00'),L('FFE23A'),q.z*1.2+1); s.om=[];s.co=[];s.ma=[]
        for k in (-1,1):
            o=s.no('ombro',s.corpo,(k*(w/2+.02),0,1.75)); s.bola(.16,lambda q:L('FFD21E'),o); s.tubo(.14,.12,.55,am,o); c=s.no('cotovelo',o,(0,0,-.55)); s.bola(.13,lambda q:L('FFC91E'),c); s.tubo(.12,.13,.5,am,c)
            m=s.no('mao',c,(0,0,-.55)); br=lambda q:mix(L('B9C7E8'),(1,1,1),q.z*1.6+.9); s.tubo(.19,.2,.1,lambda q:L('E8EEFF'),m); s.bola(.27,br,m,(0,0,-.2),(1,.72,1))
            for a in (-1,0,1): s.bola(.115,br,m,(a*.155,-.02,-.46),(1,1,1.5),6,5,(0,G(-a*14),0))
            s.bola(.115,br,m,(-k*.27,-.05,-.18),(1,1,1.45),6,5,(0,G(k*62),0)); s.om.append(o); s.co.append(c); s.ma.append(m)
        s.pe=[]
        for k in (-1,1):
            q0=s.no('quadril',s.r,(k*.55,0,.68)); s.tubo(.15,.15,.36,am,q0); p=s.no('pe',q0,(0,0,-.36)); s.bola(.36,lambda q:mix(L('8E0D16'),L('FF5A46'),q.z*2+.7),p,(0,-.2,-.06),(.95,1.45,.72),9,6); s.bola(.375,lambda q:mix(L('B9C7E8'),(1,1,1),q.z*3+.8),p,(0,-.2,-.2),(.97,1.47,.32),9,5); s.bola(.13,lambda q:(1,1,1),p,(0,-.42,.15),(1.3,.5,.4),6,4); s.pe.append(q0)
    def R(s,o,x=0,y=0,z=0): o.rotation_euler=(G(x),G(y),G(z))
    def fecha(s,t):
        for p in s.palp: p.scale=(1,1,1)
        for o in s.olho: o.scale=(0,0,0)
    def oi(s):
        s.R(s.corpo,0,-4,0); s.R(s.om[1],0,-128,0); s.R(s.co[1],0,-28,0); s.R(s.ma[1],0,12,0); s.R(s.om[0],0,34,0); s.R(s.co[0],0,-72,0); s.R(s.ant,0,14,0); s.R(s.pe[1],0,0,16); s.R(s.pe[0],0,0,-10)
    def festa(s):
        s.r.location.z+=.75; s.corpo.scale=(.94,.94,1.08); s.R(s.corpo,0,5,0); s.R(s.om[1],0,-150,0); s.R(s.om[0],0,150,0); s.R(s.co[1],0,-12,0); s.R(s.co[0],0,12,0); s.R(s.pe[0],38,8,-12); s.R(s.pe[1],-30,-14,12); s.R(s.ant,0,-22,0)
        for o in s.olho: o.location.z+=.12; o.scale=(1.15,1,1.15)
    def sono(s):
        s.corpo.scale=(1.05,1.05,.92); s.R(s.corpo,7,8,0); s.R(s.om[1],4,-8,0); s.R(s.om[0],4,10,0); s.R(s.ant,0,62,0); s.R(s.pe[0],0,0,-22); s.R(s.pe[1],0,0,22); s.fecha(0)
def cena(res=(426,240),samples=64):
    sc=bpy.context.scene; W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; b=W.node_tree.nodes['Background']; b.inputs[0].default_value=(*L('8CC4FF'),1); b.inputs[1].default_value=.75
    for r,e,c in (((48,0,-36),2.3,(1,.95,.83)),((65,0,120),.7,(.6,.75,1))):
        s=bpy.data.lights.new('s','SUN'); s.energy=e; s.angle=.05; s.color=c; o=bpy.data.objects.new('s',s); bpy.context.collection.objects.link(o); o.rotation_euler=[G(x) for x in r]
    sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'; sc.render.resolution_x,sc.render.resolution_y=res; return sc
def camera(loc,alvo,lens):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=cena((640,300))
    for x,p,z in ((-4.9,'sono',14),(0,'oi',12),(4.9,'festa',-12)):
        m=Mascote((x,0,0),p); m.r.rotation_euler=(0,0,G(z)); n=16
        m.peca([(0,0,0)]+[(1.75*math.cos(2*math.pi*i/n),1.15*math.sin(2*math.pi*i/n),0) for i in range(n)],[(0,1+i,1+(i+1)%n) for i in range(n)],lambda q:L('5FB544'),None,(x,0,-.06))
    me=bpy.data.meshes.new('f'); me.from_pydata([(-40,9,-20),(40,9,-20),(40,9,30),(-40,9,30)],[],[(0,1,2,3)]); fm=bpy.data.materials.new('f'); fm.use_nodes=True; fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*L('FFD23A'),1); fm.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(*L('FFD23A'),1); fm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.5; me.materials.append(fm); bpy.context.collection.objects.link(bpy.data.objects.new('f',me))
    camera((0,-19,3.2),(0,0,2.15),45); tri=sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons)//3; print('TRIANGULOS por mascote ~',tri)
    sc.render.filepath=sys.argv[-1]; bpy.ops.render.render(write_still=True)
