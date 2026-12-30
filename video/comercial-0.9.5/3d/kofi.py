# KOFI: caixa de produto viva. Sem braco, perna ou boca: as abas da tampa gesticulam, a caixa amassa, entorta e pula. Arte propria.
import bpy,sys,math,os
from mathutils import Vector,Matrix
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from mascote import L,mix,G,emi,cena,camera
W,DP,H=2.15,1.05,2.7
BASE=dict(x=0,y=0,z=0,yaw=0,am=1,lado=0,torce=0,frente=0,abaE=(-25,-20),abaD=(-25,-20),abaT=(-8,8),abaF=(100,25),olhar=(0,0),pisca=0,olho=1,sob=0,ant=0,brilho=1,cE=0,cD=0,pU=0,pL=0,tilt=0,pup=1)
class Kofi:
    def __init__(s): s.objs=[]; s.V=emi('kv'); im=bpy.data.images.load(D+'/rotulo_m.png'); im.scale(128,160); s.T=emi('kt',im)
    def limpa(s):
        for o in s.objs: m=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(m)
        s.objs=[]
    def P(s,x,y,z):  # deforma: achatamento com volume, inclinacao, curva e torcao
        p=s.p; am=p['am']; k=1/math.sqrt(am); t=z/H; g=1+.05*math.sin(math.pi*max(0,min(1,t))); x*=k*g; y*=k*(1+.1*math.sin(math.pi*max(0,min(1,t)))); z*=am
        z+=max(0,min(1,t)-.45)**2*2.5*(p['cD']*max(0,x/W*2)**1.5+p['cE']*max(0,-x/W*2)**1.5)
        a=G(p['torce'])*t; x,y=x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)
        for c,ang in ((0,p['lado']),(1,p['frente'])):
            th=G(ang)
            if abs(th)>1e-4:
                R=H*am/th; f=z/R; q=(R-(x if c==0 else -y)); off=R-q*math.cos(f); z=q*math.sin(f)
                if c==0: x=off
                else: y=-off
        y0=G(p['yaw']); x,y=x*math.cos(y0)-y*math.sin(y0),x*math.sin(y0)+y*math.cos(y0); return (x+p['x'],y+p['y'],z+p['z'])
    def M(s,v,f,cor,mat=None,uv=None,sm=True,bruto=False):
        me=bpy.data.meshes.new('k'); me.from_pydata([q if bruto else s.P(*q) for q in v],[],f); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER')
        for l in me.loops: ca.data[l.index].color=(*cor(Vector(v[l.vertex_index])),1)
        if uv:
            u=me.uv_layers.new()
            for l in me.loops: u.data[l.index].uv=uv[l.vertex_index]
        me.materials.append(mat or s.V)
        for q in me.polygons: q.use_smooth=sm
        o=bpy.data.objects.new('k',me); bpy.context.collection.objects.link(o); s.objs.append(o); return o
    def bola(s,c,r,cor,e=(1,1,1),seg=10,an=8):
        v=[];cc=Vector(c)
        for j in range(an+1):
            for i in range(seg): v.append((c[0]+r*e[0]*math.sin(math.pi*j/an)*math.cos(2*math.pi*i/seg),c[1]+r*e[1]*math.sin(math.pi*j/an)*math.sin(2*math.pi*i/seg),c[2]+r*e[2]*math.cos(math.pi*j/an)))
        return s.M(v,[(j*seg+i,(j+1)*seg+i,(j+1)*seg+(i+1)%seg,j*seg+(i+1)%seg) for j in range(an) for i in range(seg)],lambda q:cor((q-cc)/r))
    def aba(s,orig,u,ex,comp,larg,ang,cor,din):
        # faixa que enrola: ang=(abertura a partir da vertical, curva). ex=direcao para fora, u=ao longo da dobra
        n=5; a=G(ang[0]); p=Vector(orig); L0=[p.copy()]; T=[]
        for i in range(n): d=Vector((0,0,1))*math.cos(a)+Vector(ex)*math.sin(a); T.append(d); p=p+d*comp/n; L0.append(p.copy()); a+=G(ang[1])/n
        v=[];U=Vector(u); g=.05
        for i,q in enumerate(L0):
            d=T[min(i,n-1)]; no=Vector((0,0,1))*-math.sin(math.atan2(d.dot(Vector(ex)),d.z))+Vector(ex)*math.cos(math.atan2(d.dot(Vector(ex)),d.z)); w=larg/2*(1-.13*(i/n)**2)
            for sg in (0,1):
                for l in (-1,1): v.append(tuple(q+U*l*w+no*g*(sg-.5)*2*.5))
        f=[]
        for i in range(n):
            b=4*i; f+=[(b,b+1,b+5,b+4),(b+2,b+6,b+7,b+3),(b,b+4,b+6,b+2),(b+1,b+3,b+7,b+5)]
        f.append((4*n,4*n+1,4*n+3,4*n+2)); O=Vector(orig)
        me=s.M(v,f,lambda q:cor((q-O).length/comp)); ca=me.data.color_attributes['c']
        for pl in me.data.polygons:   # lado de dentro em papelao
            if pl.index%4==0 and pl.index<4*n:
                for li in pl.loop_indices: t=(Vector(v[me.data.loops[li].vertex_index])-O).length/comp; ca.data[li].color=(*mix(L('B9803F'),L('F0C98A'),t),1)
    def pose(s,**k):
        s.limpa(); p=s.p=dict(BASE,**k); A,B=L('0B1E86'),L('3A6BFF'); X,Z=6,8
        for sg in (-1,1):
            v=[(-W/2+W*i/X,sg*DP/2,H*j/Z) for j in range(Z+1) for i in range(X+1)]; uv=[(i/X,j/Z) for j in range(Z+1) for i in range(X+1)]; f=[(j*(X+1)+i,j*(X+1)+i+1,(j+1)*(X+1)+i+1,(j+1)*(X+1)+i) for j in range(Z) for i in range(X)]
            s.M(v,f if sg<0 else [q[::-1] for q in f],lambda q:mix(A,B,q.z/H),s.T if sg<0 else None,uv)
        for sg in (-1,1): s.M([(sg*W/2,-DP/2+DP*i/2,H*j/Z) for j in range(Z+1) for i in range(3)],[(j*3+i,j*3+i+1,(j+1)*3+i+1,(j+1)*3+i) for j in range(Z) for i in range(2)],lambda q:mix(A,L('2F5BE6'),q.z/H))
        s.M([(a*W/2,b*DP/2,0) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],lambda q:A)
        X2=6; tp=lambda q:mix(L('2F5BE6'),L('7FA2FF'),(q.y+DP/2)/DP)
        s.M([(-W/2+W*i/X2,-DP/2+DP*k/2,H) for k in range(3) for i in range(X2+1)],[(k*(X2+1)+i,k*(X2+1)+i+1,(k+1)*(X2+1)+i+1,(k+1)*(X2+1)+i) for k in range(2) for i in range(X2)],tp)
        s.M([(-W/2+W*i/X2,b*.09,H+.012) for b in (-1,1) for i in range(X2+1)],[(i,i+1,X2+2+i,X2+1+i) for i in range(X2)],lambda q:L('FFD81F'))
        # OLHOS: peca rigida a parte. Acompanham o lugar e a inclinacao da caixa, mas nunca deformam.
        e=p['olho']; lx,ly=p['olhar']; g=lambda x,y,z:Vector(s.P(x,y,z)); O=g(0,-DP/2+.14,H)
        ex=(g(.12,-DP/2+.14,H)-g(-.12,-DP/2+.14,H)).normalized(); ez=(O-g(0,-DP/2+.14,H-.2)).normalized(); ez=(ez-ex*ez.dot(ex)).normalized(); ey=ez.cross(ex)
        X=lambda a,b,c:tuple(O+ex*a+ey*b+ez*c); r=.47*e; EL=(.86,.80,1.14)
        def esf(c,rr,cor,el,seg=10,an=8):
            v=[(rr*el[0]*math.sin(math.pi*j/an)*math.cos(2*math.pi*i/seg),rr*el[1]*math.sin(math.pi*j/an)*math.sin(2*math.pi*i/seg),rr*el[2]*math.cos(math.pi*j/an)) for j in range(an+1) for i in range(seg)]
            cs=[cor(Vector(q)/rr) for q in v]; o=s.M([X(c[0]+q[0],c[1]+q[1],c[2]+q[2]) for q in v],[(j*seg+i,(j+1)*seg+i,(j+1)*seg+(i+1)%seg,j*seg+(i+1)%seg) for j in range(an) for i in range(seg)],lambda q:(1,1,1),bruto=True); ca=o.data.color_attributes['c']
            for l in o.data.loops: ca.data[l.index].color=(*cs[l.vertex_index],1)
        def palpebra(c,u,cima,tl):
            if u<.04: return
            a=math.pi*u-math.pi/2; n=Vector((0,-math.sin(a),math.cos(a)*(1 if cima else -1))); t=G(tl); n=Vector((n.x*math.cos(t)+n.z*math.sin(t),n.y,-n.x*math.sin(t)+n.z*math.cos(t)))
            e1=n.orthogonal().normalized(); e2=n.cross(e1); m=14; an=5; v=[]
            for j in range(an+1):
                f=math.pi/2*j/an
                for i in range(m): q=(n*math.cos(f)+(e1*math.cos(2*math.pi*i/m)+e2*math.sin(2*math.pi*i/m))*math.sin(f))*r*1.075; v.append((q.x*EL[0],q.y*EL[1],q.z*EL[2]))
            cs=[mix(L('0E2BA8'),L('5F8BFF'),(q[2]/r+1)*.5) for q in v]; o=s.M([X(c[0]+q[0],c[1]+q[1],c[2]+q[2]) for q in v],[(j*m+i,(j+1)*m+i,(j+1)*m+(i+1)%m,j*m+(i+1)%m) for j in range(an) for i in range(m)],lambda q:(1,1,1),bruto=True); ca=o.data.color_attributes['c']
            for l in o.data.loops: ca.data[l.index].color=(*cs[l.vertex_index],1)
        pU=max(p['pU'],p['pisca']); pL=p['pL']
        for sg in (-1,1):
            c=(sg*.4*e,0,.26+.2*(e-1)); esf(c,r,lambda n:mix(L('B8C9EE'),(1,1,1),n.z*.8+.7),EL)
            k=p['pup']; mirar=Vector((-sg*.12+lx*.42,-1,ly*.42)).normalized()
            def disco(dz,dx,ra,rr,cor,ry=1.0,n=14):   # calota colada na superficie do globo
                d=(mirar+Vector((dx,0,dz))).normalized(); a1=Vector((0,0,1)).cross(d).normalized(); a2=d.cross(a1); v=[d]
                for q in range(1,4): v+=[(d*math.cos(ra*q/3)+(a1*math.cos(2*math.pi*i/n)+a2*math.sin(2*math.pi*i/n)*ry)*math.sin(ra*q/3)).normalized() for i in range(n)]
                v=[(q.x*r*rr*EL[0],q.y*r*rr*EL[1],q.z*r*rr*EL[2]) for q in v]; f=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+q*n+i,1+(q+1)*n+i,1+(q+1)*n+(i+1)%n,1+q*n+(i+1)%n) for q in range(2) for i in range(n)]
                o=s.M([X(c[0]+q[0],c[1]+q[1],c[2]+q[2]) for q in v],f,lambda q:(1,1,1),bruto=True); ca=o.data.color_attributes['c']
                for l in o.data.loops: ca.data[l.index].color=(*cor((v[l.vertex_index][2]/r+1)*.5),1)
            disco(0,0,.56*k,1.012,lambda t:mix(L('0A7A3C'),L('4DFFA0'),t)); disco(0,0,.34*k,1.022,lambda t:L('06080F')); disco(.2,.13,.12,1.032,lambda t:(1,1,1),n=8)
            palpebra(c,pU,True,sg*p['tilt']); palpebra(c,pL,False,-sg*p['tilt']*.3)
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=cena((640,440))
    P=[dict(x=-5.2,z=3.9,yaw=8,am=.84,lado=13,frente=6,pU=.96,pL=.12),dict(x=0,z=3.9,yaw=6,lado=-11,cD=.9,olhar=(.35,.15),pL=.28),dict(x=5.2,z=4.1,yaw=-8,am=1.24,cE=.5,cD=.5,olho=1.14,pup=.62,olhar=(0,.2)),
       dict(x=-5.2,yaw=16,lado=8,torce=-14,pU=.46,pL=.26,olhar=(.95,-.05)),dict(x=0,yaw=-4,am=.9,frente=9,cE=.35,cD=.35,pU=.42,tilt=-24,olhar=(0,-.1)),dict(x=5.2,yaw=-8,am=1.06,lado=12,torce=16,cE=.7,pL=.47,pU=.08,olhar=(-.2,.25))]
    for q in P:
        k=Kofi(); k.pose(**q); n=16; me=bpy.data.meshes.new('g'); zc=3.87 if q.get('z',0)>1 else -.03; me.from_pydata([(q['x'],0,zc)]+[(q['x']+1.75*math.cos(2*math.pi*i/n),1.15*math.sin(2*math.pi*i/n),zc) for i in range(n)],[],[(0,1+i,1+(i+1)%n) for i in range(n)]); m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*L('5FB544'),1); me.materials.append(m); bpy.context.collection.objects.link(bpy.data.objects.new('g',me))
    me=bpy.data.meshes.new('f'); me.from_pydata([(-60,30,-30),(60,30,-30),(60,30,40),(-60,30,40)],[],[(0,1,2,3)]); m=bpy.data.materials.new('f'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*L('FFD23A'),1); b.inputs['Emission Color'].default_value=(*L('FFD23A'),1); b.inputs['Emission Strength'].default_value=.5; me.materials.append(m); bpy.context.collection.objects.link(bpy.data.objects.new('f',me))
    camera((0,-22,4.6),(0,0,3.75),43); sc.render.filepath=sys.argv[-1]; bpy.ops.render.render(write_still=True)
