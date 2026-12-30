# KOFI com rig de verdade. Roda dentro do Blender aberto: monta(ROTULO) cria malha, esqueleto, pesos, controles e poses.
# Eixos: origem no chao, no centro da caixa. Z para cima, frente para -Y (vista frontal do Blender). E = -X, D = +X.
# Controles: root (lugar e giro), base, topo (amassa, estica, entorta, torce), canto.E / canto.D (ergue os cantos),
#            olhos (propriedades das palpebras), olho.E / olho.D (tamanho), mira (para onde olha).
import bpy, math
from mathutils import Vector, Matrix
W, DP, H = 2.15, 1.05, 2.7
NX, NY, NZ = 8, 4, 12
R_OLHO, EL = .47, (.86, .80, 1.14)
C_OLHO = Vector((0, -DP/2+.14, H))
G = math.radians
L = lambda h: tuple((int(h[i:i+2], 16)/255)**2.2 for i in (0, 2, 4))
mix = lambda a, b, t: tuple(x+(y-x)*max(0, min(1, t)) for x, y in zip(a, b))
EMOCOES = dict(normal=(0, 0, 0, 1), alegre=(.05, .42, 0, 1.05), susto=(0, 0, 0, .6), desconfiado=(.45, .24, 0, .95),
               bravo=(.42, .05, -22, .9), sono=(.96, .12, 0, 1))


def material(nome, img=None, cores=None):
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0
    if img:
        a = t.nodes.new('ShaderNodeTexImage'); a.image = img; s = a.outputs[0]
    elif cores:   # degrade pela direcao da superficie: continua certo quando a palpebra gira
        g = t.nodes.new('ShaderNodeNewGeometry'); x = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeMapRange')
        r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = cores[2]
        c = t.nodes.new('ShaderNodeMix'); c.data_type = 'RGBA'
        c.inputs[6].default_value = (*cores[0], 1); c.inputs[7].default_value = (*cores[1], 1)
        t.links.new(g.outputs['Normal'], x.inputs[0]); t.links.new(x.outputs[2], r.inputs[0]); t.links.new(r.outputs[0], c.inputs[0]); s = c.outputs[2]
    else:
        a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'c'; s = a.outputs[0]
    t.links.new(s, b.inputs['Base Color']); t.links.new(s, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .3
    return m


def malha(nome, v, f, mat, col, cor=None, uv=None, imat=None):
    me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f)
    for m in mat: me.materials.append(m)
    if cor:
        ca = me.color_attributes.new('c', 'FLOAT_COLOR', 'CORNER')
        for p in me.polygons:
            for l in p.loop_indices: ca.data[l].color = (*cor(p, Vector(v[me.loops[l].vertex_index])), 1)
    if uv:
        u = me.uv_layers.new(name='rotulo')
        for l in me.loops: u.data[l.index].uv = uv(Vector(v[l.vertex_index]))
    for p in me.polygons:
        p.use_smooth = True
        if imat: p.material_index = imat(p)
    o = bpy.data.objects.new(nome, me); col.objects.link(o); return o


def corpo(col, rotulo):
    """Caixa fechada, numa malha so, com as faces divididas para entortar bem."""
    ids = {}; v = []; f = []
    def vert(i, j, k):
        if (i, j, k) not in ids:
            t = k/NZ; s = math.sin(math.pi*t); ids[i, j, k] = len(v)
            v.append(((i/NX-.5)*W*(1+.05*s), (j/NY-.5)*DP*(1+.1*s), t*H))
        return ids[i, j, k]
    for i in range(NX):
        for k in range(NZ):
            f.append([vert(i, 0, k), vert(i+1, 0, k), vert(i+1, 0, k+1), vert(i, 0, k+1)])
            f.append([vert(i+1, NY, k), vert(i, NY, k), vert(i, NY, k+1), vert(i+1, NY, k+1)])
        for j in range(NY):
            f.append([vert(i, j+1, 0), vert(i+1, j+1, 0), vert(i+1, j, 0), vert(i, j, 0)])
            f.append([vert(i, j, NZ), vert(i+1, j, NZ), vert(i+1, j+1, NZ), vert(i, j+1, NZ)])
    for j in range(NY):
        for k in range(NZ):
            f.append([vert(0, j+1, k), vert(0, j, k), vert(0, j, k+1), vert(0, j+1, k+1)])
            f.append([vert(NX, j, k), vert(NX, j+1, k), vert(NX, j+1, k+1), vert(NX, j, k+1)])
    n0 = len(f)
    for i in range(NX):   # fita da tampa
        a = len(v); x0, x1 = (i/NX-.5)*W, ((i+1)/NX-.5)*W
        v += [(x0, -.09, H+.012), (x1, -.09, H+.012), (x1, .09, H+.012), (x0, .09, H+.012)]; f.append([a, a+1, a+2, a+3])
    A, B, S, T = L('0B1E86'), L('3A6BFF'), L('2F5BE6'), L('7FA2FF')
    def cor(p, q):
        if p.index >= n0: return L('FFD81F')
        if p.normal.z > .9: return mix(S, T, (q.y+DP/2)/DP)
        return mix(A, S if abs(p.normal.x) > .9 else B, q.z/H)
    frente = lambda p: 0 if p.normal.y < -.9 and p.index < n0 else 1
    return malha('KOFI_corpo', v, f, [rotulo, material('KOFI_lados')], col, cor, lambda q: (max(0, min(1, q.x/(W*(1+.05*math.sin(math.pi*min(1, q.z/H))))+.5)), min(1, q.z/H)), frente)


def esfera(nome, col, mat, seg=20, an=14, meia=False):
    ang = math.pi/2 if meia else math.pi
    v = [(0, 0, 1)]+[(math.sin(ang*j/an)*math.cos(2*math.pi*i/seg), math.sin(ang*j/an)*math.sin(2*math.pi*i/seg), math.cos(ang*j/an)) for j in range(1, an+(1 if meia else 0)) for i in range(seg)]
    aneis = (len(v)-1)//seg; f = [(0, 1+i, 1+(i+1) % seg) for i in range(seg)]
    f += [(1+j*seg+i, 1+(j+1)*seg+i, 1+(j+1)*seg+(i+1) % seg, 1+j*seg+(i+1) % seg) for j in range(aneis-1) for i in range(seg)]
    if not meia: v.append((0, 0, -1)); n = len(v)-1; f += [(n, n-seg+(i+1) % seg, n-seg+i) for i in range(seg)]
    return malha(nome, v, f, [mat], col)


def iris(nome, col, mat):
    """Iris, pupila e brilho colados na superficie do globo. A shape key 'pupila' diminui o conjunto."""
    n = 20
    def pts(k):
        v = []; f = []; cs = []
        for ra, r, dx, dz, cor in ((.56*k, 1.012, 0, 0, 0), (.34*k, 1.024, 0, 0, 1), (.12, 1.036, .13*k, .2*k, 2)):
            d = Vector((dx, -1, dz)).normalized(); a1 = Vector((0, 0, 1)).cross(d).normalized(); a2 = d.cross(a1); b = len(v); v.append(d*r)
            for q in range(1, 5): v += [(d*math.cos(ra*q/4)+(a1*math.cos(2*math.pi*i/n)+a2*math.sin(2*math.pi*i/n))*math.sin(ra*q/4))*r for i in range(n)]
            fs = [(b, b+1+i, b+1+(i+1) % n) for i in range(n)]+[(b+1+q*n+i, b+1+(q+1)*n+i, b+1+(q+1)*n+(i+1) % n, b+1+q*n+(i+1) % n) for q in range(3) for i in range(n)]
            f += fs; cs += [cor]*len(fs)
        return v, f, cs
    v, f, cs = pts(1); C = lambda p, q: mix(L('0A7A3C'), L('4DFFA0'), (q.z+.55)/1.1) if cs[p.index] == 0 else (L('06080F') if cs[p.index] == 1 else (1, 1, 1))
    o = malha(nome, [tuple(q) for q in v], f, [mat], col, C); o.shape_key_add(name='Basis'); s = o.shape_key_add(name='pupila'); s.slider_min = -1
    for i, q in enumerate(pts(.5)[0]): s.data[i].co = q
    return o


def forma(nome, col, pts, ciclo=True):
    me = bpy.data.meshes.new(nome); n = len(pts); me.from_pydata(pts, [(i, (i+1) % n) for i in range(n if ciclo else n-1)], []); o = bpy.data.objects.new(nome, me); col.objects.link(o); return o


def monta(rotulo_png):
    raiz = bpy.data.collections.new('KOFI'); bpy.context.scene.collection.children.link(raiz)
    wid = bpy.data.collections.new('KOFI_formas'); raiz.children.link(wid)
    im = bpy.data.images.load(rotulo_png); im.name = 'KOFI_rotulo'; im.scale(256, 320); im.pack()
    # ---------------- esqueleto
    ar = bpy.data.armatures.new('KOFI_rig'); rig = bpy.data.objects.new('KOFI_rig', ar); raiz.objects.link(rig)
    bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
    def osso(n, h, t, pai=None, deforma=False, escala='FULL'):
        b = ar.edit_bones.new(n); b.head = h; b.tail = t; b.roll = 0; b.use_deform = deforma; b.inherit_scale = escala
        if pai: b.parent = ar.edit_bones[pai]
        return b
    osso('root', (0, 0, 0), (0, 0, .8)); osso('base', (0, 0, 0), (0, 0, .5), 'root'); osso('topo', (0, 0, H), (0, 0, H+.6), 'base')
    c = osso('corpo', (0, 0, 0), (0, 0, H), 'base', True); c.bbone_segments = 12; c.bbone_x = c.bbone_z = .12
    c.bbone_handle_type_start = c.bbone_handle_type_end = 'TANGENT'; c.bbone_custom_handle_start = ar.edit_bones['base']; c.bbone_custom_handle_end = ar.edit_bones['topo']
    for s, x in (('E', -1), ('D', 1)): osso('canto.'+s, (x*W/2, 0, H), (x*W/2, 0, H+.45), 'corpo', True)
    osso('olhos', C_OLHO, C_OLHO+Vector((0, 0, .3)), 'topo', escala='NONE')
    for s, x in (('E', -1), ('D', 1)): o = C_OLHO+Vector((x*.4, 0, .26)); osso('olho.'+s, o, o+Vector((0, 0, .5)), 'olhos')
    m = C_OLHO+Vector((0, -1.5, .26)); osso('mira', m, m+Vector((0, 0, .3)), 'olhos')
    bpy.ops.object.mode_set(mode='OBJECT')
    P = rig.pose.bones
    for b in P: b.rotation_mode = 'XYZ' if b.name in ('root', 'mira') else 'QUATERNION'
    st = P['corpo'].constraints.new('STRETCH_TO'); st.target = rig; st.subtarget = 'topo'; st.rest_length = H; st.volume = 'VOLUME_XZX'
    k = P['olhos']
    for n, v, a, z, d in (('palpebra_cima', 0., 0., 1., 'Fecha a palpebra de cima'), ('palpebra_baixo', 0., 0., 1., 'Sobe a palpebra de baixo'), ('inclinacao', 0., -45., 45., 'Negativo = bravo, positivo = triste (graus)'), ('pisca', 0., 0., 1., 'Piscada, soma com a palpebra'), ('pisca_E', 0., 0., 1., 'Fecha so o olho E (piscadela, sobrancelha caida)'), ('pisca_D', 0., 0., 1., 'Fecha so o olho D'), ('pupila', 1., .4, 1.3, 'Tamanho da pupila')):
        k[n] = v; k.id_properties_ui(n).update(min=a, max=z, soft_min=a, soft_max=z, description=d, default=v)
    # ---------------- pecas e pesos
    co = corpo(raiz, material('KOFI_rotulo', im)); gs = {n: co.vertex_groups.new(name=n) for n in ('corpo', 'canto.E', 'canto.D')}
    for v in co.data.vertices:
        x, z = v.co.x/(W/2), v.co.z/H; w = max(0, (z-.45)/.55)**2*min(1, abs(x))**1.5
        w = min(1, w)
        gs['corpo'].add([v.index], 1-w, 'REPLACE')
        if w > 1e-4: gs['canto.D' if x > 0 else 'canto.E'].add([v.index], w, 'REPLACE')
    co.parent = rig; a = co.modifiers.new('Esqueleto', 'ARMATURE'); a.object = rig; a.use_bone_envelopes = False
    mg = material('KOFI_globo', cores=(L('B8C9EE'), (1, 1, 1), (-.875, .375))); mp = material('KOFI_palpebra', cores=(L('0E2BA8'), L('5F8BFF'), (-1, 1))); mi = material('KOFI_iris')
    bpy.context.view_layer.update()
    def driver(alvo, prop, idx, expr, vs):
        d = (alvo.driver_add(prop, idx) if idx is not None else alvo.driver_add(prop)).driver; d.type = 'SCRIPTED'
        for n, path in vs.items(): q = d.variables.new(); q.name = n; q.type = 'SINGLE_PROP'; q.targets[0].id = rig; q.targets[0].data_path = path
        d.expression = expr
    pr = lambda n: f'pose.bones["olhos"]["{n}"]'
    for s, x in (('E', -1), ('D', 1)):
        g = esfera('KOFI_globo.'+s, raiz, mg); g.parent = rig; g.parent_type = 'BONE'; g.parent_bone = 'olho.'+s
        g.matrix_world = Matrix.Translation(C_OLHO+Vector((x*.4, 0, .26))) @ Matrix.Diagonal((R_OLHO*EL[0], R_OLHO*EL[1], R_OLHO*EL[2], 1))
        i = iris('KOFI_iris.'+s, raiz, mi); i.parent = g
        driver(i, 'rotation_euler', 2, f'atan({-x*.12:.3f}+mx*.42)', dict(mx='pose.bones["mira"].location[0]')); driver(i, 'rotation_euler', 0, '-atan(my*.42)', dict(my='pose.bones["mira"].location[1]'))
        driver(i.data.shape_keys.key_blocks['pupila'], 'value', None, '(1-p)*2', dict(p=pr('pupila')))
        for nome, cima in (('cima', True), ('baixo', False)):
            l = esfera(f'KOFI_palpebra_{nome}.{s}', raiz, mp, seg=24, an=8, meia=True); l.parent = g
            u = 'max(max(u,b),w)' if cima else 'max(u,.55*w)'; vs = dict(u=pr('palpebra_'+nome));
            vs['w'] = pr('pisca_'+s)
            if cima: vs['b'] = pr('pisca')
            driver(l, 'rotation_euler', 0, f'pi*{u}-pi/2' if cima else f'3*pi/2-pi*{u}', vs)
            driver(l, 'rotation_euler', 1, f'radians(t)*{x if cima else -x*.3}', dict(t=pr('inclinacao')))
            for e in range(3): driver(l, 'scale', e, f'{1.075 if cima else 1.055} if {u}>.04 else .9', vs)   # guardada dentro do globo quando aberta
    # ---------------- formas dos controles
    circ = lambda r, n=28: [(r*math.cos(2*math.pi*i/n), 0, r*math.sin(2*math.pi*i/n)) for i in range(n)]
    ret = lambda x, y: [(-x, 0, -y), (x, 0, -y), (x, 0, y), (-x, 0, y)]
    fo = {'root': circ(1.9), 'base': ret(1.3, .8), 'topo': ret(1.35, .8), 'mira': circ(.16, 14), 'olhos': ret(.95, .55), 'canto': [(-.1, 0, 0), (0, .16, 0), (.1, 0, 0), (0, -.16, 0)], 'olho': circ(.62)}
    fo = {n: forma('forma_'+n, wid, p) for n, p in fo.items()}
    for b in P:
        q = fo.get(b.name.split('.')[0])
        if q: b.custom_shape = q; b.use_custom_shape_bone_size = False
    wid.hide_viewport = True; wid.hide_render = True
    grupos = {'Controles': ('root', 'base', 'topo', 'canto.E', 'canto.D'), 'Olhos': ('olhos', 'olho.E', 'olho.D', 'mira'), 'Deformacao': ('corpo',)}
    for n, bs in grupos.items():
        c = ar.collections.new(n)
        for b in bs: c.assign(ar.bones[b])
        c.is_visible = n != 'Deformacao'
    for b in P:
        ar.bones[b.name].color.palette = 'THEME09' if b.name.split('.')[0] in ('olhos', 'olho', 'mira') else ('THEME01' if b.name == 'root' else 'THEME03')
        if b.name not in ('root', 'base', 'topo', 'canto.E', 'canto.D', 'olho.E', 'olho.D', 'mira', 'olhos'): b.lock_location = (True,)*3
        if b.name == 'mira': b.lock_rotation = (True,)*3; b.lock_scale = (True,)*3
    ar.display_type = 'BBONE'; rig.show_in_front = True
    return rig


# Movimento do corpo: sempre inteiro e na vertical. Achata e alarga no chao, estica para subir. Nunca puxa canto nem balanca de lado.
PASSO = ((0, 0, .74), (.10, 0, .76), (.22, 0, .92), (.32, .05, 1.14), (.48, .36, 1.15), (.62, .46, 1.04), (.76, .36, 1.02), (.88, .10, 1.10), (.95, 0, .94), (1, 0, .74))


def passo(f):
    """Um pulinho por batida. f de 0 a 1; f=0 e o achatamento no chao, na batida."""
    f %= 1
    for (a, z0, m0), (b, z1, m1) in zip(PASSO, PASSO[1:]):
        if f <= b: k = (f-a)/(b-a); k = k*k*(3-2*k) if z0 == z1 or f < .32 else k; return z0+(z1-z0)*k, m0+(m1-m0)*k
    return 0, .74


def _basis(rig, nome, T):
    r = rig.data.bones[nome].matrix_local; rig.pose.bones[nome].matrix_basis = r.inverted() @ T @ r


def pose(rig, x=0, y=0, z=0, yaw=0, am=1, lado=0, frente=0, torce=0, cE=0, cD=0, olhar=(0, 0), olho=1, pU=0, pL=0, tilt=0, pup=1, pisca=0, emo=None, quadro=None, oz=0, pE=0, pD=0, ry=0, rx=0, **_):
    """Mesmos nomes usados nas cenas do comercial. Mexe so nos controles do esqueleto. quadro=N grava as chaves."""
    if emo: pU, pL, tilt, pup = EMOCOES[emo]
    P = rig.pose.bones; # ry/rx: a caixa inteira tomba apoiada na quina (ginga, encosta, balanca)
    pv = Vector((math.copysign(W/2, ry)*am**-.5 if ry else 0, math.copysign(DP/2, -rx)*am**-.5 if rx else 0, 0))
    _basis(rig, 'root', Matrix.Translation((x, y, z)) @ Matrix.Rotation(G(yaw), 4, 'Z') @ Matrix.Translation(pv) @ Matrix.Rotation(G(ry), 4, 'Y') @ Matrix.Rotation(G(rx), 4, 'X') @ Matrix.Translation(-pv))
    pt = Vector((0, 0, H*am)); R = Matrix.Rotation(G(torce), 4, 'Z'); h = H*am   # topo no fim de um arco
    if abs(lado) > .01: t = G(lado); pt.x = h/t*(1-math.cos(t)); pt.z = h/t*math.sin(t); R = Matrix.Rotation(t, 4, 'Y') @ R
    if abs(frente) > .01: t = G(frente); q = pt.z/t; pt.y = -q*(1-math.cos(t)); pt.z = q*math.sin(t); R = Matrix.Rotation(t, 4, 'X') @ R
    O = Matrix.Translation((0, 0, H)); _basis(rig, 'topo', Matrix.Translation(pt) @ R @ O.inverted())
    for s, v in (('E', cE), ('D', cD)): _basis(rig, 'canto.'+s, Matrix.Translation((0, 0, .756*v))); P['olho.'+s].scale = (olho,)*3; P['olho.'+s].location = ((.4 if s == 'D' else -.4)*(olho-1), .2*(olho-1)+oz, 0)   # olhos presos ao corpo
    P['mira'].location = (olhar[0], olhar[1], 0); k = P['olhos']
    for n, v in (('palpebra_cima', pU), ('palpebra_baixo', pL), ('inclinacao', tilt), ('pisca', pisca), ('pisca_E', pE), ('pisca_D', pD), ('pupila', pup)): k[n] = float(v)
    rig.update_tag()
    if quadro is not None:
        for n in ('root', 'topo', 'canto.E', 'canto.D'):
            P[n].keyframe_insert('location', frame=quadro); P[n].keyframe_insert('rotation_euler' if P[n].rotation_mode == 'XYZ' else 'rotation_quaternion', frame=quadro)
        for n in ('olho.E', 'olho.D'): P[n].keyframe_insert('scale', frame=quadro); P[n].keyframe_insert('location', frame=quadro)
        P['mira'].keyframe_insert('location', frame=quadro)
        for n in ('palpebra_cima', 'palpebra_baixo', 'inclinacao', 'pisca', 'pisca_E', 'pisca_D', 'pupila'): k.keyframe_insert(f'["{n}"]', frame=quadro)


def acao(rig, nome, quadros, ciclo=False):
    """quadros = [(quadro, dict da pose), ...]. Guarda como acao reaproveitavel."""
    if not rig.animation_data: rig.animation_data_create()
    a = bpy.data.actions.new(nome); a.use_fake_user = True; rig.animation_data.action = a
    for q, p in quadros: pose(rig, quadro=q, **p)
    a.use_frame_range = True; a.frame_start = quadros[0][0]; a.frame_end = max(quadros[-1][0], quadros[0][0]+1); a.use_cyclic = ciclo; a.asset_mark(); return a


def biblioteca(rig):
    for n, p in dict(normal={}, alegre=dict(am=1.05), susto=dict(am=1.2, olho=1.12, olhar=(0, .2)), desconfiado=dict(am=.95, yaw=14, olhar=(.9, -.05)), bravo=dict(am=.88, frente=9, olhar=(0, -.1)), sono=dict(am=.82, frente=7)).items():
        acao(rig, 'KOFI_pose_'+n, [(1, dict(p, emo=n))])
    acao(rig, 'KOFI_pose_ironico', [(1, dict(yaw=10, frente=3, olhar=(-.25, .05), pL=.34, pU=.10, pE=.52))])
    acao(rig, 'KOFI_piscadela', [(1, dict(pL=.4)), (4, dict(pL=.5, pD=1, am=.95)), (10, dict(pL=.5, pD=1)), (13, dict(pL=.4))])
    T = 60/105.5*30    # uma batida da musica, em quadros a 30 fps
    d = []
    for i in range(33):
        b = i/8; f = b % 1; z, am = passo(f); d.append((1+b*T, dict(z=z, am=am, emo='alegre')))
    acao(rig, 'KOFI_danca', d, True)
    acao(rig, 'KOFI_respira', [(1, dict(am=1)), (24, dict(am=1.045)), (48, dict(am=1))], True)
    acao(rig, 'KOFI_pulo', [(1, {}), (5, dict(am=.8, emo='alegre')), (9, dict(z=.55, am=1.16, emo='susto')), (13, dict(z=.9, am=1.02, emo='alegre')), (17, dict(z=.45, am=1.12, emo='alegre')), (20, dict(am=.76, emo='alegre')), (24, dict(am=1.09, emo='alegre')), (28, dict(am=.97)), (32, {})])
    acao(rig, 'KOFI_pisca', [(1, {}), (3, dict(pisca=1)), (5, {})])
    rig.animation_data.action = None; pose(rig)
