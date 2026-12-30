"""Salto de calidad: materiales con textura (punto, piel, pelo, metal, madera, ladrillo) y decorados completos con profundidad."""
from planos_quiza import *
import planos_quiza as Q
def _enchufa(m):
    N, L = m.node_tree.nodes, m.node_tree.links; return N, L, next(n for n in N if n.type == 'BSDF_PRINCIPLED')
def _op(N, L, o, a, b=None, c=None):
    n = N.new('ShaderNodeMath'); n.operation = o
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if hasattr(v, 'links'): L.new(v, n.inputs[i])
        else: n.inputs[i].default_value = v
    return n.outputs[0]
def viste(h):
    """ropa de punto con relieve, piel que deja entrar la luz y pelo con mechones y brillo"""
    N, L, b = _enchufa(h.obj.active_material); at = lambda a, o='Fac': (lambda n: (setattr(n, 'attribute_name', a), n.outputs[o])[1])(N.new('ShaderNodeAttribute')); cer = isinstance(h, Cerebrito)
    r = at('rest', 'Vector'); s = N.new('ShaderNodeSeparateXYZ'); L.new(r, s.inputs[0]); g = lambda q: _op(N, L, 'MULTIPLY_ADD', q, 300., .5)
    tela = _op(N, L, 'MINIMUM', _op(N, L, 'ADD', g(at('cam')), g(at('pan'))), 1.); tela = _op(N, L, 'MAXIMUM', tela, 0.); tela.node.use_clamp = True
    ang = N.new('ShaderNodeMath'); ang.operation = 'ARCTAN2'; L.new(s.outputs['X'], ang.inputs[0]); L.new(s.outputs['Y'], ang.inputs[1])
    u = _op(N, L, 'MULTIPLY', s.outputs['X'], 330.); v = _op(N, L, 'MULTIPLY', s.outputs['Z'], 250.)
    pun = _op(N, L, 'ABSOLUTE', _op(N, L, 'SINE', _op(N, L, 'ADD', u, _op(N, L, 'MULTIPLY', _op(N, L, 'SINE', v), 1.1)))); alt = _op(N, L, 'MULTIPLY', pun, tela)
    bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .42; bu.inputs['Distance'].default_value = .006; L.new(alt, bu.inputs['Height']); viejo = b.inputs['Normal'].links[0].from_socket; L.new(viejo, bu.inputs['Normal']); L.new(bu.outputs[0], b.inputs['Normal'])
    piel = _op(N, L, 'SUBTRACT', 1., tela); L.new(_op(N, L, 'MULTIPLY', piel, .14), b.inputs['Subsurface Weight']); b.inputs['Subsurface Scale'].default_value = .05; b.inputs['Subsurface Radius'].default_value = (1., .28, .14)
    L.new(_op(N, L, 'MULTIPLY_ADD', tela, .38, .46), b.inputs['Roughness']); L.new(_op(N, L, 'MULTIPLY_ADD', tela, .55, .05), b.inputs['Sheen Weight']); L.new(_op(N, L, 'MULTIPLY', piel, .16), b.inputs['Coat Weight']); b.inputs['Coat Roughness'].default_value = .28
    if not cer:
        m = h.pelo.active_material; N, L, b = _enchufa(m)
        if 'mechas' not in m:
            m['mechas'] = 1; c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (26, 5, 7); mp.inputs['Rotation'].default_value = (.3, .5, .4); L.new(c.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 3; L.new(mp.outputs[0], n.inputs['Vector'])
            bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; bu.inputs['Distance'].default_value = .02; L.new(n.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = .42; b.inputs['Coat Weight'].default_value = .25; b.inputs['Coat Roughness'].default_value = .3
    return h
def Nico(**k): return viste(nico(**k))
def Extra(i, **k): return viste(extra(i, **k))
def Cer(e=1.): return viste(Cerebrito(e))
def metal(nom, c, rug=.32, eje='z'):
    """metal cepillado"""
    m = mat(nom, c, rug, metal=.85); N, L, b = _enchufa(m)
    if 'cep' in m: return m
    m['cep'] = 1; g = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (90, 90, 1.2) if eje == 'z' else (1.2, 90, 90); L.new(g.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2; L.new(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = rug-.10; r.inputs['To Max'].default_value = rug+.16; L.new(n.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Roughness']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .10; bu.inputs['Distance'].default_value = .004; L.new(n.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); return m
def madera(nom, c, rug=.45, eje=0):
    m = mat(nom, c, rug)
    if 'veta' in m: return m
    m['veta'] = 1; N, L, b = _enchufa(m); g = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); s = [9., 9., 9.]; s[eje] = .8; mp.inputs['Scale'].default_value = s; L.new(g.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 5; n.inputs['Distortion'].default_value = .8; L.new(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); q = hexc(c); r.color_ramp.elements[0].color = tuple(x*.45 for x in q[:3])+(1,); r.color_ramp.elements[1].color = tuple(min(1, x*1.25) for x in q[:3])+(1,); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .62; L.new(n.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .15; bu.inputs['Distance'].default_value = .01; L.new(n.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); return m
def reflejos(on=True, esc='2'):
    e = bpy.context.scene.eevee; e.use_raytracing = on
    if on: e.ray_tracing_method = 'SCREEN'; e.ray_tracing_options.resolution_scale = esc; e.ray_tracing_options.trace_max_roughness = .5; e.use_fast_gi = True; e.fast_gi_method = 'AMBIENT_OCCLUSION_ONLY'
def luces(c=(0, 0, 1.1), clave='#FFE6D2', rell='#7C9BFF', con=RO, con2=AZ, m='#4E50B4', f=.45, e=1., lado=-1):
    c = AS(c); apaga_todo(); cine(); mundo(m, f); bpy.context.scene.eevee.shadow_resolution_scale = .5
    return dict(clave=luz(tuple(c+(lado*1.6, -2.3, 1.3)), tuple(c), 120*e, .42, clave), rell=luz(tuple(c+(-lado*1.9, -2.3, .1)), tuple(c), 24*e, 1.6, rell, sombra=False), contra=luz(tuple(c+(-lado*1.0, .55, 1.05)), tuple(c), 80*e, .4, con, sombra=False), contra2=luz(tuple(c+(lado*1.1, .55, 1.0)), tuple(c), 45*e, .4, con2, sombra=False))
# ---------- ascensor ----------
class Ascensor:
    """cabina completa: paneles de metal, madera, barandilla, botonera, pantalla de pisos y suelo pulido"""
    def __init__(s, x=1.25, y=1.05, z=2.75):
        me = metal('acero', '#5E77A8', .34); os_ = metal('acero2', '#33456F', .38); lat = mat('laton', '#F2B84A', .28, metal=.8); mad = madera('nogal', '#7A3F34', .4, 2); s.x, s.y = x, y
        su = plano((0, -1.5, 0), 5, 7, mat_losas('suasc', '#2A3560', '#34437A', '#121A38', 2.2, .22), r=(0, 0, 0)); su.rotation_euler[2] = np.radians(45)
        for i in range(4): caja((-x+.32+(2*x-.0)*i/4, y, 1.72), (2*x/4-.03, .05, 1.70), me, None, .02); caja((-x+.32+(2*x)*i/4, y, .43), (2*x/4-.03, .06, .80), mad, None, .02)
        caja((0, y+.04, z/2), (2*x+.1, .03, z), os_, None, 0); caja((0, y-.02, .86), (2*x, .05, .04), lat, None, .01)
        for k in (-1, 1):
            caja((k*(x+.04), -.2, z/2), (.03, 2.6, z), os_, None, 0); [caja((k*x, y-.32-.62*i, 1.72), (.05, .58, 1.70), me, None, .02) for i in range(4)]; [caja((k*x, y-.32-.62*i, .43), (.06, .58, .80), mad, None, .02) for i in range(4)]; caja((k*(x-.02), -.2, .86), (.05, 2.6, .04), lat, None, .01); cil((k*(x-.10), -.15, 1.02), .026, 2.2, lat, rot=(90, 0, 0), n=16)
        cil((0, y-.10, 1.02), .026, 2*x-.3, lat, rot=(0, 90, 0), n=16); [cil((q, y-.05, 1.02), .016, .12, lat, rot=(90, 0, 0), n=10) for q in (-.8, 0, .8)]
        caja((0, 0, z), (2*x+.2, 2.6, .05), os_, None, 0); s.tira = [caja(p, d, mat('tira', '#CFE4FF', .5, emis=2.6), None, .02) for p, d in (((0, y-.18, z-.04), (2*x-.3, .07, .04)), ((-x+.16, -.1, z-.04), (.07, 2.0, .04)), ((x-.16, -.1, z-.04), (.07, 2.0, .04)))]
        s.pan = vacio((0, y-.05, 2.10)); s.pan.scale = (.9,)*3; caja((0, 0, 0), (.62, .05, .28), mat('pnegro', '#0B0A1E', .25), s.pan, .03); s.num = [texto(str(q), (.09, -.035, 0), .22, mat('led', '#FFB03A', .5, emis=2.2), s.pan, .002, 0) for q in range(1, 9)]; s.fl = texto('▲', (-.14, -.035, 0), .15, mat('led', '#FFB03A', .5, emis=2.2), s.pan, .002, 0)
        g = vacio((x-.04, .40, 1.30)); g.rotation_euler[2] = np.radians(90); g.rotation_euler[2] = np.radians(-90); caja((0, 0, 0), (.30, .04, .72), lat, g, .03); s.bot = []
        for i in range(8): a = ((i % 2-.5)*.13, -.03, -.22+.145*(i//2)); cil(a, .048, .03, mat('bota', '#FFF3DC', .4, emis=.25), g, rot=(90, 0, 0), n=20); s.bot.append(cil((a[0], a[1]-.012, a[2]), .036, .02, mat('boton', '#FF7A3A', .4, emis=1.6), g, rot=(90, 0, 0), n=20))
    def piso(s, n, on=True):
        for i, o in enumerate(s.num): fr(o, on and i+1 == n)
    def alarma(s, k):
        bs(s.tira[0]).inputs['Emission Color'].default_value = tuple(AS(hexc('#CFE4FF'))*(1-k)+AS(hexc('#FF3A55'))*k)
# ---------- cafeteria ----------
def taza(p, c='#FF7F66', e=1.):
    g = vacio(p); torno((0, 0, 0), [(.03, 0), (.055, .02), (.066, .085), (.060, .085), (.048, .02), (.0, .018)], mat('taza'+c, c, .22), g, 28); torno((0, 0, -.008), [(.05, 0), (.105, .012), (.105, .016), (.05, .008)], mat('platito', '#FFF7E8', .25), g, 28); cil((0, 0, .072), .055, .004, mat('cafe', '#4A2417', .15), g, n=24)
    bpy.ops.mesh.primitive_torus_add(major_radius=.028, minor_radius=.009, major_segments=20, minor_segments=8, location=(.082, 0, .048), rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.parent = g; o.data.materials.append(mat('taza'+c, c, .22)); g.scale = (e,)*3; return g
def ladrillo(): return mat_losas('ladri', '#34507E', '#2B426E', '#141B3C', 2.6, .8)
def cafeteria(sol=False):
    """rincon de cafeteria: ladrillo, ventana grande con ciudad desenfocada, lamparas, estante, plantas y mesa redonda"""
    su = plano((0, 0, 0), 9, 9, mat_losas('sucaf', '#6A3A3E', '#5A3038', '#2A1628', 1.3, .30), r=(0, 0, 0)); pa = plano((0, 2.2, 1.8), 8, 3.8, ladrillo()); no = madera('nogal2', '#6B3A2A', .5, 0); nz = madera('nogal2z', '#6B3A2A', .5, 2)
    cie = plano((0, 4.2, 1.9), 9, 4.6, mat('ciel_t', '#FFB24A' if sol else '#F0607A', .9, emis=1.0 if sol else .55)); r = np.random.default_rng(4)
    pa.hide_render = True; [caja((s*(2.35), 2.2, 1.8), (2.6, .12, 3.8), ladrillo(), None, 0) for s in (-1, 1)]; caja((0, 2.2, .42), (2.2, .12, .84), ladrillo(), None, 0); caja((0, 2.2, 3.2), (2.2, .12, .75), ladrillo(), None, 0)
    for q in range(15): x = -2.6+.38*q; h = r.uniform(.5, 1.7); caja((x, 3.7, .8+h/2), (.34, .1, h), mat('edi%d' % (q % 3), ['#6A3A7A', '#8A4478', '#54306E'][q % 3], .9, emis=.12), None, 0); [caja((x+(j % 2-.5)*.15, 3.64, 1.0+.2*(j//2)), (.06, .02, .08), mat('venl', '#FFD890', .5, emis=2.), None, 0) for j in range(int(h*8)) if r.uniform() > .4]
    for x in (-1.12, 0, 1.12): caja((x, 2.12, 1.84), (.07, .10, 2.02), nz, None, .01)
    [caja((0, 2.12, z), (2.32, .10, .07), no, None, .01) for z in (.84, 2.84, 2.3)]; caja((0, 1.98, .80), (2.5, .34, .06), no, None, .02)
    if sol: bola((.52, 3.5, 2.30), .30, mat('solq', '#FFF0A0', .5, emis=4.))
    for s in (-1, 1):       # estantes con cosas
        for z in (1.45, 1.95): caja((s*1.95, 2.02, z), (1.1, .26, .045), no, None, .01); [torno((s*1.95-.42+.17*i, 2.0, z+.022), [(.05, 0), (.055, .03), (.05, .16 if i % 3 else .10), (.022, .22 if i % 3 else .10)], mat('fras%d' % (i % 4), ['#5DB6B0', '#FF7F66', '#F2B84A', '#8B7BD8'][i % 4], .25), n=18) for i in range(6)]
    for x, y, z in ((-1.0, .9, 2.42), (1.0, .9, 2.42), (0, 1.3, 2.66)): cil((x, y, z+.7), .008, 1.2, mat('neg', '#2B2340', .6), n=8); torno((x, y, z), [(.21, 0), (.20, .04), (.10, .15), (.03, .19)], metal('laton2', '#E08A3A', .3), n=36); bola((x, y, z+.01), .062, mat('bombc', '#FFE0A0', .4, emis=6.), n=16)
    for x in (-1.55, 1.55): torno((x, 1.6, 0), [(.15, 0), (.20, .32), (.20, .36)], mat('mac_c', '#3F8F88', .6)); [bola((x+.15*np.cos(i*.7), 1.6+.15*np.sin(i*.7), .66+.10*(i % 5)), (.07, .04, .27), mat('hoja_c', '#3E9A62', .55, ruido=.2), rot=(26*np.sin(i*.7), 30*np.cos(i*.7), 0), n=14) for i in range(11)]
def mesita(p=(0, -.1, 0)):
    g = vacio(p); m = madera('mesac', '#A5623A', .32, 0); torno((0, 0, .66), [(.50, 0), (.52, .02), (.52, .045), (.50, .06)], m, g, 56); cil((0, 0, .34), .04, .66, metal('pata', '#3A3350', .35), g); torno((0, 0, 0), [(.26, 0), (.24, .03), (.05, .06)], metal('pata', '#3A3350', .35), g); return g
class Vaho:
    """volutas de vapor suaves"""
    def __init__(s, n=6):
        s.o = [halo((0, 0, 0), .5, '#FFE9DC', '#FFD0C0', .55, 'vaho') for _ in range(n)]; [N_.__setattr__('default_value', .30) for o in s.o[:1] for N_ in ()]
        for o in s.o:
            m = o.active_material; N, L = m.node_tree.nodes, m.node_tree.links; b = bs(o); q = b.inputs['Alpha'].links[0].from_socket; x = N.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = .22; L.new(q, x.inputs[0]); L.new(x.outputs[0], b.inputs['Alpha'])
    def act(s, t, p):
        for i, o in enumerate(s.o): u = (t*.40+i/len(s.o)) % 1; e = (.05+.10*u)*np.sin(np.pi*u)**.6; o.matrix_world = Matrix.Translation((p[0]+.030*np.sin(7*u+i*2), p[1]-.004*i, p[2]-.01+.30*u))@Matrix.Rotation(np.pi/2, 4, 'X')@Matrix.Diagonal((max(e, 1e-3), max(e*1.7, 1e-3), 1, 1))
# ---------- sala de control ----------
class Control:
    """cabina de mando dentro de la cabeza: consola curva, pantallon, palancas, tuberias y sirena"""
    def __init__(s, txt=None):
        os_ = metal('cobre', '#8A4A6A', .4); pz = mat('panelc', '#3A2470', .5); la = metal('laton2', '#E08A3A', .3); plano((0, 0, 0), 9, 9, mat_losas('sucon', '#3A2068', '#442878', '#160B34', 1.6, .25), r=(0, 0, 0)); m = mat('plieg2', '#8A3FA8', .55); r = np.random.default_rng(5)
        for a in np.linspace(-.12*np.pi, 1.12*np.pi, 15): [bola((q*np.cos(a), 1.75+.1*r.uniform(), 1.35+q*1.1*np.sin(a)), (.36, .24, .30+.10*r.uniform()), m, None, (0, 40*r.uniform(-1, 1), 0), n=22) for q in (1.55, 2.05)]
        caja((0, 1.35, 1.72), (2.05, .14, 1.20), os_, None, .10); s.pant = caja((0, 1.29, 1.72), (1.86, .08, 1.02), mat('pantc', '#123A7A', .3, emis=.55), None, .07); [bola((x, 1.27, z), .032, la, n=12) for x in (-.96, .96) for z in (1.20, 2.24)]
        for k in (-1, 1):
            caja((k*1.32, 1.15, .75), (.52, .5, 1.5), pz, None, .05); [caja((k*1.32+.11*((i % 4)-1.5), .885, .35+.15*(i//4)), (.07, .02, .07), mat('lu%d' % (i*7 % 4), ['#FFC24A', '#FF4F92', '#57E0C0', '#6A9BFF'][i*7 % 4], .4, emis=1.6), None, .012) for i in range(28)]; cil((k*1.62, 1.0, 1.6), .05, 3.2, la, n=18); cil((k*1.75, .9, 1.6), .035, 3.2, os_, n=14)
        s.con = vacio((0, .15, 0)); caja((0, 0, .30), (1.55, .42, .60), pz, s.con, .06); caja((0, -.02, .63), (1.65, .54, .07), os_, s.con, .03, (12, 0, 0)); s.bt = [cil((-.55+.155*i, -.13, .665+.0*i), .042, .05, mat('btc%d' % (i % 4), ['#FF4F5E', '#FFC24A', '#57E0C0', '#6A9BFF'][i % 4], .35, emis=.9), s.con, rot=(12, 0, 0), n=20) for i in range(8)]
        s.sir = vacio((.0, 1.20, 2.52)); torno((0, 0, 0), [(.13, -.04), (.13, 0), (.10, .02)], la, s.sir); torno((0, 0, .02), [(.095, 0), (.095, .10), (.05, .17), (0, .18)], mat('sirena', '#FF2F45', .2, emis=1.5), s.sir); s.ls = luz((0, .5, 2.5), (0, 0, .7), 0, .3, '#FF2F45', sombra=False)
    def sirena(s, t, k): bs(s.sir.children[1]).inputs['Emission Strength'].default_value = .4+7*k*(.5+.5*np.sin(11*t)); s.ls.data.energy = 70*k*(.5+.5*np.sin(11*t))

# ---------- objetos ----------
def grano(r, m, n=14): g = vacio(); bola((0, 0, 0), r, m, g, n=n); return g
class Soplo:
    """bocanada de aire suave que sale de la boca"""
    def __init__(s, n=9, c='#E8F4FF'):
        s.v = Vaho(n); [bs(o).inputs['Emission Strength'].__setattr__('default_value', .9) for o in s.v.o]
    def act(s, t, p, k=1., v=1.5):
        for i, o in enumerate(s.v.o): u = (t*v+i/len(s.v.o)) % 1; d = 1 if i % 2 else -1; e = max(1e-3, (.05+.16*u)*np.sin(np.pi*min(1, u*1.1+.02))*k); o.matrix_world = Matrix.Translation((p[0]+d*(.04+.40*u), p[1]-.10-.01*i, p[2]+.10*u*u))@Matrix.Rotation(np.pi/2, 4, 'X')@Matrix.Scale(e*1.6, 4)
def bocadillo(w=.62, h=.34, c='#FFFDF6', lado=-1, cont=None):
    """globo de dialogo con pico hacia el personaje"""
    g = vacio(); m = mat('boca'+c, c, .55, emis=.18); caja((0, 0, 0), (w, .08, h), m, g, .08); bola((lado*w*.30, 0, -h/2-.02), (.055, .032, .05), m, g, n=16); bola((lado*w*.42, 0, -h/2-.10), (.026, .02, .024), m, g, n=12)
    if cont: cont(g)
    return g
def letrero(s, tam=.12, c='#2B1450'): return lambda g: texto(s, (0, -.052, 0), tam, mat('letr'+c, c, .6), g, .004, 0)
def sol_(g, e=1., p=(0, -.06, 0)): m = mat('solm', '#FFB62E', .5, emis=.5); h = vacio(p, g); h.scale = (e,)*3; bola((0, 0, 0), (.075, .03, .075), m, h, n=20); [caja((.115*np.cos(a), 0, .115*np.sin(a)), (.045, .02, .018), m, h, .006, (0, -np.degrees(a), 0)) for a in np.arange(8)*np.pi/4]; return h
def copo(g, e=1., p=(0, -.06, 0)): m = mat('copom', '#4FA8FF', .4, emis=.4); h = vacio(p, g); h.scale = (e,)*3; [caja((0, 0, 0), (.26, .025, .026), m, h, .008, (0, a, 0)) for a in (0, 60, 120)]; [caja((.09*np.cos(np.radians(a)), 0, .09*np.sin(np.radians(a))), (.07, .024, .020), m, h, .006, (0, -a+90, 0)) for a in range(0, 360, 60)]; return h
def gota(c='#8FD8FF'): g = vacio(); o = torno((0, 0, 0), [(0, -.030), (.020, -.022), (.026, -.006), (.018, .014), (.006, .036), (0, .046)], mat('gota', c, .08, emis=.25), g, 16); o.visible_shadow = False; return g
class Sudor:
    """gotas que resbalan por la frente"""
    def __init__(s, n=4): s.g = [gota() for _ in range(n)]; s.p = [(-.25, -.235, 1.40), (.24, -.24, 1.42), (-.31, -.13, 1.30), (.31, -.14, 1.26)][:n]
    def act(s, h, t, k=1.):
        for i, (o, p) in enumerate(zip(s.g, s.p)): u = (t*.55+i*.37) % 1; o.matrix_world = h.M['cab']@Matrix.Translation((p[0]*(1+.05*np.sin(np.pi*u)), p[1]-.055*np.sin(np.pi*u)-.02, p[2]-.24*u*u))@Matrix.Scale(max(1e-3, k*1.15*min(1, u*6)*min(1, (1-u)*8)), 4)
def ruedaseca():
    """la planta rodadora del oeste"""
    g = vacio(); m = mat('seca', '#C9924A', .9); r = np.random.default_rng(2)
    for i in range(16): bpy.ops.mesh.primitive_torus_add(major_radius=.115+.025*r.uniform(), minor_radius=.0055, major_segments=26, minor_segments=5, rotation=tuple(r.uniform(0, 6.2, 3))); o = bpy.context.object; o.parent = g; o.data.materials.append(m)
    return g
def helado(): g = vacio(); torno((0, 0, 0), [(.004, 0), (.062, .19), (.066, .20)], mat('cucu', '#D98F45', .8, ruido=.15, escala=30), g, 24); a = bola((0, 0, .235), (.078, .078, .070), mat('fresa', '#FF7FA8', .35), g); b = bola((0, 0, .325), (.062, .062, .056), mat('vaini', '#FFE9B0', .35), g); return g, a, b
def mosca():
    g = vacio(); m = mat('mosq', '#1E1830', .35); bola((0, 0, 0), (.020, .030, .019), m, g, n=14); bola((0, -.032, .004), .016, m, g, n=12); [bola((s*.010, -.043, .009), .009, mat('mojo', '#FF4F5E', .2, emis=.5), g, n=10) for s in (-1, 1)]; al = [bola((s*.025, .010, .018), (.026, .018, .003), mat('mala', '#D8ECFF', .1, alfa=.55, emis=.4), g, (0, -s*22, s*20), 12) for s in (-1, 1)]; return g, al
class Tele:
    """pantallon con una escena de verdad dentro: dos personas charlando"""
    def __init__(s, p=(0, .75, 2.12), w=1.70, h=.92):
        s.p, s.w, s.h = AS(p), w, h; x, y, z = p; m = mat('pnegro', '#100C26', .22); caja((x, y+.32, z), (w+.5, .04, h+.5), mat('tfon', '#2F5FC0', .9, emis=.32), None, 0); [caja((x, y, z+q*(h/2+.05)), (w+.22, .16, .10), m, None, .03) for q in (-1, 1)]; [caja((x+q*(w/2+.05), y, z), (.10, .16, h+.1), m, None, .03) for q in (-1, 1)]; caja((x, y+.2, z-h/2+.02), (w, .4, .05), mat('tpiso', '#F0A050', .7, emis=.15), None, 0)
        s.a, s.b = Extra(6, esc=.45, camisa='#FF7F66'), Extra(7, esc=.45, camisa='#FFC94D'); s.bs = [bocadillo(.30, .17, k, l) for k, l in (('#FFFDF6', 1), ('#FFD84A', -1))]; [[caja((0, -.05, .035-.05*i), (.20-.06*i, .012, .020), mat('rayb', '#8B7BC8', .7), g, .004) for i in range(2)] for g in s.bs]
        s.pt = [grano(.030, mat('ptos', '#FFFFFF', .5, emis=1.2)) for _ in range(3)]; s.l = luz((x, y-.5, z+.3), (x, y+.3, z-.2), 14, .8, '#FFF0DC', sombra=False)
    def act(s, t, habla=1.):
        x, y, z = s.p; z0 = z-s.h/2+.03; f = int(t*2.6) % 2
        for i, (e, q) in enumerate(((s.a, -1), (s.b, 1))):
            on = habla > .5 and f == i; e.posa(pos=(x+q*.42, y+.16, z0), giro=-q*30, squash=resp(t, i), **PIE, manoI=(.24, -.28, .80+.06*np.sin(12*t)*on), manoD=(-.24, -.28, .80), cab=(4*np.sin(11*t)*on, 0, 0), cara=c_(dict(FELIZ, open=.05+.09*abs(np.sin(12*t))) if on else (SONRIE if habla > .5 else CORTE), t, i, gx=q*-.5 if habla > .5 else q*.6*np.sign(np.sin(2.4*t+i))))
            suelta(s.bs[i], (x+q*.10, y+.02, z+.22), (0, 0, 0), max(1e-3, (1 if on else 0)*(.9+.12*np.sin(14*t))))
        for i, o in enumerate(s.pt): suelta(o, (x+(i-1)*.10, y+.02, z+.12+.03*max(0, np.sin(5*t-i))), (0, 0, 0), 1. if habla <= .5 else 1e-3)
def salita():
    """salita de proyeccion: cortina, moqueta, apliques y butacas"""
    plano((0, 0, 0), 9, 9, mat('moq', '#4A2A6E', 1., ruido=.18, escala=40), r=(0, 0, 0)); cortinon('#7A2A78', y=1.75, luces=False)
    for s in (-1, 1): torno((s*1.52, 1.35, 1.62), [(.02, 0), (.12, .04), (.15, .24)], metal('laton2', '#E08A3A', .3), n=30); bola((s*1.52, 1.35, 1.82), .085, mat('bombc', '#FFE0A0', .4, emis=5.), n=16)
def butaca(x, y=0., c='#C0365A'):
    g = vacio((x, y, 0)); m = mat('but'+c, c, .85, ruido=.10, escala=25); caja((0, .10, .26), (.60, .56, .26), m, g, .08); caja((0, .36, .58), (.62, .18, .80), m, g, .09); [caja((s*.33, .08, .36), (.12, .58, .46), m, g, .05) for s in (-1, 1)]; return g
