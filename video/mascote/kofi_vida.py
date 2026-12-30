# Complementos do KOFI de olhos lisos: olhar certeiro (calculado do olho ate o alvo) e a bandeirinha do Brasil. Desenho proprio.
import bpy, math
import numpy as np
from mathutils import Vector, Matrix
import kofi_rig as K


def olhar(rig, alvo, tonto=None):
    """alvo = ponto do mundo (camera para encarar quem assiste). Os dois olhos vao juntos e a iris nunca some na borda."""
    bpy.context.view_layer.update(); th = el = 0
    for s in 'ED':
        d = bpy.data.objects['KOFI_globo.'+s].matrix_world.inverted() @ Vector(alvo); th += math.atan2(d.x, -d.y)/2; el += math.atan2(d.z, math.hypot(d.x, d.y))/2
    th, el = max(-.72, min(.72, th)), max(-.48, min(.48, el))
    if tonto is not None: th, el = .42*math.cos(tonto), .36*math.sin(tonto)
    rig.pose.bones['mira'].location = (math.tan(th)/.42, math.tan(el)/.42, 0)


def _textura():
    w, h = 160, 112; y, x = np.mgrid[0:h, 0:w]; X, Y = (x+.5-w/2)/(h/2), (y+.5-h/2)/(h/2); a = np.ones((h, w, 4), np.float32)
    a[..., :3] = (0, .55, .22); a[abs(X)/1.22+abs(Y)/.80 < 1, :3] = (1, .85, 0); r = np.hypot(X, Y); a[r < .42, :3] = (.02, .13, .45)
    a[(r < .42) & (abs(np.hypot(X+.25, Y+1.02)-1.10) < .055), :3] = 1
    i = bpy.data.images.new('KOFI_bandeira', w, h); i.pixels.foreach_set(a.ravel()); i.pack(); return i


def bandeira(rig):
    col = rig.users_collection[0]; b = bpy.data.objects.new('KOFI_mastro', None); col.objects.link(b); b.parent = rig; b.parent_type = 'BONE'; b.parent_bone = 'topo'; bpy.context.view_layer.update()
    b.matrix_world = Matrix.Translation((K.W/2-.16, .05, K.H-.05)) @ Matrix.Rotation(math.radians(14), 4, 'Y')
    s = 10; v = [(.045*math.cos(2*math.pi*i/s), .045*math.sin(2*math.pi*i/s), z) for z in (0, 1.75) for i in range(s)]; f = [(i, (i+1) % s, s+(i+1) % s, s+i) for i in range(s)]+[tuple(range(s, 2*s))]
    p = K.malha('KOFI_pau', v, f, [K.material('KOFI_pau', cores=(K.L('C98A3A'), K.L('F2C27A'), (-1, 1)))], col); p.parent = b
    n, m = 14, 8; W, H = 1.22, .86; v = [(.04+W*i/n, 0, .86+H*k/m) for k in range(m+1) for i in range(n+1)]; f = [(k*(n+1)+i, k*(n+1)+i+1, (k+1)*(n+1)+i+1, (k+1)*(n+1)+i) for k in range(m) for i in range(n)]
    o = K.malha('KOFI_pano', v, f, [K.material('KOFI_pano', _textura())], col, uv=lambda q: ((q.x-.04)/W, (q.z-.86)/H)); o.parent = b; return b


def agita(b, t, k=1.):
    """k = tamanho de 0 a 1 (0 esconde). O pano ondula preso ao mastro e o mastro acompanha a batida."""
    p, o = bpy.data.objects['KOFI_pau'], bpy.data.objects['KOFI_pano']; p.hide_render = o.hide_render = k < .03
    if k < .03: return
    for q in (p, o): q.scale = (k, k, k); q.rotation_euler = (0, math.radians(13)*math.sin(math.pi*(t-1.58)*1.75), 0)
    for v in o.data.vertices: u = (v.co.x-.04)/1.22; v.co.y = .15*u*math.sin(6.2*u-9.5*t)
    o.data.update()
