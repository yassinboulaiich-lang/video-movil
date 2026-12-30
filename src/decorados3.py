"""Decorados de «La trampa de gratis»: cocina con el cajon imposible, puesto de chocolates al anochecer y supermercado."""
from decorados2 import *
from calidad import _enchufa
def aro(R_, r, m, g=None, p=(0, 0, 0), rot=(90, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, major_segments=30, minor_segments=10, location=p, rotation=np.radians(rot)); o = bpy.context.object; o.parent = g; o.data.materials.append(m); return o
def etiqueta(s, c='#FFD84A', ct='#2B1450', tam=.13, w=None):
    """etiqueta de precio con agujero y cordel; mira a -Y"""
    g = vacio(); w = w or .16+.62*tam*len(s); caja((0, 0, 0), (w, .03, tam*1.85), mat('eti'+c, c, .5, emis=.22), g, .03); caja((0, .010, 0), (w+.045, .025, tam*1.85+.045), mat('blanco_e', '#FFFDF6', .6, emis=.1), g, .035); texto(s, (0, -.018, 0), tam, mat('etx'+ct, ct, .5), g, .003, 0, inter=.85); return g
# ---------- cosas gratis ----------
def llavero():
    g = vacio(); ac = metal('acero', '#8FA6CF', .3); aro(.075, .012, ac, g, (0, 0, .15)); aro(.022, .007, ac, g, (0, 0, .062), (90, 90, 0)); bola((0, 0, -.045), (.085, .045, .085), mat('llavc', '#FF5F7A', .25, emis=.08), g, n=24); [bola((s*.028, -.042, -.030), (.014, .008, .018), mat('pupm', '#1B1734', .3), g, n=12) for s in (-1, 1)]; aro(.026, .005, mat('pupm', '#1B1734', .3), g, (0, -.041, -.058)).scale = (1, 1, .55); return g
def boli(c='#3D7BFF'):
    g = vacio(); m = mat('boli'+c, c, .25); cil((0, 0, 0), .020, .26, m, g, n=18); torno((0, 0, -.175), [(.004, 0), (.018, .045)], metal('acero', '#8FA6CF', .3), g, 16); cil((0, 0, .15), .010, .045, mat('blanco_e', '#FFFDF6', .6, emis=.1), g, n=12); caja((0, -.024, .08), (.010, .008, .11), metal('acero', '#8FA6CF', .3), g, .003); return g
def gorra_b(txt='BANCO'):
    """gorra de propaganda; el origen es la base, encajada en la cabeza"""
    g = vacio(); m = mat('gorb', '#1FA971', .85, ruido=.06, escala=30); torno((0, 0, 0), [(.378, -.03), (.392, .08), (.385, .20), (.325, .32), (.20, .405), (0, .43)], m, g, 40).scale = (1, .96, 1); v = bola((0, -.36, -.005), (.27, .22, .022), mat('gorv', '#147A50', .8), g, (-10, 0, 0), n=30); bola((0, 0, .43), .028, mat('gorv', '#147A50', .8), g, n=12); p = caja((0, -.372, .145), (.40, .02, .15), mat('blanco_e', '#FFFDF6', .6, emis=.1), g, .03, (0, 0, 0)); texto(txt, (0, -.386, .145), .112, mat('gort', '#147A50', .6), g, .003, 0, inter=.85); return g
def ketchup():
    g = vacio(); m = mat('ket', '#E8202F', .28, emis=.05); caja((0, 0, 0), (.12, .022, .19), m, g, .010); [caja((0, 0, s*.093), (.125, .010, .022), mat('ket2', '#B3121F', .4), g, .002) for s in (-1, 1)]; caja((0, -.010, -.005), (.085, .008, .085), mat('blanco_e', '#FFFDF6', .6, emis=.1), g, .02); bola((0, -.016, -.010), (.026, .006, .026), m, g, n=14); bola((0, -.016, .020), (.013, .005, .008), mat('hojk', '#2F9A4A', .5), g, n=8); return g
def pato_():
    g = vacio(); m = mat('pato_', '#FFD21E', .25); bola((0, 0, 0), (.085, .10, .065), m, g, n=22); bola((0, -.055, .085), .055, m, g, n=20); bola((0, -.115, .078), (.026, .030, .012), mat('picop', '#FF7A1E', .35), g, n=14); [bola((s*.024, -.100, .100), .008, mat('pupm', '#1B1734', .3), g, n=8) for s in (-1, 1)]; bola((0, .09, .03), (.03, .04, .03), m, g, n=12); return g
def calcetin():
    g = vacio(); m = mat('calc', '#FF9A3D', .95, ruido=.12, escala=40); b = mat('calcb', '#5B2FD0', .9); c = bpy.data.curves.new('cal', 'CURVE'); c.dimensions = '3D'; s = c.splines.new('NURBS'); P = [(0, 0, .17), (0, 0, .08), (0, 0, -.02), (.02, 0, -.10), (.09, 0, -.13), (.17, 0, -.13)]; s.points.add(len(P)-1); s.use_endpoint_u = True
    for q, p in zip(s.points, P): q.co = p+(1,); q.radius = 1
    c.bevel_depth = .058; c.bevel_resolution = 8; c.use_fill_caps = True; c.materials.append(m); o = enl(bpy.data.objects.new('cal', c)); o.parent = g; cil((0, 0, .165), .066, .05, b, g, n=22); bola((.165, 0, -.13), (.055, .060, .060), b, g, n=18); return g
def cosas(): return [llavero(), boli('#3D7BFF'), pato_(), ketchup(), boli('#FF5F7A'), calcetin(), ketchup(), llavero(), boli('#22C07A'), pato_(), ketchup(), boli('#FFC21A'), ketchup(), calcetin(), ketchup(), boli('#7A4FE0')]
class Casa:
    """cocina acogedora de noche: azulejos, ventana con luna, estante, lampara colgante y la cajonera del cajon imposible"""
    def __init__(s, mueble=True):
        no = madera('nogal2', '#6B3A2A', .5, 0); pa = mat('parcas', '#1F5A66', .85, ruido=.05); plano((0, 0, 0), 9, 9, madera('sucas', '#5A3040', .4, 0), r=(0, 0, 0)); y = 1.9
        plano((0, y, 2.4), 8, 4.8, pa); plano((0, y-.01, .95), 8, 1.0, mat_losas('azucas', '#2F8C92', '#277A84', '#123A48', 4.5, .22)); caja((0, y-.04, 1.47), (8, .07, .05), no, None, .01)
        x = -.92; caja((x, y-.02, 2.12), (.92, .06, 1.0), no, None, .02); plano((x, y-.056, 2.12), .78, .86, mat('nochec', '#22357E', .8, emis=.75)); cil((x+.14, y-.066, 2.30), .11, .012, mat('lunac', '#FFF3C8', .5, emis=2.2), None, rot=(90, 0, 0), n=30); [bola((x+a, y-.066, 2.12+b), .010, mat('estc', '#FFFFFF', .5, emis=3.), n=8) for a, b in ((-.28, .30), (-.18, .05), (.27, -.12), (-.05, -.24), (-.30, -.20))]; [caja(p, d, no, None, .008) for p, d in (((x, y-.075, 2.12), (.03, .03, .90)), ((x, y-.075, 2.12), (.82, .03, .03)))]
        for z in (1.72, 2.18): caja((.95, y-.17, z), (1.10, .30, .045), no, None, .012)
        [torno((.55+.24*i, y-.17, 1.743), [(.07, 0), (.085, .05), (.085, .17), (.07, .20)], mat('tar%d' % i, c, .35, emis=.04), n=24) for i, c in enumerate(('#FF7F66', '#FFC94D', '#57C9B2', '#F08AB0'))]; [cil((.55+.24*i, y-.17, 1.965), .075, .045, no, n=22) for i in range(4)]; [torno((.62+.33*i, y-.17, 2.203), [(.03, 0), (.10, .03), (.13, .10), (.125, .11)], mat('bol%d' % i, c, .4), n=28) for i, c in enumerate(('#FFFDF6', '#7A6BD8', '#FF9A5A'))]
        s.lam = vacio((.30, .75, 2.62)); cil((0, 0, .55), .010, 1.1, mat('goma', '#171430', .6), s.lam, n=10); torno((0, 0, 0), [(.24, -.10), (.20, .02), (.05, .12), (0, .13)], mat('pantl', '#FF8A3D', .5, emis=.12), s.lam, 36); bola((0, 0, -.06), .06, mat('bombc', '#FFE0A0', .4, emis=6.), s.lam, n=16); s.ll = luz((.30, .75, 2.45), (.2, .8, 1.2), 26, .2, '#FFB868', sombra=False)
        s.c = None
        if mueble:
            m = madera('mueble', '#C9743F', .4, 0); m2 = madera('mueble2', '#E09450', .38, 0); s.m = g = vacio((0, -.45, 0)); caja((0, .10, .735), (1.66, .66, .06), m2, g, .02); [caja((k*.79, .12, .36), (.05, .56, .70), m, g, .012) for k in (-1, 1)]; caja((0, .38, .36), (1.6, .04, .70), m, g, .01); caja((0, .12, .05), (1.6, .56, .10), m, g, .01); caja((0, -.150, .20), (1.50, .03, .20), m2, g, .015); cil((0, -.19, .20), .022, .05, metal('laton2', '#E08A3A', .3), g, rot=(90, 0, 0), n=16)
            s.c = d = vacio((0, 0, 0), g); caja((0, -.165, .515), (1.52, .035, .36), m2, d, .02); caja((0, .10, .36), (1.44, .50, .03), m, d, .005); [caja((k*.72, .10, .47), (.03, .50, .24), m, d, .005) for k in (-1, 1)]; [bola((k*.30, -.205, .47), .034, metal('laton2', '#E08A3A', .3), d, n=18) for k in (-1, 1)]
            s.j = cosas(); r = np.random.default_rng(11); s.pj = [(-.60+.172*(i % 8)+r.uniform(-.02, .02), .30-.26*(i//8), .60+.09*(i % 2)+r.uniform(0, .05), r.uniform(-50, 50), r.uniform(-35, 35)) for i in range(16)]; [setattr(o, 'parent', d) for o in s.j]
    def cajon(s, t, a, v=0., e=1.):
        """a = cuanto sale hacia la camara; v = cuanto bailan las cosas"""
        s.c.location.y = -.52*a
        for i, (o, p) in enumerate(zip(s.j, s.pj)): o.matrix_parent_inverse = Matrix(); o.location = (p[0], p[1]-.02, p[2]+.05*v*abs(np.sin(7*t+i*1.7))); o.rotation_euler = np.radians((-18, p[3]+7*v*np.sin(9*t+i), p[4])); o.scale = (max(1e-3, 1.12*e),)*3
class Puesto:
    """puesto de chocolates en una plaza al anochecer: toldo a rayas, bombillas, mostrador y casas con ventanas"""
    def __init__(s, letrero_='CHOCOLATES'):
        no = madera('nogal2', '#6B3A2A', .5, 0); me = madera('mostr', '#A8522F', .36, 0); mv = madera('mostrv', '#8A3F2A', .45, 2); plano((0, 0, 0), 14, 14, mat_losas('supla', '#4A3560', '#54396A', '#1E1536', 2.2, .4), r=(0, 0, 0)); r = np.random.default_rng(12)
        plano((0, 6.0, 3), 16, 8, mat('cielop', '#4A2470', .9, emis=.55))
        for i in range(9):
            h = r.uniform(2.0, 3.6); x = -3.4+.85*i; c = ['#7A3560', '#4A3A86', '#8A4550'][i % 3]; caja((x, 3.6+.3*(i % 2), h/2), (.82, .4, h), mat('casp%d' % (i % 3), c, .9, emis=.08), None, .02); torno((x, 3.6+.3*(i % 2), h), [(.62, 0), (0, .45)], mat('tejp', '#B8405A', .8), None, 4, (0, 0, 45)); [caja((x+a, 3.38+.3*(i % 2), z), (.15, .03, .22), mat('venp', '#FFC46A', .5, emis=2.0), None, .01) for a in (-.2, .2) for z in np.arange(.9, h-.2, .5) if r.uniform() > .3]
        g = s.m = vacio((0, -.30, 0)); caja((0, 0, .76), (2.0, .66, .07), me, g, .025); [caja((-.9+.2*i, -.27, .37), (.185, .05, .72), mv if i % 2 else me, g, .012) for i in range(10)]; caja((0, -.31, .67), (1.9, .03, .05), mat('oroc', '#FFC23D', .3, metal=.7), g, .005)
        [cil((k*1.02, .35, 1.25), .035, 2.5, no, n=18) for k in (-1, 1)]; n = 12
        for i in range(n): x = -1.16+2.32*(i+.5)/n; m = mat('told%d' % (i % 2), ('#F0305A', '#FFF1DC')[i % 2], .85, ruido=.04, emis=.03); caja((x, -.02, 2.50), (2.32/n, .92, .035), m, None, .005, (17, 0, 0)); bola((x, -.465, 2.335), (1.16/n, .018, .085), m, n=16)
        s.b = [bola((-1.1+.2*i, -.50, 2.20-.05*np.sin(np.pi*((i % 4)/3.3))), .030, mat('bomq', '#FFD890', .4, emis=3.2), n=12) for i in range(12)]
        for k in (-1, 1): torno((k*1.45, .15, 0), [(.20, 0), (.25, .30), (.27, .32)], mat('macp', '#C9743F', .8), n=26); [bola((k*1.45+.13*np.cos(i*1.3), .15+.13*np.sin(i*1.3), .48+.10*(i % 3)), .15, mat('arbp', '#2F8A62', .7, ruido=.2), n=16) for i in range(6)]
        s.lp = luz((0, -.45, 2.25), (0, -.30, .8), 30, .5, '#FFC078', sombra=False)
def trufa(e=1.):
    """el bueno: trufa brillante con virutas de oro sobre peana dorada"""
    g = vacio(); g.scale = (e,)*3; oro = mat('oroc', '#FFC23D', .3, metal=.7); torno((0, 0, 0), [(.15, 0), (.15, .02), (.07, .04), (.05, .10), (.13, .13), (.17, .14), (.17, .155), (0, .155)], oro, g, 40); torno((0, 0, .155), [(.085, 0), (.135, .055), (.115, .058), (.075, .012), (0, .010)], mat('capt', '#F0305A', .6), g, 14); bola((0, 0, .245), (.105, .105, .098), mat('choco', '#5A2A18', .16, ruido=.08, escala=9), g, n=36); torno((0, 0, .325), [(.050, 0), (.066, .012), (.060, .026), (.042, .030), (.050, .040), (.044, .052), (.026, .056), (.030, .066), (.016, .080), (0, .092)], mat('nata', '#FFF1DC', .35), g, 28); r = np.random.default_rng(3); [bola((.10*np.cos(a)*np.cos(b), .10*np.sin(a)*np.cos(b), .245+.095*np.sin(b)), .008, mat('oroe', '#FFD84A', .25, emis=.8), g, n=6) for a, b in zip(r.uniform(0, 6.3, 22), r.uniform(-.1, .8, 22))]; return g
def bombon(e=1.):
    """el normalito: bomboncito envuelto en papel de plata sobre un plato soso"""
    g = vacio(); g.scale = (e,)*3; torno((0, 0, 0), [(.08, 0), (.14, .018), (.145, .025), (0, .014)], mat('platg', '#9AA8C8', .5), g, 34); torno((0, 0, .018), [(.066, 0), (.076, .022), (.062, .06), (.030, .095), (.010, .125), (0, .135)], metal('plata', '#C8D2E8', .28), g, 28); caja((.022, 0, .165), (.012, .004, .085), mat('blanco_e', '#FFFDF6', .6, emis=.1), g, .001, (0, 22, 0)); return g
class Super:
    """supermercado de noche: baldas llenas a los lados y al fondo, fluorescentes y suelo que refleja"""
    def __init__(s, cartel='OFERTAS'):
        plano((0, 0, 0), 12, 12, mat_losas('susup', '#2C4C6E', '#335880', '#16243F', 1.5, .16), r=(0, 0, 0)); plano((0, 3.4, 2.4), 12, 4.8, mat('parsu', '#1E3A66', .85, ruido=.04)); me = metal('balda', '#5A74A8', .42, 'x'); r = np.random.default_rng(21); P = ['#FF5F6E', '#FFC24B', '#46C5A5', '#7A6BF0', '#FF8A4A', '#F08AB0', '#5AB4F0']
        def lleno(g, w, n):
            for z in (.12, .62, 1.12, 1.62):
                caja((0, 0, z), (w, .36, .04), me, g, .006); caja((0, -.185, z-.005), (w, .012, .06), mat('tirap', '#FFD84A', .5, emis=.15), g, .002); x = -w/2+.06
                while x < w/2-.10:
                    c = P[r.integers(7)]; h = r.uniform(.20, .38); d = r.uniform(.10, .17); m = mat('prod'+c, c, .5)
                    if r.uniform() < .5: caja((x+d/2, -.03, z+.02+h/2), (d-.012, .20, h), m, g, .012); caja((x+d/2, -.132, z+.02+h*.55), (d*.62, .006, h*.30), mat('blanco_e', '#FFFDF6', .6, emis=.1), g, .004)
                    else: torno((x+d/2, -.05, z+.02), [(d*.46, 0), (d*.46, h*.62), (d*.20, h*.82), (d*.20, h)], m, g, 18)
                    x += d+.012
            caja((0, .19, .95), (w, .03, 1.9), mat('fonba', '#24406E', .8), g, 0); [caja((k*w/2, 0, .97), (.05, .40, 1.94), me, g, .01) for k in (-1, 1)]
        for k in (-1, 1): g = vacio((k*1.75, 1.2, 0)); g.rotation_euler[2] = -k*np.radians(62); lleno(g, 2.6, 0)
        g = vacio((0, 2.9, 0)); lleno(g, 2.5, 0); [caja((k*.95, .9, 3.05), (.10, 2.8, .05), mat('fluo', '#DDEBFF', .5, emis=3.), None, .02) for k in (-1, 1)]
        if cartel: g = vacio((0, 2.55, 2.38)); caja((0, 0, 0), (1.7, .06, .42), mat('cars', '#F0305A', .5, emis=.25), g, .06); texto(cartel, (0, -.04, 0), .24, mat('cart', '#FFF7E8', .5, emis=.6), g, .004, 0); [cil((k*.6, 0, .55), .008, .7, me, g, n=8) for k in (-1, 1)]
        s.l = luz((0, 1.8, 2.9), (0, 2.6, 1.0), 40, 1.4, '#BFD8FF', sombra=False)
class Gratis:
    """la palabra GRATIS hecha personaje: letras gordas con ojos y cejas de vendedor"""
    def __init__(s, tam=.50, c='#FFD21E'):
        s.g = vacio(); s.t = titulo('GRATIS', (0, 0, 0), tam, c, s.g, .10, .35); k = tam/.5; s.o = [bola((q*.17*k, -.10, .30*k), (.10*k, .05*k, .115*k), mat('ojm', '#FFFFFF', .3, emis=.5), s.g, n=24) for q in (-1, 1)]; s.p = [bola((q*.17*k, -.145, .29*k), (.045*k, .020*k, .060*k), mat('pupm', '#1B1734', .3), s.g, n=18) for q in (-1, 1)]; s.ce = [caja((q*.17*k, -.12, .46*k), (.17*k, .035, .035*k), mat('pupm', '#1B1734', .3), s.g, .012, (0, 0, 0)) for q in (-1, 1)]; s.k = k
    def act(s, t, p, e=1., r=0, gx=0., gz=0., ceja=0.):
        suelta(s.g, p, (0, r, 0), max(1e-3, e)); k = s.k; pa = 1-parp(t, 5); [setattr(o, 'scale', (.10*k, .05*k, .115*k*max(.08, pa))) for o in s.o]
        for q, o, c in zip((-1, 1), s.p, s.ce): o.location = (q*.17*k+.035*k*gx, -.145, .29*k+.035*k*gz); o.scale = (.045*k, .020*k, .060*k*max(.05, pa)); c.location.z = .46*k+.05*k*ceja*(q > 0); c.rotation_euler = (0, np.radians(q*10*(1-2*ceja*(q > 0))), 0)
