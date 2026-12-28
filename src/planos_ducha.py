"""Planos de "¿Ganaste la discusión?". Cada funcion monta la escena y devuelve f(t); w('palabra') = segundo en que suena."""
from cinco_sets import *
import planos_cinco as P5, util
AS = np.array; _ducha = P5._ducha
IRA = dict(open=.14, w=.115, smile=.10, brol=-24, bz=.0, low=.2); SERIO = dict(open=0, w=.05, smile=-.35, brol=-12, bz=.0); MOSCA = dict(open=0, w=.06, smile=-.3, brol=-16, lid=.18, low=.25)
def liso(o, m): o.data.materials.clear(); o.data.materials.append(m)
# ---------- objetos ----------
class Champu:
    """el rival: un bote con cara"""
    def __init__(s, c='#FF7FA0', tapa='#6C5BB0', txt='CHAMPÚ'):
        s.g = vacio(); g = s.g; m = mat('chb'+c, c, .32); caja((0, 0, .15), (.21, .125, .30), m, g, .045); caja((0, 0, .305), (.12, .085, .04), m, g, .018); s.tp = vacio((0, 0, .32), g); cil((0, 0, .03), .042, .06, mat('ch'+tapa, tapa, .4), s.tp); caja((0, -.03, .07), (.05, .11, .03), mat('ch'+tapa, tapa, .4), s.tp, .012)
        caja((0, -.062, .072), (.185, .008, .072), mat('etiq', '#FFF7E8', .7), g, .003); texto(txt, (0, -.0675, .072), .037, mat('etiqt', '#6C2A5A', .7), g, .0008, 0)
        s.oj = [bola((q*.043, -.060, .215), (.034, .018, .040), mat('ojo_blanco', '#FBF6EC', .25), g, n=20) for q in (-1, 1)]; s.pu = [bola((0, 0, 0), (.015, .009, .018), mat('pupp', '#1A1420', .2), g, n=14) for _ in (0, 1)]; s.ce = [caja((q*.045, -.070, .268), (.055, .012, .013), mat('cejac', '#6C2A5A', .7), g, .005) for q in (-1, 1)]; s.bo = bola((0, -.062, .145), (.028, .008, .012), mat('boca_dentro', '#5A1A22', .6), g, n=18)
        s.gf = []
    def posa(s, p, r=(0, 0, 0), esc=1., gx=0, gz=0, ab=.3, an=1., ceja=0., sube=0., lid=0., sq=1., tapa=0.):
        s.g.matrix_world = Matrix.Translation(p)@Matrix(eul(*r).tolist()).to_4x4()@Matrix.Diagonal((esc/np.sqrt(sq), esc/np.sqrt(sq), esc*sq, 1))
        for q, o, e, c in zip((-1, 1), s.pu, s.oj, s.ce): e.scale = (.034, .018, .040*max(.1, 1-lid)); o.scale = (.015, .009, .018*max(.1, 1-lid)); o.location = (q*.043+.015*gx, -.073, .215+.017*gz); c.location = (q*.045, -.070, .268+.016*sube-.02*lid); c.rotation_euler = (0, np.radians(-q*ceja), 0)
        s.bo.scale = (.028*an, .008, .004+.026*ab); s.tp.location = (0, 0, .32+tapa)
def gafas_lectura():
    g = vacio(); m = mat('gafl', '#2B2340', .3)
    for s in (-1, 1): bpy.ops.mesh.primitive_torus_add(major_radius=.045, minor_radius=.007, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.location = (s*.048, 0, 0); o.parent = g; o.data.materials.append(m)
    return g
class Barra:
    """barra de enfado pegada a la pantalla, en pixeles"""
    def __init__(s, C, px=212, y0=1010, y1=470, d=.72):
        s.C = C; s.px, s.y0, s.y1, s.d = px, y0, y1, d; s.g = vacio(padre=C.o); H = y0-y1; s.H = H; caja((0, H/2, -6), (92, H+34, 10), mat('barm', '#2B1A30', .6, emis=.05), s.g, 4); caja((0, H/2, -2), (72, H+14, 8), mat('barf', '#FFF1E0', .8, emis=.35), s.g, 3)
        s.m, N, L, s.b = nuevo('barll'); s.b.inputs['Emission Strength'].default_value = .85; s.ll = vacio((0, 0, 5), s.g); caja((0, .5, 0), (56, 1, 8), s.m, s.ll, 0); [caja((-12, H*k, 10), (30, 5, 3), mat('barm', '#2B1A30', .6, emis=.05), s.g, 1) for k in (.25, .5, .75)]
        caja((0, H+58, -6), (232, 66, 10), mat('barm', '#2B1A30', .6, emis=.05), s.g, 4); s.t = texto('ENFADO', (0, H+58, 2), 47, mat('bart', '#FFF7E8', .6, emis=.8), s.g, 1, 0, r=(0, 0, 0)); s.k = 0; s.v = 0; s.e = 1; C.ons.append(s)
    def pon(s, k, v=0., e=1.): s.k, s.v, s.e = k, v, e
    def act(s, t, C):
        p, m = C.loc(s.px, s.y0, C.F*s.d); x = s.v*7*np.sin(71*t); s.g.location = (p[0]+x*m, p[1]+s.v*5*np.sin(93*t)*m, p[2]); s.g.scale = (m*max(s.e, 1e-4),)*3; k = max(s.k, .004); s.ll.scale = (1, s.H*k, 1); a, b, c = (AS(hexc(q)) for q in ('#5DD08A', '#FFC43D', '#FF3A2E')); q = a+(b-a)*min(k*2, 1) if k < .5 else b+(c-b)*min((k-.5)*2, 1); s.b.inputs['Base Color'].default_value = tuple(q); s.b.inputs['Emission Color'].default_value = tuple(q)
class Gotas:
    """salpicon contra la lente"""
    def __init__(s, C, t0, n=11, seed=2, d=.62):
        r = np.random.default_rng(seed); s.t0 = t0; s.d = d; s.q = []; m = mat('gotal', '#D8F6FF', .04, alfa=.50, emis=.10); m2 = mat('gotab', '#FFFFFF', .2, emis=1.)
        L = [(170, 560, 74), (905, 500, 88), (860, 1010, 66), (235, 960, 92), (560, 1090, 50), (130, 780, 40), (960, 760, 46), (390, 610, 26), (700, 600, 24), (330, 1130, 34), (790, 1180, 30), (90, 1250, 60), (985, 1330, 70), (540, 1420, 58)][:n]
        for x, y, a in L: g = vacio(padre=C.o); bola((0, 0, 0), (a, a*1.12, a*.25), m, g, n=24); bola((-a*.35, a*.42, a*.22), (a*.17, a*.13, a*.05), m2, g, n=12); s.q.append((g, x, y, a, r.uniform(), r.uniform()))
        C.ons.append(s)
    def act(s, t, C):
        for g, x, y, a, f, h in s.q:
            u = t-s.t0-.07*f; k = R(u, 0, .12, 2.2)*(1-E(u, .75+.3*h, 1.25+.3*h)); v = max(0, u-.28-.15*h); g.scale = (1e-4,)*3
            for o in g.children: o.hide_render = bool(k < .01)
            if k > .01: p, m = C.loc(x, y+560*v*v*(60/a)**.3+40*v, C.F*s.d); g.location = p; g.scale = (m*k, m*k*(1+.9*min(v, .5)), m*k)
def bocadillo(txt, tam=.12, c='#FFFFFF', ct='#2B2340', cola=-1):
    g = vacio(); o = texto(txt, (0, -.028, 0), tam, mat('bct'+ct, ct, .8), g, .002, 0); bpy.context.view_layer.update(); w, h = o.dimensions.x+tam*1.1, o.dimensions.y+tam*.95; m = mat('boc'+c, c, .7, emis=.22); caja((0, 0, 0), (w, .045, h), m, g, .021); b = torno((cola*w*.22, 0, -h/2-tam*.22), [(.001, -tam*.35), (tam*.30, tam*.35)], m, g, 20); b.scale = (1, .45, 1); return g
def bombilla():
    g = vacio(); m, N, L, b = nuevo('bomb_i'); b.inputs['Base Color'].default_value = hexc('#FFE9A0'); b.inputs['Emission Color'].default_value = hexc('#FFD84A'); bola((0, 0, .13), (.12, .12, .125), m, g); torno((0, 0, -.06), [(.045, 0), (.052, .02), (.052, .08), (.07, .12)], mat('laton', '#E2B04A', .3, metal=.7), g, 24)
    ra = [caja((np.cos(a)*.24, 0, .13+np.sin(a)*.24), (.09, .02, .024), mat('rayo', '#FFD84A', .6, emis=1.2), g, .008, (0, -np.degrees(a), 0)) for a in np.linspace(-.35, np.pi+.35, 7)]; return g, b, ra
def guantes():
    L = []
    for _ in (0, 1): g = vacio(); r = mat('guante', '#F0383A', .35); bola((0, 0, .02), (.125, .125, .135), r, g); bola((.06, -.07, .0), (.05, .05, .06), r, g, n=18); torno((0, 0, -.15), [(.075, 0), (.085, .07)], mat('blanco_s', '#FFFBF2', .7), g, 24); L.append(g)
    return L
def sofa(p=(0, 0, 0), c='#F07F5F', c2='#FF9A78'):
    g = vacio(p); a = mat('sofa'+c, c, .95, ruido=.05, escala=12); b = mat('sofb'+c2, c2, .95, ruido=.05, escala=12); caja((0, .10, .20), (1.75, .80, .28), a, g, .08); caja((0, .50, .62), (1.75, .26, .72), a, g, .11); [caja((x, .06, .38), (.24, .84, .46), a, g, .10) for x in (-.88, .88)]; [caja((x, .0, .36), (.72, .66, .14), b, g, .06) for x in (-.36, .36)]; return g
SOFA = dict(hip=(0, .02, .11), pieI=(.13, -.52, 0), pieD=(-.13, -.52, 0))
def confeti(n=40, seed=4): r = np.random.default_rng(seed); return [(plano((0, 0, 0), .05, .032, mat('cf%d' % (i % 5), ['#FFC94D', '#FF6F59', '#5DD0B8', '#8FB6FF', '#FF9FD0'][i % 5], .8, emis=.4)), r.normal(size=3), r.uniform(0, 6, 3)) for i in range(n)]
def lanza(cf, t, t0, p=(0, -1, 2), v=1., esc=1.):
    for o, q, r in cf: u = t-t0; suelta(o, (p[0]+(.45*q[0]+.55*q[0]*min(max(u, 0), 1.5))*v, p[1]+.15*q[1], p[2]+.25*q[2]+.9*u-1.0*u*u), (r[0]*60+300*u, r[1]*60+200*u, r[2]*60), esc if 0 < u < 2.2 else .001)
def vapor(n=10, c='#FFFFFF'): return [bola((0, 0, 0), 1, mat('vap'+c, c, 1, alfa=.62, emis=.12), n=14) for _ in range(n)]
def echa(V, t, p, k=1., dx=1., v=1.5):
    for i, o in enumerate(V): u = (t*v+i/len(V)) % 1; s = 1 if i % 2 else -1; o.location = (p[0]+s*dx*(.05+.42*u), p[1]-.02*i, p[2]+.30*u*u+.03*np.sin(9*u+i)); o.scale = (max(1e-4, (.03+.10*u)*np.sin(np.pi*min(u*1.15, 1))*k),)*3
def solo(l, objs):
    """la luz solo toca esos objetos (asi no lava los rotulos)"""
    c = bpy.data.collections.new('solo'); [c.objects.link(o) for o in objs]; l.light_linking.receiver_collection = c; return l
# ---------- decorados ----------
def _estante(ch=True): 
    bs = [bote_champu(c, d, h) for c, d, h in (('#FFC94D', '#FFF7E8', .30), ('#8B7BD8', '#FFC94D', .40), ('#5DB6B0', '#FF7F66', .28))]; p = pato()
    for i, b in enumerate(bs): b.location = (-1.32+.21*i, 1.0, 1.54); b.rotation_euler = (0, 0, np.radians(32))
    p.location = (-.66, .98, 1.54); p.rotation_euler = (0, 0, np.radians(35)); return bs, p
def _salon(noche=0.):
    """la sala de estar: la sala clara con sofa, alfombra y lampara"""
    sala(); torno((0, -.75, 0), [(1.35, 0), (1.35, .02)], mat('alfs', '#7FA8C9', 1, ruido=.08, escala=20)); torno((0, -.75, .012), [(1.05, 0), (1.05, .02)], mat('alfs2', '#F6DDB0', 1, ruido=.08, escala=20)); torno((-1.55, 1.15, 0), [(.20, 0), (.20, .03), (.022, .05), (.022, 1.45)], mat('lampe', '#FFC94D', .5)); torno((-1.55, 1.15, 1.42), [(.27, 0), (.15, .28)], mat('pants', '#FFE3A8', .8, emis=1.1)); caja((0, 3.14, 1.72), (.70, .05, .52), mat('madera_d', '#B87B4C', .7, ruido=.14), None, .02); caja((0, 3.11, 1.72), (.58, .03, .40), mat('cuadro1', '#FF9A78', .8, emis=.2), None, .005); bola((.10, 3.09, 1.68), (.12, .01, .12), mat('cuadro2', '#FFE27A', .8, emis=.4), n=22)
def _ring(luzc='#FFE0B0', cuerdas=True):
    """la imaginacion: un ring de boxeo dentro de la sala a oscuras"""
    G = sala(True); mundo('#4A3A9A', .75); L = [luz((-1.2, -4.6, 2.7), (0, -.6, 1.1), 170, 1.4, luzc), luz((1.6, -4.4, 1.5), (0, -.6, 1.1), 85, 1.8, '#FFD9C8', sombra=False), luz((0, 2.9, 3.0), (0, 0, 1), 150, 2, '#9A7CF0', sombra=False)]
    if not cuerdas: return G, L
    caja((0, -.55, .06), (3.1, 2.5, .12), mat('lona', '#5E86D8', .9, ruido=.03), None, .03); caja((0, -1.81, .06), (3.1, .03, .11), mat('lonaf', '#F0383A', .8), None, .01)
    for x in (-1.40, 1.40):
        for y in (-1.6, .55): cil((x, y, .72), .05, 1.25, mat('poste', '#F7F1E6', .5)); bola((x, y, 1.38), .075, mat('guante', '#F0383A', .35), n=18)
    for j, z in enumerate((.55, .86, 1.17)):
        m = mat('cue%d' % (j % 2), ['#FFF7E8', '#F0383A'][j % 2], .6); cil((0, .55, z), .022, 2.8, m, rot=(0, 90, 0), n=12); [cil((x, -.52, z), .022, 2.15, m, rot=(90, 0, 0), n=12) for x in (-1.40, 1.40)]
    return G, L
RZ = .12
def _publico(G, idx=(0, 3, 4, 5, 6, 7), junto=False):
    es = []
    for k, i in enumerate(idx):
        x, y, z = G['sitios'][4+k % 4] if k < 4 else G['sitios'][k-4]; p = (x*(1.0 if k < 4 else 1.3), y, z)
        if junto: p = ((-.86, 0, .86, -.43, .43, 1.3)[k], .95 if k < 3 else 2.2, 0 if k < 3 else .30)
        es.append((extra(i), p)); silla(es[-1][1], c='#4A4478')
    return es
APL = lambda t, f=0., z=.95: (lambda a: dict(manoI=(.045+.16*a, -.38, z), dedI=(-.1, -.4, 1), palI=(-1, 0, 0), manoD=(-.045-.16*a, -.38, z), dedD=(.1, -.4, 1), palD=(1, 0, 0)))(abs(np.sin(11*t+f)))
ARR = lambda t, h=0.: dict(manoI=(.48, -.10, 1.42+h), dedI=(.1, 0, 1), palI=(0, -1, 0), codoI=(1, .2, -.4), manoD=(-.48, -.10, 1.42+h), dedD=(-.1, 0, 1), palD=(0, -1, 0), codoD=(-1, .2, -.4))
HOM = lambda k: dict(manoI=(.36+.10*k, -.24, .62+.36*k), dedI=(.9, -.5, .15), palI=(0, 0, 1), manoD=(-.36-.10*k, -.24, .62+.36*k), dedD=(-.9, -.5, .15), palD=(0, 0, 1))
rival = lambda: extra(1)
PIE = dict(pieI=(.10, 0, 0), pieD=(-.10, 0, 0))
# ---------- 1: el grito. El ultimo plano acaba en t=0 de este ----------
CAM0 = ((-.06, -3.05, 1.56), (-.04, .3, 1.44)); CAM1 = ((-.04, -2.05, 1.52), (-.02, .3, 1.43))
def grito(t, k=1., agita=1.):
    s = np.sin(15*t)*agita; return dict(giro=-12, pecho=(7*k+2*s*k, 0, -3*k), cab=(-3+2*s, 0, -8*k), cara=c_(dic(SERIO, IRA, k), 0, 0, gx=-.65*k, gz=-.25*k, open=max(0, (.12+.035*s)*k), lid=0), manoD=(-.38, -.36, .80+.22*k), dedD=(.3, -.9, .2), palD=(0, 0, 1), manoI=(.40+.14*k-.06*s, -.30-.08*k-.06*s, .80+.40*k+.05*s), dedI=(-.25-.2*s, -.55, .85), palI=(-1, -.2, 0))
def en_mano(n, ch, t=0, **k): p = AS(n.mano('D', .09, .055)); ch.posa(tuple(p+(0, -.01, .0)), **{**dict(r=(0, 0, 34), esc=1.22), **k})
def pa1(D, w):
    global C; C = Cam(36, 5.6); n, pon = _ducha(); _estante(); ch = Champu(); O = Onom(C, '¡Y OTRA\nCOSA!', 540, 375, 122, .02, D-.55, '#FFF7E8', '#F0383A', -5, d=.66); G = Gotas(C, .09); fl = luz((0, -2.6, 1.9), (0, .3, 1.4), 0, 1.5, '#FFFFFF', sombra=False); bl = [bola((0, 0, 0), .03+.012*(i % 3), mat('espuma', '#FFFFFF', .6, emis=.10), n=12) for i in range(12)]; r = np.random.default_rng(7).uniform(-1, 1, (12, 3)); td = w('decir', .6)
    def f(t):
        k = 1-.0*t; q = grito(t, k); pon(t, **q); sq = pulso(t, .01, .20)+.4*pulso(t, td, .2); en_mano(n, ch, t, r=(0, 8*np.sin(38*t)*min(t*20, 1), 34), gx=.7, gz=.5, ab=.7, ceja=-18, sube=1, sq=1+.22*sq, tapa=.03*sq); fl.data.energy = 260*np.exp(-max(0, t-.03)*14)*(t > .02); b = AS(ch.g.matrix_world@Vector((0, -.05, .40)))
        for i, o in enumerate(bl): u = lin(t, .01+.008*i, .20+.012*i); o.location = tuple(b*(1-u)+AS((.9*r[i, 0], -2.0, 1.5+.7*r[i, 1]))*u) if 0 < u < 1 else (0, 0, -3)
        z = E(t, 0, .13); z2 = .16*pulso(t, td-.03, .35)+.07*E(t, .3, D); C.pon(tuple(AS(CAM0[0])*(1-z)+AS(CAM1[0])*z+(0, z2*1.4, 0)), tuple(AS(CAM0[1])*(1-z)+AS(CAM1[1])*z), t, .05*np.exp(-6*max(0, t-.02))*(t > .02)+golpe(t, td, .02, 9), foco=3.0-1.0*z)
    return f
def pa2(D, w):
    global C; C = Cam(32, 6.3); n, pon = _ducha(); bs, p = _estante(); ch = Champu(); O = Onom(C, 'CRI, CRI...', 430, 400, 92, .30, .62, '#FFF7E8', '#2F8C8A', -4); O2 = Onom(C, '¡PLIC!', 700, 520, 78, w('ducha', .7)+.02, .55, '#FFF7E8', '#3E7FD0', 7); td = w('en', .5)
    def f(t):
        k = 1-.55*E(t, .45, 1.0); m = P(t, (.22, 0), (.42, 1), (td, 1), (td+.18, -.6), (D, -.6)); pon(t, **{**grito(0, k, 0), 'cara': c_(dic(IRA, dict(CORTE, bz=.7), E(t, .1, .55)), 0, 0, open=.12*(1-E(t, .25, .6)), gx=-.65*(m <= .01)+.1*m, gz=-.1, lid=parp(t, 1) if t > .8 else 0)}); en_mano(n, ch, t, r=(0, 0, 34-34*E(t, .5, .8)), gx=.6*(1-E(t, .5, .7)), gz=.3, ab=.05, an=.8, ceja=-10, sube=.6, lid=pulso(t, 1.3, .16)); p.rotation_euler = (0, 0, np.radians(35-20*E(t, .6, .8))); C.pon((-.05, -3.5-.9*E(t, 0, D), 1.62), (-.10, .3, 1.40), t)
    return f
def pa3(D, w):
    global C; C = Cam(43, 4.0); n, pon = _ducha(); ch = Champu(); b = bocadillo('¿YO?', .115, cola=1); tc = w('champú', .55); go = [bola((0, 0, 0), .012, mat('agua#BDF0FF', '#BDF0FF', .1, emis=.5), n=10) for _ in range(3)]; O = Onom(C, 'BLA, BLA', 740, 330, 68, .12, .55, '#FFF7E8', '#F0383A', 6)
    def f(t):
        q = grito(t, 1.); pon(t, **q); mi = P(t, (.15, .6), (.35, .6), (.45, -.9), (tc-.05, -.9), (tc+.08, 0)); k = E(t, tc-.05, tc+.1); en_mano(n, ch, t, r=(0, 4*np.sin(30*t)*(1-k), 14), gx=mi, gz=.3*(1-k), ab=.12+.35*k, an=.7, ceja=-20, sube=.7+.5*k, lid=pulso(t, .38, .12)); o = AS(ch.g.location); s = R(t, tc, .22, 1.8); suelta(b, (o[0]+.02, o[1]-.10, o[2]+.60+.01*np.sin(6*t)), (0, -5, 6), max(s, 1e-3)*.95)
        for i, g in enumerate(go): u = (t*1.3+i*.33) % 1; g.location = (o[0]+(-.115 if i % 2 else .115), o[1]-.06, o[2]+.32-.22*u); g.scale = (.011, .011, .016)
        C.pon((o[0]*.6-.14, -2.10+.10*E(t, 0, D), 1.55), (-.20, .0, 1.55), t, 0, foco=1.80)
    return f
# ---------- la escena de ayer ----------
def _ayer():
    _salon(); sofa((0, 1.1, 0)); return nico(), rival()
def pv1(D, w):
    global C; C = Cam(40, 5.6); n, m = _ayer(); m.ver(False); O = Onom(C, 'NICO', 540, 350, 165, .10, D, '#FFC24B', '#2B3A5E', -3)
    def f(t): s = sal(t, 12); n.posa(pos=(0, -1.0, 0), giro=-4, cab=(-3, 5*np.sin(9*t), 0), cara=c_(FELIZ, 0, 0), manoD=(-.30, -.05, .44), **PIE, **s); C.pon((.05, -4.4+.35*E(t, 0, D), 1.2), (0, -1, 1.16), t, golpe(t, .12, .012))
    return f
def pv2(D, w):
    global C; C = Cam(37, 6.3); n, m = _ayer(); mo = movil(); tb = w('bueno', .5); tq = w('quieras', .68); O = Onom(C, '¡PFFF!', 770, 420, 92, tb-.05, .55, '#FFF7E8', '#6C5BB0', 7); V = vapor(6, '#EDE6FF')
    def f(t):
        a = 1-E(t, tb-.25, tb); k = R(t, tb-.02, .28, 1.3)*(1-E(t, tq+.35, tq+.6)); n.posa(pos=(-.44, -1.0, 0), giro=34, cab=(-2+4*E(t, tq, tq+.3), 4*np.sin(4*t)*a, 6), pecho=(2, 0, 0), cara=c_(dic(SONRIE, CORTE, E(t, tq, tq+.25)), t, 1, gx=.55, open=.06*abs(np.sin(12*t))*a), manoI=(.26, -.34, .82+.05*np.sin(9*t)*a), dedI=(.2, -1, .3), palI=(0, 0, 1), manoD=(-.30, -.05, .46), **PIE)
        q = HOM(k); m.posa(pos=(.46, -1.0, 0), giro=-28, cab=(6*a, 12*k, 8*a), hip=(0, 0, .03*k), cara=c_(dic(dict(MOSCA, brol=0, gz=-.8), dict(smile=-.45, w=.06, lid=.45, bz=.8, brol=6), 1-a), t, 3, gx=-.5*(1-a), open=.035*abs(np.sin(13*t))*(tb < t < tq+.4)), manoI=q['manoI'], dedI=q['dedI'], palI=q['palI'], manoD=tuple(AS((-.14, -.36, .84))*a+AS(q['manoD'])*(1-a)), dedD=(.2, -.7, .8) if a > .5 else q['dedD'], palD=(0, 1, .4) if a > .5 else q['palD'], **PIE)
        u = AS(m.mano('D', .08, .05)); suelta(mo, tuple(u+(0, -.02, .05)), (-25, 0, 150), 1.2); [setattr(o, 'location', (.46-.35*lin(t, tb+.02*i, tb+.7), -1.4, 1.28+.03*i)) or setattr(o, 'scale', (max(1e-4, .07*pulso(t, tb+.03*i, .7)),)*3) for i, o in enumerate(V)]; C.pon((.03, -4.95+.25*E(t, 0, D), 1.28), (.05, -.9, 1.14), t)
    return f
def pv3(D, w):
    global C; C = Cam(46, 5.0); n, m = _ayer(); m.ver(False); tv = w('vale', .4); vena = [caja((0, 0, 0), (.055, .012, .014), mat('vena', '#D9382E', .7, emis=.2), None, .005) for _ in range(3)]
    def f(t):
        k = E(t, tv-.08, tv+.12); c = E(t, tv+.30, tv+.55); tic_ = pulso(t, tv+.62, .10)+pulso(t, tv+.84, .10)+pulso(t, tv+.98, .10); n.posa(pos=(0, -1.0, 0), giro=4, cab=(3-2*k, 0, 0), pecho=(3*(1-k), 0, 0), cara=c_(dic(dic(CORTE, dict(open=.03, w=.07, smile=.1, bz=.4), .6*k*(1-c)), dict(open=.045, w=.115, smile=1.0, bz=.35, brol=-3, low=.1), c), 0, 0, gx=0, lid=0, guino=.75*tic_, bzm=.6*tic_, pup=1-.3*c), manoI=tuple(AS((.32, -.10, .50))*(1-c)+AS((.32, -.36, .98))*c), dedI=(-.7, -.3, .15) if c > .4 else (.2, -.4, -1), palI=(.1, 1, 0) if c > .4 else (-1, 0, 0), manoD=(-.30, -.05, .46), **PIE)
        j = R(t, tv+.60, .18, 2.); M = n.M['cab']
        for i, o in enumerate(vena): pone(o, M, (-.215+.028*(i-1), -.262+.004*i, 1.425-.012*(i % 2)), (0, (38, -38, 38)[i], -30)); o.scale = (max(j, 1e-3)*(1+.25*tic_),)*3
        C.pon((.03, -3.45+.45*E(t, 0, D), 1.34), (.02, -1.0, 1.20), t, foco=2.15-.45*E(t, 0, D))
    return f
# ---------- nueve horas despues ----------
def pr1(D, w):
    global C; C = Cam(36, 6.3); n, pon = _ducha(); g = vacio((-.62, 1.12, 1.98)); cil((0, 0, 0), .30, .06, mat('laton', '#E2B04A', .3, metal=.7), g, rot=(90, 0, 0)); cil((0, -.02, 0), .265, .05, mat('esf', '#FFF4E0', .6), g, rot=(90, 0, 0)); a1, a2 = vacio((0, -.055, 0), g), vacio((0, -.065, 0), g); caja((0, 0, .09), (.026, .01, .20), mat('neg', '#2B2340', .6), a1, .004); caja((0, 0, .07), (.034, .01, .14), mat('ptx', '#C23B2E', .8), a2, .004); tp = w('perfecta', .68); b, bb, ra = bombilla(); L = luz((.55, -.5, 1.9), (.12, .2, 1.4), 0, .3, '#FFE27A', sombra=False); O = Onom(C, '+9 HORAS', 480, 1085, 82, w('nueve', .2)-.05, tp-.75, '#FFF7E8', '#F0383A', -4); O2 = Onom(C, '¡DING!', 760, 330, 84, tp+.10, .6, '#2B2340', '#FFD84A', 8)
    def f(t):
        s = np.sin(9*t); q = E(t, tp-.35, tp-.15); k = R(t, tp, .22, 2.); h = min(t, tp-.3); a1.rotation_euler = (0, 11*h, 0); a2.rotation_euler = (0, 11*h/6, 0); g.scale = (1+.06*abs(np.sin(11*h))*(1-q),)*3
        ma = dict(manoI=(.26, -.06, 1.50+.03*s), dedI=(-.6, 0, .8), palI=(-1, 0, 0), manoD=(-.26, -.06, 1.50-.03*s), dedD=(.6, 0, .8), palD=(1, 0, 0)); mb = dict(manoI=(.40, -.22, 1.40), dedI=(.05, -.1, 1), palI=(0, -1, 0), manoD=(-.30, -.26, .92), dedD=(.6, -.6, .2), palD=(0, 0, 1)); pon(t, giro=5*s*(1-q), pecho=(-4*min(k, 1), 6*s*(1-q), 0), cab=(-5+3*q, 8*s*(1-q), 0), cara=c_(dic(dic(dict(smile=.3, w=.05, lid=.45), dict(SERIO, brol=0), q), dict(PICARO, open=.10, w=.12, bz=1., lid=0, brol=-14), min(k, 1)), 0, 0, gz=.5*q*(1-min(k, 1))), **mez(ma, mb, float(np.clip(k, 0, 1))))
        suelta(b, (.70, .10, 1.72+.02*np.sin(6*t)), (0, 10, 0), max(k, 1e-3)*1.05); bb.inputs['Emission Strength'].default_value = 1.6*min(k, 1); L.data.energy = 26*min(k, 1); [setattr(o, 'scale', (max(1e-3, R(t, tp+.06+.02*i, .2, 2)),)*3) for i, o in enumerate(ra)]; C.pon((.05-.05*t, -3.65+.65*E(t, tp-.2, tp+.1), 1.60), (.02, .3, 1.46), t, golpe(t, tp, .015))
    return f
def pr2(D, w):
    global C; C = Cam(36, 6.3); G, L = _ring('#FFE6C0'); n = nico(); caja((0, -1.30, .62+RZ), (1.75, .55, .06), mat('madera_e', '#C98F5A', .65, ruido=.12), None, .02); caja((0, -1.30, .33+RZ), (1.60, .42, .56), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .02); K = []; T = [w('pruebas', .06)-.04, w('fechas', .4)-.04, w('capturas', .7)-.04]; zt = .65+RZ
    a = vacio(); caja((0, 0, .27), (.44, .05, .52), mat('carp', '#FFC94D', .8), a, .02); caja((-.12, 0, .55), (.17, .045, .06), mat('carp', '#FFC94D', .8), a, .015); bpy.ops.mesh.primitive_torus_add(major_radius=.085, minor_radius=.016, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.location = (-.03, -.04, .36); o.parent = a; o.data.materials.append(mat('neg', '#2B2340', .6)); cil((-.03, -.032, .36), .08, .01, mat('lupa', '#CFF2FF', .1, emis=.3), a, rot=(90, 0, 0)); caja((.075, -.04, .255), (.12, .02, .03), mat('ptx', '#C23B2E', .8), a, .008, (0, 45, 0))
    b = vacio(); caja((0, 0, .27), (.44, .05, .52), mat('blanco_s', '#FFFBF2', .7), b, .02); caja((0, -.005, .47), (.44, .055, .12), mat('ptx2', '#F0383A', .8), b, .015); [caja((-.13+.087*(i % 4), -.028, .37-.075*(i//4)), (.058, .008, .05), mat('dia%d' % (i == 5), ['#CBD6EA', '#F0383A'][i == 5], .8), b, .003) for i in range(8)]
    c = vacio(); caja((0, 0, .29), (.40, .05, .56), mat('movil', '#2B2340', .3), c, .04); caja((0, -.024, .30), (.35, .008, .50), mat('pantc', '#DDF3E4', .6, emis=.35), c, .012); [caja((x, -.031, z), (q, .008, .055), mat('bur'+k, k, .7, emis=.25), c, .003) for x, z, q, k in ((-.04, .49, .22, '#FFFFFF'), (.05, .41, .20, '#5DD08A'), (-.05, .33, .19, '#FFFFFF'), (.08, .25, .13, '#5DD08A'))]
    for g, s_, x, r in ((a, 'PRUEBAS', -.49, -5), (b, 'FECHAS', 0, 2), (c, 'CAPTURAS', .49, 5)): texto(s_, (0, -.045, .115 if g is not c else .13), .083 if g is not c else .071, mat('txev', '#2B2340', .8), g, .003, 0) if g is not c else (caja((0, -.036, .115), (.43, .012, .10), mat('carp', '#FFC94D', .8), g, .005), texto(s_, (0, -.045, .115), .074, mat('txev', '#2B2340', .8), g, .003, 0)); K.append((g, x, r))
    O = [Onom(C, '¡PAM!', x, y, 84, T[i]+.02, .42, '#FFF7E8', cc, r) for i, (x, y, cc, r) in enumerate(((270, 560, '#F0383A', -9), (540, 340, '#6C5BB0', 5), (800, 560, '#F0383A', 9)))]
    def f(t):
        g_ = max([golpe(t, q, 1, 9) for q in T]); j = max(pulso(t, q-.02, .22) for q in T); i = sum(t > q-.25 for q in T); mi = (-.7, -.7, 0, .7)[i]; n.posa(pos=(0, -.62, RZ+.31+.05*j), giro=0, cab=(4-5*j, 0, 14*mi), pecho=(8, 0, 0), cara=c_(dict(PICARO, open=.05+.05*j, w=.11, brol=-16), t, 1, gx=mi*.8, gz=-.3), manoI=(.44, -.38+.0*j, .62+.16*pulso(t, T[2]-.25, .3)), dedI=(.4, -1, .1), palI=(0, 0, -1), manoD=(-.44, -.38, .62+.16*pulso(t, T[0]-.25, .3)), dedD=(-.4, -1, .1), palD=(0, 0, -1), **PIE)
        for (g, x, r), q in zip(K, T): h = bota(t, q-.13, 1.5, .13, .36); s = 1-.22*pulso(t, q, .14); g.location = (x, -1.32, zt+(h if t > q-.14 else 9)); g.scale = (.98/np.sqrt(s), .98, .98*s); g.rotation_euler = (np.radians(-8), np.radians(r+9*np.sin(28*(t-q))*golpe(t, q, 1, 6)), np.radians(-x*14))
        C.pon((.06-.04*t, -4.75+.35*E(t, 0, D), 1.60), (0, -1., 1.30), t, .028*g_)
    return f
# ---------- el combate imaginario ----------
def _marcador():
    g = vacio((0, -.2, 2.24)); caja((0, 0, 0), (1.62, .10, .44), mat('marcad', '#1B1430', .5), g, .04); caja((0, -.04, 0), (1.54, .04, .37), mat('marcad2', '#2E2355', .6), g, .02); texto('NICO', (-.42, -.065, .09), .115, mat('mk1', '#FFF7E8', .5, emis=1.), g, .003, 0); texto('RIVAL', (.42, -.065, .09), .115, mat('mk1', '#FFF7E8', .5, emis=1.), g, .003, 0); a = [texto(s, (-.42, -.065, -.075), .19, mat('mk2', '#FFD84A', .5, emis=2.), g, .003, 0) for s in ('9', '54', '99')]; texto('0', (.42, -.065, -.075), .19, mat('mk3', '#FF6F59', .5, emis=1.6), g, .003, 0); return g, a
def pg1(D, w):
    global C; C = Cam(35, 6.3); G, L = _ring(); P_ = _publico(G); n = nico(); m = rival(); gu = guantes(); g, nu = _marcador(); O = Onom(C, '¡DING, DING!', 540, 1060, 84, .03, .42, '#2B2340', '#FFD84A', -4); r = Onom(C, '¡PIM!', 800, 560, 74, .55, .4, '#FFF7E8', '#F0383A', 9)
    def f(t):
        [setattr(o, 'hide_render', i != min(2, int(t/D*3.4))) for i, o in enumerate(nu)]; g.scale = (1.22+.06*pulso(t % .35, 0, .2),)*3; b = abs(np.sin(10*t)); a = pulso(t, .42, .26); k = 1-E(t, .72, .95); n.posa(pos=(-.42+.10*a, -.85, RZ+.05*b), giro=48*k, cab=(0, 0, 6*k), pecho=(8*k, 0, -20*a), cara=c_(dict(FELIZ, brol=-14, open=.10), 0, 0, gx=.4*k), pieI=(.14, -.10, 0), pieD=(-.12, .08, 0), **mez(dict(manoI=(.20, -.36-.30*a, .98), codoI=(.6, .5, -.6), manoD=(-.18, -.36, .92+.04*b), codoD=(-.6, .5, -.6)), dict(manoI=(.46, -.10, 1.44), codoI=(1, .2, -.4), manoD=(-.46, -.10, 1.44), codoD=(-1, .2, -.4)), 1-k))
        for q, o in zip('ID', gu): pone(o, Matrix.Translation(n.mano(q, .05, 0)), (0, 0, 0), (0, 0, 0))
        h = E(t, .54, .75); m.posa(pos=(.50+.10*h, -.80, RZ), giro=-46, pecho=(-14*h, 8*h, 0), cab=(-16*h, 14*h, 0), cara=c_(dic(SERIO, dict(SUSTO, open=.05), h), 0, 0, lid=.4*h), manoI=(.22, -.32+.2*h, .92), manoD=(-.22, -.32+.2*h, .92), pieI=(.13, 0, 0), pieD=(-.13, -.05*h, 0))
        for i, (e, p) in enumerate(P_): PLV._sienta(e, p, cara=c_(FELIZ, t, i), **APL(t, i))
        C.pon((.1-.15*t, -5.6+.3*E(t, 0, D), 1.45), (.03, -.5, 1.34), t, golpe(t, .54, .03))
    return f
def pg2(D, w):
    global C; C = Cam(40, 5.6); G, L = _ring(); n = nico(); m = rival(); gu = guantes(); b = bocadillo('. . .', .20, cola=-1); ts = w('sin', .45); O = Onom(C, '¡ZASCA!', 300, 340, 92, .06, .55, '#FFF7E8', '#F0383A', -8); O2 = Onom(C, '¡CLONC!', 720, 960, 78, ts+.52, .5, '#2B2340', '#FFD84A', 6)
    def f(t):
        t = t if t < .3 else .3+(t-.3)*.92; k = E(t, .05, .25); h = pulso(t, .05, .4); n.posa(pos=(-.62, -.62, RZ), giro=62, pecho=(6, 0, -10), cab=(-6, 0, 0), cara=c_(PICARO, t, 1, gx=.4), manoI=(.30, -.30, .60), manoD=(-.30, -.28, .60), pieI=(.12, 0, 0), pieD=(-.12, 0, 0)); [pone(o, Matrix.Translation(n.mano(q, .05, 0)), (0, 0, 0), (0, 0, 0)) for q, o in zip('ID', gu)]
        bo = abs(np.sin(7*t))*(t < ts) if t > .35 else 0; m.posa(pos=(.30, -1.0, RZ), giro=-16, pecho=(-6*h, 0, 0), cab=(-8*h+6*E(t, ts, ts+.4), 0, 0), cara=c_(dic(SUSTO, dict(PENA, bz=.8), E(t, ts+.3, ts+.6)), 0, 0, open=.03+.08*bo*k, w=.055, gz=-.7*E(t, ts+.2, ts+.5), gx=-.2), manoI=(.18, -.36, .86+.10*bo), dedI=(-.3, -.3, 1), palI=(-.5, -1, 0), manoD=(-.30, -.10, .50), **PIE)
        s = R(t, .34, .25, 1.6); u = max(0, t-ts); z = max(0, .98-3.6*u*u*.7) if u < .62 else .05*abs(np.sin(9*(u-.62)))*np.exp(-5*(u-.62)); suelta(b, (-.10+.12*min(u, .6), -1.62, .50+RZ+z*1.32), (0, -4-46*min(u, .62)+0, 0), max(s, 1e-3)*.95); C.pon((.04, -4.85+.30*E(t, 0, D), 1.42), (-.03, -.9, 1.32), t, golpe(t, .06, .035)+golpe(t, ts+.62, .012))
    return f
def pg3(D, w):
    global C; C = Cam(38, 8.); G, L = _ring('#FFD9A0', False); L[0].location = (-1.2, -2.6, 2.8); P_ = _publico(G, junto=True); cf = confeti(60); O = [Onom(C, '¡CLAP!', x, y, h, .05+.13*i, .34, c, c2, r) for i, (x, y, h, c, c2, r) in enumerate(((250, 420, 84, '#FFF7E8', '#F0383A', -9), (800, 520, 84, '#2B2340', '#FFD84A', 8), (500, 330, 96, '#FFF7E8', '#6C5BB0', 3), (240, 900, 80, '#2B2340', '#FFD84A', 7), (820, 860, 84, '#FFF7E8', '#F0383A', -6), (540, 640, 90, '#2B2340', '#5DD0B8', -4)))]
    def f(t):
        for i, (e, p) in enumerate(P_): b = abs(np.sin(8*t+i)); e.posa(pos=(p[0], p[1]-.3, p[2]+.10*b), giro=-p[0]*8, cab=(-4, 6*np.sin(8*t+i), 0), cara=c_(FELIZ, 0, 0, open=.09+.05*b), **PIE, **(APL(t*1.2, i, 1.05) if i % 3 != 2 else ARR(t, .06*b)))
        lanza(cf, t, -.12, (0, .2, 2.0), 1.5, 1.3); C.pon((.25-.4*t, -3.9+.3*t, 1.70), (0, 1.2, 1.42), t, .006, foco=4.9)
    return f
class CorRoto:
    def __init__(s, e=.26): s.g = vacio(); m = mat('corE', '#FF4D5E', .4, emis=.45); c = corazon(m, e); c.parent = s.g; [caja((x*e, -.05*e-.022, z*e), (.035*e, .012, .24*e), mat('neg', '#2B2340', .6), s.g, .001, (0, r, 0)) for x, z, r in ((.02, .24, 28), (.0, .06, -34), (.03, -.13, 28))]
def _grada():
    G, L = _ring('#FFE0C0', False); L[0].location = (-.8, -2.6, 2.3); L[0].data.energy = 95; L[1].data.energy = 60; x = extra(2); a, b = extra(0), extra(5); [silla((q, .95, 0), 0, '#4A4478') for q in (-.66, 0, .66)]; h = CorRoto(.30); return x, a, b, h
def _llanto(n=22): return [bola((0, 0, 0), (.022, .022, .030), mat('agua#BDF0FF', '#9FE3FF', .1, emis=.5), n=10) for _ in range(n)]
def _riega(ll, M, t, k):
    for i, o in enumerate(ll):
        s = 1 if i % 2 else -1; u = (t*2.0+i/len(ll)) % 1; p = M@Vector((s*(.13+.42*u), -.30-.16*u, 1.24+.62*u-1.05*u*u)); o.location = p; o.scale = (.024*k+1e-4, .024*k+1e-4, .032*k+1e-4)
def pg4(D, w):
    global C; C = Cam(45, 6.3); x, a, b, h = _grada(); ll = _llanto(30); O = Onom(C, '¡BUAAA!', 540, 350, 112, .12, D, '#FFF7E8', '#3E7FD0', -4, tiem=2.)
    def f(t):
        s = np.sin(12*t); PLV._sienta(x, (0, .95, 0), pecho=(-4+3*s, 0, 0), cab=(-12+3*s, 0, 0), cara=c_(dict(open=.15+.02*s, w=.10, smile=-1.1, brol=24, bz=.7, lid=1., low=.5), 0, 0), manoI=(.33, -.24, .86), dedI=(-.1, -.2, 1), palI=(-1, 0, 0), manoD=(-.33, -.24, .86), dedD=(.1, -.2, 1), palD=(1, 0, 0))
        for e, q, i in ((a, -.66, 0), (b, .66, 1)): PLV._sienta(e, (q, .95, 0), cara=c_(FELIZ, 0, 0), **APL(t, i))
        _riega(ll, x.M['cab'], t, 1); h.g.location = (0, 0, -5); C.pon((.06, -2.25+.25*E(t, 0, D), 1.42), (0, .9, 1.30), t, .004)
    return f
def pg5(D, w):
    global C; C = Cam(40, 6.3); x, a, b, h = _grada(); ll = _llanto(30); ta = w('ahí', .4); O = Onom(C, '¿EH?', 250, 470, 78, .42, .55, '#FFF7E8', '#6C5BB0', -8); O2 = Onom(C, '¿¿??', 820, 440, 84, .72, .7, '#2B2340', '#FFD84A', 8)
    def f(t):
        k = E(t, ta-.1, ta+.15); m = E(t, .22, .45); q = HOM(R(t, ta+.30, .25, 1.4)); PLV._sienta(x, (0, .95, 0), cab=(-10*(1-k), 10*E(t, ta+.3, ta+.5), 0), cara=c_(dic(dict(open=.14, w=.10, smile=-1.1, brol=24, bz=.7, lid=1., low=.5), dict(CORTE, open=.0, w=.075, smile=.35, bz=.9, brol=10), k), 0, 0, gx=P(t, (ta, 0), (ta+.1, -.8), (ta+.22, .8), (ta+.36, 0)), lid=1-k), **q)
        for e, z, s in ((a, -.66, 1), (b, .66, -1)): PLV._sienta(e, (z, .95, 0), giro=s*14*m, cab=(2, 0, s*34*m), cara=c_(dic(FELIZ, dict(MOSCA, bz=.5, brol=0, bzp=.8), m), t, s+2, gx=s*.8*m), manoI=(.18, -.36, .66+.2*(1-m)), manoD=(-.18, -.36, .66+.2*(1-m)))
        _riega(ll, x.M['cab'], t, 1-E(t, ta-.15, ta)); suelta(h.g, (0, .75, 1.98), (0, 8*np.sin(4*t)*(1-k), 0), 1.); C.pon((.0, -2.2-.35*E(t, 0, D), 1.42), (0, .9, 1.20), t)
    return f
# ---------- Cerebrito dirige ----------
def _boina(): g = vacio(); m = mat('boina', '#C23B4E', .95, ruido=.06, escala=20); bola((.02, 0, .035), (.215, .20, .065), m, g); cil((0, 0, 0), .15, .05, m, g); bola((.02, 0, .105), .018, m, g, n=10); return g
def _megafono(): g = vacio(); m = mat('mega', '#FFC94D', .4); torno((0, 0, 0), [(.035, 0), (.045, .08), (.13, .26)], m, g, 28); torno((0, 0, .258), [(.13, 0), (.14, .02)], mat('blanco_s', '#FFFBF2', .7), g, 28); return g
def _silladir():
    g = vacio(); ma = mat('madera_e', '#C98F5A', .65, ruido=.12); te = mat('teladir', '#2B3A5E', .9); caja((0, 0, .60), (.62, .46, .05), te, g, .01); [caja((s*.30, y, .32), (.045, .045, .64+.5*(y > 0)), ma, g, .008) for s in (-1, 1) for y in (-.2,)]; [caja((s*.30, .2, .55), (.045, .045, 1.10), ma, g, .008) for s in (-1, 1)]; caja((0, .2, .97), (.62, .035, .24), te, g, .01); return g
def pc1(D, w):
    global C; C = Cam(38, 5.6); G, L = _ring(); n = nico(); c = Cerebrito(1.45); s = _silladir(); s.location = (.0, -2.15, 0); bo = _boina(); me = _megafono(); O = Onom(C, '¡BRAVO!', 540, 350, 104, .30, D, '#2B2340', '#FFD84A', 5); es = [bola((0, 0, 0), .03, mat('estt2', '#FFE27A', .5, emis=1.2), n=10) for _ in range(10)]
    def f(t):
        b = abs(np.sin(9*t)); c.posa(pos=(0, -2.2, .63+.06*b), giro=6, cuerpo=(0, 6*np.sin(9*t), 0), squash=1+.05*b, manoI=(.37, -.10, .30+.14*b), manoD=(-.35, -.14, .30+.14*b), cara=c_(dict(FELIZ, open=.12, pup=1.3), 0, 0, lid=0)); M = c.M['cab']; pone(bo, M, (.03, 0, .575), (-6, 12, 0)); bo.scale = (1.,)*3; pone(me, Matrix.Translation(c.mano('D')), (-.0, -.04, .02), (25, -30, 0)); n.posa(pos=(.66, -.4, RZ), giro=-14, cara=c_(FELIZ, t, 1), **PIE, **ARR(t, .04*b))
        for i, o in enumerate(es): u = (t*1.2+i*.1) % 1; a = i*2.4; o.location = (np.cos(a)*(.45+.4*u), -2.3, 1.15+(.35+.4*u)*np.sin(a)); o.scale = (max(1e-4, .032*np.sin(np.pi*u)),)*3
        C.pon((.05, -5.2+.35*E(t, 0, D), 1.35), (0, -2.1, 1.16), t)
    return f
def pc2(D, w):
    global C; C = Cam(36, 6.3); G, L = _ring(); n = nico(); c = Cerebrito(1.15); bo = _boina(); me = _megafono(); tr = w('vez', .1)+.05; td = w('dramático', .5); cl = vacio(); ne = mat('clq', '#2B2340', .6); caja((0, 0, 0), (.62, .035, .44), ne, cl, .015); H = vacio((-.31, 0, .235), cl); 
    for h_, z in ((cl, .195), (H, .035)): [caja((-.25+.125*i+(.31 if h_ is H else 0), -.004, z), (.066, .04, .06), mat('blanco_s', '#FFFBF2', .7), h_, .004, (0, 28, 0)) for i in range(5)]
    caja((.31, 0, .035), (.62, .034, .07), ne, H, .01); texto('TOMA 47', (0, -.022, .06), .115, mat('tiza', '#FFF7E8', .9, emis=.2), cl, .002, 0); texto('¡DRAMA!', (0, -.022, -.10), .105, mat('tiza2', '#FFD84A', .9, emis=.3), cl, .002, 0)
    ca = rejilla(14, 18, mat('capa', '#D92B3A', .85)); ca.modifiers.new('s', 'SOLIDIFY').thickness = .012; O = Onom(C, '¡CLAC!', 270, 420, 88, tr, .42, '#FFF7E8', '#F0383A', -8); O2 = Onom(C, '¡CHAN, CHAAAN!', 540, 330, 84, td+.05, D, '#FFF7E8', '#8E1F32', -3, tiem=1.); fo = luz((.0, -3.4, 3.6), (.25, -.7, .9), 0, .15, '#FFF3C8', 'SPOT', 30); ro = luz((-2., -2., .5), (.2, -.7, 1.2), 0, .8, '#FF3040', sombra=False); e0 = [q.data.energy for q in L]; ho = [caja((0, 0, 0), (.05, .004, .035), mat('hojv', '#FFB45E', .8, emis=.3), None, .002) for _ in range(14)]
    def f(t):
        k = R(t, td-.05, .28, 1.2); q = min(max(k, 0), 1); cla = R(t, tr-.10, .10, .6); H.rotation_euler = (0, np.radians(-32*(1-cla)), 0); sale = E(t, tr+.35, tr+.6); suelta(cl, (-.05-1.6*sale, -2.15, 1.22+.03*golpe(t, tr, 1, 9)), (0, -4, 6), 1.06); [setattr(o.data, 'energy', e*(1-.72*q)) for o, e in zip(L, e0)]; fo.data.energy = 520*q; ro.data.energy = 90*q
        v = np.sin(7*t); m = mez(dict(manoI=(.34, -.16, .60), manoD=(-.34, -.16, .60)), dict(manoI=(.62, -.20, 1.25), manoD=(-.10, -.36, 1.50)), q); n.posa(pos=(.32, -.75, RZ), giro=-6*q, pecho=(-10*q, 0, 0), cab=(-14*q, 12*q, 10*q), cara=c_(dic(SERIO, dict(open=.11, w=.085, smile=-.5, brol=20, bz=.9, lid=.75), q), t, 1), dedI=(.8, -.3, .6), palI=(0, -.3, 1), dedD=(.9, .1, .4), palD=(0, 1, 0), pieI=(.18, -.10*q, 0), pieD=(-.14, .06, 0), **m)
        X = []; 
        for i in range(14):
            for j in range(18): a = (i/13-.5); b = j/17; X.append((.32+a*(.38+.45*b)+.55*b*q, -.60+.28*b+.09*np.sin(6*b*1.6-10*t+4*a)*b*q, RZ+.90-(.74-.38*b*q)*b+.05*np.sin(9*b-9*t+3*a)*b*q))
        sube(ca, X); c.posa(pos=(-.52, -1.95, .60), giro=26, cuerpo=(6, 0, 0), manoD=(-.33, -.12, .30), manoI=(.20, -.26, .30+.03*np.sin(20*t)), cara=c_(dict(PICARO, open=.03+.07*abs(np.sin(14*t))*(t < td+.6), w=.09), t, 2, gx=.6, gz=-.1)); pone(bo, c.M['cab'], (.03, 0, .575), (-6, 12, 0)); pone(me, Matrix.Translation(c.mano('I')), (0, -.04, .02), (12, 64, 0)); me.scale = (.85,)*3
        for i, o in enumerate(ho): u = (t*1.1+i*.137) % 1; suelta(o, (-1.5+3.2*u, -1.3-.3*(i % 3), .5+1.6*(i*.37 % 1)+.12*np.sin(7*u+i)), (200*u*(i % 3), 300*u, 40*i), q+1e-3)
        C.pon((.06, -4.95+.35*E(t, td-.1, D), 1.36), (.03, -1., 1.25), t, golpe(t, tr, .014)+golpe(t, td, .02))
    puf_ = torno((-.52, -1.95, 0), [(.26, 0), (.26, .60)], mat('puf', '#FFC94D', .9, ruido=.05)); return f
# ---------- por que ----------
def pp1(D, w):
    global C; C = Cam(42, 5.6); n, pon = _ducha(); c = Cerebrito(.62); th = w('haces', .4); O = Onom(C, '¿¡...!?', 760, 380, 84, .06, .6, '#FFF7E8', '#6C5BB0', 8)
    def f(t):
        k = R(t, th, .25, 1.6); pon(t*.15, cab=(0, 6*np.sin(2*t), 0), cara=c_(dic(SUSTO, dict(CORTE, bz=.6), E(t, .15, .4)), t, 1, gz=.8*E(t, th+.05, th+.2)), manoI=(.26, -.10, 1.46), dedI=(-.6, 0, .8), palI=(-1, 0, 0), manoD=(-.26, -.10, 1.46), dedD=(.6, 0, .8), palD=(1, 0, 0)); c.posa(pos=(.12, .04, 1.55+.22*k), manoI=(.36, -.10, .30+.10*k), manoD=(-.36, -.10, .30+.10*k), cara=c_(PICARO, t+.6, 2, open=.04, gz=-.2)); c.ver(bool(k > .02)); C.pon((.10, -2.95+.35*E(t, 0, D), 1.72), (.10, .3, 1.70), t)
    return f
def pp2(D, w):
    global C; C = Cam(38, 5.6); _salon(); c = Cerebrito(1.05); m = mat('arcon', '#B8734A', .7, ruido=.12); la = mat('laton', '#E2B04A', .3, metal=.7); y0 = -1.0; [caja(p, d, m, None, .02) for p, d in (((0, y0-.32, .30), (1.25, .06, .56)), ((0, y0+.32, .30), (1.25, .06, .56)), ((-.60, y0, .30), (.06, .64, .56)), ((.60, y0, .30), (.06, .64, .56)), ((0, y0, .05), (1.25, .66, .05)))]; caja((0, y0-.36, .455), (1.02, .02, .20), mat('etiq', '#FFF7E8', .7), None, .008); texto('DISCUSIÓN', (0, y0-.375, .455), .145, mat('ptx', '#C23B2E', .8), None, .003, 0); [caja((x, y0, .30), (.05, .70, .59), la, None, .008) for x in (-.56, .56)]; H = vacio((0, y0+.34, .59)); caja((0, -.34, .05), (1.30, .72, .11), m, H, .035); [caja((x, -.34, .055), (.055, .74, .125), la, H, .01) for x in (-.56, .56)]
    le = [titulo(q, (0, 0, 0), .24, k) for q, k in zip('VALE', ('#FF5D4A', '#FFC24B', '#5DD0B8', '#8B7BD8'))]; to = w('odia', .3); tc = w('sin', .6); te = tc+.62; L = luz((0, y0, .5), (0, y0, 2), 0, .5, '#FFE27A', 'POINT', sombra=False); O = Onom(C, '¡BOING!', 300, 420, 88, to, .5, '#FFF7E8', '#F0383A', -8); O2 = Onom(C, '¡PLAF!', 780, 430, 88, tc, .42, '#2B2340', '#FFD84A', 7); O3 = Onom(C, '¡BOING!', 290, 660, 88, te, .6, '#FFF7E8', '#F0383A', -6)
    def f(t):
        tie = .08+.04*np.sin(40*t); a1 = R(t, to, .22, 2.0); a2 = R(t, te, .2, 2.); ab = tie*(1-0)*(t < to)+a1*(t >= to)*(1-E(t, tc-.10, tc))+(.03+.05*abs(np.sin(26*t))*(t > tc+.25))*(tc <= t < te)+a2*(t >= te); H.rotation_euler = (np.radians(-78*ab), 0, 0); L.data.energy = 22*min(max(ab, 0), 1)
        sa = pulso(t, to, tc-to); z = .72+.80*sa; z = z if t < te else .72+.84*pulso(t, te, .7); em = 1-E(t, to-.05, to); y = y0-.02+(.10*0); gi = 0 if t < to else 360*E(t, to, tc); c.posa(pos=(0, y, z+.02*np.sin(40*t)*(t < to)), giro=0, incl=rot('X', 0)@rot('Y', gi), squash=1-.18*pulso(t, tc, .2), manoI=(.34, -.14, .20+.22*sa), manoD=(-.34, -.14, .20+.22*sa), cara=c_(dic(dict(IRA, open=.03, lid=.5), dict(SUSTO, open=.09), max(sa, float(t > te))), 0, 0, gz=-.4*(tc < t < te)))
        for i, o in enumerate(le): u = max(t-to-.03*i, 0) if t < tc else max(t-te-.03*i, 0); v = u*(tc-to)/.7 if t < tc else u; zz = .45+2.7*u-3.4*u*u*(1 if t < tc else .8); s = max(1e-3, min(1, u*7))*(zz > .4); suelta(o, (-.51+.34*i+(-.12+.08*i)*u*.7, y0-.45, zz), (90, (-1)**i*60*u, 0), max(s, 1e-3))
        C.pon((.06, -4.6+.2*E(t, 0, D), 1.32), (0, -.8, 1.01), t, golpe(t, to, .018)+golpe(t, tc, .02)+golpe(t, te, .025))
    return f
def _peli():
    d = os.path.join(BUILD, 'ducha_peli'); f = lambda q: sorted(x for x in os.listdir(d) if x.startswith(q)) if os.path.isdir(d) else []
    A = f('a')+f('r')+f('b')
    if not A: return mat('peli0', '#FFC94D', .8, emis=.6), lambda c, k: None
    m = mat_img('pelid', os.path.join(d, A[0]), emis=.55); nd = next(q for q in m.node_tree.nodes if q.type == 'TEX_IMAGE'); I = {q: [bpy.data.images.load(os.path.join(d, x)) for x in f(q)] for q in 'arb'}
    def pon(c, k): L = I[c]; nd.image = L[int(np.clip(k, 0, .999)*len(L))]
    return m, pon
def pp3(D, w):
    global C; C = Cam(30, 8, 700); m_, pon = _peli(); G = dormitorio(lampara=.35); G['techo'].hide_render = True; n = nico(); [setattr(o, 'hide_render', True) for o in list(bpy.data.objects) if o.name.startswith('caja') and abs(abs(o.location.x)-1.72) < .01]; pa = vacio((0, .95, 2.20)); pa.rotation_euler = (np.radians(8), 0, 0); caja((0, .03, 0), (1.42, .03, 1.08), mat('marcop2', '#FFF6E6', .7, emis=.15), pa, .01); plano((0, 0, 0), 1.32, .99, m_, pa); caja((0, .02, .57), (1.52, .07, .07), mat('madera_d', '#B87B4C', .7, ruido=.14), pa, .02); caja((0, 1.30, 2.6), (4.6, .1, 1.6), mat('pared_d', '#3B568F', .95, ruido=.05, escala=2), None, 0); c = Cerebrito(.95); m = mando(); l = luz((0, -.9, 2.0), (0, .4, .7), 30, .8, '#FFE0A8', sombra=False); t1, t2, t3 = w('escena', .2), w('pudiera', .45), w('final', .75); O = Onom(C, '¡CLIC!', 800, 860, 74, t1, .42, '#FFF7E8', '#F0383A', 8); O2 = Onom(C, '¡CLIC!', 780, 860, 74, t3-.12, .5, '#2B2340', '#FFD84A', -7)
    def f(t):
        if t < t1: pon('a', t/t1)
        elif t < t2: pon('r', ((t-t1)*3) % 1)
        elif t < t3-.1: pon('b', (t-t2)/(t3-.1-t2))
        elif t < t3+.22: pon('r', ((t-t3)*4) % 1)
        else: pon('a', .75+.25*(t-t3)/(D-t3))
        k = E(t, t2, t2+.2)*(1-E(t, t3-.1, t3+.05)); p = pulso(t, t1-.08, .2)+pulso(t, t3-.2, .2); l.data.energy = 26+8*np.sin(t*23)*np.sin(t*7); cama(n, t, 42, (20, 0, 6), x=-.26, manoI=(.30, -.30, .50+.2*k), manoD=(-.30, -.30, .50+.2*k), cara=c_(dic(dict(PENA, gz=.9), dict(FELIZ, open=.08), k), t, 1, gz=.95, lid=0)); G['manta'].pon(.0, x=-.26, cuerpo=.8); c.posa(pos=(.42, .16, .54), giro=-10, cuerpo=(-10, 5*np.sin(5*t), 0), manoD=(-.28, -.22, .34+.10*p), manoI=(.34, -.10, .26), cara=c_(PICARO, t, 2, gz=.8, gx=-.1, open=.05*p)); pone(m, Matrix.Translation(c.mano('D', -.06)), (0, -.02, .03), (55, 0, 12)); m.scale = (1.35,)*3; C.pon((-.24+.08*t, -3.25+.12*E(t, 0, D), 1.30), (.03, .2, 1.58), t)
    return f
def _espejo():
    bano(); P5._cort(); n = nico(); po = mat('porce', '#FFFFFF', .2); f_ = lambda q: np.maximum(smax(elip(q, (0, 0, .10), (.46, .30, .17)), q[..., 2]-.14, .03), -smax(elip(q, (0, 0, .14), (.36, .21, .12)), -q[..., 2]+.05, .02)); o = esculpe('lavabo', f_, (-.55, -.4, -.12), (.55, .4, .2), .016, po); o.location = (0, -1.78, .62); cil((0, -1.78, .28), .10, .58, po); cr = mat('cromo', '#DDE6EE', .15, metal=.9); cil((0, -2.02, .80), .022, .16, cr); ch = Champu(); p = pato()
    ce = vacio(); cil((0, 0, 0), .014, .34, mat('cepi', '#3E9FE0', .4), ce); caja((0, -.025, .15), (.035, .045, .07), mat('blanco_s', '#FFFBF2', .7), ce, .008); return n, ch, p, ce
def pp4(D, w):
    global C; C = Cam(38, 5.6); n, ch, p, ce = _espejo(); ch.posa((-.36, -1.86, .75), (0, 0, 10), .95, gx=.4, gz=.6, ab=0); p.location = (.36, -1.84, .75); p.rotation_euler = (0, 0, np.radians(-20)); p.scale = (1.25,)*3; O = Onom(C, 'EJEM, EJEM', 540, 345, 88, .10, D, '#FFF7E8', '#2F8C8A', -3)
    def f(t):
        s = pulso(t % .3, 0, .22); n.posa(pos=(0, -1.0, 0), cab=(6-10*s, 0, 0), pecho=(4, 0, 0), cara=c_(dict(SERIO, brol=-8, lid=.5, w=.05), 0, 0, open=.05*s), manoI=(.14, -.42, .98), dedI=(-.6, -.2, .7), palI=(-.3, 1, 0), manoD=(-.18, -.34, .92+.04*s), dedD=(.7, -.2, .7), palD=(.2, 1, 0), **PIE); m = AS(n.mano('I', .08, .06)); ce.location = (0, 0, -4); C.pon((.05, -3.95+.25*E(t, 0, D), 1.36), (0, -1., 1.17), t)
    return f
def pp5(D, w):
    global C; C = Cam(40, 5.6); n, ch, p, ce = _espejo(); tn = w('no', .4); tc = w('callado', .65); O = Onom(C, '¡TOMA!', 270, 370, 100, .30, .5, '#FFF7E8', '#F0383A', -8); O2 = Onom(C, '¡Y ESO!', 780, 370, 88, tn-.05, .45, '#2B2340', '#FFD84A', 8); O3 = Onom(C, '¡OLÉ!', 300, 390, 110, tc+.10, D, '#FFF7E8', '#6C5BB0', -6); cf = confeti(26, 9)
    def f(t):
        a = R(t, .22, .2, 1.6)*(1-E(t, tn-.25, tn-.1)); b = R(t, tn-.08, .2, 1.6)*(1-E(t, tc-.2, tc-.05)); k = R(t, tc, .25, 1.5); K = min(k, 1); bo = abs(np.sin(13*t)); I = AS((.30, -.26, .86))+AS((.14, -.32, .20))*a+AS((.12, .02, .30))*k; J = AS((-.30, -.26, .86))+AS((-.14, -.32, .20))*b+AS((-.02, -.02, -.14))*k
        n.posa(pos=(0, -1.0, .07*pulso(t, tc, .25)), giro=-16*a+16*b, pecho=(4, 0, 0), cab=(-4*K, 10*a-10*b, 0), cara=c_(dic(dict(PICARO, brol=-18, open=.04+.07*bo, w=.10), dict(PICARO, open=0, guino=1., w=.11, brol=-10), K), t, 1, guino=.95*K), manoI=tuple(I), dedI=(.25*a, -1, .25) if k < .4 else (.1, -.2, 1), palI=(-1, 0, 0), manoD=tuple(J), dedD=(-.25*b, -1, .25), palD=(1, 0, 0), **PIE); m = AS(n.mano('I', .08, .05)); suelta(ce, tuple(m+(0, -.05, .06)), (40-30*K, 20, 0), 1.2)
        ch.posa((-.36, -1.86, .75+.06*pulso(t, tc+.1, .25)), (0, 6*np.sin(12*t)*K, 10), .95, gx=.4, gz=.7, ab=.1+.7*K, sube=K, ceja=-8); p.location = (.36, -1.84, .75+.06*pulso(t, tc+.2, .25)); p.rotation_euler = (0, 0, np.radians(-20)); p.scale = (1.25,)*3; lanza(cf, t, tc+.05, (0, -1.5, 1.7), .9, .8); C.pon((.10*a-.10*b, -4.15+.2*E(t, 0, D), 1.36), (0, -1., 1.17), t, golpe(t, .3, .012)+golpe(t, tn, .012)+golpe(t, tc, .015))
    return f
# ---------- el cuerpo se lo cree ----------
def pk1(D, w):
    global C; C = Cam(37, 6.3); _salon(); sofa((.42, .15, 0)); n = nico(); c = Cerebrito(1.05); tz = vacio(); torno((0, 0, 0), [(.04, 0), (.06, .02), (.062, .11), (.052, .11), (.05, .02)], mat('taza#FF7F66', '#FF7F66', .5), tz); pu = torno((-.52, -1.55, 0), [(.42, 0), (.42, .36)], mat('puf', '#FFC94D', .9, ruido=.05)); q = vacio((-.86+.02, -1.75, .36)); caja((0, 0, .14), (.36, .28, .28), mat('maq', '#6C93B8', .5, ruido=.03), q, .03); H = vacio((0, 0, .27), q); cil((0, 0, .19), .02, .38, mat('laton', '#E2B04A', .3, metal=.7), H, n=14); bola((0, 0, .40), .06, mat('guante', '#F0383A', .35), H, n=18)
    q.location = (-.24, -1.80, .36); caja((0, -.15, .14), (.33, .02, .13), mat('etiq', '#FFF7E8', .7), q, .006); texto('ALARMA', (0, -.165, .14), .068, mat('ptx', '#C23B2E', .8), q, .002, 0); si = vacio((.42, .30, 2.05)); bola((0, 0, 0), (.13, .13, .14), mat('sire', '#FF3A2E', .3, emis=1.6), si); cil((0, 0, -.12), .15, .06, mat('neg', '#2B2340', .6), si); ro = luz((.42, -1.2, 2.2), (.42, 0, 1.), 0, .5, '#FF2A20', sombra=False); ts = w('serio', .77)-.05; O = Onom(C, '¡NIIINO, NIIINO!', 420, 335, 58, ts+.06, D, '#FFF7E8', '#2B3A8E', 3, tiem=1.5); pal = w('cuerpo', .45); O2 = Onom(C, '¡JE, JE!', 330, 690, 72, .95, .75, '#2B2340', '#FFD84A', -6)
    def f(t):
        k = E(t, ts-.10, ts+.03); a = E(t, pal-.1, pal+.2); s = E(t, ts, ts+.12); H.rotation_euler = (0, np.radians(-34+80*k+4*np.sin(24*t)*pulso(t, .95, .75)), 0); b = bool(int((t-ts)*9) % 2 == 0); ro.data.energy = 60*s*b; si.scale = (max(1e-3, R(t, ts, .18, 2)),)*3; x = .012*np.sin(55*t)*s; n.posa(pos=(.42+x, .17, 0), **{**SOFA, 'hip': (0, .02, .11+.10*pulso(t, ts, .25))}, cab=(-4*(1-s), 6*(1-s), -10*(1-s)), cara=c_(dic(dict(DUERME, lid=.6, low=.3, w=.08, smile=1.), dict(SUSTO, open=.07, w=.07), s), 0, 0, gx=-.4*(1-s)), manoI=(.22, -.34, .80+.12*s), dedI=(-.6, -.4, .4), palI=(-.8, .3, 0), manoD=(-.30, -.22, .66+.3*s)); m = AS(n.mano('I', .09, .06)); suelta(tz, tuple(m+(-.02, -.03, -.05)), (10*np.sin(50*t)*s, 0, 0), 1.2)
        h = AS(H.matrix_world@Vector((0, 0, .40))); h = AS((-.24, -1.80, .63))+.40*AS((np.sin(np.radians(-34+80*k)), 0, np.cos(np.radians(-34+80*k)))); P0 = AS((-.66, -1.52, .36)); m2 = (h-P0)/1.05; g = E(t, .35, .7); c.posa(pos=tuple(P0+(0, 0, .04*pulso(t, ts, .2)+.035*abs(np.sin(17*t))*pulso(t, .95, .75))), giro=0, cuerpo=(0, 8*g+10*k, 0), manoI=tuple(AS((.36, -.10, .24))*(1-g)+AS((min(m2[0]-.02, .52), m2[1]-.02, m2[2]))*g), manoD=(-.34, -.10, .22+.12*k), cara=c_(dic(PICARO, FELIZ, k), t, 1, gx=P(t, (.2, .9), (.4, .4), (ts, .9)), gz=.2)); C.pon((-.05, -5.25+.50*E(t, 0, D), 1.36), (-.12, -.7, 1.13), t, .008*s+golpe(t, ts, .02))
    return f
def _enfado(k0=0):
    _salon(); sofa((0, .75, 0)); n = nico(); ro = solo(luz((.3, -2.2, 1.6), (0, -.6, 1.2), 0, .8, '#FF2A20', sombra=False), [n.obj]+n.cara.objs); return n, ro
def pk2(D, w):
    global C; C = Cam(44, 5.0); n, ro = _enfado(); B = Barra(C); V = vapor(12, '#CFC8E0')
    def f(t):
        k = E(t, .05, .5); ro.data.energy = 70*k; B.pon(.15+.38*R(t, .10, .4, 1.4), .6*k, R(t, .0, .15, 1)*1. if t > 0 else .01); tr = .008*np.sin(60*t)*k; n.posa(pos=(.10+tr, -.70, 0), cab=(6*k, 0, 0), pecho=(6, 0, 0), cara=c_(dic(SERIO, dict(MOSCA, brol=-26, w=.09, open=.035, smile=-.6, bz=-.3), k), 0, 0), manoI=(.32, -.26, .74), dedI=(-.9, -.3, .1), palI=(0, 1, 0), manoD=(-.32, -.26, .74), dedD=(.9, -.3, .1), palD=(0, 1, 0), **PIE); echa(V, t, (.10, -.66, 1.34), k, 1.); [setattr(o, 'location', (o.location.x+(.36 if o.location.x > .1 else -.36), o.location.y, o.location.z)) for o in V]; C.pon((.05, -3.35+.55*E(t, 0, D), 1.36), (.02, -.7, 1.24), t, .010*k)
    return f
def pk3(D, w):
    global C; C = Cam(38, 5.6); n, ro = _enfado(); B = Barra(C); h = corazon(mat('corE', '#FF4D5E', .4, emis=.45), .46); tb = [.06+.30*i for i in range(12)]; O = [Onom(C, 'BUM', x, y, 78, .06+.60*i, .34, '#FFF7E8', c, r) for i, (x, y, c, r) in enumerate(((790, 520, '#F0383A', 8), (800, 900, '#8E1F32', -7), (790, 520, '#F0383A', 8)))]; tc = w('corazón', .4)
    def f(t):
        p = max(max(0, 1-abs(t-a-.05)/.10) for a in tb); g = E(t, .0, tc+.2); ro.data.energy = 60+50*p; B.pon(.53+.17*g+.03*p, .6); n.posa(pos=(.10, -.70, 0), pecho=(-5*p, 0, 0), hip=(0, .03*p, 0), cab=(12-6*p, 0, 0), cara=c_(dict(SUSTO, open=.05+.03*p, w=.07, brol=-4), 0, 0, gz=-.9), manoI=(.44, -.18, .86+.05*p), dedI=(.6, -.4, .6), palI=(0, -1, 0), manoD=(-.44, -.18, .86+.05*p), dedD=(-.6, -.4, .6), palD=(0, -1, 0), **PIE); suelta(h, (.10, -1.10-.45*p*g-.06, .70), (90, 0, 4*np.sin(9*t)), (.55+.40*g)*(1+.35*p)); C.pon((.05, -4.0+.35*E(t, 0, D), 1.24), (.02, -.75, 1.04), t, .014*p)
    return f
def pk4(D, w):
    global C; C = Cam(38, 5.0); _salon(); m = rival(); mesa((0, -1.0, 0), False, '#FFF4E0'); silla((0, -.42, 0), 0, '#C98B54'); pl = comida((-.02, -1.22, .60)); luz((.5, -2.4, 1.4), (0, -.5, 1.1), 26, .6, '#FFC27A', sombra=False); te = vacio(); cr = mat('cromo', '#DDE6EE', .15, metal=.9); cil((0, 0, .06), .008, .15, cr, te, n=10); caja((0, 0, -.03), (.035, .008, .05), cr, te, .004); al = bola((0, 0, 0), .028, mat('albo', '#A5432E', .6), n=14); se = caja((0, 0, 0), (.20, .03, .20), mat('servi', '#FFFFFF', .95), None, .012, (0, 45, 0)); no = []
    for i in range(3): g = vacio(); q = mat('nota%d' % i, ['#6C5BB0', '#F0383A', '#2F8C8A'][i], .6, emis=.2); bola((0, 0, 0), (.045, .02, .034), q, g, (0, -18, 0), 14); cil((.038, 0, .085), .009, .17, q, g, n=8); caja((.062, 0, .155), (.055, .014, .03), q, g, .004, (0, 25, 0)); no.append(g)
    O = Onom(C, 'ÑAM...', 780, 760, 70, D-.95, .8, '#2B2340', '#A9E3CF', 6)
    def f(t):
        a = P(t, (.35, 0), (.95, 1), (1.30, 1), (1.8, 0)); mas = t > 1.25; s = np.sin(3.2*t); mI = AS((.20, -.42, .74))*(1-a)+AS((.12, -.40, 1.05))*a; m.posa(pos=(0, -.40, 0), **SIT, cab=(4*(1-a), 5*s, 0), cara=c_(dict(smile=1., w=.075, lid=.35, low=.3, bz=.35), 0, 0, lid=.35+.65*E(t, 1.2, 1.45), open=.07*pulso(t, .7, .6)+.018*abs(np.sin(9*t))*mas), manoI=tuple(mI), dedI=(-.7, -.3, .5), palI=(-.2, .9, 0), manoD=(-.24, -.42, .67), dedD=(.3, -1, 0), palD=(0, 0, -1)); h = AS(m.mano('I', .09, .05)); suelta(te, tuple(h+(-.03, -.03, .01)), (0, -70+20*a, 0), 1.3); q = h+(-.13, -.03, .05); al.location = tuple(q) if t < 1.22 else (0, 0, -3); suelta(se, (0, -.735, .80), (12, 45, 0))
        for i, o in enumerate(no): u = (t*.42+i*.33) % 1; suelta(o, ((-1)**i*(.42+.12*u), -.8, 1.30+.62*u), (0, 12*np.sin(5*u+i), 0), max(1e-3, np.sin(np.pi*u))*1.15)
        C.pon((.22-.16*t/D, -4.1+.35*t/D, 1.36), (0, -.7, 1.08), t)
    return f
def pk5(D, w):
    global C; C = Cam(37, 5.6); n, pon = _ducha(); B = Barra(C, 212, 1030, 480); ro = solo(luz((.3, -2.2, 1.7), (0, .3, 1.4), 0, .8, '#FF2A20', sombra=False), [n.obj]+n.cara.objs); V = vapor(16); T = [w('más', .1), w('repites', .28), w('más', .5)+.94, w('enfadas', .6)]; T[2] = T[3]-.31; te = T[3]+.35; fr = [(bola((0, 0, 0), .035+.02*(i % 4), mat('espuma', '#FFFFFF', .6, emis=.10), n=12), *np.random.default_rng(i).normal(size=3)) for i in range(26)]; O = Onom(C, '¡PUUUM!', 640, 375, 122, te, D, '#FFF7E8', '#F0383A', -5); r_ = [Onom(C, 'GRRR', 800, 560+90*i, 62, T[i], .35, '#FFF7E8', '#8E1F32', 7*(-1)**i) for i in range(3)]
    def f(t):
        k = .55+.10*sum(R(t, q, .18, 1.6) for q in T)+.05*E(t, te-.15, te); k = min(k, 1.0); q = (k-.55)/.45; b = t > te; s = np.sin(17*t); ro.data.energy = 40+130*q; B.pon(k, .3+1.2*q, 1+.25*pulso(t, te, .2)); tr = .010*q*np.sin(63*t); pon(t*(1+q), giro=0, pecho=(6+3*s*q, 0, 0), cab=(4+8*tr*50*0-10*b, 0, 3*s*q), hip=(tr, 0, 0), cara=c_(dic(MOSCA, dict(IRA, brol=-28, bz=-.3, lid=.0), min(1, q*1.3)), 0, 0, open=.02+.13*q*(.8+.2*s) if not b else .16, gz=-.1), manoI=(.32, -.28, 1.0+.12*q), dedI=(-.9, -.2, .3), palI=(0, 1, 0), manoD=(-.32, -.28, 1.0+.12*q), dedD=(.9, -.2, .3), palD=(0, 1, 0)); echa(V, t, (.12, .26, 1.45), q*1.1, 1.1, 2.2)
        for o, x, y, z in fr: u = t-te; o.location = (.12+.22*np.sign(x)*0+x*1.5*u, .0-.3*abs(y)*u, 1.85+(1.2+.8*z)*u-2.2*u*u) if u > 0 else (0, 0, -3)
        C.pon((-.04, -3.25+.45*lin(t, 0, te)-.35*E(t, te, te+.15), 1.62), (-.02, .3, 1.46), t, .010*q+golpe(t, te, .05, 6))
    return f
# ---------- que hacer ----------
def pq1(D, w):
    global C; C = Cam(40, 5.6); _salon(); n = nico(); c = Cerebrito(.95); torno((.46, -.95, 0), [(.26, 0), (.26, .62)], mat('puf', '#FFC94D', .9, ruido=.05)); O = Onom(C, '¿¿??', 540, 360, 120, .06, D, '#FFF7E8', '#6C5BB0', 5)
    def f(t): k = R(t, .08, .22, 1.8); q = HOM(k); n.posa(pos=(-.34, -1.0, 0), giro=10, hip=(0, 0, .02*k), cab=(0, -10*k, 10*(1-k)), cara=c_(dict(CORTE, bz=.9), 0, 0, gx=.7*(1-k)), **PIE, **q); c.posa(pos=(.46, -.95, .62), giro=-8, cuerpo=(0, 8*k, 0), manoI=(.40, -.10, .22+.16*k), manoD=(-.40, -.10, .22+.16*k), cara=c_(dict(CORTE, bz=.9, brol=18), 0, 0, gx=-.7*(1-k))); C.pon((.06, -4.85+.25*E(t, 0, D), 1.3), (.09, -1, 1.18), t)
    return f
def pq2(D, w):
    global C; C = Cam(36, 6.3); G = PLV._dorm2(calido=.7, lamp=1.); n = nico(); h = vacio((.0, -1.62, .74)); h.rotation_euler = (np.radians(-6), 0, 0); caja((0, .02, .0), (1.08, .04, .60), mat('tapal', '#F0726A', .8), h, .02); caja((0, -.005, 0), (1.00, .03, .54), mat('pagina', '#FFF4DF', .9, emis=.15), h, .01); [caja((0, -.022, .11-.17*i), (.90, .004, .006), mat('renglon', '#9FB2D6', .8), h, .001) for i in range(3)]; L1, L2 = 'Me dolió que no', 'me escucharas.'; tx = lambda s, z: [texto(s[:i], (-.45, -.026, z), .118, mat('tinta', '#2B3A8E', .8), h, .0015, 0, alin='LEFT') for i in range(len(s)+1)]; A, B_ = tx(L1, .165), tx(L2, -.005); bpy.context.view_layer.update(); an = [[o.dimensions.x for o in Q] for Q in (A, B_)]; la = vacio(); cil((0, 0, .24), .028, .40, mat('lapiz', '#FFC94D', .6), la); torno((0, 0, 0), [(.004, 0), (.028, .05)], mat('madera_e', '#C98F5A', .65, ruido=.12), la); cil((0, 0, .46), .029, .05, mat('ptx3', '#FF9FB0', .8), la); t0, t1 = .22, w('molestó', .68)+.18; sm = corazon(mat('corE', '#FF4D5E', .4, emis=.45), .12)
    def f(t):
        c = int((len(L1)+len(L2))*lin(t, t0, t1)); a, b = min(c, len(L1)), max(0, c-len(L1)); [setattr(o, 'hide_render', i != a) for i, o in enumerate(A)]; [setattr(o, 'hide_render', i != b) for i, o in enumerate(B_)]; e = E(t, t1, t1+.3); x, z = (-.45+an[0][a]+.02, .13) if b == 0 else (-.45+an[1][b]+.02, -.04); X = h.matrix_world@Vector((x, -.05, z+.02*np.sin(45*t)*(1-e))); suelta(la, tuple(AS(X)+AS((.18, 0, .1))*e), (-12, 28, 0)); cama(n, t, 46, (26-14*e, 3*np.sin(3*t), 0), x=0, manoI=(.30, -.40, .66), manoD=(-.30, -.40, .66), cara=c_(dic(dict(smile=-.1, w=.045, brol=4, gz=-.9), dict(SONRIE, brol=8), e), t, 1, gz=-.9*(1-e), gx=.4*np.sin(2.2*t)*(1-e))); G['manta'].pon(-.02); suelta(sm, tuple(AS(h.matrix_world@Vector((.38, -.04, -.17)))), (84, 0, 8), max(1e-3, R(t, t1+.02, .25, 2)))
        C.pon((.05-.05*t/D, -4.0+.25*E(t, 0, D), 1.55), (0, -.6, .99), t, foco=2.65)
    return f
def pq3(D, w):
    global C; C = Cam(35, 6.3); _salon(); n = nico(); T = [w('hablarlo', .4)-.05, w('soltarlo', .64)-.05]; pe = []
    for x, s, c in ((-.47, 'HABLARLO', '#4E9FE0'), (.47, 'SOLTARLO', '#FF7FA0')): g = vacio((x, -1.5, 0)); torno((0, 0, -.6), [(.30, -.2), (.30, .60)], mat('ped'+c, c, .6), g); torno((0, 0, -.01), [(.33, 0), (.33, .05)], mat('blanco_s', '#FFFBF2', .7), g); caja((0, -.32, -.17), (.74, .04, .20), mat('blanco_s', '#FFFBF2', .7), g, .03); texto(s, (0, -.345, -.17), .106, mat('txev', '#2B2340', .8), g, .003, 0); pe.append(g)
    te = vacio(); b1 = bocadillo('HOLA', .115, '#FFFFFF', '#2B2340', -1); b1.parent = te; gl = vacio(); bola((0, 0, .25), (.19, .19, .23), mat('globo', '#FF4D67', .25, emis=.1), gl); torno((0, 0, 0), [(.03, 0), (.005, .035)], mat('globo', '#FF4D67', .25, emis=.1), gl, 14); cil((0, 0, -.16), .005, .32, mat('neg', '#2B2340', .6), gl, n=6); O = Onom(C, '¡POP!', 270, 480, 84, T[0], .45, '#2B2340', '#FFD84A', -8); O2 = Onom(C, '¡POP!', 800, 420, 84, T[1], .5, '#FFF7E8', '#6C5BB0', 8)
    def f(t):
        for g, q in zip(pe, T): g.location.z = -.05+.79*R(t, q-.12, .25, 1.4)
        k0, k1 = R(t, T[0], .25, 1.6), R(t, T[1], .25, 1.6); suelta(te, (-.47, -1.5, 1.06+.03*np.sin(6*t)), (0, 4*np.sin(5*t), 0), max(k0, 1e-3)); suelta(gl, (.47, -1.5, 1.12+.05*np.sin(3*t)+.0*k1), (0, 6*np.sin(3*t), 0), max(k1, 1e-3)*1.05); m = P(t, (T[0]-.1, 0), (T[0]+.1, -1), (T[1]-.1, -1), (T[1]+.1, 1), (D-.35, 1), (D-.15, 0)); a = E(t, .1, .4); n.posa(pos=(0, -.55, .0), giro=0, cab=(2, 6*m, 26*m), cara=c_(dict(smile=.1, w=.05, bz=.5, bzp=.6), t, 1, gx=.75*m, gz=-.1), manoI=(.12, -.36, .92*a+.5*(1-a)), dedI=(-.5, -.2, .9), palI=(0, 1, 0), codoI=(.5, .1, -1), manoD=(-.10, -.32, .72), dedD=(1, -.2, .1), palD=(0, 1, 0), **PIE); C.pon((0, -5.2+.2*E(t, 0, D), 1.48), (0, -1., 1.20), t)
    return f
def pq4(D, w):
    global C; C = Cam(39, 5.6); _salon(); sofa((0, -.45, 0), '#5B8FC0', '#7DAEDB'); n = nico(); m = rival(); tz = []; tc = w('calma', .66)
    for c in ('#FF7F66', '#FFC94D'): g = vacio(); torno((0, 0, 0), [(.04, 0), (.06, .02), (.062, .11), (.052, .11), (.05, .02)], mat('taza'+c, c, .5), g); tz.append(g)
    V = vapor(4); co = [corazon(mat('corz%d' % i, c, .45, emis=.3), .11) for i, c in enumerate(('#FF4D67', '#FFC24B', '#FF8FB0'))]; O = Onom(C, '¡CLIN!', 540, 345, 72, tc+.10, .5, '#2B2340', '#FFD84A', 0)
    def f(t):
        k = E(t, tc-.2, tc+.08); r = 1-E(t, tc+.35, tc+.6)*.5; re = np.sin(2.5*t); X = AS((.0, -.98, 1.0)); s = {**SOFA}; n.posa(pos=(-.42, -.43, 0), giro=26, **s, squash=1+.012*re, cab=(-2, 4*np.sin(2.5*t), 8), cara=c_(dict(SONRIE, open=0), t, 1, gx=.6, open=(.02+.045*abs(np.sin(10*t)))*(t < tc-.1)), manoI=tuple(AS((.26, -.36, .82))*(1-k*r)+AS((.28, -.52, .98))*k*r), dedI=(-.5, -.6, .4), palI=(-.8, .4, 0), manoD=(-.26, -.30, .66+.05*re*(t < tc))); m.posa(pos=(.42, -.43, 0), giro=-26, **s, cab=(2, -5*k, -8), cara=c_(dic(dict(smile=.2, w=.06, bz=.4), SONRIE, k), t, 3, gx=-.6), manoD=tuple(AS((-.26, -.36, .80))*(1-k*r)+AS((-.28, -.52, .92))*k*r), dedD=(.5, -.6, .4), palD=(.8, .4, 0), manoI=(.26, -.30, .66))
        for g, h in ((tz[0], n.mano('I', .09, .06)), (tz[1], m.mano('D', .09, .06))): suelta(g, tuple(AS(h)+(0, -.03, -.05)), (0, 0, 0), 1.15)
        for i, o in enumerate(V): u = (t*.6+i/4) % 1; p = AS(tz[i % 2].matrix_world.translation); o.location = tuple(p+(.02*np.sin(6*u+i), 0, .14+.22*u)); o.scale = (max(1e-4, .030*np.sin(np.pi*u)),)*3
        for i, o in enumerate(co): u = max(0, t-tc-.06-.09*i); suelta(o, ((i-1)*.16*(1+u), -1.0, 1.40+.45*u), (90, 0, 14*np.sin(5*u+i)), max(1e-3, min(1, u*6)))
        C.pon((.06-.08*t/D, -4.35+.35*E(t, 0, D), 1.34), (0, -.5, 1.12), t)
    return f
def pq5(D, w):
    global C; C = Cam(36, 6.3); _salon(); sofa((.0, .55, 0)); n = nico(); c = Cerebrito(1.0); tl = w('levántate', .13); tm = w('ocupe', .55); CO = ['#F0383A', '#FFF7E8', '#4E9FE0', '#FFC94D']; bf = [mat('buf%d' % i, k, .95, ruido=.12, escala=40) for i, k in enumerate(CO)]; NS = 34; se = [caja((0, 0, 0), (.27, .055, .10), bf[(i//2) % 4], None, .022) for i in range(NS)]; ag = [vacio() for _ in (0, 1)]; [(cil((0, 0, .10), .010, .42, mat('aguja', '#8B5BD8', .4), g, n=10), bola((0, 0, .32), .024, mat('aguja', '#8B5BD8', .4), g, n=12)) for g in ag]; an = []
    for i in range(4): bpy.ops.mesh.primitive_torus_add(major_radius=.275, minor_radius=.045, major_segments=40); o = bpy.context.object; o.data.materials.append(bf[i % 4]); o.scale = (1, .92, 1.1); util.bpy.ops.object.shade_smooth(); an.append(o)
    ov = bola((0, 0, 0), .15, bf[2], n=24); O = Onom(C, '¡HOP!', 790, 480, 92, tl, .45, '#FFF7E8', '#4E9FE0', -8); O2 = Onom(C, 'TRIC, TRAC', 640, 340, 80, tm-.55, .85, '#2B2340', '#FFD84A', 4); X0 = AS((-.22, -.80, 0))
    def f(t):
        u = E(t, tl-.05, tl+.18); g = lin(t, tl+.25, D-.15); s = np.sin(30*t)*(t > tl+.25); j = .10*pulso(t, tl, .3); n.posa(pos=(-.22, .55*(1-u)-.80*u, j), giro=8*u, **(SOFA if u < .5 else dict(hip=(0, 0, 0), **PIE)), cab=(8*u, 3*s*.5, 0), cara=c_(dic(dict(MOSCA, brol=-6), dict(SONRIE, open=.0, bz=.5), E(t, tl, tl+.4)), t, 1, gz=-.7*u, gx=.1), manoI=(.17, -.38+.02*s, .80), dedI=(-.7, -.6, .3), palI=(-.2, .6, -.6), manoD=(-.17, -.38-.02*s, .80), dedD=(.7, -.6, .3), palD=(.2, .6, -.6)); I, J = AS(n.mano('I', .08, .05)), AS(n.mano('D', .08, .05)); suelta(ag[0], tuple(I+(-.02, -.05, 0)), (20+8*s, -58, 0), 1.); suelta(ag[1], tuple(J+(.02, -.05, 0)), (20-8*s, 58, 0), 1.); M = (I+J)/2+(0, -.09, -.03)
        num = 2+(NS-2)*g if t > tl+.2 else 0
        for i, o in enumerate(se):      # baja desde las agujas y se tiende por el suelo hacia Cerebrito
            q = i*.092; H = M[2]-.05
            if i > num: o.location = (0, 0, -3); continue
            if q < H: p = (M[0], M[1], M[2]-q); r = (0, 4*np.sin(5*t+i*.4), 0)
            else: v = q-H; p = (M[0]+v*.62*np.cos(.3), M[1]-.05-.10*np.sin(v*3.2), .05+.008*(i % 2)); r = (88, 0, 0) if False else (0, 90, 25*np.cos(v*3.2))
            suelta(o, p, r, 1.)
        P0 = AS((.56, -1.10, .02)); k = E(t, tm-.3, tm); c.posa(pos=tuple(P0), giro=-16, cuerpo=(0, 5*np.sin(6*t), 0), manoI=(.36, -.08, .22+.10*k), manoD=(-.36, -.08, .22+.10*k), cara=c_(dic(SUSTO, FELIZ, E(t, tm, tm+.3)), t, 2, gx=-.4, gz=.2*k)); [pone(o, c.M['cab'], (0, 0, .10+.075*i-.0), (0, 0, 0)) or setattr(o, 'scale', (max(1e-3, R(t, tm-.35+.16*i, .2, 1.4))*(1.02-.03*i), max(1e-3, R(t, tm-.35+.16*i, .2, 1.4))*.95, 1.)) for i, o in enumerate(an[:2])]; [setattr(o, 'location', (0, 0, -4)) for o in an[2:]]; ov.location = (.95, -1.7, .15); ov.rotation_euler = (0, 9*t, 0); C.pon((.10, -4.75+.35*E(t, 0, D), 1.32), (.08, -.8, 1.02), t, golpe(t, tl+.15, .015))
    return f
# ---------- final ----------
def pz1(D, w):
    global C; C = Cam(37, 5.6); G = sala(True); mundo('#4A3A9A', .8); n = nico(); c = Cerebrito(1.0); g = vacio((0, -1.0, 3.22)); cil((0, 0, -.45), .010, .9, mat('neg', '#2B2340', .6), g, n=8); torno((0, 0, -1.08), [(.34, 0), (.10, .20), (.04, .24)], mat('lampi', '#2F8C6A', .4), g); bola((0, 0, -1.06), .085, mat('bombi', '#FFF1C8', .5, emis=4), g, n=16); L = luz((0, -1.4, 2.3), (0, -1.1, 0), 95, .25, '#FFE3B0', 'SPOT', 120); luz((.6, -4.2, 1.5), (0, -1, 1.1), 75, 1.4, '#FFE6CC', sombra=False); luz((0, 2.5, 2.6), (0, -1, 1.1), 110, 1.5, '#8A74E8', sombra=False); lu = vacio(); bpy.ops.mesh.primitive_torus_add(major_radius=.17, minor_radius=.022, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.parent = lu; o.data.materials.append(mat('laton', '#E2B04A', .3, metal=.7)); cil((0, 0, -.30), .025, .24, mat('madera_e', '#C98F5A', .65, ruido=.12), lu); cil((0, 0, 0), .165, .006, mat('lupav', '#CFF2FF', .05, alfa=.18, emis=.1), lu, rot=(90, 0, 0)); caja((0, -1.35, .60), (1.7, .5, .06), mat('madera_e', '#C98F5A', .65, ruido=.12), None, .02); caja((0, -1.35, .30), (1.55, .4, .56), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .02); tq = w('quién', .28); tn = w('sin', .6); O = Onom(C, '¡CONFIESA!', 540, 340, 92, w('confiesa', .06), tq-.15, '#FFF7E8', '#F0383A', -4); O2 = Onom(C, '¿¿QUIÉN??', 540, 340, 92, tq+.02, .85, '#2B2340', '#FFD84A', 4); O3 = Onom(C, '¡JE, JE!', 250, 420, 72, tn+.1, .8, '#FFF7E8', '#6C5BB0', -7); no = vacio(); caja((0, 0, 0), (.24, .02, .30), mat('etiq', '#FFF7E8', .7), no, .01); [caja((0, -.013, .08-.06*i), (.17, .004, .012), mat('renglon', '#9FB2D6', .8), no, .001) for i in range(4)]
    def f(t):
        a = 14*np.cos(3.4*t)*np.exp(-.35*t); g.rotation_euler = (0, np.radians(a), 0); L.location.x = -1.08*np.sin(np.radians(a)); k = R(t, tq-.10, .22, 1.4); K = min(max(k, 0), 1); e = E(t, tn-.1, tn+.2); n.posa(pos=(-.36, -.80, 0), giro=6, pecho=(12*K, 0, 0), cab=(-6*K, 8*e, 0), cara=c_(dic(dic(MOSCA, dict(MOSCA, open=.05, bzp=1.4), K), dict(PICARO, open=0), e), t, 1, gz=-.0), manoI=(.26, -.40, .78), dedI=(-.4, -1, .1), palI=(0, 0, -1), manoD=tuple(AS((-.28, -.38, .74))*(1-K)+AS((-.24, -.62, 1.02))*K), dedD=(.12, -1, .08), palD=(0, 0, -1), **PIE)
        X = AS((.44, -1.35, .63)); c.posa(pos=tuple(X+(0, 0, .03*abs(np.sin(8*t)))), giro=-8, cuerpo=(10*K, 5*np.sin(4*t), 0), manoI=(.36, -.08, .26), manoD=(-.16, -.40, .26), cara=c_(dic(PICARO, FELIZ, e), t, 2, pup=1.1)); M = c.M['cab']; lu.matrix_world = M@Matrix.Translation((.085, -.40, .375))@Matrix.Scale(.80, 4); lu.children[0].hide_render = False; C.pon((.06+.05*np.sin(1.3*t), -4.75+.40*E(t, tq-.1, tq+.15)+.25*E(t, tq, D), 1.36), (.05, -1., 1.20), t, golpe(t, tq, .022))
    return f
def pz2(D, w):
    global C; C = Cam(46, 5.0); n, pon = _ducha(); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.data and getattr(o.data, 'materials', None) and o.data.materials and o.data.materials[0].name.startswith('pompa')]; bs, p = _estante(); [setattr(b, 'location', (0, 0, -5)) for b in bs[1:]]; ch = Champu(); g = gafas_lectura(); mo = movil(); Q = AS((-1.02, .98, 1.54)); O = Onom(C, 'JUAS', 760, 420, 78, .28, .55, '#2B2340', '#FFD84A', 8)
    def f(t):
        pon(t, cab=(0, 0, 0), cara=c_(NEUTRO, t, 1)); j = .012*np.sin(26*t)*E(t, .25, .35); ch.posa(tuple(Q+(0, 0, abs(j))), (4, 60*j, 14), 1.35, gx=.35*np.sin(9*t), gz=-.9, ab=.08+.5*E(t, .25, .4), an=1.2, ceja=8, sube=.6); M = ch.g.matrix_world; g.matrix_world = M@Matrix.Translation((0, -.082, .212)); suelta(mo, tuple(Q+(.09, -.26, .10)), (-28, 0, 190), 1.35); p.location = (-.74, .98, 1.54); p.rotation_euler = (0, 0, np.radians(-20)); p.scale = (1.2,)*3; C.pon((-.80, -1.05+.18*E(t, 0, D), 1.86), (-.93, .98, 1.74), t, foco=2.0)
    return f
def pz3(D, w):
    global C; C = Cam(36, 5.6); n, pon = _ducha(); _estante(); ch = Champu(); tn = w('nada', .27); t1 = tn+.62; t2 = t1+.42; t3 = D-.42; O = Onom(C, '¡ZIP!', 720, 760, 74, tn+.22, .42, '#2B2340', '#FFD84A', 8)
    def f(t):
        no = pulso(t, .08, .6); z = lin(t, tn+.20, tn+.42); k1 = E(t, t1, t1+.12); k2 = E(t, t2, t2+.3); g = E(t, t3, D-1/30); rest = dict(giro=0, pecho=(0, 0, 0), cab=(0, 0, 16*np.sin(17*t)*no)); G_ = grito(0, 1., 0); G0 = grito(0, 0., 0); u = lin(t, tn-.12, tn+.16)*(1-E(t, tn+.55, tn+.8)); hs = AS((.10, -.40, 1.02)); hz = AS((.20-.30*z, -.40, 1.03)); m = hs if t < tn+.1 else hz
        cal = dict(PICARO, open=0, w=.10, bz=.4); ca = dic(dic(dict(SONRIE, open=.0), cal, E(t, tn, tn+.2)), dict(MOSCA, brol=-20), k2); ca = dic(ca, G_['cara'], g); op = .05*abs(np.sin(13*t))*(t < tn+.05); I = AS(G0['manoI'])*(1-u)+m*u; I = I*(1-g)+AS(G_['manoI'])*g
        J = AS(G0['manoD'])*(1-k2*.35)+AS(G_['manoD'])*k2*.35; J = J*(1-g)+AS(G_['manoD'])*g; f_ = lambda a, b: a*(1-g)+b*g; mk = k1*(1-g); s3 = rest['cab'][2]; pon(t-D, giro=f_(0, G_['giro']), pecho=tuple(AS(G_['pecho'])*g), cab=tuple(AS((0, 0, s3-10*k2))*(1-g)+AS(G_['cab'])*g), cara=c_(ca, 0, 0, gx=f_(-.95*k1, G_['cara']['gx']), gz=f_(-.35*k1, G_['cara']['gz']), lid=max(ca['lid'], parp(t+.1, 1)*(t < t1)), open=f_(op, G_['cara']['open']), guino=E(t, tn+.42, tn+.5)*(1-E(t, tn+.62, tn+.7))), manoI=tuple(I), dedI=(-.85, -.1, .5) if u > .5 else tuple(AS(G_['dedI'])), palI=(0, 1, 0) if u > .5 else tuple(AS(G_['palI'])), manoD=tuple(J), dedD=G_['dedD'], palD=G_['palD'])
        sil = E(t, t1+.1, t1+.25)*(1-g); en_mano(n, ch, t, gx=f_(P(t, (t1, 0), (t1+.15, .7), (t2, .7), (t2+.15, -.9)), .7), gz=f_(.4, .5), ab=f_(.05+.18*E(t, t2+.1, t2+.2), .7), an=f_(1-.55*E(t, t2+.1, t2+.2), 1.), ceja=f_(-6, -18), sube=f_(.4, 1), lid=pulso(t, 1.0, .14))
        q = E(t, t1, D-.1); C.pon(tuple(AS((.04, -2.55, 1.54))*(1-q)+AS(CAM0[0])*q), tuple(AS((.06, .3, 1.42))*(1-q)+AS(CAM0[1])*q), t, foco=2.6*(1-q)+3.0*q)
    return f
def pportada(D, w):
    global C; C = Cam(36, 5.6); n, pon = _ducha(); _estante(); ch = Champu(); ro = luz((-.6, -2.4, 1.2), (0, .3, 1.4), 26, .8, '#FF7060', sombra=False); G = Gotas(C, -.3, 6); O = [Onom(C, s_, 540, y, h, -1, 9, c, None, 0, star=False) for s_, y, h, c in (('¿GANASTE LA', 325, 104, '#FFF7E8'), ('DISCUSIÓN?', 435, 118, '#FFC24B'))]
    def f(t): pon(.4, **grito(.1, 1.)); en_mano(n, ch, 0, gx=.7, gz=.5, ab=.7, ceja=-18, sube=1, esc=1.35); C.pon((-.06, -2.75, 1.64), (-.06, .3, 1.54), 0.)
    return f
def pfilme(D, w):
    """la escena de ayer en apaisado, para proyectarla en el techo del plano p3"""
    global C; C = Camara(36, 8, 960); n, m = _ayer(); luz((0, -3.5, 1.4), (0, -1, 1.1), 40, 1, '#FFE6CC', sombra=False)
    def f(t):
        q = HOM(R(t, .2, .3, 1.2)*(1-E(t, 1.2, 1.5))); m.posa(pos=(.50, -1.0, 0), giro=-28, cab=(0, 8, 0), cara=c_(dict(smile=-.45, w=.06, lid=.45, bz=.8, brol=6, gx=-.5), 0, 0, open=.05*abs(np.sin(12*t))*(t < 1.2)), **PIE, **q); k = E(t, 1.4, 1.6); n.posa(pos=(-.50, -1.0, 0), giro=26, cab=(8*k, 0, 0), cara=c_(dic(SONRIE, CORTE, E(t, .4, .8)), 0, 0, gx=.5, open=.04*pulso(t, 1.5, .5)), **PIE); C.pon((0, -3.75, 1.30), (0, -1, 1.12))
    return f
