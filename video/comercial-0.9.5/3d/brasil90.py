# Brasil dentro de um PC dos anos 90. Tudo desenhado aqui: malhas simples e texturas de pixel geradas por codigo.
import bpy,math,random,bmesh
import numpy as np
from mathutils import Vector
L=lambda h:tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)); RGB=lambda h:[int(h[i:i+2],16)/255 for i in (0,2,4)]
def imagem(n,a):   # a: altura x largura x 3, linha 0 em cima
    h,w=a.shape[:2]; im=bpy.data.images.new(n,w,h); px=np.ones((h,w,4),np.float32); px[...,:3]=a[::-1]; im.pixels.foreach_set(px.ravel()); im.pack(); return im
ACESOS=[]
def mat(n,im=None,cor=None,em=.14,ext='REPEAT',brilho=0,luz=False):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.12 if brilho else 1; b.inputs['Specular IOR Level'].default_value=brilho; b.inputs['Emission Strength'].default_value=em
    if im: a=t.nodes.new('ShaderNodeTexImage'); a.image=im; a.interpolation='Closest'; a.extension=ext; t.links.new(a.outputs[0],b.inputs['Base Color']); t.links.new(a.outputs[0],b.inputs['Emission Color'])
    else: b.inputs['Base Color'].default_value=(*L(cor),1); b.inputs['Emission Color'].default_value=(*L(cor),1)
    if luz: t.links.remove(b.inputs['Base Color'].links[0]); b.inputs['Base Color'].default_value=(0,0,0,1)
    ACESOS.append((b,em)) if luz else None
    return m
def tela(h,w,c): a=np.zeros((h,w,3),np.float32); a[:]=RGB(c); return a
def ret(a,x,y,w,h,c): a[max(0,y):y+h,max(0,x):x+w]=RGB(c)
def relevo(a,x,y,w,h,base='C3C7CB',claro='FFFFFF',esc='6B7280'): ret(a,x,y,w,h,esc); ret(a,x,y,w-1,h-1,claro); ret(a,x+1,y+1,w-2,h-2,base)
def calcadao():
    n=96; y,x=np.mgrid[0:n,0:n]; f=(y+13*np.sin(2*np.pi*x/n))/(n/2)%1; a=np.where((f<.5)[...,None],RGB('FFF0DC'),RGB('2A2478')).astype(np.float32); r=np.random.RandomState(4)
    a*=(.93+.1*r.rand(n//3,n//3).repeat(3,0).repeat(3,1))[...,None]; return np.clip(a,0,1)      # pedrinhas
def placa(n=128,s=3,fundo='0F6B5C',t1='35E0A8',t2='FFC94C'):
    a=tela(n,n,fundo); r=random.Random(s)
    for _ in range(26):
        x,y=r.randrange(0,n,6),r.randrange(0,n,6); dx,dy=r.choice([(1,0),(0,1),(1,1),(1,-1)]); c=r.choice([t1,t1,t2])
        for k in range(r.randint(3,7)):
            for _ in range(r.choice((6,12))): a[y%n,x%n]=RGB(c); a[y%n,(x+1)%n]=RGB(c); x+=dx; y+=dy
            dx,dy=r.choice([(1,0),(0,1),(1,1),(1,-1),(dx,dy)])
        ret(a,x%n-1,y%n-1,4,4,'FFE48A'); 
    for _ in range(5):
        x,y=r.randrange(4,n-30),r.randrange(4,n-24); w=r.choice((14,20)); 
        for k in range(0,w,3): ret(a,x+k,y-2,1,16,'D8DEE6')
        ret(a,x,y,w,12,'1B2230'); ret(a,x+2,y+2,2,2,'8FA3C4')
    return a
def gabinete(s,cor):
    a=tela(64,32,cor); r=random.Random(s); relevo(a,0,0,32,64,cor,'9A7CB4','2A1C46')
    for k in range(2): relevo(a,4,4+8*k,24,7,'7A6296','A88CC0','2A1C46'); ret(a,6,8+8*k,16,1,'5A5648'); ret(a,24,8+8*k,2,1,r.choice(['38E07F','FFB02E']))
    relevo(a,8,21,16,4,'3E2C5C','2A1C46','9A7CB4'); ret(a,10,23,12,1,'2A2A2A')
    for j in range(5):                                             # janelas acesas do predio
        for i in range(4): ret(a,5+6*i,29+6*j,4,3,r.choice(['FFD65C','FFD65C','6FD6FF','2A1C46','2A1C46']))
    ret(a,5,60,22,1,'8E8875'); return a
def janela(tipo):
    a=tela(72,96,'C3C7CB'); relevo(a,0,0,96,72); 
    for x in range(3,93): ret(a,x,3,1,9,'%02X%02X%02X'%(10+x//2,30+x,120+x))
    for k in range(3): relevo(a,66+9*k,4,8,7)
    ret(a,68,8,4,1,'000000'); ret(a,77,6,4,3,'000000'); ret(a,78,7,2,1,'C3C7CB')
    for i in range(4): ret(a,87+i,6+i,1,1,'000000'); ret(a,90-i,6+i,1,1,'000000')
    ret(a,4,14,88,54,'0B1020')
    if tipo=='praia':
        for k in range(30): ret(a,4,14+k,88,1,'%02X%02X%02X'%(255-k,150+2*k,60+3*k))
        for y in range(-9,10):
            for x in range(-9,10):
                if x*x+y*y<81 and 32+y<44: a[32+y,30+x]=RGB('FFF3A0')
        for x in range(50,88): h=int(20*max(0,1-((x-70)/15)**2)**.5); ret(a,x,44-h,1,h,'1D5B4A')
        ret(a,4,44,88,24,'1B6FB8'); r=random.Random(2); [ret(a,4+r.randrange(76),46+r.randrange(20),r.choice((6,10)),1,'8FD8FF') for _ in range(22)]
    elif tipo=='prompt':
        for i in range(8): ret(a,10+i,24+i,3,2,'FFE000'); ret(a,17-i,31+i,3,2,'FFE000')
        ret(a,26,24,9,16,'35E07F'); [ret(a,10,48+6*k,w,2,'56627E') for k,w in enumerate((52,38,60))]
    else:                                                          # pipa
        ret(a,4,14,88,54,'5CB8F0'); 
        for y in range(-14,15): w=14-abs(y); [ret(a,48+x,36+y,1,1,'009C3B' if x<0 else 'FFDF00') for x in range(-w,w+1)]
        [ret(a,48+int(4*math.sin(k*.9)),51+k,2,1,'FFFFFF' if k%4<2 else 'E0162B') for k in range(16)]
    return a
def disquete(c):
    a=tela(32,32,c); ret(a,8,0,16,11,'C9CED6'); ret(a,18,2,4,7,c); ret(a,5,15,22,17,'F5F1E3'); [ret(a,7,18+4*k,18,1,'8FA3C4') for k in range(3)]; ret(a,30,0,2,2,'10142A'); return a
def poente():   # ceu em degraus com pontilhado de 256 cores, sol listrado e nuvens de pixel
    H,W=216,468; P=[(0,'FF8A3C'),(.05,'F4513F'),(.11,'C42A6B'),(.19,'7A1F7C'),(.29,'431A6E'),(.42,'231252'),(.60,'120B36'),(1,'070620')]; B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
    C=np.array([RGB(c) for _,c in P]); q=np.linspace(0,1,22); pal=np.stack([np.interp(q,[a for a,_ in P],C[:,k]) for k in range(3)],1); y,x=np.mgrid[0:H,0:W]; h=1-y/(H-1); i=np.clip(np.floor(h*21*.98+B[y%4,x%4]),0,21).astype(int); a=pal[i].astype(np.float32)
    r=random.Random(6)
    for _ in range(230): yy,xx=r.randrange(int(H*.74)),r.randrange(W); a[yy,xx]=RGB(r.choice(['FFFFFF','BFD0FF','8F86D8','8F86D8','FFD9F0']))
    for _ in range(26):
        x0,y0,w=r.randrange(W),r.randrange(int(H*.30),int(H*.93)),r.randint(18,64); c='F0687A' if y0>H*.84 else ('8A2A86' if y0>H*.68 else '2C1860')
        for k,(dx,f) in enumerate(((.15,.5),(0,1),(.2,.7))): ret(a,int(x0+dx*w),y0+k,int(w*f),1,c)
    cx,cy,R=W/2,H*(1-8.5/60),12.5*H/60; d=np.hypot(x-cx,y-cy); v=(y-(cy-R))/(2*R); fa=np.zeros_like(v,bool)
    for k in range(7): c0=.46+.085*k; fa|=(v>c0)&(v<c0+.012+.007*k)
    s1=np.array(RGB('FFB45A'))*(1-v[...,None])+np.array(RGB('E0206E'))*v[...,None]; m=(d<R)&~fa; a[m]=s1[m]; return np.clip(a,0,1)
def agua():
    n=160; a=np.zeros((n,n,3),np.float32); y,x=np.mgrid[0:n,0:n]; k=y/n; a[:]=np.array(RGB('5A1A6C'))*(1-k[...,None])+np.array(RGB('120C38'))*k[...,None]; r=random.Random(5)
    for y0 in range(0,n):
        for _ in range(3):
            x0=r.randrange(n); d=abs(x0-n/2)/n; w=r.choice((3,5,8)); 
            if d<.035+.05*y0/n: ret(a,x0,y0,w,1,r.choice(['FF8A3C','F4517A','FFB45A']))
            elif r.random()<.3: ret(a,x0,y0,w,1,r.choice(['7A2A8C','3A2A8C','2A6A9C']))
    return a
def brasil90():
    # perto = coisas do calcadao, que se repetem a cada 40 (assim a viagem de uma cena emenda na seguinte); longe = ceu e morros, que andam com a camera
    C=bpy.context.collection; random.seed(11); GR=dict(perto=[],longe=[],fixo=[]); onde=['fixo']
    def ob(v,f,m,uv=None,loc=(0,0,0),rot=(0,0,0),liso=False):
        me=bpy.data.meshes.new('b'); me.from_pydata(v,[],f); [me.materials.append(x) for x in (m if isinstance(m,list) else [m])]
        if uv:
            u=me.uv_layers.new(); k=0
            for p in me.polygons:
                for j,l in enumerate(p.loop_indices): u.data[l].uv=uv(p,Vector(v[me.loops[l].vertex_index]),j)
        for p in me.polygons: p.use_smooth=liso
        o=bpy.data.objects.new('b',me); C.objects.link(o); o.location=loc; o.rotation_euler=rot; GR[onde[0]].append(o); return o
    CX=[(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6),(4,5,7,6),(0,2,3,1)]
    def caixa(w,d,h,m,loc,rot=(0,0,0),frente=None):
        o=ob([(x*w/2,y*d/2,z*h) for z in(0,1) for y in(-1,1) for x in(-1,1)],CX,[frente or m,m],lambda p,q,j:((0,0),(1,0),(1,1),(0,1))[j],loc,rot)
        for p in o.data.polygons: p.material_index=0 if p.index==0 else 1
        return o
    def placa3(w,h,m,loc,rot=(0,0,0)): return ob([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m,lambda p,q,j:((0,0),(1,0),(1,1),(0,1))[j],loc,rot)
    # calcadao de ondas, meio-fio e mar
    ob([(-60,-12,0),(60,-12,0),(60,8,0),(-60,8,0)],[(0,1,2,3)],mat('calcadao',imagem('calcadao',calcadao()),em=.06,brilho=.9),lambda p,q,j:(q.x/5,q.y/5))
    caixa(140,.5,.35,mat('meiofio',cor='C3C7CB'),(0,8.2,0))
    onde[0]='longe'
    ob([(-46,8.4,.05),(46,8.4,.05),(46,68,.05),(-46,68,.05)],[(0,1,2,3)],mat('mar',imagem('mar',agua()),em=.75,luz=True),lambda p,q,j:((0,0),(1,0),(1,1),(0,1))[j]); ob([(-120,8.4,.0),(120,8.4,.0),(120,69,.0),(-120,69,.0)],[(0,1,2,3)],mat('mar2',cor='1A1048',em=.4))
    onde[0]='fixo'; ne=mat('neon',cor='FF5FD0',em=.9)
    for k in range(-26,27): kx=k*10/3; ob([(kx-.035,8.6,.08),(kx+.035,8.6,.08),(kx+.07,60,.08),(kx-.07,60,.08)],[(0,1,2,3)],ne)
    y=9.6
    while y<60: ob([(-90,y,.08),(90,y,.08),(90,y+.03+y*.002,.08),(-90,y+.03+y*.002,.08)],[(0,1,2,3)],ne); y*=1.17
    onde[0]='longe'
    placa3(130,60,mat('poente',imagem('poente',poente()),em=1.0,luz=True,ext='EXTEND'),(0,70,30))
    # morros: Pao de Acucar, Urca e serra
    # em penumbra: so silhueta contra o sol, mais clara quanto mais longe, com degrau de cor e pontilhado
    def penumbra(n,topo,base):
        h,w=48,32; B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.; y,x=np.mgrid[0:h,0:w]; k=np.clip(np.floor(y/(h-1)*5+B[y%4,x%4]),0,5)/5; a=(np.array(RGB(topo))*(1-k[...,None])+np.array(RGB(base))*k[...,None]).astype(np.float32); return mat(n,imagem(n,a),em=1,luz=True,ext='EXTEND')
    pl=penumbra('perto','0D0726','1A0D3C'); pm=penumbra('meio','180C3A','331452'); pe=penumbra('longe','281250','561C62')
    def morro(x,y,R,H,m,exp=2.6,n=12,k=9,ex=1.):
        v=[(ex*R*math.cos(2*math.pi*i/n),R*math.sin(2*math.pi*i/n)*.8,0) for i in range(n)]; f=[]
        for j in range(1,k+1):
            z=j/k; rr=(1-z**exp)**(1/2.) if j<k else .12; v+=[(ex*R*rr*math.cos(2*math.pi*i/n),R*rr*math.sin(2*math.pi*i/n)*.8,H*z) for i in range(n)]
            f+=[((j-1)*n+i,(j-1)*n+(i+1)%n,j*n+(i+1)%n,j*n+i) for i in range(n)]
        f.append(tuple(k*n+i for i in range(n))); ob(v,f,m,lambda p,q,j:((q.x+q.y*.6)/7,q.z/H),(x,y,-.2),(0,0,.3))
    morro(8.2,27,4.0,9.4,pl); morro(-.6,29,4.6,4.9,pl,2.0,ex=1.3); morro(17,32,7,5.5,pm,1.8); morro(-20,42,11,11,pe,1.7); morro(-7,44,10,8.4,pe,1.6); morro(29,44,10,11,pe,1.8)
    # bondinho: um mouse bege pendurado no cabo
    A,B=Vector((-.6,27.6,5.0)),Vector((8.0,25.8,9.2)); q=lambda t:A.lerp(B,t)-Vector((0,0,1.1*math.sin(math.pi*t))); cb=mat('cabo',cor='20284A')
    for i in range(8): a,b=q(i/8),q((i+1)/8); ob([a+Vector((0,0,-.05)),b+Vector((0,0,-.05)),b+Vector((0,0,.05)),a+Vector((0,0,.05))],[(0,1,2,3)],cb)
    p=q(.45); be=mat('bege',cor='E6D3A0',em=.3); caixa(.08,.08,.5,cb,p-Vector((0,0,.5))); caixa(1.7,.9,.75,be,p-Vector((0,0,1.25))); caixa(.75,.92,.3,mat('botao',cor='CFC6AA'),p-Vector((.42,.05,.8))); caixa(.75,.92,.3,mat('botao2',cor='CFC6AA'),p-Vector((-.42,.05,.8)))
    onde[0]='perto'
    # predios da orla: gabinetes
    for k,(x,y,w,h) in enumerate(((-15.4,17,2.5,6.6),(-12.6,18,2.3,5.0),(-10.0,16.5,2.4,7.2),(-7.3,18,2.2,4.6),(-17.8,19,2.4,5.4),(14.8,17.5,2.4,6.0),(17.6,18.5,2.4,4.6),(20.4,18,2.5,6.8),(-20.3,17.6,2.2,4.4))):
        c=['5B4478','4E3A6C','665084','574074'][k%4]; caixa(w,1.8,h,mat('gl%d'%k,cor=c,em=.15),(x,y,0),(0,0,.12*(-1 if x>0 else 1)),mat('gf%d'%k,imagem('gab%d'%k,gabinete(k,c)),em=.95))
    # coqueiros: tronco de teclas empilhadas, folhas em blocos
    vd=[mat('fo%d'%k,cor=c) for k,c in enumerate(('1E8F3C','47B83F','8FD645'))]; te=[mat('te0',cor='DEC48E'),mat('te1',cor='A98F5F')]; co=mat('coco',cor='6B4320')
    def coqueiro(x,y,h,inc):
        n=9; p=Vector((x,y,0))
        for k in range(n):
            a=inc*k*.045; s=.52-.018*k; ob([(X*s*z_/2,Y*s*z_/2,Z*h/n) for Z,z_ in((0,1.0),(.94,.76)) for Y in(-1,1) for X in(-1,1)],CX,te[k%2],None,p,(0,a,0)); p=p+Vector((math.sin(a),0,math.cos(a)))*(h/n)
        for k in range(8):
            a=2*math.pi*k/8+x
            for j,(u,z,w) in enumerate(((.25,.12,.62),(.85,.22,.74),(1.45,.06,.62),(1.95,-.32,.44))): caixa(.62,w,.12,vd[(k+j)%3],p+Vector((math.cos(a)*u,math.sin(a)*u,z)),(0,(-.25,.05,.45,.85)[j],a))
        for k in range(3): caixa(.26,.26,.26,co,p+Vector((.26*math.cos(k*2.1),.26*math.sin(k*2.1)-.1,-.3)),(0,0,k))
    coqueiro(-5.9,3.2,4.7,1.2); coqueiro(6.4,4.6,5.2,-1.3); coqueiro(-12.4,6,4.5,-.8); coqueiro(13.6,4.2,4.8,1.1); coqueiro(-17.6,3.4,5.0,-1.0); coqueiro(18.6,6.6,4.6,.9)
    # bandeirinhas de festa junina
    bc=[mat('bd%d'%k,cor=c,em=.38) for k,c in enumerate(('FFDF00','009C3B','2563EB','E0382B','FFFFFF'))]
    def varal(a,b,n,f,t=.42):
        a,b=Vector(a),Vector(b); P=[a.lerp(b,i/n)-Vector((0,0,f*math.sin(math.pi*i/n))) for i in range(n+1)]
        for i in range(n):
            p,s=P[i],P[i+1]; ob([p+Vector((0,0,-.02)),s+Vector((0,0,-.02)),s+Vector((0,0,.02)),p+Vector((0,0,.02))],[(0,1,2,3)],cb); m=(p+s)/2; ob([(-t/2,0,0),(t/2,0,0),(t/2,0,-t*1.35),(0,0,-t*.9),(-t/2,0,-t*1.35)],[(4,3,2,1,0)],bc[i%5],None,m,(random.uniform(-.2,.2),math.atan2(p.z-s.z,s.x-p.x),0))
    [varal((-20+10*k,6.4,5.75),(-10+10*k,6.4,5.75),14,.75) for k in range(4)]
    onde[0]='longe'
    # janelas flutuando e nuvens de blocos
    for n,x,y,z,s,g in ():   # sem janelas antigas no ceu: brigavam com os titulos
        m=mat('j_'+n,imagem('jan_'+n,janela(n)),em=.75); placa3(s,s*.75,m,(x,y,z),(0,g,0)); placa3(s,s*.75,mat('sombra_'+n,cor='22408A',em=.1),(x+.16,y+.1,z-.16),(0,g,0))
    nu=mat('nuvem',cor='4A2478',em=.6)
    for x,y,z,s in ((-11,30,10.6,1.2),(17,31,12.4,1.0),(24,34,11,1.3)):
        for dx,dz,w,h in ((0,0,4.2,.7),(-.5,.7,2.6,.7),(.8,.7,1.4,.4)): caixa(w*s,.6,h*s,nu,(x+dx*s,y,z+dz*s))
    onde[0]='perto'; teclas(C,caixa)
    # na calcada: disquetes, bola
    for x,y,s,g,c in ((-6.9,1.6,1.25,.35,'009C3B'),(-9.4,3.4,1.05,-.25,'E9B800'),(4.6,2.9,1.2,-.4,'2563EB'),(11.2,2.4,1.2,.3,'009C3B'),(16.2,2.2,1.1,-.3,'E0382B'),(-14.6,2.3,1.2,.25,'2563EB')): m=mat('dq'+c,imagem('dq'+c,disquete(c)),em=.14); caixa(s,.12,s,mat('dl'+c,cor=c,brilho=.5),(x,y,0),(-.18,0,g),m)
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); I=[v.co.normalized() for v in bm.verts]; bm.free(); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=.62); me=bpy.data.meshes.new('bola'); bm.to_mesh(me); bm.free()
    me.materials.append(mat('bb',cor='F8F8F4',brilho=.5)); me.materials.append(mat('bp',cor='1B2350')); o=bpy.data.objects.new('bola',me); C.objects.link(o); o.location=(3.5,1.7,.62); o.rotation_euler=(.4,.5,.2)
    for p in me.polygons: d=p.center.normalized(); p.material_index=1 if max(d.dot(i) for i in I)>.945 else 0; p.use_smooth=True
    GR['perto'].append(o)
    for o in list(GR['perto']):
        for dx in(-40,40): d=o.copy(); C.objects.link(d); d.location.x+=dx
    return GR
def teclas(C,caixa):   # blocos de teclado brilhantes, como brinquedo
    for x,y,z,c,g in ((-8.1,1.2,0,'E0382B',.2),(7.4,2.6,0,'009C3B',-.2),(7.3,2.6,.82,'FFDF00',.15),(8.4,3.1,0,'2563EB',.3)): caixa(.8,.8,.8,mat('k'+c+str(z),cor=c,brilho=.6,em=.25),(x,y,z),(0,0,g))
def ceu_faixas():   # ceu em degraus, como tela de 256 cores
    t=bpy.context.scene.world.node_tree; cr=next(n for n in t.nodes if n.type=='VALTORGB'); s=t.nodes.new('ShaderNodeMath'); s.operation='SNAP'; s.inputs[1].default_value=.03; o=cr.inputs[0].links[0].from_socket; t.links.new(o,s.inputs[0]); t.links.new(s.outputs[0],cr.inputs[0])
