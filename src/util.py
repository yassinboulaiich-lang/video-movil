import bpy, numpy as np, os
from mathutils import Matrix, Vector
from materiales import *
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); FUENTE = '/usr/share/fonts/opentype/montserrat/Montserrat-ExtraBold.otf'
# ---------- tiempo ----------
def E(t, a, b): x = np.clip((t-a)/max(b-a, 1e-6), 0, 1); return x*x*(3-2*x)
def lin(t, a, b): return float(np.clip((t-a)/max(b-a, 1e-6), 0, 1))
def P(t, *k):
    """clave suave: P(t,(t0,v0),(t1,v1)...)"""
    if t <= k[0][0]: return np.array(k[0][1], float) if np.ndim(k[0][1]) else float(k[0][1])
    for (a, x), (b, y) in zip(k, k[1:]):
        if t <= b: return np.array(x, float)+(np.array(y, float)-np.array(x, float))*E(t, a, b)
    return np.array(k[-1][1], float) if np.ndim(k[-1][1]) else float(k[-1][1])
def R(t, a, d=.35, amp=1.7):
    """0->1 con anticipacion minima y rebote al final"""
    x = np.clip((t-a)/d, 0, 1)
    if x <= 0: return 0.
    return 1.+(amp+1)*(x-1)**3+amp*(x-1)**2 if x < 1 else 1.
def pulso(t, a, d): return float(np.sin(np.pi*np.clip((t-a)/d, 0, 1)))
def parp(t, s=0):
    """parpadeo cada 2-4 s"""
    q = 0; T = .7+(s*.77) % 1.9
    for i in range(12): q = max(q, 1-abs(t-T)/.085); T += 2.1+((s*3.3+i*1.7) % 1.7)
    return float(np.clip(q*1.4, 0, 1))
def resp(t, s=0): return 1+.008*np.sin(t*2.6+s)
def dic(a, b, k):
    r = dict(a)
    for q in set(a) | set(b): from_ = a.get(q, BASE.get(q, 0)); r[q] = from_+(b.get(q, BASE.get(q, 0))-from_)*k
    return r
BASE = dict(gx=0, gz=0, lid=0., low=0., lidrol=0, bz=0., brol=0., bcurv=.25, w=.085, open=0., smile=.5, bx=0., bocaz=0., teeth=1., tongue=1., pup=1.)
FELIZ = dict(open=.13, w=.12, smile=1.1, bz=.5, low=.18); SONRIE = dict(open=0, w=.105, smile=1.1, bz=.25, low=.14)
SUSTO = dict(open=.05, w=.05, smile=-.2, bz=1., pup=.72, tongue=0); CORTE = dict(open=0, w=.055, smile=-.5, bz=.55, brol=14, low=.06)
PENA = dict(open=0, w=.06, smile=-.7, bz=.35, brol=20); NEUTRO = dict(); PICARO = dict(open=0, w=.09, smile=1., bx=.02, bz=.35, lid=.22, low=.12, brol=-8)
RIE = dict(open=.15, w=.125, smile=1.25, bz=.7, lid=1., low=.5); SILBA = dict(open=.022, w=.02, smile=0, bz=.6, teeth=0, tongue=0); DUERME = dict(lid=1., w=.07, smile=.7)
def limpio():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def enl(o): bpy.context.scene.collection.objects.link(o); return o
def vacio(p=(0, 0, 0), padre=None): o = enl(bpy.data.objects.new('g', None)); o.location = p; o.parent = padre; return o
def _fin(o, m, padre, bis, suave=True, seg=3):
    if m: o.data.materials.append(m)
    o.parent = padre
    if bis: b = o.modifiers.new('b', 'BEVEL'); b.width = bis; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = np.radians(40)
    if suave:
        o.data.polygons.foreach_set('use_smooth', np.ones(len(o.data.polygons), bool))
        if bis: w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = True
    return o
def caja(p, d, m, padre=None, bis=.015, r=(0, 0, 0)):
    x, y, z = np.array(d)/2; v = [(a*x, b*y, c*z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    me = bpy.data.meshes.new('caja'); me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); o = enl(bpy.data.objects.new('caja', me)); o.location = p; o.rotation_euler = np.radians(r)
    return _fin(o, m, padre, min(bis, min(d)*.45), True)
def torno(p, perfil, m, padre=None, n=40, r=(0, 0, 0), esc=1):
    """solido de revolucion: perfil [(radio, z)...]"""
    a = np.linspace(0, 2*np.pi, n, endpoint=False); v = [(q*np.cos(b)*esc, q*np.sin(b)*esc, z*esc) for q, z in perfil for b in a]
    f = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(len(perfil)-1) for j in range(n)]+[tuple(range(n))[::-1], tuple(range((len(perfil)-1)*n, len(perfil)*n))]
    me = bpy.data.meshes.new('torno'); me.from_pydata(v, [], f); o = enl(bpy.data.objects.new('torno', me)); o.location = p; o.rotation_euler = np.radians(r)
    _fin(o, m, padre, 0); b = o.modifiers.new('b', 'BEVEL'); b.width = .008*esc; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = np.radians(35); return o
def cil(p, r, h, m, padre=None, rt=None, rot=(0, 0, 0), n=32): return torno(p, [(r, -h/2), (r if rt is None else rt, h/2)], m, padre, n, rot)
def bola(p, r, m, padre=None, rot=(0, 0, 0), n=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=n, ring_count=n//2); o = bpy.context.object; o.scale = r if np.ndim(r) else (r,)*3; o.location = p; o.rotation_euler = np.radians(rot); return _fin(o, m, padre, 0)
def texto(s, p, tam, m, padre=None, prof=.02, bis=.004, r=(90, 0, 0), alin='CENTER', inter=.95):
    c = bpy.data.curves.new('txt', 'FONT'); c.body = s; c.font = bpy.data.fonts.load(FUENTE, check_existing=True); c.size = tam; c.extrude = prof; c.bevel_depth = bis; c.bevel_resolution = 2; c.align_x = alin; c.align_y = 'CENTER'; c.space_line = inter
    o = enl(bpy.data.objects.new('txt', c)); o.location = p; o.rotation_euler = np.radians(r); o.parent = padre
    if m: c.materials.append(m)
    return o
def plano(p, w, h, m, padre=None, r=(90, 0, 0)):
    me = bpy.data.meshes.new('pl'); me.from_pydata([(-w/2, -h/2, 0), (w/2, -h/2, 0), (w/2, h/2, 0), (-w/2, h/2, 0)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); u.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1])
    o = enl(bpy.data.objects.new('pl', me)); o.location = p; o.rotation_euler = np.radians(r); o.parent = padre
    if m: me.materials.append(m)
    return o
def rejilla(nx, ny, m, nombre='rej'):
    f = [(i*ny+j, (i+1)*ny+j, (i+1)*ny+j+1, i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]; me = bpy.data.meshes.new(nombre); me.from_pydata([(0, 0, 0)]*(nx*ny), [], f); me.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); o = enl(bpy.data.objects.new(nombre, me)); me.materials.append(m); return o
def sube(o, X): o.data.vertices.foreach_set('co', np.asarray(X, np.float32).ravel()); o.data.update()
# ---------- luz y camara ----------
def luz(p, a, e, tam, c, tipo='AREA', ang=60, sombra=True):
    l = bpy.data.lights.new('luz', tipo); l.energy = e; l.color = hexc(c)[:3]; l.use_shadow = sombra
    if tipo == 'AREA': l.size = tam
    elif tipo == 'SPOT': l.shadow_soft_size = tam; l.spot_size = np.radians(ang); l.spot_blend = .6
    elif tipo == 'POINT': l.shadow_soft_size = tam
    else: l.angle = tam
    o = enl(bpy.data.objects.new('luz', l)); o.location = p; o.rotation_euler = (Vector(a)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); return o
def mundo(c1, f=1., c2=None):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; b = next(n for n in N if n.type == 'BACKGROUND'); b.inputs[1].default_value = f; b.inputs[0].default_value = hexc(c1)
    if c2:
        g = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB'); L.new(g.outputs['Generated'], s.inputs[0]); L.new(s.outputs['Z'], r.inputs[0]); r.color_ramp.elements[0].color = hexc(c2); r.color_ramp.elements[1].color = hexc(c1); r.color_ramp.elements[1].position = .45; L.new(r.outputs[0], b.inputs[0])
class Camara:
    def __init__(s, lente=50, f=2.8, yc=705):
        s.c = bpy.data.cameras.new('cam'); s.o = enl(bpy.data.objects.new('cam', s.c)); bpy.context.scene.camera = s.o; s.c.lens = lente; s.c.dof.use_dof = True; s.c.dof.aperture_fstop = f; s.c.shift_y = -(960-yc)/1920; s.c.clip_start = .03
    def pon(s, p, a, foco=None, lente=None, rol=0, up='Y'):
        s.o.location = p; d = Vector(a)-Vector(p); q = d.to_track_quat('-Z', up); s.o.rotation_euler = (q.to_matrix()@Matrix.Rotation(np.radians(rol), 3, 'Z')).to_euler(); s.c.dof.focus_distance = foco or d.length
        if lente: s.c.lens = lente
