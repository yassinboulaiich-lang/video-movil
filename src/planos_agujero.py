"""Tienes un agujero en la vista. Dos mundos: la sala empapelada de Nico y el interior del ojo."""
from realismo import *
from calidad import Nico, Cer
def rayos(spp):
    S = bpy.context.scene; S.render.engine = 'CYCLES'; c = S.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .035; c.max_bounces = 5; c.diffuse_bounces = 3; c.glossy_bounces = 2; c.sample_clamp_indirect = 3; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.caustics_reflective = c.caustics_refractive = False; c.seed = 3
    S.render.use_persistent_data = True; b = S.view_settings; b.view_transform = 'AgX'; b.look = 'AgX - Medium High Contrast'; b.exposure = .45
def cine_(): pass
def mate(h, k=1.):
    piel_mate_(h); b = next(q for q in h.obj.active_material.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Subsurface Scale'].default_value = .05*k; return h
def piel_mate_(h):
    b = next(q for q in h.obj.active_material.node_tree.nodes if q.type == 'BSDF_PRINCIPLED')
    for k, v in (('Coat Weight', 0.), ('Roughness', .66), ('Specular IOR Level', .3)):
        [h.obj.active_material.node_tree.links.remove(l) for l in list(b.inputs[k].links)]; b.inputs[k].default_value = v
def nic(pelo=True):
    n = Nico(); b = next(q for q in n.pelo.active_material.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .58; b.inputs['Coat Weight'].default_value = 0; b.inputs['Specular IOR Level'].default_value = .35; pelo and melena(n, .045, 26000); return mate(n)
def cer(e=1.): return mate(Cer(e), e)
BRZ = dict(manoI=(.24, -.08, .42), manoD=(-.24, -.08, .42))
# ---------- la sala empapelada ----------
ZB, YB = 1.50, 1.02      # balda: altura y fondo
def sala(luz_=1., abre=None):
    apaga_todo(); G = {}; pa = tex('papel', .62, None, 1., .82); mad = tex('dark_paneled_wood', .8, '#6B4028'); cl = mat('zoc', '#2A1C16', .45)
    G['pared'] = caja((0, 1.25, 1.7), (7, .1, 3.4), pa, None, 0)
    if abre: q = caja(abre[0], abre[1], None, None, 0); q.hide_render = True; b = G['pared'].modifiers.new('b', 'BOOLEAN'); b.object = q; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'; caja((abre[0][0], 2.1, abre[0][2]), (1.6, .05, 1.6), mat('hondo', '#1A0F14', 1.), None, 0)
    caja((0, 1.185, .30), (7, .03, .60), mad, None, .004); caja((0, 1.17, .615), (7, .06, .045), tex('wood_table_001', 1.2), None, .012); caja((0, 1.17, .05), (7, .05, .10), cl, None, .01)
    plano((0, -1.2, 0), 8, 8, tex('old_wood_floor', .6)).rotation_euler = (0, 0, 0)
    G['balda'] = caja((0, YB, ZB-.02), (7, .26, .035), tex('wood_table_001', 1.4), None, .006)
    G['key'] = luz((-2.1, -1.9, 3.0), (0, .6, 1.3), 150*luz_, .55, '#FFD3A1'); G['rell'] = luz((2.3, -2.4, 1.6), (0, .5, 1.2), 26, 1.6, '#7FA6E8', sombra=False); G['contra'] = luz((1.5, .95, 2.7), (0, .0, 1.2), 55, .5, '#FFB26B'); mundo('#26324A', .35); return G
def cruz(x, z, k=.05):
    """cruz de tiza sobre el papel"""
    g = vacio((x, 1.195, z)); m = mat('tiza', '#FFF7E8', .9, emis=.55); [caja((0, 0, 0), q, m, g, .003) for q in ((2*k, .006, k*.42), (k*.42, .006, 2*k))]; return g
def roto(r, nom='roto', c='#05060A', semilla=2, pelo=.16):
    """agujero de borde desgarrado, negro del todo"""
    q = np.random.default_rng(semilla); a = np.linspace(0, 2*np.pi, 64, endpoint=False); R_ = r*(1+pelo*(np.convolve(np.r_[u := q.uniform(-1, 1, 64), u[:2]], [.5, .3, .2], 'valid'))); me = bpy.data.meshes.new(nom); me.from_pydata([(0, 0, 0)]+[(R_[i]*np.cos(a[i]), 0, R_[i]*np.sin(a[i])) for i in range(64)], [], [(0, 1+i, 1+(i+1) % 64) for i in range(64)]); o = enl(bpy.data.objects.new(nom, me)); m, N, L, b = nuevo(nom+c); b.inputs['Base Color'].default_value = hexc(c); b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0; me.materials.append(m); return o
class Tira:
    """tira de papel que se desenrolla desde arriba; k = cuanto ha bajado; riz = esquina que se despega"""
    def __init__(s, an, al, m=None, rol=0.):
        s.an, s.al, s.nx, s.nz = an, al, 14, 60; s.g = vacio((0, 0, 0)); s.o = rejilla(s.nx, s.nz, m or tex('papel', .62, None, 1., .82)); s.o.parent = s.g; s.rol = rol; q = s.o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .004
        s.r = cil((0, 0, 0), .05, an*1.01, mat('rolloP', '#D8C9A8', .9), s.g, rot=(0, 90, 0))
    def pon(s, p, k, riz=0., esc=1.):
        s.g.location = p; s.g.rotation_euler = (0, np.radians(s.rol), 0); s.g.scale = (esc,)*3; s.g.hide_render = bool(k < .01); s.o.hide_render = s.r.hide_render = bool(k < .01); k = max(k, .01)
        x = np.linspace(-s.an/2, s.an/2, s.nx); z = np.linspace(0, -s.al*k, s.nz); X, Z = np.meshgrid(x, z, indexing='ij'); Y = -.004-.006*np.sin(Z*9)*(1-k)
        if riz > 0:      # esquina inferior izquierda que se enrosca
            d = np.clip((-(X+s.an/2)-(Z+s.al*k))*.707+.62*riz*s.an, 0, None); ra = .13*s.an; a = np.minimum(d/ra, 2.6); q = d-ra*np.sin(a); X = X+q*.707; Z = Z+q*.707; Y = Y-ra*(1-np.cos(a))
        sube(s.o, np.stack([X, Y, Z], -1)); s.r.location = (0, -.04, -s.al*k); s.r.scale = (1, 1, 1) if k < .995 else (1e-3,)*3
def brocha():
    g = vacio((0, 0, 0)); cil((0, 0, 0), .016, .34, tex('wood_table_001', 3.), g); caja((0, 0, .20), (.20, .04, .07), metal('virola', '#B08A4A', .3), g, .008); caja((0, 0, .27), (.20, .035, .10), tex('wool_boucle', 9., '#E6D4B0'), g, .012); return g
def gorro(c):
    """gorro de papel de pintor"""
    me = bpy.data.meshes.new('gorro'); me.from_pydata([(-.15, -.07, 0), (.15, -.07, 0), (.15, .07, 0), (-.15, .07, 0), (-.11, 0, .15), (.11, 0, .15)], [], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)]); o = enl(bpy.data.objects.new('gorro', me)); me.materials.append(tex('rough_linen', 2., '#F3EBD8')); o.modifiers.new('s', 'SOLIDIFY').thickness = .006; return o
def gorro_en(o, c): o.matrix_world = c.M['cab']@Matrix.Translation((.02, .01, .575))@Matrix.Rotation(np.radians(8), 4, 'Y')
# ---------- el interior del ojo ----------
def carne():
    m, N, L, b = nuevo('retina'); c = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .9; n.inputs['Detail'].default_value = 8; L.new(c.outputs['Object'], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = hexc('#6E1512'); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].color = hexc('#E8622E'); r.color_ramp.elements[1].position = .75; L.new(n.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])
    v = N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 9; L.new(c.outputs['Object'], v.inputs['Vector']); u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .45; u.inputs['Distance'].default_value = .05; L.new(v.outputs['Distance'], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = .38; b.inputs['Coat Weight'].default_value = .5; b.inputs['Coat Roughness'].default_value = .2; b.inputs['Subsurface Weight'].default_value = .38; return m
RO_, CH_ = 6., (0., 5.75, 2.9)       # radio del ojo, centro del boquete
def enpared(x, z):
    """punto de la pared curva a x, z del centro del boquete"""
    return np.array([x, np.sqrt(max(.1, RO_**2-x*x-z*z))-.25, CH_[2]+z])
def tubo3(P, r, m):
    c = bpy.data.curves.new('tb', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 2; s = c.splines.new('POLY'); s.points.add(len(P)-1); [setattr(s.points[i], 'co', (*p, 1)) for i, p in enumerate(P)]; s.use_smooth = True; c.materials.append(m); return enl(bpy.data.objects.new('tb', c))
def ojo_dentro(hueco=1.25, tabla=True):
    apaga_todo(); G = {}; o = bola((0, -.25, CH_[2]), RO_, carne(), n=96); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; r = np.random.default_rng(4); fib = mat('fibra', '#F2B45A', .45, emis=.04); ven = mat('vena', '#7A0F14', .3)
    for i in range(84):          # fibras que van de toda la pared al boquete
        a = 2*np.pi*i/84+r.uniform(-.03, .03); R0 = r.uniform(3.2, 5.2); q = np.linspace(R0, hueco*.97, 26); w = .16*np.sin(q*1.7+r.uniform(0, 6)); tubo3([enpared(x*np.cos(a+b_/max(x, 1)), x*np.sin(a+b_/max(x, 1)))+(0, -.03-.02*(i % 3), 0) for x, b_ in zip(q, w)], r.uniform(.012, .030), fib)
    for i in range(9):
        a = 2*np.pi*i/9+.3; q = np.linspace(5.0, hueco, 30); w = .55*np.sin(q*1.1+i); tubo3([enpared(x*np.cos(a+b_/max(x, 1)), x*np.sin(a+b_/max(x, 1)))+(0, -.02, 0) for x, b_ in zip(q, w)], .05, ven)
    h = roto(hueco, pelo=.05); h.location = (0, 5.60, CH_[2]); G['hueco'] = h; bpy.ops.mesh.primitive_torus_add(major_radius=hueco*1.02, minor_radius=.10, major_segments=90, minor_segments=18, rotation=(np.pi/2, 0, 0), location=(0, 5.60, CH_[2])); t = bpy.context.object; t.data.materials.append(mat('labio_', '#F08A4A', .35)); [setattr(p, 'use_smooth', True) for p in t.data.polygons]; G['labio'] = t; G['cable'] = []
    if tabla:
        ma = tex('wooden_planks', .8); [caja((0, 3.35+.33*i, .98), (5.4, .31, .07), ma, None, .01) for i in range(5)]; hi = metal('tuboA', '#8A93A8', .35)
        for x in (-2.0, 2.0): [cil((x, y, .1), .045, 1.9, hi) for y in (3.3, 4.7)]
    G['luz'] = luz((-2.4, -2.6, 6.6), (0, 4.8, 2.3), 330, .5, '#FFF1DC'); G['azul'] = luz((3.6, 1.2, 4.8), (0, 4.6, 2.0), 110, .9, '#5FA0FF'); G['int'] = luz((0, 2.1, 1.3), (0, 5, 2.8), 16, 1.4, '#FFAA66', sombra=False); mundo('#3A1014', .22); return G
def lunas(n=9, R_=1.25):
    m = tex('moon_04', .55, None, 1.6); b = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); L = m.node_tree.links; L.new(b.inputs['Base Color'].links[0].from_socket, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .5; r = R_*.30; O = [(0, 0)]+[(R_*.665*np.cos(np.pi/2-i*np.pi/4), R_*.665*np.sin(np.pi/2-i*np.pi/4)) for i in range(8)]; V_ = []
    for i, (x, z) in enumerate(O): o = bola((0, 0, 0), r*(1.10 if i else 1.32), m, n=40); o.rotation_euler = (i*1.3, i*.7, i*2.1); V_.append((o, (x, 5.28, CH_[2]+z)))
    return V_
def parla(t, a, b, v=13.): return .09*abs(np.sin(v*t))*(a < t < b)
SALUDA = lambda t, v=11.: dict(manoI=(.33+.05*np.sin(v*t), -.10, .50), dedI=(.25*np.sin(v*t), -.1, 1))
ZONA = {'b3': (640, 520, 1080, 1010)}      # el truco: camara quieta, solo se mueve el
# ---------- planos ----------
def pa1(D, w):
    """la pupila de Nico es un boquete y alguien vive dentro"""
    global C; C = Cam(48, 5.6, yc=960); apaga_todo(); K = 10.; n = mate(Nico(), K); n.esc = K; c = cer(.82); h = roto(.40, pelo=.09); h2 = roto(.425, 'papelroto', '#8A5A3A', 2, .10); ta = w('agujero', .3); tm = w('ahora', .5); te = w('enseñar', .85)
    luz((-5, -9, 17), (1.3, -3, 11.8), 1300, .9, '#FFE0BD'); luz((7, -7, 11), (1.3, -3, 11.8), 420, 2.5, '#6C9BFF', sombra=False); lz = luz((1.3, -4.6, 11.2), (1.3, -3, 11.9), 0, .3, '#FFC07A'); mundo('#33405F', .5)
    def f(t):
        k = E(t, .0, .5); s = E(t, ta-.10, ta+.25)*1.; n.posa(cara=c_(dict(open=0, w=.05, smile=-.1, bz=.45+.25*s, pup=1.05), .3, 1, lid=.45*(1-E(t, 0, .22))+.10*pulso(t, tm-.1, .2), low=.12)); bpy.context.view_layer.update(); [e[q].modifiers.new('s', 'SUBSURF') for _, _, e in n.cara.ojo for q in ('bla', 'iri', 'sup', 'inf') if not e[q].modifiers]; [setattr(m, 'render_levels', 2) for _, _, e in n.cara.ojo for q in ('bla', 'iri', 'sup', 'inf') for m in e[q].modifiers]; [setattr(e[q], 'hide_render', True) for _, _, e in n.cara.ojo for q in ('bri2',)]
        sd, L, e = n.cara.ojo[1]; W = e['bla'].matrix_world; cen = np.array(W.translation); d = np.array((0, -1., 0)); rr = np.array([W.to_scale()[1]]); p = cen+d*rr*1.03; h.location = tuple(p); h2.location = tuple(p+(0, .012, 0)); up = R(t, ta-.05, .35, 1.3)
        c.posa(pos=tuple(p+(0, -.12, -.56+.33*up)), cuerpo=(12*up, 0, 5*np.sin(3*t)), squash=1+.02*np.sin(6*t), manoD=(-.24, -.26, .30), **(SALUDA(t) if t > tm-.1 else dict(manoI=(.24, -.26, .30))), cara=c_(dic(dict(open=0, w=.05, smile=.1, bz=.4), dict(SONRIE), E(t, tm-.1, tm+.2)), t, 3, gx=.7*np.sin(2.2*t)*(t < tm)))
        for o in c.objs: o.hide_render = bool(up < .03)
        z = E(t, 0, D); C.pon(tuple(p+(.25-.25*z, -6.0+2.9*z, .25-.1*z)), tuple(p+(.0, 0, .08)), t, golpe(t, ta, .010), foco=5.8-2.9*z)
    return f
def _movilN(n, tel, p, r=(0, 0, 0)): suelta(tel, p, r, 1.35)
def pb1(D, w):
    """se tapa el izquierdo, muy obediente"""
    global C; C = Cam(46, 2.2, yc=900); G = sala(); n = nic(); c = cer(.34); cruz(-.55, ZB+.13); tel = movil('#BFE0FF', 1.6); tl = luz((0, -.55, 1.1), (0, -.2, 1.25), .8, .12, '#BFE0FF', sombra=False); ti = w('izquierdo', .5)
    def f(t):
        k = R(t, ti-.25, .30, 1.2); n.posa(pos=(0, .05, 0), squash=resp(t), **PIE, cab=(4, 5*k, 0), manoI=tuple(AS((.25, -.20, .55))*(1-k)+AS((.135, -.365, 1.125))*k), dedI=(-.16, -.02, 1), palI=(0, 1, 0), manoD=(-.17, -.50, .86), dedD=(.15, -.2, 1), palD=(.1, -1, 0), cara=c_(dic(dict(open=0, w=.05, smile=.05, bz=.3), dict(open=0, w=.055, smile=-.15, bz=.75, lid=.0), k), t, 1, gx=-.1*k, gz=-.35, guino=k)); _movilN(n, tel, (-.13, -.56, .97), (-14, 0, 180))
        c.posa(pos=(.52, YB-.02, ZB), squash=resp(t, 2), **SALUDA(t, 9), manoD=(-.31, -.03, .2), cara=c_(SONRIE, t, 3)); z = E(t, 0, D); C.pon((.30-.12*z, -2.95+.25*z, 1.32), (.02, 0, 1.17), t, 0, foco=2.55-.25*z)
    return f
def pb2(D, w):
    """acerca el movil hasta bizquear"""
    global C; C = Cam(50, 2.0, yc=900); G = sala(); n = nic(); c = cer(.34); cruz(-.55, ZB+.13); tel = movil('#BFE0FF', 1.8); tl = luz((-.1, -.62, 1.1), (-.1, -.2, 1.2), 1.1, .12, '#CFE6FF', sombra=False); tp = w('palmo', .8)
    def f(t):
        k = .55*E(t, .1, tp*.6)+.45*R(t, tp-.25, .3, 1.5); n.posa(pos=(0, .05, 0), giro=-32, squash=resp(t), **PIE, cab=(4-7*k, 3, 0), manoI=(.135, -.365, 1.125), dedI=(-.16, -.02, 1), palI=(0, 1, 0), manoD=(-.17, -.80+.24*k, 1.02), dedD=(.15, -.1, 1), palD=(.1, -1, 0), cara=c_(dict(open=.0, w=.045, smile=-.1, bz=.6+.3*k, pup=1-.2*k, brol=10*k), t, 1, gx=.55*k, gz=-.1, guino=1)); q = rot('Z', -32)@AS((-.10, -.84+.24*k, 1.14))+AS((0, .05, 0)); _movilN(n, tel, tuple(q), (-6, 0, 148)); tl.location = tuple(q+(.06, .05, 0))
        c.posa(pos=(.62, YB-.02, ZB), squash=resp(t, 2), giro=-10, manoI=(.2, -.28, .28), manoD=(-.2, -.28, .28), cuerpo=(8, 0, 0), cara=c_(dict(open=0, w=.05, smile=.2, bz=.4), t, 3, gx=-.7, gz=-.4)); z = E(t, 0, D); C.pon((.42-.1*z, -2.75+.35*z, 1.30), (-.17, -.1, 1.16), t, 0, foco=2.6-.35*z)
    return f
KT = 36/50*2.2; PXM = KT/1920; Z0 = ZB+(960-862)*-PXM
def _truco():
    """camara fija: cruz a la izquierda, Cerebrito a la derecha, a la distancia justa para el punto ciego"""
    global C; C = Cam(50, 8., yc=960); G = sala(); G['key'].location = (-1.2, -2.6, 3.0); G['contra'].data.energy = 15; G['rell'].data.energy = 40; z0 = ZB-(960-862)*PXM; C.pon((0, YB-2.2, z0), (0, YB, z0), 0, foco=2.2)
    X = lambda px: (px-540)*PXM; cr = cruz(X(145), z0+(960-716)*PXM, .046); return G, X, z0, cr
def pb3(D, w):
    G, X, z0, cr = _truco(); c = cer(.265); ta = w('arriba', .35); tn = w('ahora', .5); ty = w('está', .93); L = letrero_('¡MÍRAME!'); td = w('despacio', .6)
    def f(t):
        b = E(t, ta-.2, ta+.2)*(1-E(t, ty-.1, ty)); s = np.sin(8.4*t); lev = R(t, td+.5, .25, 1.4)*(1-E(t, ty-.15, ty)); c.posa(pos=(X(850)+.006*s*b, YB-.03, ZB+.018*abs(s)*b), squash=1+.05*np.sin(16.8*t)*b, cuerpo=(0, 9*s*b, 0), **(dict(manoI=(.30, -.12, .46+.10*s*b), manoD=(-.30, -.12, .46-.10*s*b)) if b > .02 else {**SALUDA(t, 9), 'manoD': (-.31, -.03, .2)}), cara=c_(dic(dict(SONRIE), dict(FELIZ), b), t, 3)); suelta(L, (X(850), YB-.075, ZB+.20), (0, 6*s, 0), max(1e-3, lev))
    return f
def letrero_(s):
    g = vacio((0, 0, 0)); caja((0, 0, 0), (.15, .006, .055), mat('cartL', '#FFF7E8', .8), g, .004); texto(s, (0, -.005, 0), .028, mat('cartT', '#C0392B', .7), g, .001, 0); return g
def pc1(D, w):
    """sigue ahi, y ya se le cansa el brazo"""
    global C; C = Cam(60, 2.0, yc=900); G = sala(); c = cer(.60); tp = w('saludando', .5)
    def f(t):
        k = E(t, tp, D); c.posa(pos=(.25, YB-.10, ZB), squash=resp(t, 2)-.03*k, cuerpo=(3, -7*k, 0), manoI=(.33+.05*np.sin((10-4*k)*t), -.10, .50-.09*k), dedI=(.25*np.sin((10-4*k)*t), -.1, 1), manoD=(-.31, -.05, .20), cara=c_(dic(dict(SONRIE), dict(open=0, w=.07, smile=.55, lid=.30, bz=.5, brol=-14), k), t, 3)); z = E(t, 0, D); C.pon((.02+.08*z, YB-2.05+.35*z, ZB+.26), (.25, YB, ZB+.20), t, 0, foco=1.96-.35*z)
    return f
def _obrero(e=1.15): return cer(e), gorro(0)
def pd1(D, w):
    """el boquete por el que sale el cable, y un encargado muy pequeño"""
    global C; C = Cam(30, 5.6, yc=960); G = ojo_dentro(); c, go = _obrero(1.0); tc = w('cable', .3); tn = w('nada', .85); pul = [bola((0, 0, 0), .05, mat('pulso_', '#FFE9A8', .5, emis=9.), n=12) for _ in range(26)]; r = np.random.default_rng(6); A = r.uniform(0, 2*np.pi, 26); F_ = r.uniform(0, 1, 26)
    def f(t):
        for o, a, q in zip(pul, A, F_): u = (q+t*.75) % 1; x = 4.6*(1-u)+1.15*u; o.location = tuple(enpared(x*np.cos(a), x*np.sin(a))+(0, -.10, 0))
        n_ = E(t, tn-.2, tn+.1); c.posa(pos=(-.62, 3.5, 1.02), giro=150*(1-n_)+18*n_, squash=resp(t, 2), manoI=(.33, -.12, .30+.22*(1-n_)), manoD=(-.31, -.05, .2), cara=c_(dict(open=0, w=.05, smile=-.15, bz=.5*n_), t, 3, gx=.3)); gorro_en(go, c); z = E(t, 0, D); C.pon((.7-.7*z, -2.0+1.5*z, 1.5+.6*z), (0, 5, 2.55-.1*z), t, 0, foco=6.2-1.5*z)
    return f
def pd2(D, w):
    """nueve lunas encajan en el boquete"""
    global C; C = Cam(36, 5.6, yc=960); G = ojo_dentro(); V_ = lunas(); c, go = _obrero(1.0); tc = w('caben', .35); tl = w('llenas', .9); dt = (tl-.15-tc)/9
    def f(t):
        u9 = tc+8*dt
        for i, (o, p) in enumerate(V_): u = t-(tc+i*dt); y = bota(u+.16, .0, 2.6, .16, .25) if u > -.16 else 9; o.location = (p[0], p[1]-.5*max(0, min(1, y/2.6)), p[2]+y); o.hide_render = bool(u < -.16)
        q = E(t, tc, tl); c.posa(pos=(-.52, 3.3, 1.02), giro=140, squash=resp(t, 2)-.04*sum(golpe(t, tc+i*dt, 1, 20) for i in range(9)), manoI=(.20, -.24, .34), manoD=(-.20, -.24, .34), cuerpo=(-10*q, 0, 0), cara=c_(dict(open=.04, w=.05, smile=.1, bz=.9), t, 3, gz=.7)); gorro_en(go, c); z = E(t, 0, D); C.pon((.35*np.sin(.5*t), -1.0+.7*z, 2.0), (0, 5, 2.62), t, sum(golpe(t, tc+i*dt, .008, 16) for i in range(9)), foco=6.3-.7*z)
    return f
def pd3(D, w):
    """llega con el cubo, la escalera y muy pocas ganas"""
    global C; C = Cam(44, 2.8, yc=930); G = ojo_dentro(); c, go = _obrero(1.15); cu = objeto('wooden_bucket_01', (0, 0, 0), 0, .55); br = brocha(); es = objeto('ladder_sectioned_01', (1.35, 4.35, 1.02), 12, .62); tt_ = w('alguien', .6); tp = w('tapando', .9)
    def f(t):
        k = E(t, .05, tt_+.1); v = np.sin(11*t)*(k < .98); x = -2.3+2.15*k; z_ = E(t, tt_, tt_+.35); c.posa(pos=(x, 3.75, 1.02+.05*abs(v)), giro=68*(1-z_)+4*z_, squash=1+.03*abs(v), cuerpo=(0, 6*v, 0), manoD=(-.33, -.06, .20), manoI=tuple(AS((.33, -.08, .24))*(1-z_)+AS((.33, -.16, .44))*z_), dedI=(.1, -.2, 1), cara=c_(dic(dict(open=0, w=.05, smile=-.3, lid=.35), dict(PICARO), z_), t, 3, gx=-.0)); gorro_en(go, c)
        m = c.mano('D'); suelta(cu, (m[0], m[1]-.02, m[2]-.30), (0, 5*v, 0), .55); m = c.mano('I'); suelta(br, tuple(m), (-10, 14*(1-z_)+6, 0), 1.25); C.pon((-.55+.40*k, .55+.25*E(t, 0, D), 1.72), (-.55+.45*k, 4, 1.55), t, 0, foco=3.0-.2*E(t, 0, D))
    return f
def _tiras(G, n=4):
    V_ = []
    for i in range(n): s = Tira(.86, 3.35, rol=(0, 0, 0, 6.5)[i % 4]); V_.append((s, (-1.24+.80*i+(.10 if i == 3 else 0), 5.02-.03*i, 4.62)))
    return V_
def pe1(D, w):
    """aqui, pared; aqui... pues mas pared"""
    global C; C = Cam(36, 4., yc=930); G = ojo_dentro(); c, go = _obrero(1.15); br = brocha(); V_ = _tiras(G); t1, t3 = w('pared', .2), w('más', .75); t2 = max(t1+.5, t3-.65); T = (-1, t1-.12, t3-.35, t3+.08)
    def f(t):
        K_ = [1. if a < 0 else E(t, a, a+.34) for a in T]
        for (s, p), k in zip(V_, K_): s.pon(p, k)
        q = E(t, t2-.3, t2); m_ = (-.55+1.0*q); u = np.sin(13*t); c.posa(pos=(m_, 4.0, 1.02+.03*abs(u)), giro=24-10*q, squash=1+.03*u, manoI=(.34, -.10, .46+.10*u), dedI=(.1, 0, 1), manoD=(-.33, -.12, .28-.05*u), cara=c_(dic(dict(open=parla(t, 0, t1+.35), w=.07, smile=.1, brol=8), dict(open=parla(t, t3-.3, D-.15), w=.06, smile=-.15, brol=-16, lid=.15), q), t, 3, gx=.5-1.0*pulso(t, t2, .5))); gorro_en(go, c); m = c.mano('I'); suelta(br, tuple(m), (-10, 20*u, 0), 1.25); z = E(t, 0, D); C.pon((-.15+.3*z, .15+.15*z, 1.9), (.05, 4.4, 2.05), t, sum(golpe(t, a+.3, .008) for a in T[1:]), foco=3.9-.15*z)
    return f
def pf1(D, w):
    """mira a un lado, mira al otro y se lo inventa"""
    global C; C = Cam(58, 2.2, yc=930); G = ojo_dentro(); c, go = _obrero(1.15); br = brocha(); V_ = _tiras(G); ti = w('inventa', .6); ta = w('alrededor', .4)
    def f(t):
        [s.pon(p, 1.) for s, p in V_]; k = E(t, ti-.2, ti+.1); g = np.sin(2*np.pi*t/max(.6, ta*1.15))*(1-k); c.posa(pos=(.05, 3.9, 1.02), giro=30*g, squash=resp(t, 2)+.03*pulso(t, ti, .3), cuerpo=(6*(1-k), -4*k, 0), manoI=(.33, -.16, .34+.16*k), dedI=(.1, -.1, 1), manoD=tuple(AS((-.16, -.40, .17))*(1-k)+AS((-.38, -.10, .40))*k), dedD=(-.3, -.2, 1), cara=c_(dic(dict(open=0, w=.05, smile=-.2, brol=14, low=.25), dict(open=.0, w=.09, smile=.8, bz=.8, brol=-18), k), t, 3, gx=.9*g)); gorro_en(go, c); suelta(br, tuple(c.mano('I')), (-10, 10, 0), 1.25); z = E(t, 0, D); C.pon((.25-.2*z, 1.15+.25*z, 1.62), (.05, 4, 1.43), t, 0, foco=2.55-.25*z)
    return f
def pf2(D, w):
    """donde estaba el no quedo un agujero negro: quedo papel"""
    G, X, z0, cr = _truco(); h = roto(.135, pelo=.22); x = X(790); z = ZB+.15; s = Tira(.36, .37, rol=-4.); tn, tp = w('negro', .35), w('papel', .55); te = w('él', .9); c = cer(.42); br = brocha(); p0 = (0, YB-2.2, z0)
    def f(t):
        k = R(t, .12, .22, 1.5); h.location = (x, .985 if t < tp else 1.10, z); h.scale = (max(1e-3, k*(1+.02*np.sin(9*t))),)*3; q = E(t, tp-.16, tp+.10); s.pon((x-.01, .975, z+.235), q); s.r.scale = (1e-3,)*3 if q > .99 else (.4, .4, 1); a = R(t, te-.50, .28, 1.3); c.posa(pos=(x-.27, .74, ZB-.27+.235*a), giro=-14, cuerpo=(6, 0, 0), squash=resp(t, 2), manoI=(.31, -.12, .44+.04*np.sin(9*t)), dedI=(.5, 0, .9), manoD=(-.2, -.2, .24), cara=c_(SONRIE, t, 3, gx=.1)); suelta(br, tuple(c.mano('I')), (0, 22, 0), .45)
        for o in c.objs: o.hide_render = bool(a < .03)
        for o in br.children: o.hide_render = bool(a < .03)
        v = E(t, 0, D); C.pon((.085*v, p0[1]+.58*v, z0+.05*v), (.085*v, YB, z0+.05*v), t, golpe(t, tp+.08, .010), foco=2.2-.58*v)
    return f
def _parche(): s = Tira(.40, .50, rol=-5.); return s
def pf3(D, w):
    """Nico se acerca al parche; algo no le cuadra"""
    global C; C = Cam(50, 2.2, yc=900); G = sala(); luz((.95, -.7, 1.75), (.5, 1.15, 1.15), 16, .2, '#FFD9A8'); n = nic(); s = _parche(); td = w('delante', .8)
    def f(t):
        k = E(t, .1, D*.8); s.pon((.50, 1.13, 1.38), 1., .10); n.posa(pos=(-.12+.05*k, .46, 0), giro=104-4*k, squash=resp(t), **PIE, cab=(14*k, 9*k, 0), pecho=(10*k, 0, 0), manoI=(.24, -.14, .48), manoD=tuple(AS((-.24, -.14, .48))*(1-k)+AS((-.10, -.60, .84))*k), dedD=(.2, -.2, 1), palD=(.4, 1, 0), cara=c_(dict(open=0, w=.045, smile=-.25, brol=12, bz=.3, low=.28, lid=.12), t, 1, gx=-.1)); z = E(t, 0, D); C.pon((.62-.10*z, -2.15+.25*z, 1.34), (.26, .5, 1.18), t, 0, foco=2.75-.25*z)
    return f
def pf4(D, w):
    """se gira hacia nosotros: ya no se fia de nada"""
    global C; C = Cam(56, 2.0, yc=880); G = sala(); luz((.95, -.7, 1.75), (.5, 1.15, 1.15), 12, .2, '#FFD9A8'); n = nic(); s = _parche(); tv = w('viendo', .3); tc = w('contando', .8); G['key'].location = (-1.6, -2.4, 2.5)
    def f(t):
        k = E(t, tv-.35, tv+.05); s.pon((.50, 1.13, 1.38), 1., .10+.10*E(t, tc, D)); n.posa(pos=(-.16, .38, 0), giro=100*(1-k)+6*k, squash=resp(t), **PIE, cab=(4, 0, -14*(1-k)), manoI=(.24, -.14, .48), manoD=(-.25, -.12, .46), cara=c_(dic(dict(open=0, w=.045, smile=-.25, brol=12), dict(open=0, w=.05, smile=-.3, bz=.85, pup=.78), k), t, 1, gx=.9*pulso(t, tc-.2, .7))); z = E(t, 0, D); C.pon((.10, -2.35+.40*z, 1.28), (.02, .2, 1.19), t, 0, foco=2.45-.40*z)
    return f
def pg1(D, w):
    """la esquina se despega y detras esta el"""
    global C; C = Cam(56, 2.4, yc=900); G = sala(abre=((.50, 1.25, 1.135), (.33, .3, .40))); s = _parche(); c = cer(.52); luz((.15, 1.75, 1.51), (.5, 1.45, 1.06), 9, .15, '#FFB066'); luz((.1, -.3, 1.26), (.45, 1.4, 1.06), 7, .25, '#FFE0BD', sombra=False)
    def f(t):
        k = R(t, .02, .40, 1.1); s.pon((.50, 1.10, 1.38), 1., .10+1.0*k); u = E(t, .12, .45); c.posa(pos=(.47-.03*u, 1.50-.10*u, 0.80+.05*u), giro=-6, cuerpo=(5*u, -6*u, 0), cara=c_(dic(dict(open=0, w=.05, smile=-.2), dict(open=0, w=.10, smile=.9, bz=.8, brol=-16, teeth=1.), E(t, .5, .8)), t, 3, open=.05*abs(np.sin(13*t))*(t < .55), gx=-.25)); z = E(t, 0, D); C.pon((.30, -.62+.22*z, 1.18), (.47, 1.1, 1.17), t, 0, foco=1.70-.22*z)
    return f
def pportada(D, w):
    """portada: la cruz, Cerebrito saludando y el agujero a punto de tragarselo"""
    global C; C = Cam(50, 2., yc=1120); G = sala(); G['contra'].data.energy = 20; c = cer(.66); cruz(-.27, ZB+.17, .055); h = roto(.285, pelo=.13); h.location = (.15, 1.19, ZB+.235); h2 = roto(.305, 'papelroto', '#9A7A52', 2, .15); h2.location = (.15, 1.195, ZB+.235); luz((-.3, -.3, ZB+.5), (.15, YB, ZB+.2), 7, .3, '#FFD9B0')
    def f(t): c.posa(pos=(.15, YB-.04, ZB), manoI=(.34, -.10, .52), dedI=(.1, -.1, 1), manoD=(-.31, -.05, .2), cara=c_(FELIZ, .3, 3)); C.pon((.06, YB-1.98, ZB+.20), (.06, YB, ZB+.20), 0, foco=1.94)
    return f
