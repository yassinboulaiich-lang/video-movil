"""Planos de "¿A qué venía yo?" (voz6)."""
from planos_punto import *
from planos_punto import _sof, _salon, _mesa, W, AS
# ---------- decorado ----------
def _coc():
    """cocina de frente: puerta en el centro, nevera a la izquierda y cajones a la derecha. Devuelve la bisagra"""
    mundo('#FFE6B0', .50); plano((0, -1, 0), 9, 10, mat_losas('suk', '#F6E3BE', '#E9CFA0', '#CDAE7E', 1.6, .6), r=(0, 0, 0)); pa = mat('pared_c', '#FFC85A', .95, ruido=.03, escala=2); bl = mat('blanco_e', '#FFF6E6', .75); mu = mat('mueble_c', '#4FB5A2', .6)
    for x, w, z, h in ((-1.55, 1.98, 1.7, 3.4), (1.55, 1.98, 1.7, 3.4), (0, 1.14, 2.78, 1.26)): caja((x, 1.6, z), (w, .12, h), pa, None, 0)
    [caja((x, -1, 1.7), (.1, 5.4, 3.4), pa, None, 0) for x in (-2.5, 2.5)]; caja((0, 3.0, 1.7), (3, .1, 3.4), mat('pas', '#8B7BD8', .9, emis=.25), None, 0); caja((0, 2.3, .0), (1.2, 1.4, .01), mat('pas2', '#C98F5A', .9), None, 0)
    [caja((x, 1.53, 1.05), (.10, .16, 2.12), bl, None, .02) for x in (-.54, .54)]; caja((0, 1.53, 2.12), (1.18, .16, .12), bl, None, .02); H = vacio((-.48, 1.50, 0)); caja((.48, 0, 1.03), (.95, .05, 2.02), mat('hojak', '#FF7F5A', .55), H, .02); [caja((.48, -.03, z), (.64, .02, .68), mat('hojak2', '#FF9A78', .6), H, .02) for z in (.56, 1.46)]; bola((.84, -.06, 1.0), .042, mat('laton', '#E2B04A', .3, metal=.7), H, n=16)
    nv = mat('nevf', '#E8F6F4', .35); caja((-1.22, 1.18, .98), (.84, .66, 1.96), nv, None, .06); caja((-1.22, .84, 1.36), (.80, .03, 1.12), nv, None, .03); caja((-1.22, .84, .42), (.80, .03, .66), nv, None, .03); [caja((-.90, .80, z), (.03, .04, .34), mat('cromo', '#DDE6EE', .15, metal=.9), None, .012) for z in (1.15, .56)]; [caja((x, .82, z), (.10, .01, .12), mat('imn'+c, c, .7), None, .004, (0, r, 0)) for x, z, c, r in ((-1.42, 1.62, '#FFC94D', -8), (-1.24, 1.50, '#FF7F66', 6), (-1.36, 1.38, '#8FD3F0', 3))]
    caja((1.52, 1.24, .43), (1.72, .60, .86), mu, None, .02); caja((1.52, 1.22, .89), (1.80, .68, .06), bl, None, .02)
    for i in range(3):
        for j, (z, h) in enumerate(((.70, .22), (.32, .46))): caja((.95+.57*i, .925, z), (.52, .03, h), mat('mueble_c2', '#68C7B5', .6), None, .02); bola((.95+.57*i, .90, z+.05*j*2), .022, mat('laton', '#E2B04A', .3, metal=.7), n=12)
    caja((1.55, 1.42, 1.92), (1.5, .30, .62), mu, None, .03); [caja((1.18+.74*i, 1.26, 1.92), (.68, .03, .54), mat('mueble_c2', '#68C7B5', .6), None, .03) for i in (0, 1)]; torno((1.05, 1.2, .92), [(.12, 0), (.15, .16)], mat('olla', '#FF6F59', .4)); torno((1.75, 1.25, .92), [(.05, 0), (.07, .2), (.03, .26)], mat('jarr', '#8B7BD8', .5))
    luz((-1.8, -3.6, 3.2), (0, .5, 1), 120, 1.2, '#FFF0D0'); luz((2., -3.4, 1.8), (0, .5, 1), 46, 1.8, '#D6F0FF', sombra=False); luz((0, 2.6, 2.4), (0, 0, 1.2), 60, .8, '#E8DCFF', sombra=False); luz((.4, .9, 2.9), (0, -.3, 1.2), 34, .8, '#FFE0A0', sombra=False); return H
def abre(H, k): H.rotation_euler[2] = np.radians(-104*k)
class Capa:
    def __init__(s, c='#F0383A'): s.o = rejilla(14, 14, mat('capa'+c, c, .85)); m = s.o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .012; caja_ = None
    def pon(s, n, t=0, vuelo=.25):
        u, v = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(0, 1, 14), indexing='ij'); sube(s.o, np.stack([u*(.17+.20*v), .10+.05*(1-u*u)+vuelo*v+.05*v*np.sin(9*t+4*v+2*u), .82-.56*v*(1-.35*vuelo)], -1)); s.o.matrix_world = n.M['pec']
def ojitos(g, p=(0, 0, 0), r=.03, sep=.035):
    L = []
    for q in (-1, 1): bola((p[0]+q*sep, p[1], p[2]), (r, r*.6, r*1.2), mat('ojo_blanco', '#FBF6EC', .25), g, n=18); L.append(bola((p[0]+q*sep, p[1]-r*.55, p[2]), (r*.45, r*.25, r*.6), mat('pupp', '#1A1420', .2), g, n=12))
    return L
def mira(L, p, r, sep, gx, gz): [setattr(o, 'location', (p[0]+q*sep+gx*r*.42, p[1]-r*.52, p[2]+gz*r*.5)) for q, o in zip((-1, 1), L)]
def tijeras(e=1.):
    g = vacio(); g.h = None if False else None; return g
def tijeras():
    """abiertas en X, centradas en el eje; grupo con dos hojas que giran"""
    g = vacio(); L = []
    for s in (-1, 1):
        h = vacio((0, s*.006, 0), g); me = bpy.data.meshes.new('hoja'); v = [(-.028, -.008, -.05), (.028, -.008, -.05), (.026, -.008, .22), (-.004, -.008, .36), (-.028, .008, -.05), (.028, .008, -.05), (.026, .008, .22), (-.004, .008, .36)]; me.from_pydata([(x*s, y, z) for x, y, z in v], [], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); o = enl(bpy.data.objects.new('hoja', me)); o.parent = h; me.materials.append(mat('acero', '#6F8BB0', .35)); cil((s*.035, 0, -.10), .022, .16, mat('mango', '#F0383A', .45), h, rot=(0, s*-24, 0), n=14); bpy.ops.mesh.primitive_torus_add(major_radius=.075, minor_radius=.024, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.location = (s*.085, 0, -.24); o.parent = h; o.data.materials.append(mat('mango', '#F0383A', .45)); L.append((h, s))
    bola((0, -.02, 0), .018, mat('laton', '#E2B04A', .3, metal=.7), g, n=12); return g, L
def corta(L, a): [setattr(h, 'rotation_euler', (0, np.radians(s*a), 0)) for h, s in L]
def nube_idea(c='#FFFFFF'):
    g = vacio(); m = mat('nid'+c, c, .9, emis=.30); [bola(p, (r, r*.45, r), m, g, n=24) for p, r in (((0, .03, 0), .27), ((.25, .03, .02), .20), ((-.25, .03, .02), .20), ((.12, .03, .16), .20), ((-.13, .03, .15), .20), ((.13, .03, -.13), .19), ((-.13, .03, -.13), .19))]; return g
def carta(txt, c='#FFC24B', ct='#2B2340', w=.62, h=.36, tam=.12): return tarjeta(txt, c, ct, w, h, tam)
KB0 = ((0, -3.6, 1.42), (0, .4, 1.28)); KB1 = ((0, -2.55, 1.46), (0, .2, 1.34))
DECI = dict(open=0, w=.10, smile=.7, brol=-18, bz=.05, low=.12)
def marcha(n, t, y, k=1., v=11., **o): q = CORRE(t, v); return n.posa(**{**dict(pos=(0, y, 0), pecho=(6*k, 0, 6*np.sin(v*t)*k), cab=(-4*k, 0, 0), cara=c_(DECI, 0, 0), manoI=(.32, -.10-.26*np.sin(v*t)*k, .66), manoD=(-.32, -.10+.26*np.sin(v*t)*k, .66)), **q, **o})
# ---------- 1 ----------
def pa1(D, w):
    global C; C = Cam(36, 5.6); H = _coc(); n = nico(); ca = Capa(); O = Onom(C, '¿A QUÉ\nVENÍA YO?', 540, 375, 122, .05, D-.12, '#FFF7E8', '#6C5BB0', -4, d=.64); fl = luz((0, -2.2, 2.1), (0, .4, 1.3), 0, 1.6, '#FFFFFF', sombra=False); po = [bola((0, 0, 0), 1, mat('vap#FFFFFF', '#FFFFFF', 1, alfa=.62, emis=.12), n=14) for _ in range(8)]; tv = w('venía', .5)
    def f(t):
        k = E(t, .02, .14); y = .85-.75*k; m = 1-k; q = CORRE(0, 11); hip = AS(q['hip'])*m+AS((0, 0, 0))*k; j = .06*pulso(t, .10, .2)
        n.posa(pos=(0, y, j), pecho=(6*m-5*k*np.exp(-6*max(0, t-.12)), 0, 0), cab=(-4*m, 6*E(t, tv, tv+.25), 0), hip=tuple(hip), pieI=tuple(AS(q['pieI'])*m+AS((.11, 0, 0))*k), pieD=tuple(AS(q['pieD'])*m+AS((-.11, 0, 0))*k), cara=c_(dic(DECI, dict(open=.045, w=.05, smile=-.1, bz=.9, brol=10, pup=.72), k), 0, 0, lid=pulso(t, .75, .12)+pulso(t, 1.0, .12), gx=.55*np.sin(6*max(0, t-.35))), manoI=tuple(AS((.32, -.10, .66))*m+AS((.36, -.22, .84))*k), manoD=tuple(AS((-.32, -.10, .66))*m+AS((-.36, -.22, .84))*k)); ca.pon(n, t, .38*m+.10*k+.25*pulso(t, .05, .35))
        abre(H, 1-E(t, .03, .16)); fl.data.energy = 210*np.exp(-max(0, t-.10)*13)*(t > .09); [suelta(o, ((-1 if i % 2 else 1)*(.16+.11*(i//2))*(.6+u), y-.05+.10*(i % 3)-.2*u, .05+(.05+.05*(i % 3))*u), (0, 0, 0), max(1e-3, (.10-.018*(i//2))*np.sin(np.pi*u))) for i, o in enumerate(po) for u in (lin(t, .08, .55),)]
        z = E(t, .02, .16); C.pon(tuple(AS(KB0[0])*(1-z)+AS(KB1[0])*z+(0, .15*E(t, .3, D), 0)), tuple(AS(KB0[1])*(1-z)+AS(KB1[1])*z), t, golpe(t, .10, .05, 7), foco=4.4-1.75*z)
    return f
def pa2(D, w):
    global C; C = Cam(35, 6.3); H = _coc(); abre(H, 0); n = nico(); ca = Capa(); tp = w('pie', .7); O = [Onom(C, '¿?', x, y, h, q, D, c, c2, r) for x, y, h, q, c, c2, r in ((250, 420, 100, .15, '#FFF7E8', '#F0383A', -9), (820, 380, 110, .50, '#2B2340', '#FFD84A', 8), (300, 760, 80, tp, '#FFF7E8', '#2F8C8A', 6))]
    def f(t): s = P(t, (.05, 0), (.3, -.9), (.55, -.9), (.8, .9), (1.1, .9), (1.3, 0)); n.posa(pos=(0, -.1, 0), cab=(0, 5*s, 34*s), pecho=(0, 0, 10*s), cara=c_(dict(CORTE, brol=8), t, 1, gx=.9*s), **mez(HOM(0), HOM(.5), E(t, tp-.1, tp+.15)), **PIE); ca.pon(n, t, .08); C.pon((.05, -3.9-.5*E(t, 0, D), 1.45), (0, 0, 1.16), t)
    return f
def _limon_cara(): li = limon(); return li, ojitos(li, (0, -.050, .062), .017, .022), bola((0, -.052, .032), (.013, .006, .006), mat('boca_dentro', '#5A1A22', .6), li, n=12)
def pa3(D, w):
    global C; C = Cam(30, 5.6); g, P_, l, n, li0 = P5._nevera(); li0.location = (0, 0, -5); li, oj, bo = _limon_cara(); caja((.20, .04, .85), (.30, .20, .07), mat('yog', '#FF9FD0', .6), None, .02); tc = w('contestar', .75); b = bocadillo('. . .', .075, cola=1); O = Onom(C, 'CRI, CRI...', 760, 1090, 64, tc-.1, .9, '#FFF7E8', '#2F8C8A', 5)
    def f(t):
        P_.rotation_euler[2] = np.radians(118); l[0].data.energy = 26; k = E(t, .55, .9)*(1-E(t, tc-.3, tc)); q = E(t, tc, tc+.2); n.posa(pos=(0, -.84+.08*k, 0), giro=180, pecho=(8+6*k, 0, 0), cab=(4, 16*k, 8*k), cara=c_(dic(dict(CORTE, bz=.6), dict(PENA, w=.05), q), t, 3, gx=-.25+.1*k, gz=-.6, bzm=.5*k), manoI=(.32, -.14, .72), manoD=(-.52, -.20, 1.0)); s = 1+.10*pulso(t, tc-.4, .3); suelta(li, (.20, .04, .885), (0, 7*np.sin(5*t)*q, 180-20), 1.55*s); mira(oj, (0, -.050, .062), .017, .022, .5*np.sin(3*t)*(1-q), .6*(1-q)-.5*q); esc_ = max(R(t, tc-.35, .2, 1.8)*(1-E(t, D-.12, D)), 1e-3); suelta(b, (.40, -.02, 1.12), (0, 0, 180), esc_); P5._cam_nev(t, E(t, 0, D))
    P5.C = C; return f
# ---------- hace diez segundos ----------
def pv1(D, w):
    global C; C = Cam(40, 5.6); _sof(); n = nico(); O = Onom(C, 'NICO', 540, 350, 165, .08, D, '#FFC24B', '#2B3A5E', -3)
    def f(t): n.posa(pos=(0, .55, .04*abs(np.sin(11*t))), **SOFA, cab=(-3, 5*np.sin(9*t), 0), cara=c_(FELIZ, 0, 0), **ARR(t, .05*np.sin(11*t))); C.pon((.05, -3.3+.3*E(t, 0, D), 1.45), (0, .5, 1.30), t, golpe(t, .1, .012))
    return f
def pv2(D, w):
    global C; C = Cam(36, 6.3); _sof(); n = nico(); c = Cerebrito(1.1); tm = w('misión', .75); ts = w('segundos', .3); b, bb, ra = bombilla(); L = luz((-.1, -.4, 2.1), (-.1, .4, 1.4), 0, .3, '#FFE27A', sombra=False); r = vacio((0, 1.2, 2.02)); cil((0, 0, 0), .30, .06, mat('laton', '#E2B04A', .3, metal=.7), r, rot=(90, 0, 0)); cil((0, -.02, 0), .265, .05, mat('esf', '#FFF4E0', .6), r, rot=(90, 0, 0)); a = vacio((0, -.06, 0), r); caja((0, 0, .10), (.03, .01, .20), mat('neg', '#2B2340', .6), a, .004); O = Onom(C, '-10 SEGUNDOS', 540, 1090, 78, .06, ts+.35, '#FFF7E8', '#2B3A5E', -3); O2 = Onom(C, '¡MISIÓN!', 540, 345, 104, tm, D, '#2B2340', '#FFD84A', 3)
    def f(t):
        k = R(t, tm-.05, .24, 1.8); K = min(max(k, 0), 1); a.rotation_euler = (0, -13*min(t, ts+.3), 0); n.posa(pos=(-.12, .55, .05*pulso(t, tm-.05, .3)), **SOFA, cab=(8-10*K, 0, 6*(1-K)), cara=c_(dic(dict(smile=.2, w=.05, lid=.35, low=.1), dict(FELIZ, bz=.9), K), t, 1, gz=.5*K-.2, gx=.2*(1-K)), manoI=tuple(AS((.24, -.30, .62))*(1-K)+AS((.38, -.22, 1.36))*K), dedI=(.05, -.1, 1), palI=(0, -1, 0), manoD=(-.24, -.32, .62)); suelta(b, (-.12, .35, 1.86), (0, 6*np.sin(6*t), 0), max(k, 1e-3)*.95); bb.inputs['Emission Strength'].default_value = 1.7*K; L.data.energy = 24*K; [setattr(o, 'scale', (max(1e-3, R(t, tm+.05+.02*i, .2, 2)),)*3) for i, o in enumerate(ra)]
        c.posa(pos=(.58, .46, .43+.05*abs(np.sin(9*t))*K), giro=-14, manoI=(.36, -.06, .22+.24*K), manoD=(-.36, -.06, .22+.24*K), cara=c_(dic(dict(DUERME), FELIZ, K), t if t > tm else 0, 3)); r.location.z = 2.02+2.0*E(t, ts+.35, ts+.6); C.pon((.04, -3.95+.3*E(t, 0, D), 1.52), (0, .4, 1.42), t, golpe(t, tm, .012))
    return f
def _salta(D, w, vuelta=False):
    global C; C = Cam(36, 6.3); _sof(); n = nico(); ca = Capa(); g = nube_idea(); T_, L = tijeras(); T_.parent = g; T_.location = (0, -.16, .04); T_.scale = (.62,)*3; corta(L, 24); td = w('decisión', .6); O = Onom(C, '¡TACHÁN!', 540, 1085, 80, td-.05, D, '#FFF7E8', '#F0383A', -4)
    def f(t):
        u = E(t, .05, .32); y = .55-1.35*u; j = .30*np.sin(np.pi*lin(t, .05, .34)); k = R(t, td-.12, .22, 1.6); K = min(max(k, 0), 1); s = SOFA if u < .35 else dict(hip=(0, 0, 0), **PIE); n.posa(pos=(0, y, j), **s, pecho=(-5*K, 0, 0), cab=(-4*K, 0, 0), cara=c_(DECI, 0, 0, open=.03*K, smile=1.), manoI=tuple(AS((.32, -.10, .60))*(1-K)+AS((.27, .02, .60))*K), codoI=(1, .1, .2), dedI=(-.8, -.2, -.3), palI=(-.5, 0, -1), manoD=tuple(AS((-.32, -.10, .60))*(1-K)+AS((-.44, -.18, 1.40))*K), dedD=(-.1, -.2, 1), palD=(0, -1, 0)); ca.pon(n, t, .45-.15*u+.10*np.sin(5*t)); corta(L, 14+12*abs(np.sin(8*t))); suelta(g, (.46, y+.15, 1.74+j*.6+.02*np.sin(6*t)), (0, 5, 0), .80); C.pon((0, -4.55+.35*E(t, 0, D), 1.20), (.04, -.4, 1.18), t, golpe(t, .34, .022)+golpe(t, td, .012), foco=3.6)
    return f
def pv3(D, w): return _salta(D, w)
def pv4(D, w):
    global C; C = Cam(36, 6.3); H = _coc(); n = nico(); ca = Capa(); g = nube_idea(); T_, L = tijeras(); T_.parent = g; T_.location = (0, -.16, .04); T_.scale = (.62,)*3; corta(L, 22); tp = w('puerta', .3); ta = w('acabó', .85); tx = tp+.12; O = Onom(C, '¡CLONC!', 760, 500, 100, tx, .6, '#2B2340', '#FFD84A', 8); O2 = Onom(C, '¿EH?', 300, 420, 100, ta, D, '#FFF7E8', '#6C5BB0', -7)
    def f(t):
        y = 2.5-2.1*lin(t, 0, tx); yy = y-1.0*E(t, tx, tx+.45); an = 1-E(t, tx+.30, tx+.5); k = E(t, tx+.45, tx+.65); q = {x: tuple(AS(v)*an+AS(PIE.get(x, (0, 0, 0)))*(1-an)) for x, v in CORRE(t, 12).items()}; n.posa(pos=(0, yy, 0), pecho=(6*an, 0, 5*np.sin(12*t)*an), cab=(-3*an, 6*k, 0), cara=c_(dic(DECI, dict(open=.035, w=.05, smile=-.1, bz=.9, brol=10, pup=.75), k), 0, 0, gx=.5*np.sin(7*t)*k, lid=pulso(t, ta+.2, .12)), manoI=(.32, -.10-.24*np.sin(12*t)*an, .66), manoD=(-.32, -.10+.24*np.sin(12*t)*an, .66), **q); ca.pon(n, t, .10+.30*an); abre(H, E(t, 0, .1)); u = max(0, t-tx)
        if u == 0: p, r = (.0, y+.05, 1.98+.02*np.sin(12*t)), 0
        else: p, r = (.05+.5*min(u, .8), 1.95+.3*min(u, .6), max(.30, 1.98+.7*u-4.2*u*u)), 200*min(u, .6)
        suelta(g, p, (0, r, 0), .85*(1-.25*pulso(t, tx, .15))); C.pon((.06, -3.6-.25*E(t, tx, D), 1.42), (.02, .4, 1.30), t, golpe(t, tx, .03), foco=3.6+.0*t)
    return f
def pv5(D, w):
    global C; C = Cam(36, 6.3); limbo('#F4F0EA'); n = nico(); r = np.random.default_rng(5); g = vacio(); m = mat('ramas', '#B98A55', .9)
    for i in range(16): bpy.ops.mesh.primitive_torus_add(major_radius=.20+.03*r.uniform(), minor_radius=.010, rotation=tuple(r.uniform(0, 3.1, 3))); o = bpy.context.object; o.parent = g; o.data.materials.append(m)
    def f(t): n.posa(pos=(0, .3, 0), cara=c_(dict(CORTE, open=0, w=.04, smile=0, brol=6), 0, 0, lid=pulso(t, .45, .14)), **PIE); x = -1.25+2.6*t; suelta(g, (x, -.9, .24+.10*abs(np.sin(7*t))), (0, 420*t, 0), 1.); C.pon((0, -5.2-.7*E(t, 0, D), 1.5), (0, 0, 1.05), t)
    return f
# ---------- cajones ----------
class Isla:
    """mostrador con dos cajones que se abren hacia la camara"""
    def __init__(s, y=-.7):
        mu = mat('mueble_c', '#4FB5A2', .6); bl = mat('blanco_e', '#FFF6E6', .75); caja((0, y, .74), (1.86, .70, .06), bl, None, .02); caja((0, y+.04, .36), (1.74, .56, .72), mu, None, .02); s.c = []
        for x in (-.44, .44):
            g = vacio((x, y-.26, .50)); caja((0, 0, 0), (.80, .04, .34), mat('mueble_c2', '#68C7B5', .6), g, .03); caja((0, -.04, .02), (.26, .04, .035), mat('laton', '#E2B04A', .3, metal=.7), g, .012); caja((0, .24, -.13), (.72, .46, .03), mat('madera_e', '#C98F5A', .65, ruido=.12), g, .005); [caja((q*.36, .24, -.02), (.02, .46, .22), mat('madera_e', '#C98F5A', .65, ruido=.12), g, .005) for q in (-1, 1)]; s.c.append(g)
        s.y = y-.26
    def abre(s, i, k): s.c[i].location.y = s.y-.44*k
def _caj(D, w, i, tn, cosa, txt, c2, on):
    global C; C = Cam(36, 6.3); H = _coc(); abre(H, 0); n = nico(); I = Isla(); g, act = cosa(); sx = (-1, 1)[i]; O = Onom(C, '¡RAAS!', 540-sx*230, 420, 80, .10, .5, '#2B2340', '#FFD84A', sx*7); O2 = Onom(C, txt, 540, 345, 100, tn, D, '#FFF7E8', c2, -3)
    def f(t):
        a = R(t, .06, .22, 1.3); k = E(t, tn-.05, tn+.12); I.abre(i, a); p = I.c[i].location; z = R(t, .22, .25, 2.); act(t, k); suelta(g, (p[0], p[1]+.22, p[2]-.08+.24*max(z, 0)), (0, 0, 0), max(z, 1e-3)); M = dict(manoI=(.36 if sx > 0 else .30, -.55, .80), dedI=(.1, -1, -.2), palI=(0, 0, -1), manoD=(-.36 if sx < 0 else -.30, -.55, .80), dedD=(-.1, -1, -.2), palD=(0, 0, -1)); n.posa(pos=(sx*.12, -.12, .10), cab=(16-12*k, 0, sx*14), pecho=(12-6*k, 0, sx*5), cara=c_(dic(dict(SONRIE, bz=.8), dict(PENA, w=.06, brol=10), k), t, 1+i, gx=sx*.4, gz=-.8*(1-k)-.3), **M, **PIE); C.pon((sx*.12, -4.1+.3*E(t, 0, D), 1.72), (sx*.06, -.5, 1.02), t, golpe(t, .20, .014)+golpe(t, tn, .01))
    return f
def _pato():
    g = vacio(); p = pato(); p.parent = g; p.scale = (1.35,)*3; b = [cil((q*.036, -.125, .262), .030, .012, mat('gafl', '#2B2340', .3), g, rot=(90, 0, 0)) for q in (-1, 1)]; caja((0, -.128, .268), (.08, .008, .010), mat('gafl', '#2B2340', .3), g, .002); return g, lambda t, k: setattr(p, 'rotation_euler', (0, np.radians(8*np.sin(8*t)), 0))
def _durm():
    g = vacio(); c = Cerebrito(.62); h = vacio(padre=g)
    def act(t, k): c.posa(pos=tuple(g.matrix_world.translation+Vector((0, .02, .03))), giro=0, cuerpo=(0, 6*np.sin(4*t)*(1-k), 0), manoI=(.34, -.08, .22+.26*k), manoD=(-.33, -.08, .18), cara=c_(dic(DUERME, dict(SONRIE, open=.04), k), 0, 0))
    return g, act
def pb1(D, w): return _caj(D, w, 0, W('b1', 'no', 0, .5), _pato, 'NO ES AQUÍ', '#F0383A', 0)
def pb2(D, w): return _caj(D, w, 1, W('b2', 'tampoco', 0, .6), _durm, 'TAMPOCO', '#6C5BB0', 1)
def tarro():
    g = vacio(); torno((0, 0, 0), [(.12, 0), (.13, .02), (.13, .24), (.10, .28), (.10, .32)], mat('cris2', '#E4F7EC', .05, alfa=.28, emis=.05), g, 32); r = np.random.default_rng(2); [bola((.075*np.cos(i*2.4)*r.uniform(.5, 1), .075*np.sin(i*2.4)*r.uniform(.5, 1), .04+.03*(i//4)*1.6), .030, mat('aceit', '#7FA33A', .35), g, n=14) for i in range(16)]; caja((0, -.128, .13), (.16, .01, .10), mat('etiq', '#FFF7E8', .7), g, .003); return g
def pb3(D, w):
    global C; C = Cam(40, 5.6); H = _coc(); abre(H, 0); n = nico(); I = Isla(); ta = tarro(); ta.location = (.42, -.72, .77); ac = vacio(); bola((0, 0, 0), .042, mat('aceit', '#7FA33A', .35), ac, n=20); bola((0, -.036, .012), .014, mat('ptx2', '#F0383A', .8), ac, n=12); tl = w('aceituna', .45); tc = tl+.48; O = Onom(C, '¡ÑAM!', 760, 520, 96, tc, .26, '#FFF7E8', '#7FA33A', 8); td = w('disimular', .75); O2 = Onom(C, 'FIU, FIU...', 290, 400, 80, td-.05, D, '#2B2340', '#FFD84A', -6)
    def f(t):
        u = t-tl; k = E(t, tl-.05, tl+.1)*(1-E(t, tc+.05, tc+.2)); s = E(t, td-.12, td+.05); boc = P(t, (tl+.1, 0), (tc-.08, 1), (tc, 1), (tc+.06, 0)); mas = np.sin(16*t)*(tc+.08 < t < td-.1); n.posa(pos=(-.12, -.12, .10), pecho=(4-8*k+0*s, 0, -6*s), cab=(4-26*k-4*s, 0, -26*s), cara=c_(dic(dic(dict(SONRIE), dict(open=.11, w=.07, smile=0, teeth=0), boc), SILBA, s), t, 1, gz=.9*k+.7*s, gx=-.9*s, open=.11*boc+.022*s+.012*max(0, mas)), manoD=tuple(AS((-.30, -.50, .84))+AS((0, .05, .30))*pulso(t, tl-.25, .3)), dedD=(.1, -.6, .6), palD=(0, .2, 1), manoI=(.32, -.52, .80), dedI=(.2, -1, -.1), palI=(0, 0, -1), **PIE); M = n.M['cab']
        if u < 0: p = AS(n.mano('D', .09, .07))
        else: b = AS(M@Vector((0, -.30, 1.03))); q = min(u/(tc-tl), 1); a = AS((-.42, -.60, 1.10)); p = a*(1-q)+b*q+(0, -.02, .95*4*q*(1-q)*.62)
        suelta(ac, tuple(p) if t < tc else (0, 0, -5), (0, 0, 500*max(u, 0)), 1.); C.pon((-.02, -3.75+.25*E(t, 0, D), 1.52), (-.02, -.2, 1.34), t, golpe(t, tc, .01))
    return f
def pb4(D, w):
    global C; C = Cam(36, 6.3); H = _coc(); abre(H, 0); n = nico(); I = Isla(); q0 = []; li, ol, _ = _limon_cara(); q0.append((li, -.62, 1.7)); pa = pato(); q0.append((pa, -.28, 1.05)); ta = tarro(); ot = ojitos(ta, (0, -.135, .19), .030, .040); q0.append((ta, .30, .95)); tz = vacio(); torno((0, 0, 0), [(.07, 0), (.09, .16)], mat('taza', '#FF7F66', .5), tz); oz = ojitos(tz, (0, -.088, .10), .026, .034); q0.append((tz, .64, 1.25)); tv = w('vive', .6); td = w('quién', .4); O = Onom(C, '¿¿QUIÉN??', 540, 345, 100, td-.05, tv-td-.02, '#FFF7E8', '#F0383A', -3); O2 = Onom(C, 'CRI, CRI...', 540, 345, 84, tv+.25, D, '#FFF7E8', '#2F8C8A', 4)
    def f(t):
        k = E(t, td-.12, td+.1); s = np.sin(5.5*(t-td))*k*(t < tv); q = E(t, tv, tv+.3)
        for i, (g, x, e) in enumerate(q0): suelta(g, (x, -.80, .77+.05*abs(np.sin(9*t+i))*(1-k)), (0, 0, 180*(1-E(t, .1+.05*i, .3+.05*i)) if False else -18*np.sign(x)*(1-q)), e)
        for o, p, r, sp in ((ol, (0, -.050, .062), .017, .022), (ot, (0, -.135, .19), .030, .040), (oz, (0, -.088, .10), .026, .034)): mira(o, p, r, sp, .9*s, .6*(1-q))
        n.posa(pos=(0, -.12, .10), cab=(4, 0, 26*s), cara=c_(dic(SILBA, dic(dict(CORTE, brol=0), dict(PENA, w=.05), q), k), t, 1, gx=.9*s, gz=.6*(1-k)-.6*q), manoI=(.32, -.40, .80), manoD=(-.32, -.40, .80), **PIE); C.pon((0, -3.7-.75*E(t, tv-.1, tv+.35), 1.62), (0, -.4, 1.20), t)
    return f
# ---------- la oficina de Cerebrito ----------
def _ofi():
    limbo('#5B4FA0'); caja((0, -.95, .56), (1.70, .60, .06), mat('madera_e', '#C98F5A', .65, ruido=.12), None, .02); caja((0, -.90, .27), (1.55, .46, .54), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .02)
    for x, z in ((-1.02, 0), (1.02, 0)):
        caja((x, .55, .85), (.62, .50, 1.70), mat('arch', '#7FA8C9', .5), None, .03); [(caja((x, .285, .30+.40*i), (.54, .03, .34), mat('arch2', '#9CC0DB', .5), None, .02), caja((x, .26, .30+.40*i), (.18, .03, .04), mat('laton', '#E2B04A', .3, metal=.7), None, .01)) for i in range(4)]
    for x, n in ((-.62, 9), (.64, 13)): [caja((x+.012*((i*7) % 3-1), -.95, .60+.022*i), (.34, .26, .018), mat('papelb', '#FFFDF6', .85, emis=.12), None, .003, (0, 0, (i*37 % 13)-6)) for i in range(n)]
def _lente2(ga, c): ga.matrix_world = c.M['cab']@Matrix.Translation((0, -.262, .372))@Matrix.Scale(2.0, 4)
def pc1(D, w):
    global C; C = Cam(38, 6.3); _ofi(); c = Cerebrito(1.45); ga = gafas_lectura(); tp = w('aquí', .6); g = carta('COCINA', '#FFFDF6', '#2B2340', .84, .52, .185); ho = [caja((0, 0, 0), (.30, .008, .22), mat('papelb', '#FFFDF6', .85, emis=.12), None, .003) for _ in range(9)]; O = Onom(C, 'FRAS, FRAS', 300, 400, 80, .10, tp-.2, '#2B2340', '#FFD84A', -6, tiem=1.); caja((0, -.50, .30), (.6, .3, .6), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .03)
    def f(t):
        k = R(t, tp-.15, .25, 1.5); K = min(max(k, 0), 1); s = np.sin(18*t)*(1-K); c.posa(pos=(0, -.50, .60), cuerpo=(8*(1-K), 5*s, 0), manoI=(.30, -.20, .24+.10*s+.02*K), manoD=(-.30, -.20, .24-.10*s+.02*K), cara=c_(dic(dict(MOSCA, open=.02, lid=.1), dict(FELIZ, open=.05*abs(np.sin(11*t))+.02), K), t, 2, gx=.7*np.sin(9*t)*(1-K), gz=-.6*(1-K)-.3*K)); _lente2(ga, c); suelta(g, (0, -1.10, .60+.19*K if K > 0 else -3), (-8, 3*np.sin(5*t), 0), max(k, 1e-3)*.84)
        for i, o in enumerate(ho): u = t*1.35-.17*i; x = 1 if i % 2 else -1; suelta(o, (x*(.35+.5*u), -.8-.4*u, .9+1.9*u-1.9*u*u), (190*u, 120*x*u, 70*u), 1. if 0 < u < 1.1 and t < tp+.5 else .001)
        C.pon((.04, -4.45+.35*E(t, 0, D), 1.55), (0, -.7, 1.18), t, golpe(t, tp-.05, .01))
    return f
def pc2(D, w):
    global C; C = Cam(42, 5.6); _ofi(); c = Cerebrito(1.45); ga = gafas_lectura(); g = vacio(); a = carta('COCINA', '#FFFDF6', '#2B2340', .84, .52, .185); a.parent = g; b = vacio(padre=g); b.rotation_euler = (0, 0, np.pi); b.location = (0, .02, 0); x = carta('¿?', '#FFE27A', '#F0383A', .84, .52, .34); x.parent = b; O = Onom(C, 'UPS...', 540, 345, 96, w('qué', .7), D, '#FFF7E8', '#F0383A', -4); caja((0, -.50, .30), (.6, .3, .6), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .03)
    def f(t): k = E(t, .12, .38); c.posa(pos=(0, -.50, .60), cuerpo=(0, 6*np.sin(4*t), 0), manoI=(.30, -.20, .26), manoD=(-.30, -.20, .26), cara=c_(dic(SONRIE, dict(PENA, open=.0, bz=.9, w=.08), k), t, 2, gx=.8*np.sin(5*t)*k)); _lente2(ga, c); suelta(g, (0, -1.10, .79), (-8, 0, 180*k), .84); C.pon((-.04, -4.1+.25*E(t, 0, D), 1.5), (0, -.7, 1.18), t, golpe(t, .38, .012))
    return f
# ---------- la explicacion ----------
def barba():
    g = vacio(); m = mat('barb', '#FFFFFF', .9, ruido=.03, emis=.08); [bola(p, r, m, g, n=20) for p, r in (((0, 0, -.10), (.13, .07, .15)), ((-.13, .03, -.02), (.09, .07, .13)), ((.13, .03, -.02), (.09, .07, .13)), ((-.20, .07, .09), (.055, .06, .11)), ((.20, .07, .09), (.055, .06, .11)), ((-.055, -.035, .055), (.07, .035, .032)), ((.055, -.035, .055), (.07, .035, .032)))]; return g
def pp1(D, w):
    global C; C = Cam(38, 6.3); _sof(); n = nico(); c = Cerebrito(1.15); B_ = barba(); ba = vacio(); cil((0, 0, .40), .022, .80, mat('madera_e2', '#A86F42', .7, ruido=.12), ba); bola((0, 0, .82), .045, mat('laton', '#E2B04A', .3, metal=.7), ba, n=16); tt_ = w('tranquilo', .7); O = Onom(C, '¿¿VIEJO??', 540, 345, 100, w('viejo', .45)-.1, tt_-w('viejo', .45), '#FFF7E8', '#6C5BB0', -4); O2 = Onom(C, '¡RAAAS!', 540, 345, 96, tt_, D, '#2B2340', '#FFD84A', 5)
    def f(t):
        k = E(t, tt_-.02, tt_+.10); v = .012*np.sin(34*t)*(1-k); n.posa(pos=(-.26+v, -.4, 0), giro=10, pecho=(20*(1-k), 0, 0), cab=(-10*(1-k), 0, 6), cara=c_(dic(dict(PENA, lid=.35, brol=14), dict(SUSTO, open=.05, w=.07), k), t if k == 0 else 0, 1, gx=.3), manoD=(-.24, -.46, .74), dedD=(.5, -.5, -.3), palD=(0, 0, -1), manoI=(.30, -.10, .55), **PIE); q = AS(n.mano('D', .07, .03)); suelta(ba, (q[0], q[1], q[2]-.82 if k == 0 else -.1), (0, 0, 0), 1. if t < tt_+.0 else .001)
        c.posa(pos=(.44, -.62, .52+.06*pulso(t, tt_-.1, .25)), giro=-30, cuerpo=(0, -8*k, 0), manoD=(-.30, -.16, .36+.10*k), manoI=(.33, -.08, .22+.2*k), cara=c_(dic(PICARO, FELIZ, k), t, 3, gx=-.5)); h = AS(c.mano('D')); M = n.M['cab']
        if k == 0: pone(B_, M, (0, -.285, 1.03), (0, 0, 0))
        else: suelta(B_, tuple(AS(M@Vector((0, -.285, 1.03)))*(1-k)+(h+(-.02, -.12, .10))*k), (0, 40*k+8*np.sin(20*t)*k, -10), 1.)
        C.pon((.05, -4.25+.3*E(t, 0, D), 1.36), (.05, -.4, 1.14), t, golpe(t, tt_, .014))
    caja((.44, -.62, .26), (.44, .38, .52), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .03); return f
class PuertaS:
    """puerta suelta, con luz detras y rotulo"""
    def __init__(s, p=(0, 0, 0), txt='', c='#FF7F5A', c2='#FF9A78', rot='#2B2340'):
        s.g = g = vacio(p); m = mat('marcop', '#FFF6E6', .7); [caja((x, 0, 1.02), (.10, .16, 2.06), m, g, .02) for x in (-.55, .55)]; caja((0, 0, 2.08), (1.20, .16, .12), m, g, .02); s.H = vacio((-.49, -.02, 0), g); caja((.49, 0, 1.0), (.97, .05, 1.98), mat('hj'+c, c, .55), s.H, .02); [caja((.49, -.03, z), (.66, .02, .66), mat('hj'+c2, c2, .6), s.H, .02) for z in (.55, 1.44)]; bola((.86, -.06, .98), .042, mat('laton', '#E2B04A', .3, metal=.7), s.H, n=16)
        s.luz = plano((0, .05, 1.0), 1.0, 1.98, mat('luzp', '#FFF3C0', .5, emis=1.6), g)
    def abre(s, k): s.H.rotation_euler[2] = np.radians(-108*k)
def pp2(D, w):
    global C; C = Cam(36, 6.3); limbo('#2F8C8A'); n = nico(); c = Cerebrito(1.05); d = PuertaS((0, .35, 0)); g = tarjeta('EL EFECTO\nDE LA PUERTA', '#2B2340', '#FFE27A', 1.56, .56, .185); te = w('efecto', .5); O = Onom(C, '¡TOC, TOC!', 540, 1085, 74, .10, .55, '#2B2340', '#FFD84A', -4)
    def f(t): h = bota(t, te-.14, 1.3, .14, .36); suelta(g, (0, -.10, 1.98+h if t > te-.16 else 9), (0, 4*np.sin(24*(t-te))*golpe(t, te, 1, 5), 0), 1.); k = E(t, te, te+.15); d.abre(R(t, te, .3, 1.)); n.posa(pos=(-.60, -.45, 0), giro=24, cab=(-4*k, 0, 0), cara=c_(dic(CORTE, dict(SUSTO, open=.05), k), t, 1, gx=.5, gz=.4*k), manoI=(.30, -.30, .92+.08*np.sin(22*t)*(1-k)), dedI=(0, -.3, 1), palI=(.6, .6, 0), manoD=(-.30, -.08, .55), **PIE); c.posa(pos=(.60, -.50, .40), giro=-24, manoI=(.36, -.06, .22+.24*k), manoD=(-.36, -.06, .22+.24*k), cara=c_(dic(PICARO, FELIZ, k), t, 3, gx=-.4)); C.pon((.03, -4.55+.3*E(t, 0, D), 1.45), (0, 0, 1.36), t, golpe(t, te, .025))
    caja((.60, -.50, .20), (.44, .38, .40), mat('ped', '#FFF6E6', .7), None, .03); return f
def _episodio(i):
    """cartel de episodio con dibujito en relieve"""
    g = vacio(); c = ['#FFB45E', '#8B7BD8', '#4FB5A2'][i]; caja((0, .02, 0), (.80, .05, 1.05), mat('epm', '#FFF7E8', .6), g, .04); caja((0, -.01, .08), (.72, .03, .80), mat('ep'+c, c, .8), g, .02); texto(['1. SOFÁ', '2. PUERTA', '3. COCINA'][i], (0, -.012, -.42), .115, mat('txev', '#2B2340', .8), g, .003, 0); r = mat('sofa#F07F5F', '#F07F5F', .95)
    if i == 0: caja((0, -.05, .10), (.52, .06, .28), r, g, .05); caja((0, -.08, -.06), (.52, .10, .16), r, g, .05); [caja((q*.27, -.08, .0), (.10, .10, .28), r, g, .04) for q in (-1, 1)]
    elif i == 1: caja((0, -.03, .08), (.36, .04, .66), mat('blanco_e', '#FFF6E6', .75), g, .01); caja((0, -.055, .06), (.28, .04, .60), mat('hojak', '#FF7F5A', .55), g, .015); bola((.09, -.085, .06), .022, mat('laton', '#E2B04A', .3, metal=.7), g, n=12)
    else: caja((-.10, -.05, .08), (.28, .08, .60), mat('nevf', '#E8F6F4', .35), g, .03); caja((-.10, -.095, .02), (.27, .01, .012), mat('neg', '#2B2340', .6), g, .001); caja((.18, -.05, -.10), (.24, .08, .24), mat('mueble_c2', '#68C7B5', .6), g, .015)
    return g
def claqueta():
    g = vacio(); ne = mat('claq', '#E8505B', .6); bl = mat('blanco_s', '#FFFBF2', .7); caja((0, 0, 0), (.50, .05, .34), ne, g, .02); h = vacio((-.24, 0, .19), g); caja((.24, 0, .03), (.50, .05, .065), ne, h, .01); [caja((.08+.13*i, -.004, .03), (.05, .05, .062), bl, h, .003, (0, 30, 0)) for i in range(4)]; [caja((-.0, -.028, .06-.10*i), (.40, .006, .012), bl, g, .001) for i in range(2)]; return g, h
def pp3(D, w):
    global C; C = Cam(36, 6.3); limbo('#2B2F5E'); L = [_episodio(i) for i in range(3)]; c = Cerebrito(1.2); q, h = claqueta(); ts = w('escenas', .55); tr = w('serie', .85); O = Onom(C, '¡ACCIÓN!', 540, 345, 96, .55, .7, '#2B2340', '#FFD84A', -4); O2 = Onom(C, '¡SIGUIENTE!', 540, 345, 90, tr-.15, D, '#FFF7E8', '#F0383A', 3)
    def f(t):
        x = 0-.0*t+P(t, (.15, 1.3), (.45, 0), (ts-.05, 0), (ts+.2, -.92), (tr-.2, -.92), (tr+.05, -1.84))
        for i, g in enumerate(L): u = x+.92*i; a = 1-.22*min(abs(u), 1); suelta(g, (u, .30+.35*min(abs(u), 1), 1.62), (0, 0, -14*np.clip(u, -1, 1)), a*(1+.03*np.sin(6*t)*(abs(u) < .1)))
        cl = max(pulso(t, .50, .22), pulso(t, ts-.12, .24), pulso(t, tr-.22, .24)); c.posa(pos=(-.28, -.75, .22), cuerpo=(0, 5*np.sin(7*t), 0), manoI=(.30, -.22, .34), manoD=(-.33, -.08, .22+.2*cl), cara=c_(dic(PICARO, FELIZ, cl), t, 3, gx=.4)); u = AS(c.mano('I')); suelta(q, tuple(u+(.16, -.08, .06)), (0, 6, -8), .95); h.rotation_euler = (0, np.radians(-32*(1-cl)), 0); C.pon((0, -4.6+.3*E(t, 0, D), 1.42), (0, -.2, 1.26), t, .008*cl)
    caja((-.28, -.75, .11), (.50, .42, .22), mat('ped2', '#6C5BB0', .7), None, .03); return f
def pp4(D, w):
    global C; C = Cam(36, 6.3); limbo('#FF8F6B'); n = nico(); c = Cerebrito(.95); d = PuertaS((0, .25, 0), c='#4E8FE0', c2='#7FB0F0'); d.luz.location.y = .9; q, h = claqueta(); a = tarjeta('CAPÍTULO 1', '#2B2340', '#FFF7E8', 1.30, .32, .175); b = tarjeta('CAPÍTULO 2', '#F0383A', '#FFF7E8', 1.30, .32, .175); tp = w('puerta', .35); tc = w('capítulo', .9)-.05; O = Onom(C, '¡CLAC!', 800, 900, 84, tc, .6, '#2B2340', '#FFD84A', 8)
    def f(t):
        d.abre(R(t, .15, .3, 1.)); u = E(t, tp-.35, tp+.45); y = 1.3-1.75*u; an = np.sin(np.pi*u)**.4; k = E(t, tc-.05, tc+.12); r = {x: tuple(AS(v)*an+AS(PIE.get(x, (0, 0, 0)))*(1-an)) for x, v in CORRE(t, 9).items()}; n.posa(pos=(-.16*u, y, 0), cab=(0, 0, 0), cara=c_(dic(DECI, dict(open=.04, w=.055, smile=-.1, bz=.9, brol=10), k), t, 1, gx=.4*np.sin(6*t)*k, gz=.4*k), manoI=(.32, -.10-.2*np.sin(9*t)*an, .62), manoD=(-.32, -.10+.2*np.sin(9*t)*an, .62), **r); g = 180*E(t, tc-.14, tc+.12); suelta(a, (0, -.02, 2.02), (g, 0, 0), 1. if g < 90 else .001); suelta(b, (0, -.02, 2.02), (g-180, 0, 0), 1. if g >= 90 else .001)
        cl = pulso(t, tc-.16, .3); c.posa(pos=(.62, -.55, .50), giro=-18, manoD=(-.30, -.20, .34), manoI=(.33, -.08, .22+.2*cl), cara=c_(dic(PICARO, FELIZ, k), t, 3, gx=-.5)); v = AS(c.mano('D')); suelta(q, tuple(v+(.10, -.16, -.16)), (0, -6, 6), .66); h.rotation_euler = (0, np.radians(-34*(1-cl)), 0); C.pon((.03, -4.5+.35*E(t, 0, D), 1.45), (0, 0, 1.32), t, golpe(t, tc, .018), foco=4.0)
    caja((.62, -.55, .25), (.44, .38, .50), mat('ped', '#FFF6E6', .7), None, .03); return f
def pp5(D, w):
    global C; C = Cam(40, 5.6); limbo('#5B4FA0'); c = Cerebrito(1.35); caja((.42, -.05, .60), (.80, .70, 1.20), mat('arch', '#7FA8C9', .5), None, .04); caja((.42, -.42, .32), (.72, .03, .44), mat('arch2', '#9CC0DB', .5), None, .02); g = vacio((.42, -.42, .86)); caja((0, 0, 0), (.72, .04, .46), mat('arch2', '#9CC0DB', .5), g, .02); caja((0, -.04, -.10), (.24, .04, .05), mat('laton', '#E2B04A', .3, metal=.7), g, .012); caja((0, -.024, .08), (.46, .012, .14), mat('etiq', '#FFF7E8', .7), g, .003); texto('ANTES', (0, -.032, .08), .095, mat('txev', '#2B2340', .8), g, .002, 0); caja((0, .28, -.16), (.66, .54, .03), mat('arch', '#7FA8C9', .5), g, .005); nu = nube_idea(); T_, L = tijeras(); T_.parent = nu; T_.location = (0, -.16, .04); T_.scale = (.62,)*3; corta(L, 22); ta = w('archiva', .6); O = Onom(C, '¡PLAM!', 540, 345, 110, ta+.12, D, '#FFF7E8', '#F0383A', -5)
    def f(t):
        k = E(t, ta+.02, ta+.12); a = R(t, .02, .2, 1.2)*(1-k); g.location.y = -.42-.50*a; u = E(t, .30, ta-.02); p = AS((-.40, -.80, 1.35))*(1-u)+AS((.42, -.70, .92))*u+(0, 0, .55*4*u*(1-u)*.5); suelta(nu, tuple(p) if k < .5 else (0, 0, -5), (0, 80*u, 0), .80*(1-.55*u)); c.posa(pos=(-.46, -.45, .0+.05*pulso(t, ta, .25)), giro=22, cuerpo=(4-6*k, 0, 0), manoI=tuple(AS((.24, -.24, .52))*(1-k)+AS((.38, -.22, .34))*k), manoD=(-.28, -.18, .50-.2*u), cara=c_(dic(PICARO, FELIZ, k), 0, 0, gx=.5)); C.pon((0, -3.95+.25*E(t, 0, D), 1.35), (0, -.3, .95), t, golpe(t, ta+.12, .035))
    return f
def pp6(D, w):
    global C; C = Cam(42, 5.6); H = _coc(); abre(H, 0); n = nico(); tm = w('misión', .7); O = Onom(C, 'NADA', 540, 345, 110, tm-.1, D, '#FFF7E8', '#6C5BB0', -3); li = _limon_cara(); po = bola((0, 0, 0), .05, mat('vap#FFFFFF', '#FFFFFF', 1, alfa=.62, emis=.12), n=14)
    def f(t): k = E(t, .2, .55); q = E(t, tm-.1, tm+.2); n.posa(pos=(0, -.2, 0), pecho=(4+6*q, 0, 0), cab=(4+8*k, 4*np.sin(3*t), 10*np.sin(4*t)*(1-q)), squash=1-.05*q, cara=c_(dic(dict(CORTE), PENA, q), t, 1, gz=-.75*k, gx=.6*np.sin(4*t)*k*(1-q)), manoI=(.26, -.42, .86-.10*q), dedI=(-.2, -1, .1), palI=(0, 0, 1), manoD=(-.26, -.42, .86-.10*q), dedD=(.2, -1, .1), palD=(0, 0, 1), **PIE); po.location = (.32+.5*lin(t, .7, 1.4), -.45, 1.05-.25*lin(t, .7, 1.4)); po.scale = (.05*pulso(t, .7, .7)+1e-3,)*3; suelta(li[0], (.95, .95, .92), (0, 0, 14), 1.8); C.pon((.02, -3.6+.35*E(t, 0, D), 1.52), (.02, 0, 1.20), t)
    return f
def pe1(D, w):
    global C; C = Cam(40, 6.3); sala(); c = Cerebrito(1.45); ga = gafas_lectura(); caja((0, -.8, .28), (.70, .5, .56), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .03); g = tarjeta('ESTUDIADO', '#2F8C6A', '#FFF7E8', 1.30, .42, .20); s = vacio(); cil((0, 0, .06), .16, .10, mat('madera_e', '#C98F5A', .65, ruido=.12), s); cil((0, 0, .20), .045, .22, mat('madera_e', '#C98F5A', .65, ruido=.12), s); bola((0, 0, .32), .07, mat('ptx2', '#F0383A', .8), s, n=18); v = vacio(); cil((0, 0, 0), .15, .02, mat('ptx2', '#F0383A', .8), v, rot=(90, 0, 0)); [caja((x, -.016, z), (l, .012, .04), mat('blanco_s', '#FFFBF2', .7), v, .008, (0, r, 0)) for x, z, l, r in ((-.045, -.015, .09, 45), (.03, .015, .16, -50))]; O = Onom(C, '¡PUM!', 260, 620, 84, .32, .5, '#2B2340', '#FFD84A', -8)
    def f(t): k = pulso(t, .12, .40); q = t > .32; c.posa(pos=(0, -.8, .56+.04*k), cuerpo=(-3, 6*np.sin(8*t), 0), manoI=(.38, -.10, .46), manoD=(-.38, -.08, .30), cara=c_(FELIZ, t, 3)); _lente2(ga, c); suelta(g, (0, -.6, 1.80+.0*k), (0, 3*np.sin(26*t)*golpe(t, .32, 1, 6), 0), 1.); suelta(v, (.56, -.70, 1.52) if q else (0, 0, -5), (0, -12, 0), 1.); suelta(s, (.56, -.99+.22*pulso(t, .20, .24), 1.52), (90, 0, 0), 1. if t < .62 else .001); C.pon((.05, -4.35+.3*E(t, 0, D), 1.45), (0, -.7, 1.28), t, golpe(t, .32, .025))
    return f
def pe2(D, w):
    global C; C = Cam(36, 6.3); H = _coc(); n = nico(); tm = w('mil', .5); tc = w('cabeza', .85); Q = []
    def add(g, e, h, r=0): Q.append((g, e, h, r))
    g = vacio(); [caja((0, 0, .03+.062*i), (.42-.02*i, .30, .055), mat('lbm%d' % i, ['#F0383A', '#4E8FE0', '#FFC94D'][i], .8), g, .01, (0, 0, 8*i-8)) for i in range(3)]; add(g, 1., .19); g = Reloj((0, 0, 0), .26, ('5:07',)); add(g.g, .26, .27); mo = movil(); m2 = vacio(); mo.parent = m2; mo.location = (0, 0, .10); add(m2, 1.15, .22); p = pato(); add(p, 1.05, .24); T = [.12, tm-.25, tm+.05, tm+.35]; O = Onom(C, '¡BIP, BIP!', 270, 520, 76, .35, .8, '#FFF7E8', '#4E8FE0', -7, tiem=1.); O2 = Onom(C, '¡CATAPLAM!', 540, 1080, 90, tc+.05, D, '#2B2340', '#FFD84A', -4)
    def f(t):
        y = 1.0-1.15*E(t, 0, 1.0); an = 1-E(t, .9, 1.1); k = E(t, tc-.05, tc+.1); a = 5*np.sin(7*t)*(1-k); r = {x: tuple(AS(v)*an+AS(PIE.get(x, (0, 0, 0)))*(1-an)) for x, v in CORRE(t, 9).items()}; abre(H, 1.); n.posa(pos=(.02*np.sin(7*t), y, -.05), cab=(0, a, 0), cara=c_(dic(dict(open=.04, w=.10, smile=-.4, bz=.7, brol=12), dict(SUSTO, lid=.9, open=.05), k), t, 1, gz=.8*(1-k)), manoI=(.46, -.14, 1.02+.05*np.sin(7*t)), manoD=(-.46, -.14, 1.02-.05*np.sin(7*t)), **r); M = n.M['cab']; z = 1.64; B0 = AS(M@Vector((-.02, .0, z)))
        for i, ((g, e, h, r_), q) in enumerate(zip(Q, T)):
            cae = max(0, t-tc-.03*i); s = (-1, 1, -1, 1)[i]; hh = bota(t, q-.12, .7, .13, .3); x = B0[0]+np.sin(np.radians(a))*(z*.1+(B0[2]*0+.18*i))*1.4; p = (x+s*1.3*cae, B0[1]-.5*cae, (B0[2]+hh)+.9*cae-4.2*cae*cae); suelta(g, p if t > q-.13 else (0, 0, 9), (0, a*(1+.5*i)+s*260*cae, (8, -8, 160, -10)[i]), e*.86); B0 = B0+(0, 0, h*.86)
        C.pon((.02, -4.5+.2*E(t, 0, D), 1.55), (0, .1, 1.50), t, golpe(t, tc+.12, .02), foco=4.0)
    return f
# ---------- que hacer ----------
def megafono():
    g = vacio(); torno((0, 0, 0), [(.045, 0), (.07, .10), (.15, .30), (.155, .32)], mat('mega', '#F0383A', .45), g, 32, (90, 0, 0)); torno((0, -.318, 0), [(.128, 0), (.128, .008)], mat('mega2', '#2B2340', .6), g, 32, (90, 0, 0)); cil((0, -.06, -.09), .022, .14, mat('neg', '#2B2340', .6), g); return g
MEG = dict(manoD=(-.13, -.44, .90), dedD=(.3, -.3, .9), palD=(.2, -.8, 0)); 
def pon_meg(m, n, r=0): suelta(m, tuple(AS(n.M['cab']@Vector((0, -.36, 1.025)))), (0, 0, r), 1.05)
def pq1(D, w):
    global C; C = Cam(36, 6.3); _sof(); n = nico(); c = Cerebrito(1.1); m = megafono(); tv = w('voz', .55); ta = w('levantarte', .85); O = Onom(C, '¿QUÉ HACER?', 540, 345, 96, .05, .75, '#FFF7E8', '#2F8C6A', -3); O2 = Onom(C, '¡EN VOZ ALTA!', 540, 345, 90, tv-.05, D, '#2B2340', '#FFD84A', 3)
    def f(t):
        k = R(t, tv-.15, .25, 1.4); K = min(max(k, 0), 1); s = E(t, ta-.1, ta+.05)*(1-E(t, ta+.3, ta+.45)); n.posa(pos=(-.16, .55, .08*s), **SOFA, giro=4, cab=(-4*K, 0, 0), pecho=(6*s, 0, 0), cara=c_(dic(dict(CORTE, bz=.5), dict(SONRIE, open=.0, bz=.7), K), t, 1, gx=.7*(1-K)*np.sin(4*t)+.5*K), manoI=(.26, -.32, .64), manoD=tuple(AS((-.26, -.32, .62))*(1-K)+AS((-.34, -.40, .98))*K), dedD=(0, -.4, 1), palD=(.6, -.6, 0)); u = AS(n.mano('D', .08, .05)); suelta(m, tuple(u+(.02, -.02, .10)) if K > 0 else (0, 0, -5), (0, 0, 62), max(k, 1e-3)); c.posa(pos=(.56, .42, .43+.04*abs(np.sin(8*t))*K), giro=-14, manoD=(-.34, -.10, .22+.22*pulso(t, tv-.3, .5)), manoI=(.34, -.06, .22), cara=c_(dic(PICARO, FELIZ, K), t, 3, gx=-.5)); C.pon((.04, -4.0+.25*E(t, 0, D), 1.48), (0, .4, 1.28), t, golpe(t, tv, .01))
    return f
def _ondas(k): return None
def pq2(D, w):
    global C; C = Cam(38, 6.3); _sof(); n = nico(); m = megafono(); tj = w('tijeras', .5); O = Onom(C, '¡VOY POR LAS\nTIJERAS!', 540, 385, 92, .05, D, '#FFF7E8', '#F0383A', -4, tiem=1.5); T_, L = tijeras(); an = [torno((0, 0, 0), [(.16, 0), (.18, .02)], mat('ond', '#FFD84A', .6, emis=1.), None, 36, (90, 0, 0)) for _ in range(0)]
    def f(t): g = .5+.5*abs(np.sin(13*t)); n.posa(pos=(-.22, .30, 0), giro=22, pecho=(-6, 0, 0), cab=(-4+2*np.sin(26*t), 0, 0), cara=c_(dict(open=.10*g, w=.10, smile=.2, brol=-14, bz=.3), 0, 0, lid=.35), **MEG, manoI=(.34, -.10, .60), **PIE); pon_meg(m, n, 58); k = R(t, tj-.08, .22, 2.); corta(L, 10+18*abs(np.sin(9*t))); suelta(T_, (.50, -.10, 1.62), (0, 14*np.sin(6*t), -8), max(k, 1e-3)*1.05); C.pon((.05, -3.5+.3*E(t, 0, D), 1.45), (.08, .2, 1.32), t, .012*g)
    return f
def pq3(D, w):
    global C; C = Cam(36, 6.3); _sof(); n = nico(); m = megafono(); X = [extra(1), extra(2), extra(4)]; tr = w('raro', .6); O = Onom(C, '¿¿...??', 540, 345, 96, .25, D, '#2B2340', '#FFD84A', 4)
    def f(t):
        k = E(t, tr-.1, tr+.1); n.posa(pos=(.0, -.55, 0), cab=(0, 0, 14*np.sin(6*t)*k), cara=c_(dic(dict(open=.08, w=.10, brol=-10, lid=.2), dict(open=0, w=.11, smile=.5, bz=.7, brol=14), k), t, 1, gx=.9*np.sin(6*t)*k), manoD=(-.30, -.36, .84-.10*k), dedD=(.2, -.4, .8), palD=(.4, -.8, 0), manoI=(.32, -.10, .52), **PIE); u = AS(n.mano('D', .08, .05)); suelta(m, tuple(u+(.03, -.05, .10)), (12, 0, 60), .95)
        for i, (x, (px, py, g)) in enumerate(zip(X, ((-.66, .15, 24), (.66, .15, -24), (.36, .62, -10)))): x.posa(pos=(px, py, 0 if i < 2 else .22), giro=g, cab=(0, 9*(1 if i % 2 else -1), 0), cara=c_(dict(open=0, w=.05, smile=-.3, lid=.15, brol=4, bzp=1.1 if i % 2 else 0, bzm=0 if i % 2 else 1.1), t, i+2, gx=(.5, -.5, -.3)[i], gz=-.2), **PIE)
        C.pon((0, -4.5+.3*E(t, 0, D), 1.45), (0, -.2, 1.20), t)
    return f
def pq4(D, w):
    global C; C = Cam(38, 6.3); H = _coc(); abre(H, .0); n = nico(); T_, L = tijeras(); cf = confeti(46); G = luz((-.2, -.5, 2.6), (-.2, -.2, 1.4), 0, .3, '#FFE27A', 'SPOT', 60); tl = w('llegas', .25); O = Onom(C, '¡SÍÍÍ!', 780, 400, 110, tl, D, '#2B2340', '#FFD84A', 8); ra = [caja((0, 0, 0), (.22, .02, .035), mat('rayo', '#FFD84A', .6, emis=1.2), None, .012) for _ in range(9)]
    def f(t):
        k = R(t, tl-.15, .25, 1.6); K = min(max(k, 0), 1); n.posa(pos=(.04, -.3, .10*pulso(t, tl-.05, .35)), pecho=(-6*K, 0, 0), cab=(-6*K, 5*np.sin(8*t), 0), cara=c_(FELIZ, 0, 0, gx=-.3, gz=.3), manoD=tuple(AS((-.30, -.30, .80))*(1-K)+AS((-.42, -.20, 1.42))*K), dedD=(-.1, -.3, 1), palD=(.3, -.9, 0), manoI=(.27, .02, .60), codoI=(1, .1, .2), dedI=(-.8, -.2, -.3), palI=(-.5, 0, -1), **PIE); u = AS(n.mano('D', .08, .05)); q = (u[0]-.02, u[1]-.04, u[2]+.22); corta(L, 10+16*abs(np.sin(10*t))); suelta(T_, q, (0, -6, 0), .95); G.data.energy = 260*K; [suelta(o, (q[0]+np.cos(a)*(.40+.04*np.sin(12*t)), q[1]+.12, q[2]+.05+np.sin(a)*(.40+.04*np.sin(12*t))), (0, -np.degrees(a), 0), max(1e-3, K)) for i, o in enumerate(ra) for a in (i*2*np.pi/9+t,)]; lanza(cf, t, tl, (0, -.5, 1.9), 1.2, 1.2); C.pon((.02, -3.95+.3*E(t, 0, D), 1.40), (-.04, -.2, 1.34), t, golpe(t, tl, .012))
    return f
def pq5(D, w):
    global C; C = Cam(36, 6.3); H = _coc(); n = nico(); ca = Capa(); tv = w('vuelve', .5); O = Onom(C, '¿¿Y YO QUÉ??', 540, 345, 88, .15, tv-.35, '#FFF7E8', '#6C5BB0', -3); O2 = Onom(C, '<< REBOBINA', 540, 345, 92, tv, D, '#2B2340', '#FFD84A', 3); li = [caja((0, 0, 0), (2.4, .004, .012), mat('vhs', '#FFFFFF', .7, alfa=.45, emis=.6), None, .001) for _ in range(4)]
    def f(t):
        u = max(0, t-tv); y = -.35+1.9*lin(u, .05, D-tv-.05); an = E(u, 0, .12); q = {x: tuple(AS(v)*an+AS(PIE.get(x, (0, 0, 0)))*(1-an)) for x, v in CORRE(-t, 13).items()}; s = np.sin(4.5*t)*(1-an); n.posa(pos=(0, y, 0), pecho=(-4*an, 0, 6*np.sin(13*t)*an), cab=(0, 6*s, 10*s), cara=c_(dic(PENA, dict(open=.05, w=.10, smile=.1, bz=.9), an), t, 1, gx=.8*s), manoI=tuple(AS((.34, -.28, .90))*(1-an)+AS((.32, -.10+.26*np.sin(13*t), .66))*an), manoD=tuple(AS((-.16, -.36, .98))*(1-an)+AS((-.32, -.10-.26*np.sin(13*t), .66))*an), dedD=(.3, -.2, 1) if an < .5 else (-.2, -.5, -.6), palD=(.3, .9, 0) if an < .5 else (1, 0, 0), **q); ca.pon(n, t, .10-.25*an); abre(H, E(u, .05, .25)); [suelta(o, (0, -1.9, .55+((i*.41+t*1.4) % 1)*1.5), (0, 0, 0), 1. if an > .5 else .001) for i, o in enumerate(li)]; C.pon((.02, -4.2+.25*E(t, 0, tv)-.1*an, 1.45), (0, .2, 1.24), t, .006*an, foco=3.9+.8*lin(u, 0, D-tv))
    return f
class Idea:
    """la idea: una bombilla con cara, brazos y piernas"""
    def __init__(s): s.g = vacio(); b, s.b, s.ra = bombilla(); b.parent = s.g; b.scale = (2.1,)*3; b.location = (0, 0, .30); s.oj = ojitos(s.g, (0, -.235, .60), .050, .075); s.bo = bola((0, -.245, .475), (.05, .012, .028), mat('boca_dentro', '#5A1A22', .6), s.g, n=16); n_ = mat('neg', '#2B2340', .6); s.pi = [caja((q*.06, -.14, .12), (.03, .30, .03), n_, s.g, .012) for q in (-1, 1)]; [bola((q*.06, -.30, .13), (.045, .06, .04), mat('zapi', '#F0383A', .5), s.g, n=14) for q in (-1, 1)]; s.ar = [vacio((q*.22, -.02, .48), s.g) for q in (-1, 1)]; [caja((q*.09, 0, 0), (.20, .028, .028), n_, a, .012) for q, a in zip((-1, 1), s.ar)]; [bola((q*.20, 0, 0), .035, mat('blanco_s', '#FFFBF2', .7), a, n=12) for q, a in zip((-1, 1), s.ar)]
    def posa(s, p, t, e=1., giro=0, br=1., sal=0., gx=0, ry=1.): suelta(s.g, p, (0, 3*np.sin(5*t), giro), e); s.b.inputs['Emission Strength'].default_value = br; s.ar[1].rotation_euler = (0, np.radians(35-sal*(75+22*np.sin(13*t))), 0); s.ar[0].rotation_euler = (0, np.radians(-35), 0); mira(s.oj, (0, -.235, .60), .050, .075, gx, 0); s.bo.scale = (.05, .012, .012+.022*sal); [setattr(o, 'scale', (max(1e-3, ry),)*3) for o in s.ra]
def pq6(D, w):
    global C; C = Cam(40, 5.6); _sof(); I = Idea(); L = luz((0, -.3, 1.3), (0, .8, .8), 14, .4, '#FFE27A', 'POINT', sombra=False); ts = w('sentada', .85); O = Onom(C, 'LA, LA, LA', 290, 420, 78, .25, .85, '#FFF7E8', '#6C5BB0', -6); O2 = Onom(C, '¡HOLA!', 780, 420, 100, ts-.1, D, '#2B2340', '#FFD84A', 7)
    def f(t): k = E(t, ts-.3, ts-.05); I.posa((0, .55, .44+.02*abs(np.sin(6*t))), t, 1.25, 8*np.sin(3*t)*(1-k), 1.1+.3*np.sin(6*t), k, .8*np.sin(3*t)*(1-k)); C.pon((.05, -2.9+.45*E(t, 0, D), 1.35), (0, .6, 1.05), t)
    return f
# ---------- cierre ----------
def pz1(D, w):
    global C; C = Cam(38, 6.3); limbo('#2F8C8A'); n = nico(); c = Cerebrito(1.15); K = []; T = (w('qué', .3), w('buscar', .5), w('tú', .75)); Q = ((-.60, 1.96, -5), (.08, 2.18, 3), (.64, 1.84, 6))
    for i in range(3): g = nube_idea(); g.scale = (.8,)*3; K.append(g)
    a = vacio(padre=K[0]); cil((0, -.16, .05), .055, .03, mat('laton', '#E2B04A', .3, metal=.7), a, rot=(90, 0, 0)); caja((0, -.16, -.10), (.03, .02, .22), mat('laton', '#E2B04A', .3, metal=.7), a, .005); caja((.035, -.16, -.17), (.05, .02, .03), mat('laton', '#E2B04A', .3, metal=.7), a, .004); m = movil(); m.parent = K[1]; m.location = (0, -.18, 0); m.scale = (1.7,)*3; li = limon(); li.parent = K[2]; li.location = (0, -.17, -.06); li.scale = (2.1,)*3; O = Onom(C, '¿Y TÚ?', 540, 1112, 84, T[2], D, '#FFF7E8', '#F0383A', -3)
    def f(t):
        k = R(t, T[2]-.15, .25, 1.4); Z = min(max(k, 0), 1); n.posa(pos=(-.34, -.1, 0), giro=6, pecho=(5*Z, 0, 0), cab=(0, 5*np.sin(4*t), 0), cara=c_(dict(SONRIE, open=.05*abs(np.sin(11*t)), w=.10, bz=.5), t, 1), manoD=(-.26, -.56*Z-.1, .60+.32*Z), dedD=(.12, -1, .08), palD=(0, 0, -1), manoI=(.30, -.05, .50), **PIE); c.posa(pos=(.44, -.3, .50), giro=-8, cuerpo=(8*Z, 6*np.sin(6*t), 0), manoD=(-.16, -.40, .28) if Z > .5 else (-.33, -.08, .22), manoI=(.34, -.10, .30), cara=c_(FELIZ, t, 3, open=.06)); [suelta(g, (x, .1, z+.012*np.sin(5*t+3*x)), (0, r+3*np.sin(4*t+x), 0), max(R(t, q-.08, .24, 2.), 1e-3)*.80) for (x, z, r), g, q in zip(Q, K, T)]; C.pon((0, -4.55+.3*E(t, 0, D), 1.46), (.02, 0, 1.40), t, sum(golpe(t, q, .008) for q in T))
    caja((.44, -.3, .25), (.46, .42, .50), mat('ped', '#FFF6E6', .7), None, .04); return f
def pz2(D, w):
    global C; C = Cam(38, 6.3); _sof(); n = nico(); I = Idea(); ts = w('sienta', .75); L = luz((.45, -.3, 1.4), (.3, .8, .8), 12, .4, '#FFE27A', 'POINT', sombra=False); O = Onom(C, '¡PLOF!', 280, 420, 92, ts+.02, .6, '#FFF7E8', '#FF7F3D', -7)
    def f(t):
        u = E(t, 0, ts-.15); an = 1-E(t, ts-.35, ts-.15); k = E(t, ts-.10, ts+.05); x = -1.05+.73*u; q = {a: tuple(AS(v)*an+AS(PIE.get(a, (0, 0, 0)))*(1-an)) for a, v in CORRE(t, 9).items()} if k < .5 else SOFA; n.posa(pos=(x, -.45+1.0*k, -.0+.04*pulso(t, ts, .2)), giro=70*(1-E(t, ts-.4, ts-.12))+8*k, cab=(6*k, 0, 14*E(t, ts+.2, ts+.4)), cara=c_(dic(dict(PENA, brol=10), dict(CORTE, open=.0, bz=.7), E(t, ts+.2, ts+.4)), t, 1, gx=.7*E(t, ts+.15, ts+.3)), manoI=(.28, -.20, .60), manoD=(-.28, -.20, .60), squash=1-.12*pulso(t, ts, .18), **q); I.posa((.46, .55, .44+.07*pulso(t, ts, .25)), t, 1.05, -14, 1.2, E(t, ts+.25, ts+.35), -.8*E(t, .3, .6)); C.pon((.05, -3.95+.35*E(t, 0, D), 1.42), (.05, .3, 1.16), t, golpe(t, ts, .014))
    return f
def pz3(D, w):
    global C; C = Cam(40, 5.6); _sof(); n = nico(); I = Idea(); T_, L_ = tijeras(); g = nube_idea(); T_.parent = g; T_.location = (0, -.16, .04); T_.scale = (.70,)*3; L = luz((.1, -.8, 2.0), (0, .6, 1.2), 0, .5, '#FFE27A', sombra=False); O = Onom(C, '¡¡LAS TIJERAS!!', 540, 1080, 86, .08, D, '#FFF7E8', '#F0383A', -3, tiem=1.)
    def f(t): k = R(t, .04, .22, 1.8); K = min(max(k, 0), 1); n.posa(pos=(-.28, .55, .10*pulso(t, .04, .3)), **SOFA, giro=4, cab=(-6*K, 0, 4), cara=c_(dic(CORTE, dict(FELIZ, open=.15, bz=1.), K), 0, 0, gz=.5*K, gx=.3), manoI=(.38, -.22, .70+.66*K), dedI=(.05, -.1, 1), palI=(0, -1, 0), manoD=(-.40, -.20, .66+.40*K)); I.posa((.50, .55, .44+.08*abs(np.sin(9*t))), t, 1.05, -10, 2.2, 1, -.6); corta(L_, 12+16*abs(np.sin(11*t))); suelta(g, (.36, .30, 1.80), (0, 5*np.sin(8*t), 0), max(k, 1e-3)*.80); L.data.energy = 30*K; C.pon((.05, -3.3+.3*E(t, 0, D), 1.52), (.08, .4, 1.40), t, golpe(t, .10, .02))
    return f
def pz4(D, w): return _salta(D, w)
def pz5(D, w):
    global C; C = Cam(36, 5.6); H = _coc(); n = nico(); ca = Capa(); O = Onom(C, '¡BLAM!', 270, 460, 100, .22, .5, '#2B2340', '#FFD84A', -8)
    def f(t): a = E(t, .14, .26); abre(H, a); u = lin(t, .16, D-1/30); marcha(n, t-D+1/30, 2.5-1.65*u); ca.pon(n, (t-D+1/30), .38); C.pon(KB0[0], KB0[1], t, golpe(t, .24, .025), foco=4.4)
    return f
def pportada(D, w):
    global C; C = Cam(36, 5.6); H = _coc(); abre(H, 0); n = nico(); b = [Onom(C, '¿?', x, y, h, -1, 9, '#2B2340', '#FFD84A', r) for x, y, h, r in ((190, 760, 100, -10), (890, 700, 110, 9))]; O = Onom(C, '¿A QUÉ\nVENÍA YO?', 540, 400, 124, -1, 9, '#FFF7E8', '#6C5BB0', -4, d=.60)
    def f(t): n.posa(pos=(0, 0, 0), cab=(0, 6, 0), cara=c_(dict(open=.045, w=.05, smile=-.1, bz=.9, brol=10, pup=.75), 0, 0, gx=.3, gz=.3), manoI=(.40, -.22, .82), manoD=(-.17, -.38, .96), dedD=(.3, -.2, 1), palD=(.3, .9, 0), **PIE); C.pon((0, -2.75, 1.60), (0, .2, 1.50), 0.)
    return f
