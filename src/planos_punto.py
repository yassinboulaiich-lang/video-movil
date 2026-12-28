"""Planos de "¿Por qué con punto?" (voz5). Cada funcion monta la escena y devuelve f(t); w('palabra') = segundo en que suena."""
from planos_ducha import *
from planos_ducha import _salon, AS
import json as _js
from video import PLANOS as _PL
_J = _js.load(open(_PL))
def W(pid, s, k=0, d=0.):
    """segundo (dentro del plano) en que suena por k-esima vez una palabra"""
    p = next(q for q in _J['planos'] if q['id'] == pid); L = [q['ini']-p['inicio'] for q in _J['palabras'] if p['inicio']-.05 <= q['ini'] < p['fin'] and s in q['txt'].lower()]; return L[k] if len(L) > k else d*(p['fin']-p['inicio'])
def fr(o, si): o.hide_render = not si; [fr(h, si) for h in o.children]
def esc(o, k): o.scale = (max(k, 1e-3),)*3
# ---------- personajes y objetos nuevos ----------
class Punto:
    """el punto final, con muy mal caracter. Radio 1; mira a -Y"""
    def __init__(s):
        s.g = vacio(); bola((0, 0, 0), 1, mat('puntoN', '#2B2340', .22), s.g, n=48); b = mat('ojo_blanco', '#FBF6EC', .25); s.pu = []; s.ce = []; s.la = []
        for q in (-1, 1): bola((q*.33, -.82, .22), (.25, .16, .30), b, s.g); s.pu.append(bola((0, 0, 0), (.11, .06, .14), mat('pupp', '#1A1420', .2), s.g, n=18)); s.ce.append(caja((q*.36, -.98, .62), (.46, .12, .12), mat('cejaP', '#FF6F59', .7), s.g, .05))
        s.bo = vacio((0, -.86, -.34), s.g); bola((0, 0, 0), (.40, .14, .30), mat('bocaP', '#D9382E', .6), s.bo); bola((0, -.05, -.10), (.24, .12, .14), mat('lengua', '#E8707A', .5), s.bo, n=18); s.di = caja((0, -.11, .20), (.44, .05, .10), mat('dientes', '#FFF9EE', .35), s.bo, .02)
    def posa(s, p, r=.2, gx=0., gz=0., ab=.1, an=1., sq=1., giro=0, rol=0, cab=0):
        s.g.location = p; s.g.scale = (r/np.sqrt(sq), r/np.sqrt(sq), r*sq); s.g.rotation_euler = np.radians((cab, rol, giro)); s.bo.scale = (.55+.5*ab, 1, max(.07, ab*1.25)); s.di.hide_render = bool(ab < .15)
        for q, o, c in zip((-1, 1), s.pu, s.ce): o.location = (q*.33+.11*gx, -.965, .22+.13*gz); c.rotation_euler = (0, np.radians(q*24*an), 0); c.location.z = .60-.05*an
class Tel:
    """movil gigante con el chat abierto. Ancho .92, alto 1.5, centrado en el origen"""
    def __init__(s, nombre='ANA', fondo='#DDEBF7'):
        s.g = g = vacio(); caja((0, 0, 0), (.92, .08, 1.50), mat('movil', '#2B2340', .3), g, .07); caja((0, -.042, 0), (.83, .012, 1.40), mat('chat'+fondo, fondo, .7, emis=.30), g, .035); caja((0, -.050, .59), (.83, .012, .20), mat('cabch', '#3F9A94', .6, emis=.15), g, .02); bola((-.29, -.058, .59), (.065, .012, .065), mat('avat', '#FFC94D', .6, emis=.2), g, n=24); texto(nombre, (-.18, -.060, .59), .085, mat('txb', '#FFFFFF', .6, emis=.4), g, .001, 0, alin='LEFT')
    def bur(s, txt, x, z, tam=.10, c='#FFFFFF', ct='#2B2340', cola=-1): b = bocadillo(txt, tam, c, ct, cola); b.parent = s.g; b.location = (x, -.085, z); return b
    def caja_txt(s, z=-.18):
        caja((0, -.060, z), (.76, .02, .19), mat('cajt', '#FFFFFF', .7, emis=.35), s.g, .010); s.z = z
    def escribe(s, frase, tam=.085, c='#2B2340'): return [texto(frase[:i], (-.34, -.075, s.z), tam, mat('bct'+c, c, .8), s.g, .001, 0, alin='LEFT') for i in range(1, len(frase)+1)]
def ver_n(L, n): [setattr(o, 'hide_render', bool(i != n-1)) for i, o in enumerate(L)]
def gorra():
    """gorra de detective, en coordenadas de la cabeza de Cerebrito"""
    g = vacio(); a = mat('gorra', '#A8713F', .9, ruido=.12, escala=30); b = mat('gorra2', '#7E4F2A', .9); bola((0, 0, 0), (.215, .20, .125), a, g); bola((0, -.19, -.045), (.15, .13, .022), b, g); bola((0, .19, -.045), (.15, .12, .022), b, g); bola((0, 0, .125), .026, b, g, n=14); return g
def lupa_ojo(ojo=True):
    """lupa con un ojo enorme dentro"""
    g = vacio(); bpy.ops.mesh.primitive_torus_add(major_radius=.17, minor_radius=.024, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.parent = g; o.data.materials.append(mat('laton', '#E2B04A', .3, metal=.7)); cil((0, 0, -.31), .028, .26, mat('madera_e', '#C98F5A', .65, ruido=.12), g)
    if not ojo: cil((0, 0, 0), .165, .006, mat('lupav', '#CFF2FF', .05, alfa=.18, emis=.1), g, rot=(90, 0, 0)); return g, None
    cil((0, .012, 0), .165, .02, mat('ojo_blanco', '#FBF6EC', .25), g, rot=(90, 0, 0)); p = vacio((0, 0, 0), g); bola((0, -.004, 0), (.088, .014, .088), mat('iris#2B2340', '#2B2340', .2), p, n=28); bola((.032, -.018, .036), (.026, .008, .026), mat('brillo', '#FFFFFF', .2, emis=1.2), p, n=14); return g, p
def maleta():
    g = vacio(); m = mat('male', '#FF6F59', .6); caja((0, 0, .27), (.62, .26, .46), m, g, .05); [caja((x, 0, .27), (.05, .272, .47), mat('male2', '#A63F33', .7), g, .012) for x in (-.18, .18)]; bpy.ops.mesh.primitive_torus_add(major_radius=.085, minor_radius=.018, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.location = (0, 0, .53); o.parent = g; o.data.materials.append(mat('neg', '#2B2340', .6)); [cil((x, 0, .03), .035, .22, mat('neg', '#2B2340', .6), g, rot=(90, 0, 0), n=16) for x in (-.22, .22)]
    for x, z, c in ((-.04, .36, '#FFC94D'), (.07, .20, '#8FD3F0')): cil((x, -.135, z), .055, .01, mat('peg'+c, c, .7), g, rot=(90, 0, 0))
    return g
def bigote(k=1.):
    g = vacio(); m = mat('bigo', '#2B1A14', .8, ruido=.1); [bola((q*.062*k, 0, -.006*k), (.074*k, .026*k, .030*k), m, g, (0, q*16, 0)) for q in (-1, 1)]; [bola((q*.128*k, 0, .012*k), (.030*k, .018*k, .018*k), m, g, (0, -q*38, 0), n=14) for q in (-1, 1)]; return g
def bolsa(c='#D9A56A'):
    g = vacio(); caja((0, 0, .20), (.36, .22, .40), mat('bols'+c, c, .9, ruido=.05), g, .025); bpy.ops.mesh.primitive_torus_add(major_radius=.075, minor_radius=.011, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.location = (0, 0, .43); o.parent = g; o.data.materials.append(mat('neg', '#2B2340', .6))
    caja((.09, .02, .50), (.075, .075, .40), mat('pan', '#D98F45', .8, ruido=.1), g, .036, (0, 14, 0)); cil((-.10, .02, .46), .026, .30, mat('puerro', '#F2F5DC', .7), g, rot=(0, -10, 0)); [caja((-.13-.03*i, .02, .66+.01*i), (.035, .02, .22), mat('hoja', '#5FA05A', .8), g, .008, (0, -22+16*i, 0)) for i in range(3)]; bola((0, -.03, .41), .062, mat('naran', '#FF9A2E', .6), g, n=18); return g
def tarjeta(txt, c='#2B2340', ct='#FFF7E8', w=1., h=.30, tam=.15):
    g = vacio(); caja((0, 0, 0), (w, .05, h), mat('tar'+c, c, .7, emis=.05), g, .03); texto(txt, (0, -.030, 0), tam, mat('tat'+ct, ct, .7, emis=.35), g, .003, 0); return g
TELD = dict(manoD=(-.13, -.39, .74), dedD=(.2, -.7, .8), palD=(0, 1, .4)); TELI = dict(manoI=(.16, -.39, .77), dedI=(-.3, -.8, .5), palI=(0, 1, .4))
def telf(n, mo, s=1.2): u = AS(n.mano('D', .08, .05)); suelta(mo, tuple(u+(.02, -.02, .05)), (-25, 0, 160), s)
CORRE = lambda t, v=11.: dict(pieI=(.09, -.24*np.sin(v*t), .16*max(0, np.cos(v*t))), pieD=(-.09, .24*np.sin(v*t), .16*max(0, -np.cos(v*t))), hip=(0, 0, .02+.03*abs(np.sin(v*t))))
amiga = lambda: extra(0)
def _sof(): _salon(); sofa((0, 1.1, 0))
MES0 = dict(pos=(0, .55, 0))
def base(n, t=0, **k): return n.posa(**{**dict(pos=(0, .55, 0), squash=1.), **SOFA, **TELD, **TELI, **k})
KA0 = ((0, -3.55, 1.62), (0, .4, 1.52)); KA1 = ((0, -2.75, 1.60), (0, .4, 1.60))
CAB0 = dict(cab=(12, 0, 0), pecho=(3, 0, 0)); CAR0 = dict(open=0, w=.095, smile=.9, bz=.2, gz=-.75, gx=0, low=.1)
# ---------- 1 ----------
def pa1(D, w):
    global C; C = Cam(36, 5.6); _sof(); n = nico(); mo = movil(); P_ = Punto(); a = titulo('OK', (-.21, .05, 0), .56, '#FFF7E8', None, .07, .75); b = titulo('OK', (-.21, .11, 0), .56, '#F0383A', None, .07, .3); b.data.offset = .03; fl = luz((0, -2.4, 2.2), (0, .5, 1.3), 0, 1.6, '#FFFFFF', sombra=False); tp = W('a1', 'punto', 0, .5); O = Onom(C, '¡PUM!', 300, 1030, 84, tp+.03, .5, '#2B2340', '#FFD84A', -9); ra = [caja((0, 0, 0), (.30, .02, .035), mat('rayo', '#FFD84A', .6, emis=1.2), None, .012) for _ in range(10)]
    def f(t):
        k = E(t, .05, .14); j = pulso(t, .06, .3)+.7*pulso(t, tp, .26); base(n, t, hip=(0, .02, .11+.07*j), cab=(12-14*k, 0, 0), pecho=(3-5*k, 0, 0), squash=1+.05*j, cara=c_(dic(CAR0, dict(SUSTO, open=.09, w=.07), k), 0, 0, gz=-.75*(1-k)+.75*k, gx=.25*E(t, tp, tp+.1), lid=0), manoI=tuple(AS(TELI['manoI'])*(1-k)+AS((.38, -.26, 1.18))*k), dedI=(-.3, -.5, .8), palI=(-.6, -.6, 0)); telf(n, mo)
        h = bota(t, -.02, 1.4, .10, .34); s = 1-.25*pulso(t, .08, .14)-.10*pulso(t, tp, .14); z = 2.06+h
        for o in (a, b): o.location.z = z; o.scale = (1/np.sqrt(s), 1, s)
        hp = bota(t, tp-.13, 1.3, .13, .42); P_.posa((.41, -.05, 1.96+hp if t > tp-.14 else 9), .125, gx=-.2, gz=-.7, ab=.12, an=1, sq=1-.3*pulso(t, tp, .12))
        for i, o in enumerate(ra): q = i*2*np.pi/10+.3; u = lin(t, .08, .34); suelta(o, (.05+np.cos(q)*(.62+.5*u), .30, 2.02+np.sin(q)*(.40+.35*u)), (0, -np.degrees(q), 0), (1-u)*(t > .08))
        fl.data.energy = 230*np.exp(-max(0, t-.07)*13)*(t > .06); q = E(t, .03, .17); C.pon(tuple(AS(KA0[0])*(1-q)+AS(KA1[0])*q+(0, .18*E(t, .3, D), 0)), tuple(AS(KA0[1])*(1-q)+AS(KA1[1])*q), t, golpe(t, .07, .05, 7)+golpe(t, tp, .035, 8), foco=3.95-.8*q)
    return f
def pa2(D, w):
    global C; C = Cam(46, 5.0); limbo('#FFC94D'); n = nico(); P_ = Punto(); O = Onom(C, '¿?', 780, 380, 150, w('punto', .7)-.1, .7, '#FFF7E8', '#6C5BB0', 9)
    def f(t):
        k = E(t, 0, .35); n.posa(pos=(-.60+.14*k, 0, 0), giro=50, pecho=(14*k, 0, 0), cab=(2, 6*np.sin(5*t), 0), cara=c_(dict(open=.0, w=.055, smile=-.4, bz=.1, brol=-14, lid=.30, low=.35, bzp=1.), 0, 0, gx=.3, gz=-.1), manoI=(.20, -.30, .72), manoD=(-.22, -.30, .72), **PIE); P_.posa((.31, -.42, 1.16+.012*np.sin(7*t)), .235, gx=-.9, gz=.1, ab=.05+.12*pulso(t, .5, .3), an=1, giro=-34, sq=1+.05*pulso(t, .45, .3)); C.pon((.05, -3.2+.35*E(t, 0, D), 1.30), (.02, -.15, 1.24), t, foco=2.85)
    return f
def pa3(D, w):
    global C; C = Cam(36, 6.3); limbo('#8B7BD8'); n = nico(); P_ = Punto(); B = [bocadillo(s, tm, c, ct, q) for s, tm, c, ct, q in (('¡JAJAJA!', .135, '#FFFFFF', '#2B2340', -1), ('¡¡SÍÍÍ!!', .150, '#FFE27A', '#2B2340', 1), ('OKIS', .150, '#A9F0D6', '#2B2340', -1))]; Q = ((-.44, 2.10, -5), (.50, 1.86, 5), (-.62, 1.42, -4)); tp = W('a3', 'punto', 0, .5); g = vacio(); o = bocadillo('OK', .24, '#F0383A', '#FFF7E8', 1); o.parent = g; T = (.05, .28, .50)
    def f(t):
        k = E(t, tp-.05, tp+.12); n.posa(pos=(0, 0, 0), cab=(-10+6*k, 0, 10*np.sin(4*t)*(1-k)-14*k), cara=c_(dic(SONRIE, CORTE, k), t, 2, gx=.9*np.sin(4*t)*(1-k)+.8*k, gz=.7*(1-k)), **mez(HOM(.6), HOM(0), k), **PIE)
        for (x, z, r), b, q in zip(Q, B, T): cae = max(0, t-tp-.02)**2*4; suelta(b, (x, -.1, z-cae+.01*np.sin(5*t+x)), (0, r+60*x*cae, 0), max(R(t, q, .22, 2), 1e-3))
        h = bota(t, tp-.14, 1.5, .14, .35); suelta(g, (.50, -.35, 1.30+h if t > tp-.15 else 9), (0, 3, 0), 1.); P_.posa((.80, -.45, 1.24+h if t > tp-.15 else 9), .085, gx=-.4, ab=.3, an=1); C.pon((0, -4.25+.25*E(t, 0, D), 1.50), (0, 0, 1.44), t, golpe(t, tp, .03))
    return f
# ---------- el mensaje ----------
def pv1(D, w):
    global C; C = Cam(40, 5.6); calle(); n = nico(); mo = movil(); O = Onom(C, 'NICO', 540, 350, 165, .08, D, '#FFC24B', '#2B3A5E', -3)
    def f(t): s = sal(t, 12); n.posa(pos=(0, -1.0, 0), giro=-4, cab=(-3, 5*np.sin(9*t), 0), cara=c_(FELIZ, 0, 0), manoD=(-.28, -.24, .62), **PIE, **s); telf(n, mo); C.pon((.05, -4.4+.35*E(t, 0, D), 1.2), (0, -1, 1.16), t, golpe(t, .1, .012))
    return f
def _largo():
    """burbuja que va creciendo: piezas (objeto, alto)"""
    g = vacio(); m = mat('burL', '#5DD08A', .7, emis=.18); f = caja((0, 0, -.5), (.80, .05, 1.), m, g, .0); L = []; ren = mat('renb', '#FFFFFF', .7, emis=.35)
    def li(n): o = vacio(); [caja((-.32+q/2, 0, -.035-.075*i), (q, .012, .034), ren, o, .006) for i, q in enumerate([.62, .54, .64, .46, .60][:n])]; return o, .075*n+.02
    c = vacio(); q = corazon(mat('corE', '#FF4D5E', .4, emis=.45), .24); q.parent = c; q.location = (0, 0, -.13); fo = vacio(); caja((0, 0, -.15), (.44, .02, .28), mat('blanco_s', '#FFFBF2', .7), fo, .01); caja((0, -.012, -.15), (.39, .01, .23), mat('fotc', '#8FD3F0', .6, emis=.2), fo, .004); bola((.10, -.02, -.10), (.045, .008, .045), mat('solp', '#FFF0B0', .5, emis=2.2), fo, n=18); [bola((x, -.02, -.235), (.12, .008, .07), mat('hoja', '#5FA05A', .8), fo, n=18) for x in (-.09, .09)]
    ch = vacio(); texto('¡JA, JA!', (0, -.012, -.09), .15, mat('jaj', '#FFE27A', .6, emis=.5), ch, .006, 0)
    for o, h in (li(4), (c, .28), li(2), (fo, .33), li(2), (ch, .20)): o.parent = g; L.append((o, h))
    return g, f, L
def crece(g, f, L, T, t, top, x, y, e=1.):
    z = -.05
    for (o, h), q in zip(L, T): k = min(max(R(t, q, .22, 1.6), 0), 1.12); o.location = (0, -.035, z); esc(o, k); z -= h*min(k, 1)
    f.scale = (1, 1, abs(z)+.04); f.location.z = -.5*(abs(z)+.04)+.0; g.location = (x, y, top); g.scale = (e,)*3
def pv2(D, w):
    global C; C = Cam(36, 6.3); _sof(); n = nico(); mo = movil(); g, f_, L = _largo(); tc, tf, tj = w('corazón', .5), w('foto', .7), w('chiste', .85); T = (.35, tc-.05, (tc+tf)/2, tf-.05, (tf+tj)/2, tj-.05); O = Onom(C, 'TAC, TAC, TAC', 300, 400, 76, .15, .9, '#2B2340', '#FFD84A', -6); O2 = Onom(C, '¡MUÁ!', 260, 460, 80, tc, .5, '#FFF7E8', '#FF4D5E', -8); O3 = Onom(C, '¡CLIC!', 260, 420, 80, tf, .5, '#FFF7E8', '#3E7FD0', 6)
    def f(t):
        s = np.sin(24*t); b = pulso(t, tj, .4); base(n, t, pos=(-.44, .55, 0), giro=8, cab=(10-6*b, 5*np.sin(6*t), 0), cara=c_(dic(dict(CAR0, tongue=1), FELIZ, E(t, tj-.1, tj+.1)), t, 1, gz=-.6*(1-b), gx=.35), manoI=(.14, -.40, .73+.02*s), manoD=(-.13, -.39, .75-.01*s)); telf(n, mo)
        crece(g, f_, L, T, t, 2.10, .50, -.10, .80); g.rotation_euler = (0, np.radians(1.5*np.sin(5*t)), np.radians(-8)); C.pon((.05-.1*lin(t, 0, D), -4.05+.25*E(t, 0, D), 1.58), (.02, .4, 1.42), t, sum(golpe(t, q, .008) for q in T))
    return f
def pv3(D, w):
    global C; C = Cam(40, 5.6); _sof(); n = nico(); mo = movil(); g, f_, L = _largo(); to = w('ok', .5); b = bocadillo('OK.', .085, '#FFFFFF', '#2B2340', 1); O = Onom(C, 'PLIC', 420, 1010, 62, to+.05, .5, '#2B2340', '#FFD84A', -5)
    def f(t):
        k = E(t, to+.05, to+.25); base(n, t, pos=(.10, .55, 0), giro=-6*k, cab=(4+2*k, 0, 6*(1-k)), cara=c_(dic(FELIZ, CORTE, k), 0, 0, gx=-.7*k+.4*(1-k), gz=-.5*k-.5*(1-k), lid=pulso(t, to+.55, .14)+pulso(t, to+.75, .12))); telf(n, mo); crece(g, f_, L, (-1,)*6, t, 2.14, .74, .05, .72); g.rotation_euler = (0, 0, np.radians(-14)); h = bota(t, to-.1, .8, .14, .5); suelta(b, (-.50, -.10, 1.18+h if t > to-.12 else 9), (0, -6*np.exp(-5*max(0, t-to)), 0), 1.05); q = E(t, to, D); C.pon((-.02-.10*q, -3.6+.55*q, 1.5), (.03-.12*q, .4, 1.38), t, golpe(t, to, .01), foco=3.9-.5*q)
    return f
# ---------- Cerebrito investiga ----------
def lente(lu, c, k=1., x=.085):
    M = c.M['cab']; lu.matrix_world = M@Matrix.Translation((x, -.34, .375-.35*(1-k)))@Matrix.Scale(.80, 4)
def pc1(D, w):
    global C; C = Cam(40, 5.6); _sof(); n = nico(); mo = movil(); c = Cerebrito(1.25); go = gorra(); lu, pu = lupa_ojo(); tl = w('lupa', .8); O = Onom(C, '¡AJÁ!', 780, 400, 96, tl, .7, '#2B2340', '#FFD84A', 8)
    def f(t):
        s = R(t, .05, .28, 1.6); k = R(t, tl-.25, .22, 1.5); base(n, t, pos=(-.42, .55, 0), giro=10, cab=(6, -4, 18*E(t, .1, .3)), cara=c_(dic(CORTE, dict(SUSTO, open=.03), E(t, .1, .3)), t, 1, gx=.85, gz=-.2)); telf(n, mo); c.posa(pos=(.46, .30, .43-.55*(1-min(s, 1))+.05*max(0, s-1)), giro=-12, cuerpo=(4+6*k, 6*np.sin(5*t), 0), manoD=(-.30, -.10, .20), manoI=(.16, -.34, .20), cara=c_(dict(PICARO, open=.04*abs(np.sin(11*t)), brol=-14), t, 3, gx=-.5)); pone(go, c.M['cab'], (0, .02, .545)); lente(lu, c, min(max(k, 0), 1.1) if k > .02 else 20); pu.location = (-.05+.03*np.sin(8*t), 0, .01); C.pon((.05, -3.35+.35*E(t, tl-.2, D), 1.42), (.04, .4, 1.22), t, golpe(t, tl, .012))
    return f
def pc2(D, w):
    global C; C = Cam(36, 6.3); limbo('#3E5C94'); n = nico(); c = Cerebrito(1.2); go = gorra(); caja((.05, .75, 1.72), (1.86, .06, 1.16), mat('madera_e', '#C98F5A', .65, ruido=.12), None, .02); caja((.05, .72, 1.72), (1.74, .05, 1.04), mat('corcho', '#D9A56A', .95, ruido=.1, escala=30), None, .01); Q = [(-.58, 2.00, '#FFE27A', '¿9:04?', -6), (.66, 2.02, '#A9E3CF', '¿¿??', 7), (.70, 1.46, '#FF9FB0', 'PUNTO', -5), (-.56, 1.50, '#9FD0FF', 'MARZO', 5)]; ce = (.05, 1.78); caja((ce[0], .67, ce[1]), (.52, .02, .34), mat('blanco_s', '#FFFBF2', .7), None, .008); texto('OK.', (ce[0], .655, ce[1]), .19, mat('ptx', '#C23B2E', .8), None, .003, 0); hi = []
    for x, z, k, s, r in Q:
        g = vacio((x, .67, z)); g.rotation_euler = (0, np.radians(r), 0); caja((0, 0, 0), (.42, .02, .27), mat('nt'+k, k, .8), g, .006); texto(s, (0, -.014, 0), .095, mat('txev', '#2B2340', .8), g, .002, 0); d = AS((x-ce[0], 0, z-ce[1])); L = np.linalg.norm(d); h = caja((ce[0]+d[0]/2, .63, ce[1]+d[2]/2), (L, .014, .014), mat('hilo', '#F0383A', .7, emis=.3), None, .004, (0, -np.degrees(np.arctan2(d[2], d[0])), 0)); hi.append(h); bola((x, .63, z+.09), .026, mat('hilo', '#F0383A', .7, emis=.3), n=14)
    bola((ce[0], .63, ce[1]+.12), .028, mat('hilo', '#F0383A', .7, emis=.3), n=14); pal = cil((0, 0, 0), .011, .62, mat('madera_e', '#C98F5A', .65, ruido=.12)); ts = w('seguro', .6); O = Onom(C, '¡ALGO LE PASA!', 540, 1105, 72, w('algo', .05), D, '#FFF7E8', '#F0383A', -3)
    def f(t):
        for i, h in enumerate(hi): h.scale = (max(1e-3, E(t, .02+.10*i, .16+.10*i)), 1, 1)
        g = pulso(t, .15, .2)+pulso(t, ts, .25); c.posa(pos=(.40, -.25, .50+.03*g), giro=16, cuerpo=(-6, 6*np.sin(7*t), 0), manoD=(-.36, -.10, .44+.05*g), manoI=(.34, -.10, .30), cara=c_(dict(open=.05+.05*abs(np.sin(12*t)), w=.12, smile=.3, brol=-16), t, 2, gx=-.3)); pone(go, c.M['cab'], (0, .02, .545)); u = AS(c.mano('D')); suelta(pal, tuple(u+(-.05, .16, .24)), (28, -14, 0)); caja_.location = (.40, -.25, .25)
        n.posa(pos=(-.52, -.15, 0), giro=-20, cab=(-6, 4*np.sin(5*t), -24), cara=c_(dic(CORTE, SUSTO, E(t, ts-.1, ts+.1)), t, 1, gx=.7, gz=.5), **{**CARAS(1.), 'manoI': (.30, -.22, 1.02), 'manoD': (-.30, -.22, 1.02)}, **PIE); C.pon((-.04, -4.55+.35*E(t, 0, D), 1.55), (.02, 0, 1.42), t, golpe(t, ts, .015))
    caja_ = caja((.40, -.25, .25), (.46, .40, .50), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .03); return f
def pc3(D, w):
    global C; C = Cam(40, 5.6); limbo('#FF8F6B'); n = nico(); c = Cerebrito(1.15); go = gorra(); P_ = Punto(); caja((0, -.55, .36), (.60, .50, .72), mat('ped', '#FFF6E6', .7), None, .04); lu, _ = lupa_ojo(False); tg = w('grita', .75); O = Onom(C, '¡¡AAAAH!!', 540, 335, 120, tg, D, '#FFF7E8', '#2B3A5E', -4, tiem=3.); vi = [caja((0, 0, 0), (.32, .012, .022), mat('vien', '#FFFFFF', .7, emis=.5), None, .008) for _ in range(12)]
    def f(t):
        k = E(t, tg-.04, tg+.08); v = np.sin(40*t)*k; n.posa(pos=(-.60-.06*k, -.15, 0), giro=38, pecho=(10-26*k, 0, 0), cab=(6-16*k+2*v, 0, 0), cara=c_(dic(dict(MOSCA, lid=.3), dict(open=.08, w=.11, smile=-.8, lid=.75, brol=18), k), 0, 0, gx=.4, gz=-.2), **mez(dict(manoI=(.22, -.30, .74), manoD=(-.22, -.28, .74)), dict(manoI=(.34, -.24, 1.10), manoD=(-.34, -.24, 1.10)), k), **PIE)
        c.posa(pos=(.64+.05*k, -.35, .42), giro=-34, cuerpo=(6-24*k, 3*v, 0), manoD=(-.20, -.32, .28), manoI=(.34, -.08, .20+.12*k), cara=c_(dic(PICARO, dict(open=.08, w=.12, smile=-.6, lid=.7, brol=16), k), 0, 0, gx=-.4)); pone(go, c.M['cab'], (0, .02+.05*k, .545+.12*k), (-18*k, 0, 0)); u = AS(c.mano('D')); suelta(lu, tuple(AS((.12, -1.02, 1.06))*(1-k)+(u+(.05, -.1, .25))*k), (0, -28, 0), 1.15); r = .20+.10*k+.012*v; P_.posa((0, -.60, .72+r), r, gx=.6*np.sin(5*t)*(1-k), gz=0, ab=.05+1.0*k, an=1, sq=1+.10*k+.03*v)
        for i, o in enumerate(vi): q = i*2*np.pi/12; u = ((t-tg)*2.4+i*.37) % 1; suelta(o, (np.cos(q)*(.45+.6*u), -.8, 1.03+np.sin(q)*(.42+.55*u)), (0, -np.degrees(q), 0), (1-u)*k)
        C.pon((.02, -3.9+.45*E(t, 0, tg)-.25*k, 1.42), (0, -.3, 1.18), t, .014*k, foco=3.3)
    caja((.64, -.35, .21), (.46, .42, .42), mat('ped', '#FFF6E6', .7), None, .04); return f
# ---------- de madrugada ----------
def _cama(hora='3:07', x=0.):
    G = dormitorio(hora=hora); n = nico(); mo = movil('#CFE8FF', 1.6); L = luz((x, -.25, 1.05), (x, .5, 1.25), 7, .18, '#BFDcFF'.upper(), sombra=False); return G, n, mo, L
def encama(n, t, x=0., **k): return n.posa(**{**dict(pos=(x, .50, .13), hip=(0, .05, -.07), pieI=(.11, -.72, .30), pieD=(-.11, -.72, .30), squash=resp(t)), **TELD, **TELI, 'manoD': (-.13, -.40, .66), 'manoI': (.15, -.41, .63), **k})
def pn1(D, w):
    global C; C = Cam(40, 5.0); G, n, mo, L = _cama(); G['manta'].pon(.22, -.34, 1.); tm = w('marzo', .7); M_ = ['DIC', 'NOV', 'OCT', 'SEP', 'AGO', 'JUL', 'JUN', 'MAY', 'ABR', 'MAR']; g = vacio((.44, .05, 1.40)); caja((0, .02, 0), (.52, .03, .56), mat('blanco_s', '#FFFBF2', .7, emis=.10), g, .015); caja((0, 0, .21), (.52, .05, .14), mat('ptx2', '#F0383A', .8, emis=.1), g, .015); tx = [texto(s, (0, -.005, -.05), .19, mat('txev', '#2B2340', .8), g, .003, 0) for s in M_]; ho = [caja((0, 0, 0), (.48, .008, .40), mat('papelb', '#FFFDF6', .85, emis=.12), None, .003) for _ in range(9)]; T = [.15+(tm-.25)*(i/9)**.75 for i in range(1, 10)]; O = Onom(C, 'FRSSS', 280, 400, 80, .15, tm-.3, '#2B2340', '#FFD84A', -6, tiem=1.)
    def f(t):
        i = sum(t > q for q in T); [setattr(o, 'hide_render', j != i) for j, o in enumerate(tx)]; k = E(t, tm, tm+.2); encama(n, t, -.34, giro=8, cab=(13-8*k, 0, 4), cara=c_(dic(dict(open=0, w=.05, smile=-.2, brol=-6, lid=.12, low=.25), dict(SUSTO, open=.03, low=.3), k), t, 1, gz=-.75+.15*np.sin(20*t)*(1-k), gx=.05), manoI=(.15, -.41, .63+.05*(t*5 % 1)*(1-k))); telf(n, mo)
        for j, (o, q) in enumerate(zip(ho, T)): u = max(0, t-q); s = 1 if j % 2 else -1; suelta(o, (.44+s*.7*u, .0-.9*u, 1.37+.55*u-1.9*u*u), (200*u, 90*s*u, 60*u), 1. if 0 < u < .9 else .001)
        g.rotation_euler = (0, np.radians(3*np.sin(30*t)*(1-k)), np.radians(-10)); esc(g, .88+.12*pulso(t, tm, .25)); C.pon((.04, -3.05+.25*E(t, 0, D), 1.52), (.08, .4, 1.22), t, golpe(t, tm, .012))
    return f
def _tn(G, x=.40, z=1.30): T_ = Tel(); T_.g.location = (x, -.55, z); T_.g.rotation_euler = (0, 0, np.radians(-9)); return T_
def pn2(D, w):
    global C; C = Cam(36, 5.6); G, n, mo, L = _cama(); G['manta'].pon(.22, -.42, 1.); T_ = _tn(G); T_.bur('OK.', -.20, .33, .12); T_.caja_txt(-.02); a = T_.escribe('¿Te pasa algo?', .088); b = T_.escribe('Jaja', .115); t0, b0, t1, b1 = W('n2', '¿te', 0, .15), W('n2', 'borra', 0, .4), W('n2', 'jaja', 0, .65), W('n2', 'borra', 1, .8); cu = caja((0, -.075, T_.z), (.012, .01, .11), mat('curs', '#F0383A', .6, emis=.6), T_.g, .002); O = Onom(C, 'TAC, TAC', 270, 420, 74, t0, .7, '#2B2340', '#FFD84A', -6); O2 = Onom(C, '¡NO!', 250, 420, 100, b0, .5, '#FFF7E8', '#F0383A', 7); O3 = Onom(C, '¡TAMPOCO!', 280, 400, 76, b1, .6, '#FFF7E8', '#F0383A', -5); go = [bola((0, 0, 0), .02, mat('agua#BDF0FF', '#9FE3FF', .1, emis=.5), n=10) for _ in range(3)]
    def f(t):
        na = int(round(14*lin(t, t0-.15, t0+.55)*(1-lin(t, b0-.05, b0+.32)))); nb = int(round(4*lin(t, t1-.1, t1+.2)*(1-lin(t, b1-.05, b1+.2)))); ver_n(a, na); ver_n(b, nb); cu.location.x = -.34+.050*na+.068*nb+.015; cu.hide_render = bool((t*3) % 1 > .6 and na+nb == 0); du = max(E(t, b0-.12, b0)*(1-E(t, t1-.25, t1)), E(t, b1-.12, b1))
        j = pulso(t, b0, .25)+pulso(t, b1, .25); encama(n, t, -.44, giro=12, cab=(8-6*du, 0, 6+10*np.sin(18*t)*j), cara=c_(dic(dict(open=0, w=.06, smile=.2, bz=.3, brol=8, low=.15), dict(open=.02, w=.10, smile=-1., brol=16, bz=.4, low=.3), du), t, 1, gz=-.6, gx=.25), manoI=(.15, -.41, .63+.025*np.sin(26*t))); telf(n, mo); M = n.M['cab']
        for i, o in enumerate(go): u = (t*1.2+i/3) % 1; o.location = M@Vector(((-.30, .30, -.33)[i], -.20, 1.42-.30*u)); esc(o, .018+.010*du)
        T_.g.rotation_euler = (0, np.radians(2.5*np.sin(30*t)*j), np.radians(-9)); C.pon((.06, -3.35+.25*E(t, 0, D), 1.48), (.10, .2, 1.28), t, golpe(t, b0, .012)+golpe(t, b1, .015), foco=3.0)
    return f
def pn3(D, w):
    global C; C = Cam(40, 5.6); G = dormitorio(); G['manta'].pon(.3, 0, .0); n = nico(); c = Cerebrito(1.25); T_ = Tel(); T_.g.location = (.0, -1.50, 1.36); T_.g.scale = (.80,)*3; T_.bur('OK.', -.20, .33, .12); b = vacio(padre=T_.g); caja((0, 0, 0), (.50, .045, .26), mat('boc#FFFFFF', '#FFFFFF', .7, emis=.22), b, .021); pt = [bola((x, -.035, 0), .038, mat('pts', '#6C7A99', .6), b, n=18) for x in (-.13, 0, .13)]; ty = w('ya', .5); luz((0, -3.6, 2.2), (0, -1.6, 1.2), 34, 1.2, '#CFE0FF', sombra=False); O = Onom(C, '¡PUF!', 540, 860, 84, ty, .5, '#FFF7E8', '#6C5BB0', -5); caja((.62, -1.75, .35), (.5, .45, .70), mat('madera_d', '#B87B4C', .7, ruido=.14), None, .03)
    def f(t):
        k = E(t, ty, ty+.12); cae = E(t, ty+.25, ty+.6); s = R(t, .02, .2, 1.8)*(1-k); suelta(b, tuple(T_.g.location+Vector((-.10, -.075, .02))), (0, 0, 0), max(s, 1e-3)*.95); [setattr(o, 'location', (o.location.x, -.035, .035*max(0, np.sin(9*t-i*.9)))) for i, o in enumerate(pt)]
        n.posa(pos=(-.62, -1.80, 0), giro=22, pecho=(6+4*cae, 0, 6), cab=(-2+16*cae, 0, 4), cara=c_(dic(dict(SONRIE, open=.03, bz=1., w=.08), PENA, k), t, 1, gx=.75, gz=-.2*(1-cae)-.8*cae), manoI=(.26, -.32, .98-.4*cae), manoD=(-.24, -.30, .98-.5*cae), **PIE); c.posa(pos=(.62, -1.80, .70), giro=-26, cuerpo=(6+16*cae, 0, 0), squash=1-.08*cae, manoI=(.24, -.24, .42-.28*cae), manoD=(-.24, -.24, .42-.28*cae), cara=c_(dic(dict(SONRIE, open=.05, bz=1.), PENA, k), t, 3, gx=-.7, gz=-.1-.6*cae)); C.pon((0, -5.75+.40*E(t, 0, ty)-.15*cae, 1.45), (0, -1.8, 1.24), t, 0, foco=3.75)
    return f
# ---------- la huida ----------
def pm1(D, w):
    global C; C = Cam(38, 6.3); calle(); n = nico(); c = Cerebrito(1.05); m = maleta(); so = bola((0, 0, 0), 1, mat('vap#FFFFFF', '#FFFFFF', 1, alfa=.62, emis=.12), n=14); V = [so]+[bola((0, 0, 0), 1, mat('vap#FFFFFF', '#FFFFFF', 1, alfa=.62, emis=.12), n=14) for _ in range(6)]; O = Onom(C, '¡ADIÓS!', 540, 340, 116, .15, D, '#FFF7E8', '#F0383A', -5); bi = vacio(); caja((0, 0, 0), (.30, .01, .15), mat('bill', '#FFE27A', .8), bi, .004); caja((.09, -.007, 0), (.05, .004, .13), mat('ptx2', '#F0383A', .8), bi, .001)
    def f(t):
        y = 1.2-1.5*t; q = CORRE(t, 13); n.posa(pos=(-.26, y, 0), giro=6, pecho=(12, 0, 5*np.sin(13*t)), cab=(-10, 4*np.sin(13*t), 0), cara=c_(dict(open=.08, w=.12, smile=.1, bz=1., brol=10), 0, 0, gx=.3*np.sin(6*t)), manoI=(.42, .06, .60), dedI=(.1, 0, -1), palI=(-1, 0, 0), manoD=(-.48, -.24, 1.16+.06*np.sin(13*t)), dedD=(0, -.3, 1), palD=(.5, -.8, 0), **q); u = AS(n.mano('D', .10, .03)); suelta(bi, tuple(u+(0, -.03, .06)), (0, 14*np.sin(13*t), 10), 1.2)
        b = .05*abs(np.sin(13*t)); suelta(m, (.36, y+.02, b), (0, 5*np.sin(13*t), 0), 1.); c.posa(pos=(.36, y, .50+b+.05*abs(np.sin(13*t+.6))), giro=-6, cuerpo=(-6, 8*np.sin(13*t), 0), manoI=(.40, -.05, .50), manoD=(-.40, -.05, .50), cara=c_(FELIZ, t, 3))
        for i, o in enumerate(V): u_ = (t*2.2+i/7) % 1; o.location = (-.2+.5*(i % 2), y+.35+.5*u_, .08+.10*u_); esc(o, .11*np.sin(np.pi*u_))
        C.pon((.10, y-3.75+.15*t, 1.18), (.04, y, 1.06), t, .006)
    return f
def pm2(D, w):
    global C; C = Cam(42, 5.6); calle(); n = nico(); c = Cerebrito(1.05); m = maleta(); m.location = (.50, -.95, 0); B, b = bigote(1.25), bigote(.85); g = tarjeta('ME LLAMO\nROBERTO', '#FFF7E8', '#C23B2E', .66, .34, .115); s0 = vacio(); so = mat('somb', '#4A3A2A', .9); torno((0, 0, 0), [(.40, 0), (.40, .03), (.27, .035), (.25, .24), (.20, .27)], so, s0); torno((0, 0, .035), [(.276, 0), (.272, .05)], mat('ptx2', '#F0383A', .8), s0); tn = w('nombre', .75); O = Onom(C, 'SÍ, CLARO...', 760, 380, 60, tn+.1, .8, '#2B2340', '#FFD84A', 6)
    def f(t):
        k = R(t, .05, .25, 1.8); e = pulso(t, tn-.05, .3); n.posa(pos=(-.22, -1.0, 0), giro=-2, cab=(2, 4*np.sin(5*t), 0), cara=c_(dict(PICARO, open=0, smile=.2, w=.05), t, 1, gx=.9*np.sign(np.sin(6*t)), bzp=.6*e, bzm=.6*e), manoI=(.19, -.36, .68), dedI=(-.8, -.2, .2), palI=(0, 1, 0), manoD=(-.19, -.36, .68), dedD=(.8, -.2, .2), palD=(0, 1, 0), **PIE); M = n.M['cab']; pone(B, M, (0, -.345, 1.075+.6*(1-min(k, 1))), (0, 6*np.sin(9*t)*e, 0)); pone(s0, M, (0, -.01, 1.50+.7*(1-min(k, 1))), (-6, 0, 0)); suelta(g, (-.22, -1.46, .80+.01*np.sin(7*t)), (-6, 0, 0), 1.)
        c.posa(pos=(.50, -.95, .50), giro=-10, cara=c_(dict(PICARO, open=0, smile=.3, w=.06), t, 2, gx=-.9*np.sign(np.sin(6*t))), manoI=(.33, -.08, .18), manoD=(-.33, -.08, .18)); pone(b, c.M['cab'], (0, -.262, .268), (0, 0, 0)); C.pon((.10, -4.85+.3*E(t, 0, D), 1.30), (.10, -1., 1.14), t)
    return f
# ---------- por que ----------
def pp1(D, w):
    global C; C = Cam(40, 5.6); _sof(); n = nico(); P_ = Punto(); O = Onom(C, '¿¿POR QUÉ??', 540, 345, 96, .04, D, '#FFF7E8', '#6C5BB0', -3)
    def f(t): k = R(t, .05, .25, 1.5); n.posa(pos=(-.18, -.5, 0), cab=(-3, 8*k, 0), cara=c_(dict(open=.05*abs(np.sin(11*t)), w=.08, smile=-.1, bz=.9, brol=12), t, 1), **HOM(k), **PIE); P_.posa((.33, -.82, 1.22+.03*np.sin(6*t)), .155, gx=-.7, gz=.4, ab=.06, an=.9, giro=-10, rol=8*np.sin(6*t)); C.pon((.05, -3.75+.3*E(t, 0, D), 1.36), (.08, -.4, 1.18), t)
    return f
def pp2(D, w):
    global C; C = Cam(38, 6.3); limbo('#4FB5AC'); n = nico(); g = vacio(); m = mat('boc#FFFFFF', '#FFFFFF', .7, emis=.12); caja((0, 0, 0), (1.02, .20, .78), m, g, .095); q = torno((-.22, 0, -.46), [(.001, -.15), (.13, .15)], m, g, 24); q.scale = (1, .6, 1); texto('OK.', (0, -.112, .215), .22, mat('bct#2B2340', '#2B2340', .8), g, .004, 0); ojo = []; tc, tv = w('cara', .5), w('voz', .8)
    for s in (-1, 1): e = vacio(); bola((0, 0, 0), (.105, .05, .125), mat('ojo_blanco', '#FBF6EC', .25), e); cil((0, .012, 0), .118, .03, mat('neg', '#2B2340', .6), e, rot=(90, 0, 0)); bola((0, -.045, 0), (.045, .02, .055), mat('pupp', '#1A1420', .2), e, n=18); ojo.append((e, s))
    bo = vacio(); bola((0, 0, 0), (.15, .05, .075), mat('bocaP', '#D9382E', .6), bo); caja((0, -.04, .045), (.18, .03, .03), mat('dientes', '#FFF9EE', .35), bo, .008); O = Onom(C, '¡PLOP!', 770, 318, 66, tc+.02, .5, '#2B2340', '#FFD84A', 7); O2 = Onom(C, '¡PLOP!', 770, 318, 66, tv+.02, .5, '#FFF7E8', '#F0383A', -6)
    def f(t):
        P0 = AS((.34, -.1, 1.22+.015*np.sin(5*t))); suelta(g, tuple(P0), (0, 3*np.sin(5*t), -6), 1.)
        for e, s in ojo: u = max(0, t-tc-.05*(s > 0)); z = P0[2]-.03; h = z if u == 0 else .125+bota(u, .0, z-.125, .42, .5); suelta(e, (P0[0]+s*(.20+.16*min(u, 1)), P0[1]-.14-.55*min(u*2.4, 1)*(u > 0), h), (0, s*240*min(u, .9), 0), 1.)
        u = max(0, t-tv); z = P0[2]-.22; suelta(bo, (P0[0]-.0, P0[1]-.14-.75*min(u*2.4, 1), z if u == 0 else .08+bota(u, 0., z-.08, .38, .5)), (0, 0, 0), 1.+.12*np.sin(14*t)*(u == 0)); k = E(t, tc, tc+.2); n.posa(pos=(-.60, .05, 0), giro=26, cab=(2+10*k, 0, 0), cara=c_(dic(NEUTRO, dict(SUSTO, open=.06), k), t, 1, gx=.6, gz=-.7*k), **mez(HOM(.1), HOM(.9), k), **PIE); C.pon((0, -4.5+.3*E(t, 0, D), 1.30), (0, 0, .78), t, golpe(t, tc+.42, .01))
    return f
def _mural(noche=False):
    g = vacio((.22, .30, 1.42)); caja((0, .05, 0), (1.40, .06, 1.40), mat('madera_e', '#C98F5A', .65, ruido=.12), g, .02); caja((0, .015, 0), (1.28, .03, 1.28), mat('negro_h', '#1B1420', .9), g, .01); L = []; Cc = ['#8FD3F0', '#8FD3F0', '#FFD84A', '#8FD3F0', None, '#BFE8F8', '#7CC46B', '#5FA05A', '#7CC46B']
    for i, k in enumerate(Cc):
        x, z = -.42+.42*(i % 3), .42-.42*(i//3)
        if k: p = vacio((x, -.02, z), g); caja((0, 0, 0), (.405, .05, .405), mat('pz'+k, k, .7), p, .02); L.append(p)
    for i, x, z, r in ((0, 0, .02, .09), (3, .0, -.05, .07)): p = L[i]; [bola((x+q*.08, -.03, z+(.03 if q == 0 else 0)), (r, .02, r*.75), mat('nubp', '#FFFFFF', .8, emis=.2), p, n=16) for q in (-1, 0, 1)]
    bola((0, -.03, 0), (.13, .02, .13), mat('solq', '#FF9A2E', .6, emis=.4), L[2], n=24); [bola((q, -.03, .03), (.035, .015, .035), mat('fl#FF7F9C', '#FF7F9C', .7), L[j], n=12) for j, q in ((5, -.08), (6, .06), (7, .02), (5, .1))]; return g, L
def pp3(D, w):
    global C; C = Cam(36, 6.3); sala(); g, L = _mural(); n = nico(); c = Cerebrito(1.1); th, tr = w('huecos', .6), w('rellena', .85); caja((.22, -.32, .40), (.52, .42, .80), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .03); pz = vacio(); caja((0, 0, 0), (.40, .06, .40), mat('pzm', '#F0383A', .6), pz, .02); texto('?', (0, -.035, 0), .30, mat('txb', '#FFFFFF', .6, emis=.4), pz, .004, 0); O = Onom(C, '¡PAM!', 300, 380, 110, tr+.05, .6, '#FFF7E8', '#F0383A', -7); O2 = Onom(C, 'GRRR', 280, 420, 76, th, .6, '#2B2340', '#FFD84A', 6, tiem=2.); nv = nico
    def f(t):
        a = E(t, th-.3, th)*(1-E(t, tr-.25, tr)); gol = E(t, tr-.05, tr+.03); c.posa(pos=(.22+.012*np.sin(50*t)*a, -.34, .80-.0*gol), giro=-14+20*np.sin(3*t)*(t < th-.3), cuerpo=(-4+10*gol, 0, 0), manoI=(.30, -.05, .44+.12*gol), manoD=(-.30, -.05, .44+.12*gol), cara=c_(dic(dict(NEUTRO, open=.02), dic(dict(open=.03, w=.12, smile=-.4, brol=-22, lid=.1), FELIZ, gol), min(1, a+gol)), t, 2, gx=.2, gz=.3, guino=.5*abs(np.sin(24*t))*a)); q0 = AS((.62, -.55, 1.95)); q1 = AS((.22, .235, 1.42)); s = R(t, th-.05, .2, 1.8); suelta(pz, tuple(q0*(1-gol)+q1*gol), (0, 14*(1-gol)-7*gol, 0), max(s, 1e-3)*(1+.0*gol))
        [setattr(p, 'rotation_euler', (0, np.radians((7 if i % 2 else -6)*golpe(t, tr, 1, 3)*np.cos(24*(t-tr))), 0)) for i, p in enumerate(L)]; n.posa(pos=(-.66, -.35, 0), giro=26, cab=(-4, 0, -8), cara=c_(dic(NEUTRO, dict(SUSTO, open=.05), gol), t, 1, gx=.6, gz=.2), **mez(dict(manoI=(.30, -.05, .50), manoD=(-.30, -.05, .50)), HOM(.7), gol), **PIE); C.pon((-.02, -4.55+.4*E(t, 0, D), 1.52), (-.06, 0, 1.32), t, golpe(t, tr, .03))
    return f
def pp4(D, w):
    global C; C = Cam(36, 6.3); G = sala(True); mundo('#4A2F6E', .7); L1 = luz((-1.2, -4.4, 2.6), (0, -.6, 1.1), 120, 1.2, '#FFE0C8'); L2 = luz((1.4, -3.6, 1.0), (0, -.6, 1.2), 50, 1.4, '#FF6A5A', sombra=False); luz((0, 2.6, 2.8), (0, -.5, 1.1), 150, 1.8, '#9A6CF0', sombra=False); n = nico(); c = Cerebrito(1.05); tm, tr, tp = w('miedo', .2), w('rellena', .5), w('peor', .8); K = [(tarjeta('ME ODIA', '#F0383A', '#FFF7E8', .98, .30, .175), -.22, 1.90, -6, tr-.05), (tarjeta('FUE EL CHISTE', '#2B2340', '#FFE27A', 1.12, .28, .130), .26, 1.64, 5, (tr+tp)/2), (tarjeta('SE ACABÓ', '#F0383A', '#FFF7E8', 1.16, .34, .195), -.07, .73, -3, tp-.05)]; O = Onom(C, '¡GLUPS!', 300, 420, 82, tm, .55, '#2B2340', '#FFD84A', -6)
    def f(t):
        k = E(t, tm-.1, tm+.15); v = np.sin(38*t)*k; n.posa(pos=(-.14+.008*v, -.55, 0), giro=6, pecho=(4*k, 0, 0), cab=(6*k, 0, 8*k), squash=1-.04*k, cara=c_(dic(NEUTRO, dict(open=.05, w=.12, smile=-.9, brol=22, bz=.8, teeth=1), k), 0, 0, gx=.5*np.sin(5*t), gz=.4*k), manoI=(.22, -.32, .86), dedI=(-.7, -.4, .2), palI=(-.3, 1, 0), manoD=(-.02, -.38, .80), dedD=(.8, -.3, .1), palD=(.2, 1, 0), **PIE); c.posa(pos=(.30-.008*v, -.92, .56), giro=-8, cuerpo=(0, -10*k, 0), manoD=(-.28, -.16, .34), manoI=(.18, -.26, .36), cara=c_(dic(NEUTRO, dict(open=.05, w=.12, smile=-.8, brol=20, bz=.8), k), 0, 0, gx=-.4*np.sin(5*t), gz=.4*k))
        for g, x, z, r, q in K: h = bota(t, q-.13, 1.6, .13, .3); suelta(g, (x, -1.05-.22*(z < 1), z+h if t > q-.14 else 9), (0, r+5*np.sin(26*(t-q))*golpe(t, q, 1, 6), 0), 1.)
        L2.data.energy = 50+40*np.sin(9*t)*k; C.pon((0, -4.55+.35*E(t, 0, D), 1.42), (0, -.6, 1.26), t, sum(golpe(t, q, .028) for *_, q in K))
    caja((.30, -.92, .28), (.44, .36, .56), mat('ped2', '#6C5BB0', .7), None, .03); return f
# ---------- el estudio ----------
def pe1(D, w):
    global C; C = Cam(38, 6.3); sala(); c = Cerebrito(1.45); g = tarjeta('EL ESTUDIO', '#2F8C6A', '#FFF7E8', 1.42, .40, .205); ga = gafas_lectura(); caja((0, -.8, .28), (.70, .5, .56), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .03); O = Onom(C, '¡CLONC!', 790, 660, 66, .22, .45, '#2B2340', '#FFD84A', 8)
    def f(t): h = bota(t, .02, 1.3, .16, .38); suelta(g, (0, -.6, 1.80+h), (0, 4*np.sin(24*t)*np.exp(-5*t), 0), 1.); c.posa(pos=(0, -.8, .56), giro=0, cuerpo=(-3, 6*np.sin(8*t), 0), manoI=(.38, -.08, .46), manoD=(-.38, -.08, .46), cara=c_(FELIZ, t, 3)); ga.matrix_world = c.M['cab']@Matrix.Translation((0, -.262, .372))@Matrix.Scale(2.0, 4); C.pon((.05, -4.3+.3*E(t, 0, D), 1.45), (0, -.7, 1.28), t, golpe(t, .18, .02))
    return f
def _mesa(y=-.55): caja((0, y, .62), (1.80, .60, .06), mat('madera_e', '#C98F5A', .65, ruido=.12), None, .02); caja((0, y+.02, .31), (1.62, .44, .56), mat('madera_e2', '#A86F42', .7, ruido=.12), None, .02)
def pe2(D, w):
    global C; C = Cam(36, 6.3); sala(); _mesa(); x = extra(1); tb, ts = w('broma', .6), w('serio', .85); so = vacio(); caja((0, 0, 0), (.52, .03, .34), mat('blanco_s', '#FFFBF2', .7, emis=.1), so, .012); [caja((s*.125, -.018, .075), (.30, .008, .02), mat('renglon', '#9FB2D6', .8), so, .001, (0, s*-34, 0)) for s in (-1, 1)]; bola((0, -.02, -.01), (.035, .012, .035), mat('ptx2', '#F0383A', .8), so, n=16); B = []
    for x_, s, k in ((-.44, 'BROMA', '#FFC94D'), (.44, 'EN SERIO', '#4E8FE0')):
        g = vacio((x_, -.72, .65)); torno((0, 0, 0), [(.23, 0), (.23, .05)], mat('neg', '#2B2340', .6), g); b = vacio((0, 0, .05), g); torno((0, 0, 0), [(.185, 0), (.185, .06), (.13, .10)], mat('bot'+k, k, .4, emis=.15), b); t_ = tarjeta(s, k, '#2B2340' if k == '#FFC94D' else '#FFFFFF', .70, .22, .118); t_.location = (x_, -.90, .40); B.append(b)
    O = Onom(C, '¡SEGURÍSIMO!', 540, 345, 96, tb-.75, .75, '#FFF7E8', '#6C5BB0', -4); O1 = Onom(C, '¡PAM!', 250, 480, 84, tb, .42, '#2B2340', '#FFD84A', -8); O2 = Onom(C, '¡PAM!', 830, 480, 84, ts, .45, '#FFF7E8', '#4E8FE0', 8)
    def f(t):
        a, b = pulso(t, tb-.14, .32), pulso(t, ts-.14, .32); [setattr(o, 'location', (0, 0, .05-.045*q)) for o, q in zip(B, (a > .75, b > .75))]; e = R(t, .1, .25, 1.6); suelta(so, (0, -.62, .92+.01*np.sin(6*t)), (-14, 0, 0), max(e, 1e-3)); x.posa(pos=(0, -.02, .10), giro=0, cab=(8-10*max(a, b), 0, 14*(b-a)), pecho=(8, 0, 12*(b-a)), cara=c_(dict(PICARO, open=.05*max(a, b), w=.11, bz=.5), t, 2, gx=.5*(b-a), gz=-.4*(1-max(a, b))), manoD=(-.37+.0*a, -.52-.06*a, .92+.22*np.sin(np.pi*min(1, a*.0+E(t, tb-.45, tb-.1)*(1-E(t, tb-.1, tb))))-.05*a), dedD=(-.2, -1, -.1), palD=(0, 0, -1), manoI=(.37, -.52-.06*b, .92+.22*np.sin(np.pi*min(1, E(t, ts-.40, ts-.1)*(1-E(t, ts-.1, ts))))-.05*b), dedI=(.2, -1, -.1), palI=(0, 0, -1), **PIE); C.pon((.04, -4.5+.3*E(t, 0, D), 1.62), (0, -.4, 1.00), t, golpe(t, tb, .016)+golpe(t, ts, .016))
    return f
def pe3(D, w):
    global C; C = Cam(36, 6.3); limbo('#5E8FC9'); x = extra(1); c = Cerebrito(1.1); tp = w('poco', .5); g = vacio((0, .35, 1.86)); caja((0, 0, 0), (1.66, .08, .34), mat('neg', '#2B2340', .6), g, .05); caja((0, -.03, 0), (1.56, .06, .25), mat('barv', '#FF8F7A', .7), g, .02); re = caja((0, -.045, 0), (1.56, .06, .25), mat('barl', '#5DD08A', .6, emis=.25), g, .02); [caja((q, -.08, 0), (.012, .01, .25), mat('neg', '#2B2340', .6), g, .001) for q in (0,)]; tx = [titulo(f'{i} %', (-.0, -.25, 2.30), .36, '#FFF7E8', None, .05, .7) for i in (12, 28, 41, 50, 56)]; lb = tarjeta('ACIERTAN', '#FFF7E8', '#2B2340', .90, .20, .125); lb.location = (.36, .2, 1.56); O = Onom(C, '¿¿SOLO??', 330, 1115, 66, tp+.35, .9, '#2B2340', '#FFD84A', -6)
    def f(t):
        k = E(t, .15, tp+.15); v = .56*k; re.scale = (max(v, 1e-3), 1, 1); re.location.x = -.78+.78*v; i = min(4, int(k*4.999)); [setattr(o, 'hide_render', j != i) for j, o in enumerate(tx)]; j = E(t, tp, tp+.2); x.posa(pos=(-.42, -.35, -.18), giro=8, cab=(-6+4*j, 0, 0), cara=c_(dic(PICARO, dict(CORTE, open=.03), j), t, 2, gz=.7*(1-j), gx=.3*(1-j)), **mez(dict(manoI=(.20, -.30, .72), manoD=(-.20, -.30, .72)), dict(manoI=(.30, -.22, 1.02), manoD=(-.30, -.22, 1.02)), j), **PIE); c.posa(pos=(.48, -.45, .34), giro=-10, cuerpo=(0, 5*np.sin(7*t), 0), manoD=(-.30, -.10, .56), manoI=(.34, -.10, .22), cara=c_(dic(PICARO, FELIZ, j), t, 3, gx=-.3, gz=.4)); C.pon((0, -4.6+.25*E(t, 0, D), 1.60), (0, 0, 1.58), t, golpe(t, tp+.12, .02))
    caja((.48, -.45, .17), (.46, .40, .34), mat('ped', '#FFF6E6', .7), None, .03); return f
def pe4(D, w):
    global C; C = Cam(38, 6.3); calle(); n = nico(); c = Cerebrito(1.05); g = vacio(); m = mat('oro', '#F2B63C', .25, metal=.75); cil((0, 0, 0), .33, .07, m, g, rot=(90, 0, 0), n=48); cil((0, 0, 0), .285, .078, mat('oro2', '#FFD978', .35, metal=.4), g, rot=(90, 0, 0), n=48); texto('BROMA', (0, -.045, 0), .128, mat('txev', '#2B2340', .8), g, .004, 0); texto('EN\nSERIO', (0, .045, 0), .145, mat('txev', '#2B2340', .8), g, .004, 0, r=(90, 0, 180)); tl = w('lanzar', .4); O = Onom(C, '¡CLINC!', 270, 420, 84, tl, .5, '#2B2340', '#FFD84A', -7)
    def f(t):
        u = max(0, t-tl); z = 1.58+.42*np.sin(np.pi*min(u/.95, 1)); a = 360*2.5*min(u/.95, 1); suelta(g, (.10, -1.30, z), (0, 0, a), 1.); k = np.sin(np.pi*min(u/.95, 1)); n.posa(pos=(-.56, -.85, 0), giro=18, cab=(-10-8*k, 0, 0), cara=c_(dict(SUSTO, open=.05), t, 1, gx=.5, gz=.6), manoI=(.32, -.34, .98+.18*pulso(t, tl-.08, .25)), dedI=(.2, -.5, .6), palI=(0, 0, 1), manoD=(-.30, -.05, .50), **PIE); c.posa(pos=(.56, -.95, .55), giro=-20, cuerpo=(-10-6*k, 0, 0), manoI=(.30, -.10, .44), manoD=(-.30, -.10, .44), cara=c_(dict(FELIZ, open=.08), t, 3, gx=-.4, gz=.7)); C.pon((.02, -4.6+.25*E(t, 0, D), 1.35), (0, -1, 1.36), t, foco=3.3)
    caja((.56, -.95, .275), (.44, .40, .55), mat('barro', '#C4694A', .8), None, .04); return f
# ---------- que hacer ----------
def campana_cristal():
    g = vacio(); m = mat('cris', '#DDF6FF', .05, alfa=.26, emis=.05); torno((0, 0, 0), [(.20, 0), (.20, .20), (.18, .29), (.12, .36), (.03, .39)], m, g, 40); bola((0, 0, .41), .032, mat('laton', '#E2B04A', .3, metal=.7), g, n=16); torno((0, 0, -.03), [(.24, 0), (.24, .03)], mat('madera_e', '#C98F5A', .65, ruido=.12), g); return g
def pq1(D, w):
    global C; C = Cam(36, 6.3); _sof(); n = nico(); c = Cerebrito(1.1); mo = movil(); ca = campana_cristal(); tc, td = w('contestar', .5), w('dos', .75); caja((0, -.62, .52), (1.10, .46, .05), mat('madera_e', '#C98F5A', .65, ruido=.12), None, .02); [cil((x, -.62, .25), .03, .5, mat('madera_e2', '#A86F42', .7, ruido=.12)) for x in (-.45, .45)]; K = [(tarjeta('1', '#4E8FE0', '#FFFFFF', .42, .46, .36), -.62, -6), (tarjeta('2', '#FF8F4D', '#FFFFFF', .42, .46, .36), .62, 6)]; O = Onom(C, '¡CLIN!', 290, 860, 80, tc+.02, .5, '#2B2340', '#FFD84A', -7); O2 = Onom(C, '¿QUÉ HACER?', 540, 345, 96, .05, .75, '#FFF7E8', '#2F8C6A', -3)
    def f(t):
        k = E(t, tc-.5, tc-.1); r = E(t, tc+.15, tc+.45); base(n, t, pos=(-.10, .45, 0), cab=(8-6*r, 0, -6*(1-r)), cara=c_(dic(dict(PENA, open=0), dict(SONRIE, open=.0), r), t, 1, gz=-.5*(1-r)+.2*r, gx=.6*np.sin(4*t)*E(t, td, td+.2)), manoI=tuple(AS(TELI['manoI'])*(1-k)+AS((.26, -.46, .74))*k), manoD=tuple(AS(TELD['manoD'])*(1-k)+AS((-.20, -.52, .74))*k)); u = AS(n.mano('D', .08, .05))+(.02, -.02, .05); suelta(mo, tuple(u*(1-k)+AS((0, -.66, .67))*k), (-25+13*k, 0, 160*(1-k)), 1.2); h = .9*(1-E(t, tc-.18, tc)); ca.location = (0, -.66, .575+h if t > tc-.45 else 9)
        c.posa(pos=(.56, .42, .43), giro=-14, cuerpo=(0, 5*np.sin(6*t), 0), manoI=(.34, -.08, .24+.2*E(t, td-.1, td)), manoD=(-.34, -.08, .24+.2*E(t, td-.1, td)), cara=c_(dic(MOSCA, FELIZ, E(t, td-.1, td)), t, 3, gx=-.5*(t < td)))
        for i, (g, x, r_) in enumerate(K): s = R(t, td-.05+.16*i, .24, 1.8); suelta(g, (x, -.10, 1.98+.015*np.sin(5*t+i)), (0, r_, 0), max(s, 1e-3))
        C.pon((.04, -4.05+.25*E(t, 0, D), 1.52), (0, .2, 1.34), t, golpe(t, tc, .014)+golpe(t, td, .01))
    return f
def pq2(D, w):
    global C; C = Cam(38, 6.3); calle(); a = amiga(); mo = movil(); T_ = tarjeta('1', '#4E8FE0', '#FFFFFF', .26, .28, .22); O = Onom(C, '¡TARDE, TARDE!', 540, 345, 86, .05, D, '#FFF7E8', '#F0383A', -4)
    def f(t): y = .6-2.2*t; a.posa(pos=(0, y, 0), pecho=(14, 0, 6*np.sin(14*t)), cab=(-10, 5*np.sin(14*t), 0), cara=c_(dict(open=.09, w=.10, smile=-.1, bz=1., brol=12), 0, 0), manoI=(.34, -.30*np.sin(14*t)-.1, .82), manoD=(-.34, .30*np.sin(14*t)-.1, .82), **CORRE(t, 14)); u = AS(a.mano('D', .08, .05)); suelta(mo, tuple(u+(0, -.02, .04)), (-10, 10, 0), 1.2); suelta(T_, (.62, y-.1, 1.34), (0, 6, 0), 1.); C.pon((.05, y-3.7, 1.2), (0, y, 1.12), t, .008)
    return f
def pq3(D, w):
    global C; C = Cam(36, 6.3); bano(); a = amiga(); mo = movil(); p = pato(); T_ = tarjeta('2', '#FF8F4D', '#FFFFFF', .26, .28, .22); r = np.random.default_rng(3); es = [bola((r.uniform(-.85, .85), .35+r.uniform(-.26, .10), .60+r.uniform(-.03, .06)), .09+.06*r.uniform(), mat('espuma', '#FFFFFF', .6, emis=.10), n=18) for _ in range(46)]; O = Onom(C, 'GLU, GLU', 300, 380, 76, .1, .6, '#FFF7E8', '#3E7FD0', -6)
    def f(t): a.posa(pos=(-.05, .50, .06), hip=(0, .05, -.05), cab=(4, 5*np.sin(5*t), 0), cara=c_(FELIZ, t, 2, gz=-.4), manoD=(-.30, -.36, .74), dedD=(.2, -.7, .8), palD=(0, 1, .4), manoI=(.44, -.16, 1.05+.05*np.sin(9*t)), pieI=(.1, -.2, .2), pieD=(-.1, -.2, .2)); telf(a, mo); p.location = (.66, .12, .66+.02*np.sin(6*t)); p.rotation_euler = (0, np.radians(6*np.sin(5*t)), np.radians(-20)); esc(p, 1.5); suelta(T_, (.66, .1, 1.70), (0, 6, 0), 1.); C.pon((.04, -3.75+.2*t, 1.55), (0, .3, 1.22), t)
    return f
def pq4(D, w):
    global C; C = Cam(36, 6.3); _sof(); n = nico(); mo = movil(); T_ = Tel(); T_.bur('OK.', -.20, .33, .12); T_.caja_txt(-.02); a = T_.escribe('¿Todo bien?', .098); av = avion(); tp = w('pregunta', .6); O = Onom(C, '¡FIUUU!', 290, 380, 80, tp+.05, .7, '#FFF7E8', '#4E9FE0', -8)
    def f(t):
        k = E(t, tp-.02, tp+.12); ver_n(a, int(round(11*lin(t, .05, tp-.12)))*(k < .5)); base(n, t, pos=(-.46, .50, 0), giro=10, cab=(8-8*k, 0, 4), cara=c_(dic(dict(open=0, w=.07, smile=.5), SONRIE, k), t, 1, gz=-.6*(1-k), gx=.3), manoI=(.14, -.40, .72+.02*np.sin(22*t)*(1-k))); telf(n, mo); T_.g.location = (.40, -.30, 1.30); T_.g.rotation_euler = (0, 0, np.radians(-9)); u = max(0, t-tp); suelta(av, (.34+.5*u, -.55-.6*u, 1.30+1.2*u), (-10, -28, 60), max(R(t, tp, .12, 1.2), 1e-3)*.9); C.pon((.05, -4.0+.2*E(t, 0, D), 1.50), (.04, .3, 1.30), t)
    return f
def pq5(D, w):
    global C; C = Cam(36, 6.3); _sof(); n = nico(); mo = movil(); c = Cerebrito(1.15); g = titulo('JAJA', (0, 0, 0), .34, '#FFD84A', None, .06, .6); ts, tj = w('sin', .45), w('jaja', .65); O = Onom(C, '¡UNA!', 300, 380, 96, w('una', .05), .6, '#FFF7E8', '#2F8C6A', -6); O2 = Onom(C, '¡ALTO!', 330, 380, 100, ts, .7, '#FFF7E8', '#F0383A', 6)
    def f(t):
        x = 1.35-.90*E(t, .1, ts-.05); k = R(t, ts-.12, .2, 1.4); K = min(max(k, 0), 1); cae = E(t, tj, tj+.3); s = np.sin(12*t)*(t < ts-.05); c.posa(pos=(x, -.55, .03*abs(s)), giro=-30+0*K, cuerpo=(0, 5*s, 0), squash=1-.06*cae, manoI=(.26, -.05, .60-.38*cae), manoD=(-.26, -.05, .60-.38*cae), cara=c_(dic(dict(FELIZ, brol=-10), PENA, E(t, ts, ts+.15)), t, 3, gx=-.6, gz=.4)); h = .86*(1-cae**2)+.16*cae; suelta(g, (x-.02, -.62-.35*cae, h+.03*abs(s)), (90-78*cae, 4*s, -16), 1.-.12*cae)
        n.posa(pos=(-.40, -.40, 0), giro=26, cab=(6*K, 10*np.sin(14*t)*E(t, ts, ts+.1)*0, 8*np.sin(14*t)*pulso(t, ts, .6)), cara=c_(dic(SONRIE, dict(MOSCA, brol=-14, lid=.3), K), t, 1, gx=.6, gz=-.3), **mez(TELD, TELD, 0), manoI=tuple(AS((.16, -.36, .92))*(1-K)+AS((.34, -.52, 1.02))*K), dedI=(.1, -.15, 1), palI=(.1, -1, .1), **PIE); telf(n, mo); C.pon((.05, -4.45+.35*E(t, 0, D), 1.32), (.04, -.4, 1.08), t, golpe(t, ts, .012)+golpe(t, tj+.26, .014))
    return f
# ---------- la otra persona ----------
def pz1(D, w):
    global C; C = Cam(38, 6.3); calle(False); mundo('#3A2A66', .55, '#7A4A7E'); luz((-3, -5, 6), (0, 0, 1), 260, 2., '#8E7CF0'); luz((0, 4.5, 3.2), (0, -.5, 1.2), 420, 1.2, '#FFB06A', sombra=False); L = luz((0, -5, 4), (0, 0, 1), 0, 2., '#EAF0FF', sombra=False); a = amiga(); n = nico(); c = Cerebrito(1.0); to = w('otra', .6); O = Onom(C, 'CHAN, CHAN...', 540, 345, 88, .4, to-.42, '#FFF7E8', '#6C2A5A', -3); O2 = Onom(C, '¡CHAAAN!', 540, 345, 104, to, D, '#FFF7E8', '#F0383A', 3); fz = luz((0, -3.6, 1.5), (0, -1.2, .7), 26, .8, '#D8CCFF', sombra=False); ar = vacio(); [bola(p, r, mat('seto', '#3F7A4C', .9, ruido=.2, escala=8), ar, n=24) for p, r in (((-.75, 0, .22), .34), ((-.35, .05, .26), .36), ((.1, 0, .24), .34), ((.5, .04, .25), .36), ((.85, 0, .2), .3))]; ar.location = (0, -1.55, .10); b1, b2 = bolsa(), bolsa('#EFE6D6')
    def f(t):
        q = max(np.exp(-((t-.55)*14)**2), np.exp(-((t-to-.03)*12)**2)); L.data.energy = 520*q; k = R(t, .1, .3, 1.3); fz.data.energy = 62+30*q; a.posa(pos=(.10, .7, 0), giro=180, cab=(6, 3*np.sin(3*t), 0), cara=c_(NEUTRO), manoI=(.34, -.10, .50), manoD=(-.16, -.36, .98), **PIE); u = AS(a.mano('I', .08, 0)); suelta(b1, tuple(u+(0, 0, -.45)), (0, 0, 0), .8)
        b2.location = (0, 0, -5); n.posa(pos=(-.42, -1.25, -.62+.14*min(k, 1.1)), giro=170, cab=(0, 0, 0), cara=c_(SUSTO), **PIE); v = E(t, to-.05, to+.1); n.posa(pos=(-.42, -1.20, -.60+.14*min(k, 1.1)-.05*v), giro=-14, cab=(-2, 0, 0), cara=c_(dic(dict(PICARO, open=0, brol=0), dict(SUSTO, open=.09), v), t, 1, gx=.55, gz=.1), **{**CARAS(.6), 'manoI': (.30, -.24, 1.0), 'manoD': (-.30, -.24, 1.0)}, **PIE); c.posa(pos=(.42, -1.25, .34*min(k, 1.1)), giro=12, cara=c_(dic(PICARO, dict(SUSTO, open=.08), v), t, 3, gx=-.5, gz=.2), manoI=(.30, -.12, .36), manoD=(-.30, -.12, .36)); C.pon((0, -4.6+.45*E(t, 0, D), 1.32), (.02, -.6, 1.18), t, .014*q, foco=3.4)
    return f
def pz2(D, w):
    global C; C = Cam(38, 6.3); calle(); a = amiga(); mo = movil(); b1, b2 = bolsa(), bolsa('#EFE6D6'); P_ = Punto(); b = bocadillo('OK', .16, '#FFFFFF', '#2B2340', 1); te = w('escribía', .55); na = [bola((0, 0, 0), .062, mat('naran', '#FF9A2E', .6), n=18) for _ in range(4)]; O = Onom(C, '¡UY, UY!', 270, 400, 84, .15, .6, '#2B2340', '#FFD84A', -8); O2 = Onom(C, '¡TIC!', 800, 640, 74, te, .5, '#FFF7E8', '#4E8FE0', 8); tp = te+.32
    def f(t):
        s = np.sin(7*t)*np.exp(-.5*t); a.posa(pos=(-.12, -1.0, 0), giro=4, pecho=(-4, 7*s, 0), cab=(6, -6*s, -4), cara=c_(dic(dict(open=.06, w=.09, smile=.3, bz=.9), FELIZ, E(t, tp-.1, tp+.1)), t, 2, gx=.4, gz=-.6), manoD=(-.30, -.26, .66), dedD=(0, -1, .1), palD=(1, 0, .2), manoI=(.24, -.40, 1.02+.01*np.sin(20*t)), dedI=(-.2, -.7, .8), palI=(0, 1, .4), pieI=(.12, 0, .05*max(0, s)), pieD=(-.12, 0, .05*max(0, -s))); u = AS(a.mano('I', .08, .05)); suelta(mo, tuple(u+(-.02, -.02, .05)), (-25, 0, 200), 1.25); v = AS(a.mano('D', .04, .06)); suelta(b1, tuple(v+(-.07, -.02, -.34)), (0, 7*s, 0), .95); suelta(b2, tuple(v+(.23, .05, -.38)), (0, -5*s, 8), .95)
        k = R(t, te, .22, 1.8); suelta(b, (.34, -1.35, 1.62), (0, 4, 0), max(k, 1e-3)); h = bota(t, tp-.10, .7, .12, .45); P_.posa((.56, -1.40, 1.565+h if t > tp-.12 else 9), .052, ab=.3, an=-.8, gx=-.4)
        for i, o in enumerate(na): q = .35+.22*i; z = bota(t, q, .75, .28, .55); o.location = (-.42-.16*(i-1.2)*max(0, t-q)*1.6, -1.45-.12*i, .06+z if t > q else -3)
        C.pon((.06, -4.55+.4*E(t, 0, D), 1.22), (.02, -1, 1.12), t, golpe(t, te, .008))
    return f
# ---------- cierre ----------
def pz3(D, w):
    global C; C = Cam(38, 6.3); limbo('#FF8F6B'); n = nico(); c = Cerebrito(1.15); B = [bocadillo(s, tm, k, ct, q) for s, tm, k, ct, q in (('"K"', .20, '#FFFFFF', '#2B2340', 1), ('"YA."', .17, '#FFE27A', '#2B2340', -1), ('"VALE."', .15, '#A9F0D6', '#2B2340', 1))]; Q = ((-.60, 2.02, -6), (.10, 2.24, 3), (.62, 1.86, 6)); T = (w('mensaje', .2), w('corto', .4), w('quitado', .65)); O = Onom(C, '¿Y EL TUYO?', 540, 1118, 70, w('sueño', .85)-.25, D, '#FFF7E8', '#2B3A5E', -3)
    def f(t):
        k = R(t, .1, .25, 1.4); K = min(max(k, 0), 1); n.posa(pos=(-.34, -.1, 0), giro=6, pecho=(5*K, 0, 0), cab=(0, 5*np.sin(4*t), 0), cara=c_(dict(SONRIE, open=.05*abs(np.sin(11*t)), w=.10, bz=.5), t, 1), manoD=(-.26, -.56*K-.1, .92), dedD=(.12, -1, .08), palD=(0, 0, -1), manoI=(.30, -.05, .50), **PIE); c.posa(pos=(.44, -.3, .50), giro=-8, cuerpo=(8*K, 6*np.sin(6*t), 0), manoD=(-.16, -.40, .28), manoI=(.34, -.10, .30), cara=c_(FELIZ, t, 3, open=.06))
        for (x, z, r), b, q in zip(Q, B, T): suelta(b, (x, .1, z+.012*np.sin(5*t+3*x)), (0, r+3*np.sin(4*t+x), 0), max(R(t, q-.05, .24, 2.), 1e-3))
        C.pon((0, -4.55+.3*E(t, 0, D), 1.46), (.02, 0, 1.40), t, sum(golpe(t, q, .008) for q in T))
    caja((.44, -.3, .25), (.46, .42, .50), mat('ped', '#FFF6E6', .7), None, .04); return f
def pz4(D, w):
    global C; C = Cam(36, 5.6); _sof(); n = nico(); mo = movil(); c = Cerebrito(1.1); tl, ts = w('leo', .1), w('solo', .5); tz = w('contesto', .75); O = Onom(C, 'BZZ, BZZ', 760, 560, 72, tz+.02, .5, '#2B2340', '#FFD84A', 7, tiem=2.)
    def f(t):
        g = E(t, D-.50, D-1/30); a = E(t, ts-.15, ts+.1)*(1-E(t, tz, tz+.2)); vi = np.sin(60*t)*.008*pulso(t, tz, .4); base(n, t, cab=tuple(AS((6-6*a, 0, 0))*(1-g)+AS(CAB0['cab'])*g), pecho=(3, 0, 0), cara=c_(dic(dic(SONRIE, PICARO, a), CAR0, g), t if t < D-.6 else 0, 1, gz=(-.6*(1-a)+.05*a)*(1-g)-.75*g, gx=0, open=.05*abs(np.sin(11*t))*(t < tz-.05)+0, lid=(.20*a)*(1-g)), manoD=(-.13+vi, -.39, .75)); telf(n, mo)
        c.posa(pos=(.62, .50, .43-2.4*E(t, tz+.10, tz+.42)), giro=-16, cuerpo=(0, 5*np.sin(6*t), 0), cara=c_(dic(SONRIE, PICARO, a), t, 3, gx=-.5)); C.pon(tuple(AS((.12, -3.2, 1.50))*(1-g)+AS(KA0[0])*g), tuple(AS((.12, .4, 1.36))*(1-g)+AS(KA0[1])*g), t, 0, foco=3.6*(1-g)+3.95*g)
    return f
def pportada(D, w):
    global C; C = Cam(36, 5.6); _sof(); n = nico(); mo = movil(); P_ = Punto(); O = Onom(C, '¿POR QUÉ\nCON PUNTO?', 540, 400, 118, -1, 9, '#FFF7E8', '#F0383A', -4, d=.62)
    def f(t): base(n, 0, pos=(-.34, .45, 0), giro=10, cab=(2, 0, 4), cara=c_(dict(SUSTO, open=.08, w=.07), 0, 0, gx=.7, gz=-.1), manoI=(.36, -.24, 1.16), dedI=(-.3, -.5, .8), palI=(-.6, -.6, 0)); telf(n, mo); P_.posa((.36, -.35, 1.50), .235, gx=-.7, gz=.1, ab=.25, an=1, giro=-14); C.pon((0, -3.0, 1.66), (0, .4, 1.56), 0., foco=3.4)
    return f
