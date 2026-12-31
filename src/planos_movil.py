"""Planos de "El movil que no vibro". Azul = tranquilo, rojo/amarillo = alerta."""
from decorados2 import *
from planos_quiza import letra, CL
from planos_silencio import pantalla
BR = dict(manoI=(.25, -.06, .42), manoD=(-.25, -.06, .42))
VACILA = dict(open=0, w=.06, smile=-.1, bz=.9, brol=12, pup=.8, low=.1)
def cinta(p, r=0): return tuple(p)
def mando():
    g = vacio(); caja((0, 0, 0), (.085, .035, .26), mat('mandoN', '#2A2440', .45), g, .015); [bola(((i % 3-1)*.022, -.019, .05-.030*(i//3)), (.009, .005, .009), mat('btm%d' % (i % 3), ['#FFFFFF', '#FFC24A', '#57E0C0'][i % 3], .5, emis=.4), g, n=10) for i in range(12)]; bola((0, -.019, .10), (.014, .007, .014), mat('btmr', '#FF3A55', .4, emis=1.2), g, n=14); return g
def platano():
    g = vacio(); m = mat('platano', '#FFD22E', .45, ruido=.05); a = np.linspace(-.9, .9, 15); c = bpy.data.curves.new('pl', 'CURVE'); c.dimensions = '3D'; s = c.splines.new('POLY'); s.points.add(14)
    for i, q in enumerate(a): s.points[i].co = (.17*np.cos(q)-.15, 0, .17*np.sin(q), 1); s.points[i].radius = max(.22, 1-abs(q/.9)**4*.75)
    c.bevel_depth = .036; c.bevel_resolution = 6; c.materials.append(m); o = enl(bpy.data.objects.new('pl', c)); o.parent = g; [bola((.17*np.cos(q)-.15, 0, .17*np.sin(q)), (.012, .012, .02), mat('plp', '#5A3A1E', .8), g, n=12) for q in (-.95, .95)]; return g
def con_cable(o, n, m='D', r=(0, 0, 0), e=1., d=(0, -.03, .06)): suelta(o, tuple(AS(n.mano(m, .06, .05))+d), r, e)
# ---------- autobus ----------
def _bus(gente=True, **k):
    L = luces((0, -.35, 1.1), '#FFDCC0', con='#FF8A4A', con2=AZ, m='#5058B8', **k); B_ = Bus(); n = Nico(); ex = [Extra(1), Extra(5, pant='#3E5A86'), Extra(4)] if gente else []; mo = [movil('#A8D0FF', 1.8) for _ in ex]; go = mat('goma', '#171430', .6); caja((PX+.43, -.65, 1.88), (.035, .012, .92), go, None, .004); bpy.ops.mesh.primitive_torus_add(major_radius=.075, minor_radius=.015, major_segments=28, minor_segments=8, location=(PX+.43, -.65, 1.36), rotation=(np.pi/2, 0, 0)); bpy.context.object.data.materials.append(mat('asac', '#FFF3DC', .35)); return L, B_, n, ex, mo
SENB = dict(hip=(0, .0, -.02), pieI=(.10, -.30, 0), pieD=(-.10, -.30, 0))
def _pasaje(ex, mo, t, k=0.):
    """viajeros sentados mirando el movil; con k>0 levantan la vista hacia Nico"""
    for i, (e, m) in enumerate(zip(ex, mo)):
        x = (-1.10, 0, 1.10)[i]; e.posa(pos=(x, .62, .20), squash=resp(t, i), **SENB, cab=(16*(1-k), 2*np.sin(2.6*t), 0), manoD=TELD['manoD'], dedD=TELD['dedD'], palD=TELD['palD'], manoI=(.15, -.34, .60), cara=c_(dic(dict(open=0, w=.05, smile=.05, lid=.28), dict(open=0, w=.05, smile=-.15, bz=.8), k), t, i+2, gz=-.7*(1-k)+.1*k, gx=-(x)*.55*k)); telf(e, m, .95)
AGARRA = dict(manoI=(.42, -.05, 1.24), dedI=(0, -.2, 1), palI=(0, -1, 0))
PX = -.02
def _nota(n, t, B_, k):
    """el temblor del bolsillo: pose que abre y cierra el video"""
    v = np.sin(46*t)*k; n.posa(pos=(PX+.006*v, -.62, 0), giro=3, squash=resp(t)+.004*v, hip=(.012*v, 0, 0), pecho=(4, 0, 0), cab=(9, 3*np.sin(2.6*t), -7), **PIE, **AGARRA, manoD=(-.31, -.08, .60), dedD=(.3, -.5, -.6), cara=c_(dict(SUSTO, open=.045, w=.055, bz=1., pup=.62), t, 1, gx=-.45, gz=-.85))
def _onb(o, t, k): zum(o, t, (PX-.12, -.86, .46), k, .95, 0, .09)
def pv1(D, w):
    global C; C = Cam(38, 3.6, yc=1010); L, B_, n, ex, mo = _bus(); o = ondas(); lb = luz((PX-.2, -1.15, .55), (PX-.15, -.6, .5), 0, .12, '#FFD84A', sombra=False); ts = w('si', .6); tv = w('vibrado', .85)
    def f(t):
        B_.act(t); k = 1-E(t, tv+.10, tv+.25); _nota(n, t, B_, k)
        q = E(t, ts-.05, ts+.12)
        if q > 0: v = np.sin(46*t)*k; n.posa(pos=(PX+.006*v, -.62, 0), giro=3, squash=resp(t)+.004*v, pecho=(4-6*q, 0, 0), cab=(9-9*q, 3*np.sin(2.6*t), -7+7*q), **PIE, **AGARRA, manoD=(-.31, -.08, .60), dedD=(.3, -.5, -.6), cara=c_(dic(dict(SUSTO, open=.045, w=.055, bz=1., pup=.62), dict(CORTE, bz=1., pup=.8), q), t, 1, gx=-.45*(1-q), gz=-.85*(1-q)))
        _pasaje(ex, mo, t); _onb(o, t, k*(1+.10*np.sin(20*t))); lb.data.energy = 5*k*(.6+.4*np.sin(30*t)); z = E(t, 0, D); C.pon((PX-.02, -3.15+.12*z, 1.22), (PX, 0, 1.02), t, .004*k+golpe(t, 0, .012)+golpe(t, tv+.1, .010), foco=2.45)
    return f
def pe5(D, w):
    """viaje tranquilo hasta que vuelve a vibrar: acaba justo como empieza el video"""
    global C; C = Cam(38, 3.6, yc=1010); L, B_, n, ex, mo = _bus(); o = ondas(); lb = luz((PX-.2, -1.15, .55), (PX-.15, -.6, .5), 0, .12, '#FFD84A', sombra=False); tv = w('vibra', .6)
    def f(t):
        s = t-D; B_.act(s); k = E(t, tv-.05, tv+.10); j = E(t, D-.65, D-.30); v = np.sin(46*s)*k; a = 1-k
        c0 = dict(SILBA, lid=.35); c1 = dict(SUSTO, open=.045, w=.055, bz=1., pup=.62); n.posa(pos=(PX+.006*v, -.62, 0), giro=3, squash=resp(s)+.004*v, hip=(.012*v, 0, 0), pecho=(4*j, 0, 0), cab=(9*j-6*k*(1-j), 3*np.sin(2.6*s)+6*np.sin(4*t)*a, -7*j), **PIE, **AGARRA, manoD=(-.31+.04*(1-j), -.08, .60-.16*(1-j)), dedD=(.3, -.5, -.6), cara=c_(dic(c0, c1, k), s, 1, gx=-.45*j, gz=-.85*j+.4*a)); _pasaje(ex, mo, s); _onb(o, s, k*(1+.10*np.sin(20*s))); lb.data.energy = 5*k*(.6+.4*np.sin(30*s)); z = E(t, 0, D); C.pon((PX-.02, -3.45+.30*z, 1.22), (PX, 0, 1.02), t, .004*k*E(t, D-.4, D), foco=2.75-.30*z)
    return f
def _saca(D, w, obj, t0, t1, grito, giro_o):
    """saca del bolsillo algo que NO es el movil"""
    global C; C = Cam(38, 3.4, yc=1010); L, B_, n, ex, mo = _bus(); H = halo((PX, .30, 1.45), .85, '#FFE08A', '#FF8A3A', .7, 'hbus'); lz = luz((PX-.2, -1.6, 1.9), (PX, -.5, 1.2), 0, .4, '#FFE0A0', sombra=False)
    def f(t):
        B_.act(t); a = E(t, t0-.22, t0+.06); b = E(t, t1-.10, t1+.10); m = AS((-.31, -.10, .52))*(1-a)+AS((-.30, -.34, 1.26 if grito else 1.02))*a; m = m*(1-b)+AS((-.33, -.38, .74))*b; h = golpe(t, t0+.06, 1, 7)
        n.posa(pos=(PX, -.62, 0), giro=2, squash=1+.05*pulso(t, t0-.02, .22)-.03*b, cab=((-9 if grito else 4)*a*(1-b)+10*b, 5*np.sin(14*t)*h, -4*a), **PIE, **AGARRA, manoD=tuple(m), dedD=(-.1, -.25, 1), palD=(.2, 1, 0) if not grito else (0, -1, 0), cara=c_(dic(dic(VACILA, dict(FELIZ, open=.13, bz=.9) if grito else dict(SONRIE, bz=.7), a), dict(CORTE, lid=.12, bz=.2, open=0), b), t, 1, gx=-.45, gz=(.45 if grito else -.1)*(1-b)-.45*b))
        con_cable(obj, n, 'D', giro_o(t, b), max(1e-3, 1.35*E(t, t0-.12, t0+.02))); _pasaje(ex, mo, t, E(t, t0+.05, t0+.25) if grito else 0.); em(H, .15+1.0*a*(1-b)); lz.data.energy = 40*a*(1-b); C.pon((PX+.05*np.sin(t), -3.25+.28*E(t, 0, D), 1.34), (PX-.02, 0, 1.14), t, golpe(t, t0, .012)+golpe(t, t1, .010), foco=2.45)
    return f
def pv2(D, w): return _saca(D, w, mando(), w('sacas', .2), w('nada', .5), False, lambda t, b: (0, 0, 8*np.sin(4*t)))
def pv3(D, w): return _saca(D, w, platano(), w('ahora', .35), w('nada', .75), True, lambda t, b: (0, 10+8*np.sin(10*t)*(1-b), 20))
# ---------- oficina ----------
def _ofi(e=1., c=(0, -.2, 1.1), **k): L = luces(c, '#FFD8B0', con='#FF7A3A', con2='#4F8CFF', m='#5A4AA8', e=e, **k); return L, Oficina()
def pv4(D, w):
    """el movil, solito en la mesa, vibrando"""
    global C; C = Cam(46, 2.8, yc=1010); L, O_ = _ofi(.8, (0, -.4, .9)); F_ = Fono([('3', .16, .52), ('LLAMADAS\nPERDIDAS', -.26, .095)], '#E8364F'); o = ondas(3, '#FF6F7F'); n = Nico(); te, tm = w('estaba', .5), w('mesa', .75); O_.f.location.x = -.72; O_.f.rotation_euler[2] = np.pi; O_.lf.location.x = -.48
    def f(t):
        b = E(t, .05, .2)*(.55+.45*np.sign(np.sin(9*t))); v = np.sin(60*t)*b; F_.g.location = (-.10+.008*v, -.62, 1.03); F_.g.scale = (.50,)*3; F_.g.rotation_euler = (np.radians(-8), 0, np.radians(-7+1.5*v)); F_.luz(.9+.4*b); k = E(t, te-.1, te+.25); zum(o, t, (-.10, -.60, 1.05), b*(1-k), 1.0, 0, .19); s = 11*t
        n.posa(pos=(1.25-.79*k, .50, 0), giro=-12, squash=resp(t), cab=(6*(1-k), 0, -14*k), **PIE, manoI=(.29, -.10+.05*np.sin(s), .50), manoD=(-.29, -.10-.05*np.sin(s), .50), cara=c_(dic(VACILA, dict(CORTE, lid=.15, bz=.7), E(t, tm-.1, tm+.1)), t, 1, gx=-.6*k, gz=-.55)); C.pon((.06+.05*np.sin(t), -2.65+.25*E(t, 0, D), 1.24), (.14, 0, 1.12), t, .002*b+golpe(t, tm, .012), foco=2.05+.4*k)
    return f
# ---------- aula y votacion ----------
def _aula(p, **k): L = luces((0, -.2, 1.1), '#FFE6C8', con='#FFB04A', con2='#5DE0C8', m='#5A58B8', **k); return L, Aula(p)
def pk1(D, w):
    global C; C = Cam(40, 3.4, yc=1010); L, A = _aula('NORMAL'); n = Nico(); c = Cer(1.15); caja((.34, -.32, .20), (.44, .38, .40), madera('mesac', '#A5623A', .32, 0), None, .03); tl = w('loco', .7)
    def f(t):
        k = E(t, tl-.05, tl+.20); p = abs(np.sin(9*t)); n.posa(pos=(-.32, -.02, 0), squash=1+.02*k*np.sin(9*t), cab=(4*(1-k), 7*np.sin(3*t)*k, 12), **PIE, manoI=(.14, -.30, .56), manoD=(-.20, -.30, .62), cara=c_(dic(dict(PENA), dict(SONRIE, lid=.1), k), t, 1, gx=.5)); c.posa(pos=(.34, -.32, .40), giro=10, manoD=(-.35, -.04, .36+.05*p), manoI=(.32, -.10, .22), cara=c_(dict(SONRIE), t, 3, gx=-.7)); C.pon((.02, -3.15+.2*E(t, 0, D), 1.38), (.02, 0, 1.18), t, foco=2.95)
    return f
def pk2(D, w):
    global C; C = Cam(37, 4.4, yc=1010); L, A = _aula('¿TE PASA?'); ex = [Extra(i) for i in (1, 4, 5, 2)]; X = ((-.80, -.05), (-.27, -.62), (.31, -.62), (.84, -.05)); [A.pupitre(x, y-.36) for x, y in X]; mo = [movil('#A8D0FF', 1.8) for _ in ex]; tp = w('pasaba', .8); tc = w('trescientos', .4)
    def f(t):
        for i, (e, (x, y)) in enumerate(zip(ex, X)):
            k = E(t, tp-.25+.07*i, tp-.02+.07*i); e.posa(pos=(x, y+.05, 0), giro=-x*8, squash=resp(t, i)+.03*k*abs(np.sin(9*t+i)), cab=(4*(1-k), 5*np.sin(3*t+i), 0), **PIE, manoI=tuple(AS((.17, -.34, .70))*(1-k)+AS((.25, -.12, 1.52))*k), dedI=(0, -.1, 1) if k > .4 else (-.3, -.9, .1), palI=(0, -1, 0), manoD=(-.17, -.34, .70), dedD=(.3, -.9, .1), cara=c_(dic(dict(open=0, w=.055, smile=.05, bz=.3), dict(FELIZ, open=.07), k), t, i, gx=.4*np.sin(2*t+i))); suelta(mo[i], (x+.13, y-.42, .635), (90, 0, 15), 1.)
        C.pon((-.30+.30*E(t, 0, D), -4.55+.35*E(t, 0, D), 1.62), (0, 0, 1.26), t, golpe(t, tp, .008), foco=3.9)
    return f
XV = (-.60, 0, .60)
class Voto:
    """tres paneles con diez moviles cada uno: se iluminan 1, 5 o 9"""
    def __init__(s):
        s.g, s.on, s.of, s.le = [], [], [], []
        for i in range(3):
            g = vacio(); caja((0, 0, 0), (.53, .06, 1.02), mat('pav%d' % i, ('#1E3F9A', '#12665A', '#8A1F58')[i], .5, emis=.12), g, .05); caja((0, .016, 0), (.57, .05, 1.06), mat('votb', '#FFFDF6', .6, emis=.1), g, .06); a, b = [], []
            for j in range(10): p = (-.115+.23*(j % 2), -.045, .36-.18*(j//2)); a.append(caja(p, (.085, .03, .145), mat('mvo%d' % i, CL[i], .4, emis=1.7), g, .012)); b.append(caja(p, (.085, .03, .145), mat('mvf', '#1B1734', .5), g, .012))
            s.g.append(g); s.on.append(a); s.of.append(b); s.le.append(letra('ABC'[i], CL[i]))
    def pon(s, i, p, e, n, t=0, r=0, tiem=0.):
        suelta(s.g[i], p, (0, r, 0), max(1e-3, e))
        for j in range(10): a = j < n; fr(s.on[i][j], a); fr(s.of[i][j], not a); s.on[i][j].rotation_euler = (0, np.radians(9*tiem*np.sin(50*t+j)), 0)
        suelta(s.le[i], (p[0], p[1]-.05, p[2]+.68*e), (0, 0, 0), max(1e-3, e*.80))
def _plato2(): limbo('#3A1F8A'); L = luces((0, 0, 1.2), '#FFF0E0', con='#FF4FA0', con2='#4F8CFF', m='#5A46C0'); cortinon('#4A2AA0', luces=True, zl=3.62); return L
def pk3(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L = _plato2(); c = Cer(1.55); m, _ = micro(); P = titulo('?', (0, 0, 0), .95, '#FFD84A', None, .09, .7); tc = w('cuántos', .3)
    def f(t): s = bota(t, .08, 1., .13, .4); c.posa(pos=(.02, -.45, .03+s), squash=1-.10*golpe(t, .10, 1, 8), cuerpo=(-5, 6*np.sin(6*t), 0), manoD=(-.24, -.36, .20), manoI=(.36, -.14, .44+.05*np.sin(9*t)), dedI=(.2, -.2, 1), cara=c_(dict(FELIZ, open=.05+.08*abs(np.sin(13*t)), brol=-10), t, 3)); en_micro(m, c.mano('D'), (-10, 14, 0), 1.05); suelta(P, (0, .2, 1.78), (90, 0, 16*np.sin(4*t)), max(1e-3, R(t, tc-.1, .28, 1.9))); C.pon((.08*np.sin(t), -3.75+.35*E(t, 0, D), 1.32), (0, 0, 1.12), t, golpe(t, .1, .015), foco=3.1)
    return f
def pk4(D, w):
    global C; C = Cam(38, 5.0, yc=1010); L = _plato2(); V_ = Voto(); c = Cer(.95); T = [.06, w('b:', .33), w('c:', .66)]
    def f(t):
        for i in range(3): u = pulso(t, T[i], .35); V_.pon(i, (XV[i], -.10, 1.17+.05*u), R(t, T[i]-.05, .28, 1.7)*(1+.06*u), (1, 5, 9)[i], t, 0, 1. if t < T[i]+.9 else .35)
        i = sum(t > q for q in T)-1; q_ = (-.6, 0, .6)[max(0, i)]; c.posa(pos=(.55*q_, -.75, .03+.10*pulso(t, T[max(0, i)], .3)), giro=0, squash=resp(t), manoI=(.26, -.10, .52), manoD=(-.26, -.10, .52), dedI=(0, 0, 1), dedD=(0, 0, 1), cara=c_(dict(SONRIE, open=.06*abs(np.sin(12*t))), t, 3, gx=.4*np.sign(q_), gz=.7)); C.pon((.12*np.sin(.8*t), -4.42+.30*E(t, 0, D), 1.36), (0, 0, 1.28), t, sum(golpe(t, q, .010) for q in T), foco=3.95)
    return f
def pk5(D, w):
    global C; C = Cam(38, 5.0, yc=1010); L = _plato2(); V_ = Voto(); c = Cer(.95); T = [w('tres', .1), w('dos', .4), w('uno', .7)]
    def f(t):
        n = sum(t > q for q in T); q = int(t*(5+2*n)) % 3
        for i in range(3): V_.pon(i, (XV[i], -.10, 1.17), 1.08 if q == i else .95, (1, 5, 9)[i], t, 3*np.sin(9*t+i), float(q == i))
        c.posa(pos=(0, -.75, .03), squash=1+.05*np.sin(14*t), manoI=(.18, -.28, .34), manoD=(-.18, -.28, .34), cara=c_(dict(SUSTO, open=.02, w=.06, smile=-.3), .3, 3, gx=.8*np.sin(9*t), gz=.5)); L['clave'].data.energy = 60+60*(q == 1); C.pon((0, -4.30+.30*E(t, 0, D), 1.36), (0, 0, 1.28), t, .003*n+sum(golpe(t, x, .012) for x in T), foco=3.75)
    return f
def pk6(D, w):
    """gana la C: nueve moviles vibran y uno ronca"""
    global C; C = Cam(40, 4.2, yc=1010); L = _plato2(); H = halo((0, .9, 1.3), 1.2, '#FFC24A', '#F0307A', .8, 'hk6'); V_ = Voto(); cf = confeti(44); tc, tn = w('c.', .1), w('nueve', .45); c = Cer(1.0); g = titulo('9 DE 10', (0, 0, 0), .27, '#FFFFFF', None, .06, .6)
    def f(t):
        a = E(t, tc-.05, tc+.25); [V_.pon(i, (XV[i]*(1+1.6*a), -.10, 1.17), max(1e-3, 1-a), (1, 5, 9)[i], t) for i in (0, 1)]; V_.pon(2, (.60-.25*a, -.10-.25*a, 1.17-.03*a), 1+.22*a+.08*pulso(t, tc, .3), 9, t, 2*np.sin(8*t)*a, 1.); lanza(cf, t, tc+.05, (.2, -.6, 1.7), 1.15); s = abs(np.sin(8*t)); c.posa(pos=(-.33, -.62, .03+.16*s*a), squash=1+.05*np.sin(16*t), manoI=(.30, -.14, .42+.05*s), dedI=(0, 0, 1), manoD=(-.30, -.14, .42+.05*s), dedD=(0, 0, 1), cara=c_(FELIZ, t, 3, open=.06+.07*s)); suelta(g, (-.33, -.35, 1.42), (90, 0, 6*np.sin(5*t)), max(1e-3, R(t, tn-.06, .28, 1.9)*.66)); em(H, .3+.6*a); C.pon((.05*np.sin(t), -3.85+.25*E(t, 0, D), 1.36), (.02, 0, 1.22), t, golpe(t, tc, .022)+golpe(t, tn, .012), foco=3.35)
    return f
# ---------- la torre del bolsillo ----------
def _torre(c=(0, 0, 1.35), **k): L = luces(c, '#FFE0B8', **{**dict(con='#FF9A4A', con2='#6A9BFF', m='#4048A8'), **k}); return L, Bolsillo()
CT = dict(pos=(0, -.02, .87))
def pb1(D, w):
    global C; C = Cam(34, 4.8, yc=1010); L, B_ = _torre(); c = Cer(1.05); ca = catalejo(); tm = w('mensaje', .8); e_ = bocadillo(.42, .30, '#FFFDF6', -1, None); so = vacio((0, -.05, 0), e_); caja((0, 0, 0), (.24, .02, .16), mat('sobre', '#FFD84A', .6, emis=.15), so, .01); [caja((s*.055, -.014, .022), (.13, .008, .012), mat('sobr2', '#B36A1E', .6), so, 0, (0, s*32, 0)) for s in (-1, 1)]
    def f(t):
        x = np.sin(2.2*t); c.posa(pos=(.10*x, -.02, .87), giro=24*x, squash=resp(t), manoI=(.12, -.34, .36), manoD=(-.12, -.34, .36), cara=c_(dict(open=0, w=.05, smile=.05, bz=.5), t, 3)); ca.matrix_world = c.M['cab']@Matrix.Translation((0, -.30, .37))@Matrix.Scale(1.25, 4); suelta(e_, (.46, -.95, 1.66+.02*np.sin(4*t)), (0, 4*np.sin(5*t), 0), max(1e-3, R(t, tm-.10, .26, 1.9)*.95)); z = E(t, 0, D); C.pon((.35-.25*z, -4.5+.6*z, 1.05+.35*z), (0, 0, 1.18+.08*z), t, foco=4.3-.6*z)
    return f
def pb2(D, w):
    global C; C = Cam(44, 3.0, yc=1010); L, B_ = _torre(); c = Cer(1.15); ca = catalejo(); tv = w('vigila', .4)
    def f(t):
        x = np.tanh(4*np.sin(3.4*t)); k = E(t, tv+.25, tv+.40); c.posa(pos=(0, -.06, .87), giro=16*x*(1-k), squash=resp(t), cuerpo=(8*k, 0, 0), manoI=(.12, -.34, .36-.12*k), manoD=(-.12, -.34, .36-.12*k), cara=c_(dict(open=0, w=.05, smile=.1, lid=.38, brol=-20, low=.25), .3, 3, gx=.8*np.sin(5*t))); ca.matrix_world = c.M['cab']@Matrix.Translation((0, -.30-.06*k, .37-.20*k))@Matrix.Scale(1.25, 4); B_.sirena(t, .0); C.pon((.10*x, -2.75+.25*E(t, 0, D), 1.52), (0, 0, 1.36), t, foco=2.35)
    return f
def pb3(D, w):
    """un roce de nada y se monta la de dios"""
    global C; C = Cam(36, 4.0, yc=1010); L, B_ = _torre(con='#FF5A5A'); c = Cer(1.12); m = megafono(); tr, tg = w('roza', .15), w('escriben', .7); td = w('nos', .6)
    pl = vacio(); [bola((.05*np.cos(i), .04*np.sin(2*i), .04*np.sin(i)), (.06, .05, .045), mat('pelusa', '#9FB6E8', 1., ruido=.3, escala=22), pl, n=14) for i in range(6)]
    def f(t):
        r = pulso(t, tr-.05, .6); B_.roce(t, .3+r); k = E(t, tr+.25, tr+.42); a = np.sin(17*t); B_.sirena(t, k); suelta(pl, (-1.0+1.5*E(t, tr-.1, tr+.5), -.55, 1.15+.45*np.sin(3*t)), (0, 200*t, 0), 1.1)
        c.posa(pos=(.03*a*k, -.04, .87+.09*abs(np.sin(8.5*t))*k), squash=1+.05*a*k, cuerpo=(-6*k, 5*a*k, 0), manoD=(-.13, -.36, .30), manoI=(.32, -.12, .30+.10*a*k), cara=c_(dic(dict(SUSTO, open=0, w=.05), dict(open=.12+.04*a, w=.11, smile=-.1, bz=.4, brol=-22), k), .3 if k > .5 else t, 3, gx=-.6*(1-k))); q = c.M['cab']@Vector((-.02, -.33, .245)); suelta(m, tuple(q), (0, 0, 14), max(1e-3, 1.15*k)); C.pon((.05*np.sin(3*t), -3.75+.55*E(t, tr, D), 1.42), (0, 0, 1.30), t, .003*r+.006*k+golpe(t, td, .020), foco=3.2, rol=2.2*np.sin(4*t)*k)
    return f
def pb4(D, w):
    global C; C = Cam(38, 4.0, yc=1010); L, B_ = _torre(); c = Cer(1.05); g = vacio((0, -.36, .52)); caja((0, 0, 0), (1.42, .05, .50), madera('torrex', '#A9683C', .55, 0), g, .02); caja((0, -.02, 0), (1.32, .04, .42), mat('tabl', '#123A4E', .7), g, .02); texto('FALSAS ALARMAS', (0, -.045, .12), .115, mat('letb', '#FFF7E8', .6, emis=.5), g, .002, 0); N_ = [texto(str(i), (0, -.045, -.085), .24, mat('letn', '#FFC24A', .5, emis=1.2), g, .002, 0) for i in (97, 98, 99, 100)]; tc, tp = w('cien', .4), w('perderse', .75)
    def f(t):
        i = int(np.clip((t-(tc-.55))/.18, 0, 3)); [fr(o, j == i) for j, o in enumerate(N_)]; g.scale = (1+.07*sum(pulso(t, tc-.55+.18*q, .14) for q in (1, 2, 3)),)*3; k = E(t, tp-.1, tp+.15); s = abs(np.sin(8*t)); c.posa(pos=(0, .02, .87+.06*s*(1-k)), squash=1+.03*np.sin(16*t)*(1-k), cuerpo=(0, 6*np.sin(5*t), 0), manoI=(.32-.16*k, -.12-.2*k, .42*(1-k)+.30*k), manoD=(-.32+.16*k, -.12-.2*k, .42*(1-k)+.30*k), cara=c_(dic(dict(FELIZ, brol=-14), dict(PICARO, lid=.15), k), t, 3)); B_.sirena(t, .5*(1-k)); C.pon((.07*np.sin(t), -3.85+.3*E(t, 0, D), 1.28), (0, 0, 1.12), t, golpe(t, tc, .014), foco=3.4)
    return f
def pe3(D, w):
    """de guardia... dormido. mas o menos"""
    global C; C = Cam(40, 3.4, yc=1010); L, B_ = _torre('#fff' and (0, 0, 1.3), con='#6A9BFF', con2='#4F8CFF', m='#34409A'); L['clave'].data.energy = 75; c = Cer(1.15); Z = [titulo('Z', (0, 0, 0), .16, '#CFE4FF', None, .03, .6) for _ in range(3)]; tm = w('menos', .85); ca = catalejo()
    def f(t):
        k = E(t, tm-.22, tm-.08); s = np.sin(2.2*t); c.posa(pos=(0, -.06, .87), giro=6, cuerpo=(8*(1-k)+2*s*(1-k), 9*(1-k), 0), squash=1+.03*s*(1-k), manoI=(.24, -.24, .16), manoD=(-.24, -.24, .16), cara=c_(dic(DUERME, dict(open=0, w=.05, smile=-.1, lid=.0, bz=.8, pup=.7), k), .3, 3, gx=.8*k*np.sin(7*(t-tm)))); suelta(ca, (.34, -.15, 1.17), (0, 18, 30), 1.1)
        for i, o in enumerate(Z): u = (t*.55+i/3) % 1; suelta(o, (.24+.34*u, -.25, 1.72+.42*u), (90, 0, 14*np.sin(3*t+i)), max(1e-3, (.5+.9*u)*np.sin(np.pi*u)**.5*(1-k)))
        B_.far.children[0].scale = (.05*(1-.3*(1-k)),)*3; C.pon((.05*np.sin(t), -3.15+.35*E(t, 0, D), 1.50), (0, 0, 1.36), t, golpe(t, tm-.1, .012), foco=2.7)
    return f
# ---------- test ----------
def pt1(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L, O_ = _ofi(); c = Cer(1.15); m, _ = micro(); g = vacio(); caja((0, 0, 0), (1.10, .08, .44), mat('vot', '#FFC21A', .5, emis=.2), g, .07); caja((0, .014, 0), (1.17, .07, .51), mat('votb', '#FFFDF6', .6), g, .08); texto('TEST RÁPIDO', (0, -.055, 0), .155, mat('vott', '#2B1450', .6), g, .006, .001); cf = confeti(30); tt_ = w('test', .1)
    def f(t): s = abs(np.sin(8*t)); c.posa(pos=(0, -.40, .73+.10*s), squash=1+.05*np.sin(16*t), manoD=(-.24, -.36, .17), manoI=(.32, -.10, .46+.05*np.sin(10*t)), dedI=(0, 0, 1), cara=c_(FELIZ, t, 3, open=.05+.09*abs(np.sin(13*t)))); en_micro(m, c.mano('D'), (-10, 14, 0), 1.0); suelta(g, (0, -.10, 1.84), (0, 3*np.sin(5*t), 0), max(1e-3, R(t, tt_-.05, .26, 1.9))); lanza(cf, t, tt_, (0, -.7, 1.8), 1.); C.pon((.08*np.sin(t), -3.55+.35*E(t, 0, D), 1.50), (0, 0, 1.28), t, golpe(t, tt_+.03, .016), foco=2.9)
    return f
def _sentado(n, t, x=-.25, **k): return n.posa(**{**dict(pos=(x, .02, .10), squash=resp(t), **PIE, manoI=(.17, -.34, .74), manoD=(-.17, -.34, .74), dedI=(-.4, -.9, 0), dedD=(.4, -.9, 0), palI=(0, 0, -1), palD=(0, 0, -1)), **k})
def _sinflexo(O_): O_.f.location.z = -5; O_.lf.data.energy = 0
def pt2(D, w):
    """disimula... y lo mira"""
    global C; C = Cam(40, 3.4, yc=1010); L, O_ = _ofi(); _sinflexo(O_); n = Nico(); mo = movil('#A8D0FF', 2.4); lm = luz((-.35, -1.0, 1.05), (-.3, -.1, 1.25), 0, .2, '#A8D0FF', sombra=False); jefe = Extra(3); tm, ts = w('mirado', .3), w('sonara', .85); F_ = Fono([('0', .12, .60), ('AVISOS', -.28, .14)], '#2F6FE0')
    def f(t):
        k = E(t, tm-.15, tm+.10); z = E(t, ts-.35, ts-.15); _sentado(n, t, cab=(12*k, 0, 0), manoD=tuple(AS((-.17, -.34, .74))*(1-k)+AS((-.10, -.42, .70))*k), dedD=TELD['dedD'], palD=TELD['palD'], cara=c_(dic(dict(SILBA), dict(open=0, w=.05, smile=.1, lid=.2, brol=8), k), t, 1, gx=.7*np.sin(4*t)*(1-k), gz=-.65*k)); telf(n, mo, 1.1); mo.scale = (max(1e-3, k)*1.1,)*3; lm.data.energy = 5*k; jefe.posa(pos=(.62, .75, 0), giro=-28, squash=resp(t, 1), **PIE, manoI=(.12, -.24, .72), manoD=(-.12, -.24, .74), cara=c_(dict(open=0, w=.055, smile=-.35, lid=.3, brol=-14), t, 2, gx=-.7)); F_.g.location = (.31, -.72, 1.04); F_.g.rotation_euler = (0, 0, np.radians(-10)); F_.g.scale = (max(1e-3, R(t, ts-.35, .26, 1.7)*.56),)*3; C.pon((.05+.05*np.sin(t), -3.05+.2*E(t, 0, D), 1.46), (.05, 0, 1.24), t, golpe(t, ts-.3, .008), foco=2.8)
    return f
def pt3(D, w):
    """mira la hora y un segundo despues no la sabe"""
    global C; C = Cam(40, 3.4, yc=1010); L, O_ = _ofi(); _sinflexo(O_); n = Nico(); mo = movil('#FFD890', 2.4); a = Extra(2); tm, ts = w('mirado', .25), w('sabes', .65); g = bocadillo(.52, .36, '#FFFDF6', 1, letrero('¿HORA?', .125)); q = [interr(.24, c) for c in ('#FFD84A', '#FF6FA8', '#5DE0C8')]
    def f(t):
        k = E(t, tm-.12, tm+.10)*(1-E(t, ts-.30, ts-.12)); z = E(t, ts-.12, ts+.08); _sentado(n, t, -.32, cab=(12*k-3*z, 7*z*np.sin(2*t), 12*z), manoD=tuple(AS((-.17, -.34, .74))*(1-k)+AS((-.10, -.42, .70))*k), dedD=TELD['dedD'], palD=TELD['palD'], cara=c_(dic(dict(open=0, w=.05, smile=.15), dict(open=.02, w=.05, smile=-.1, bz=1., pup=.6), z), t, 1, gz=-.65*k+.5*z, gx=.5*z)); telf(n, mo, 1.1); a.posa(pos=(.52, .10, .10), giro=-24, squash=resp(t, 1), cab=(0, 5, 0), **PIE, manoI=(.16, -.34, .74), manoD=(-.26, -.26, .92), dedD=(0, -.3, 1), cara=c_(dict(open=.05*abs(np.sin(12*t))*(t < ts), w=.06, smile=.3, bz=.5), t, 2, gx=-.6)); suelta(g, (.44, -.10, 1.88), (0, 3*np.sin(4*t), 0), max(1e-3, R(t, .06, .26, 1.8)))
        [suelta(o, (-.60+.25*i, -.05, 1.76+.07*(i == 1)+.03*np.sin(5*t+i)), (90, 0, 14*np.sin(4*t+i)), max(1e-3, R(t, ts-.05+.10*i, .24, 2.))) for i, o in enumerate(q)]; C.pon((.05*np.sin(t), -3.15+.2*E(t, 0, D), 1.48), (.03, 0, 1.26), t, golpe(t, ts, .010), foco=2.9)
    return f
def pt4(D, w):
    """busca el movil como loco mientras habla por el"""
    global C; C = Cam(38, 3.8, yc=1010); L, O_ = _ofi(); n = Nico(); mo = movil('#A8D0FF', 1.4); th = w('hablabas', .7); r = np.random.default_rng(4); pa = [caja((0, 0, 0), (.17, .004, .22), mat('papl', '#FFFDF6', .8, emis=.1), None, 0) for _ in range(9)]; pr = r.uniform(-1, 1, (9, 3)); fl = vacio(); m = mat('flech', '#FF2F5E', .4, emis=.8); caja((0, 0, .13), (.07, .05, .20), m, fl, .01); torno((0, 0, 0), [(0, -.09), (.11, .05)], m, fl, 4, (0, 0, 45)); _sinflexo(O_)
    def f(t):
        k = E(t, th-.10, th+.12); s = np.sin(11*t)*(1-k); n.posa(pos=(-.12, .02, .10), giro=4, squash=1+.02*abs(s), pecho=(14*(1-k), 0, 12*s), cab=(4*(1-k), 0, 16*s), **PIE, manoI=(.44, -.12, 1.08), dedI=(-.1, -.1, 1), palI=(-1, .2, 0), codoI=(1, -.2, -.6), manoD=tuple(AS((-.30+.08*s, -.34, .66+.10*np.cos(11*t)))*(1-k)+AS((-.24, -.10, .46))*k), cara=c_(dic(dict(open=.05+.06*abs(np.sin(13*t)), w=.07, smile=-.3, bz=.6, brol=12), dict(CORTE, bz=1., pup=.65, open=0), k), t if k < .5 else .3, 1, gx=-.6*s+.95*k, gz=-.4*(1-k))); h = AS(n.mano('I', .0, .03)); suelta(mo, tuple(h+(-.03, -.06, .06)), (0, -8, 38), 1.45)
        for i, o in enumerate(pa): u = (t*.8+i/9) % 1; suelta(o, (-.45+1.0*pr[i, 0]*u, -.30+.3*pr[i, 1], .80+(1.2+.3*pr[i, 2])*np.sin(np.pi*u)), (200*u*pr[i, 2], 160*u, 90*pr[i, 0]), 1-k*.999)
        suelta(fl, tuple(h+(.10, -.12, .40+.05*abs(np.sin(9*t)))), (0, 25, 0), max(1e-3, R(t, th, .25, 2.))); C.pon((.02+.05*np.sin(t), -3.45+.4*E(t, 0, D), 1.48), (.02, 0, 1.26), t, .003*(1-k)+golpe(t, th, .012), foco=2.75)
    return f
def pt5(D, w):
    """el movil pasea a Nico con correa"""
    global C; C = Cam(36, 4.4, yc=1010); L, O_ = _ofi(1., (0, -.4, 1.1)); O_.m.location = O_.t.location = (0, 6, 0); n = Nico(); F_ = Fono(None, '#3D7BFF'); m = mat('ojm', '#FFFFFF', .3, emis=.5); ne = mat('pupm', '#1B1734', .3); oj = [bola((s*.13, -.06, .16), (.085, .03, .11), m, F_.g, n=22) for s in (-1, 1)]; pu = [bola((s*.13, -.092, .15), (.042, .014, .058), ne, F_.g, n=18) for s in (-1, 1)]; bo = torno((0, -.058, -.12), [(.10, 0), (.10, .012)], ne, F_.g, 30, (90, 0, 0)); bo.scale = (1, 1, .5); rj = mat('correa', '#FF2F5E', .5, emis=.2); br = [bola((0, 0, 0), .06, metal('fmar#1B1734', '#1B1734', .3), None, n=16) for _ in range(2)]; pt = [caja((s*.15, 0, -.63), (.13, .16, .20), metal('fmar#1B1734', '#1B1734', .3), F_.g, .04) for s in (-1, 1)]; es = [bola((0, 0, 0), .017, rj, None, n=10) for _ in range(26)]; tt_ = w('tiene', .6); bpy.ops.mesh.primitive_torus_add(major_radius=.135, minor_radius=.024, major_segments=30, minor_segments=10); co = bpy.context.object; co.data.materials.append(rj)
    def f(t):
        s = np.sin(8*t); F_.g.location = (.36, -.10, .87+.05*abs(s)); F_.g.rotation_euler = (0, np.radians(4*s), np.radians(-10)); F_.g.scale = (1.12,)*3; [setattr(o, 'location', (q*.13-.028, -.092, .13)) for o, q in zip(pu, (-1, 1))]; [setattr(o, 'rotation_euler', (np.radians(14*s*q), 0, 0)) for o, q in zip(pt, (-1, 1))]; k = E(t, tt_-.05, tt_+.12); n.posa(pos=(-.50, -.42, 0), giro=6, squash=1-.03*k, pecho=(6, 0, 0), cab=(4, 5*np.sin(3*t), 8*(1-k)), pieI=(.10, -.06*s, .04*max(0, s)), pieD=(-.10, .06*s, .04*max(0, -s)), manoI=(.17, -.34, .74), manoD=(-.17, -.34, .74), dedI=(0, -.4, -1), dedD=(0, -.4, -1), cara=c_(dic(dict(FELIZ, open=.05), dict(CORTE, bz=.8), k), t, 1, gx=.6*(1-k)))
        c0 = AS(n.M['cab']@Vector((0, -.02, .985))); co.location = tuple(c0+(0, 0, -.02)); a = c0+(.13, -.05, -.02); b = AS((.04, -.32, .94+.06*s)); br[0].location = tuple(b); br[1].location = (.69, -.24, .83-.05*s)
        for i, o in enumerate(es): u = i/25; o.location = tuple(a*(1-u)+b*u-AS((0, 0, .16*np.sin(np.pi*u))))
        C.pon((.06*np.sin(t), -3.95+.3*E(t, 0, D), 1.36), (.02, 0, 1.12), t, golpe(t, tt_, .012), foco=3.5)
    return f
# ---------- salida ----------
def pe1(D, w):
    global C; C = Cam(40, 3.6, yc=1010); L, O_ = _ofi(); _sinflexo(O_); n = Nico(); F_ = Fono([('AVISOS', .27, .125)], '#24408A'); tq = w('quita', .4); ta = w('avisos', .55); pi = [caja((0, -.055, .0), (.40, .03, .20), mat('ton', '#FF3A55', .4, emis=.8), F_.g, .10), caja((0, -.055, .0), (.40, .03, .20), mat('tof', '#8FA0C8', .5, emis=.2), F_.g, .10)]; bo = bola((0, -.09, 0), (.085, .03, .085), mat('tob', '#FFFFFF', .4, emis=.4), F_.g, n=24); av = [vacio() for _ in range(6)]; [bola((0, 0, 0), (.075, .05, .075), mat('avr', '#FF3A55', .4, emis=.7), g, n=20) for g in av]; [texto(str(i+3), (0, -.052, 0), .10, mat('avt', '#FFFFFF', .5, emis=.8), g, .002, 0) for i, g in enumerate(av)]; r = np.random.default_rng(2); pr = r.uniform(-1, 1, (6, 2)); p = [(.05, 1.80), (.44, 1.80), (.25, 1.86), (-.16, 1.84), (.52, 1.64), (.12, 1.66)]
    def f(t):
        x = ta-.02; k = E(t, x-.08, x+.06); F_.g.location = (.34, -.55, 1.16); F_.g.rotation_euler = (0, 0, np.radians(-8)); F_.g.scale = (.92*(1-.05*pulso(t, x-.1, .22)),)*3; fr(pi[0], k < .5); fr(pi[1], k >= .5); bo.location = (.10-.20*k, -.09, 0); n.posa(pos=(-.42, .04, .10), giro=14, squash=resp(t), cab=(2-4*k, 6*k, 6), **PIE, manoI=(.30, -.40, .86), dedI=(1, -.5, .3), palI=(0, 0, -1), manoD=(-.25, -.06, .42), cara=c_(dic(VACILA, dict(SONRIE, lid=.15), E(t, x+.05, x+.3)), t, 1, gx=.75))
        for i, g in enumerate(av): u = max(0, t-x-.03*i); suelta(g, (p[i][0]+.5*pr[i, 0]*u, -.70, p[i][1]+.03*np.sin(6*t+i)+1.0*u-4.2*u*u), (0, 300*u*pr[i, 1], 0), max(1e-3, R(t, .02+.05*i, .22, 1.9)*(1-E(t, x+.55, x+.75))*(1+.08*np.sin(14*t+i)*(1-k))))
        C.pon((.04*np.sin(t), -3.35+.2*E(t, 0, D), 1.42), (.02, 0, 1.22), t, golpe(t, x, .012), foco=2.85)
    return f
def pe2(D, w):
    """del pantalon a la mochila"""
    global C; C = Cam(38, 3.8, yc=1010); L, O_ = _ofi(); _sinflexo(O_); n = Nico(); mo = movil('#A8D0FF', 1.5); tc, tb = w('cámbialo', .2), w('bolsillo', .6); g = vacio((.36, -.45, .73)); mm = mat('moch', '#FF7F4A', .85, ruido=.08, escala=26); m2 = mat('moch2', '#D85A2E', .85); caja((0, 0, .26), (.46, .28, .52), mm, g, .10); caja((0, -.15, .17), (.36, .08, .26), m2, g, .05); caja((0, -.195, .23), (.30, .012, .018), mat('crem', '#FFE27A', .3, metal=.6), g, .004); bpy.ops.mesh.primitive_torus_add(major_radius=.07, minor_radius=.016, major_segments=26, location=(0, 0, .54), rotation=(np.pi/2, 0, 0)); q = bpy.context.object; q.parent = g; q.data.materials.append(m2); pz = Cer(.40)
    def f(t):
        u = E(t, tc, tb+.02); a = AS((-.60, -.60, .86)); b = AS((.36, -.66, 1.14)); x = a*(1-u)+b*u+AS((0, 0, .45*np.sin(np.pi*u))); d = E(t, tb-.02, tb+.14); n.posa(pos=(-.36, .04, .10), giro=12, squash=resp(t), cab=(4-4*u, 5*u, 12*u), **PIE, manoD=(-.24, -.36, .72+.12*pulso(t, tc-.1, .3)), manoI=(.32, -.32, .84+.22*np.sin(np.pi*u)), dedI=(.5, -.5, .5), cara=c_(dic(dict(open=0, w=.05, smile=.2), SONRIE, u), t, 1, gx=-.5+1.2*u, gz=-.4+.4*u)); suelta(mo, tuple(x-AS((0, 0, .30*d))), (0, 380*u, 0), max(1e-3, 1.35*(1-d))); g.scale = (1+.07*golpe(t, tb+.08, 1, 8), 1, 1-.09*golpe(t, tb+.08, 1, 8)); C.pon((.05*np.sin(t), -3.5+.25*E(t, 0, D), 1.40), (.0, 0, 1.14), t, golpe(t, tb+.06, .008), foco=2.95)
        s = R(t, tb+.25, .25, 1.6); pz.posa(pos=(.36, -.44, 1.02+.25*s), cara=c_(dict(SUSTO, open=0, w=.05), .3, 3, gx=.7*np.sin(6*t))); pz.obj.scale = (1,)*3
    return f
def pe4(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L, O_ = _ofi(1.05, (0, -.3, 1.0)); O_.m.location = O_.t.location = (0, 6, 0); n = Nico(); c = Cer(1.15); g = vacio((.0, -.60, .56)); caja((0, 0, 0), (.95, .12, .27), mat('bseg', '#FF2F5E', .35, emis=.25), g, .06); texto('+ SEGUIR', (0, -.075, 0), .155, mat('tseg', '#FFFFFF', .5, emis=.6), g, .004, 0); ts = w('sígueme', .1); cs = [coraz(j, .12) for j in range(6)]; caja((.40, -.35, .18), (.42, .36, .36), madera('mesac', '#A5623A', .32, 0), None, .03)
    def f(t):
        a = pulso(t, ts+.22, .28); u = golpe(t, ts+.36, 1, 7); g.scale = (max(1e-3, R(t, .02, .25, 1.8))*(1-.10*a),)*3; n.posa(pos=(-.30, -.10, 0), squash=resp(t), cab=(2, 7*np.sin(3*t), 0), **PIE, manoD=(-.38, -.12, .98+.05*np.sin(11*t)), dedD=(.15*np.sin(11*t), 0, 1), palD=(0, -1, 0), manoI=(.29, -.10, .42), cara=c_(FELIZ, t, 1)); c.posa(pos=(.40, -.35, .36+.14*pulso(t, ts+.02, .32)), giro=-8, squash=1-.08*u, manoI=(.33, -.10, .24), manoD=(-.20, -.30, .30-.16*a), cara=c_(dict(FELIZ, brol=-6), t, 3, gx=-.2)); lluvia(cs, t, ts+.36, (.42, -.65, .95), .42, 1.0, 1.1, 1.4); C.pon((.10*np.sin(.8*t), -3.6+.2*E(t, 0, D), 1.36), (0, 0, 1.08), t, .012*u, foco=3.15)
    return f
