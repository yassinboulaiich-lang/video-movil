"""Planos de "La trampa de gratis". Azul = cabeza fria, naranja/rojo = antojo."""
from decorados3 import *
from planos_quiza import letra, CL
from planos_silencio import pantalla
from planos_movil import VACILA
OJOS = dict(FELIZ, open=.08, bz=.9, pup=1.25)
MES = dict(manoI=(.27, -.38, .74), dedI=(.2, -.9, 0), palI=(0, 0, -1), manoD=(-.27, -.38, .74), dedD=(-.2, -.9, 0), palD=(0, 0, -1))
def _casa(e=1., c=(0, -.2, 1.15), mueble=True, **k): L = luces(c, '#FFDDB4', e=e, **{**dict(con='#FF9A3A', con2='#3FA8FF', m='#3E5AA0'), **k}); return L, Casa(mueble)
def _pie(n, t, **k): return n.posa(**{**dict(pos=(0, .20, .10), squash=resp(t), **PIE, **MES), **k})
def sinsombra(o):
    o.visible_shadow = False; [sinsombra(h) for h in o.children]
def hal(h, k, e=1.):
    """el resplandor crece y se apaga sin dejar un disco negro"""
    if 'b0' not in h: h['b0'] = tuple(h.scale)
    q = max(1e-3, k); h.scale = tuple(x*q for x in h['b0']); em(h, e); h.hide_render = bool(k < .02)
# ---------- el cajon ----------
def _abre(n, t, H, a, k):
    """cajon abierto que rebosa: pose que abre y cierra el video. a = salida, k = susto"""
    H.cajon(t, a, k); s = np.sin(9*t); _pie(n, t, squash=resp(t)+.015*k*s, pecho=(10, 0, 0), cab=(12, 4*np.sin(3*t), 0), manoI=(.29, -.38, .75), manoD=(-.29, -.38, .75), cara=c_(dic(dict(VACILA), dict(SUSTO, open=.07, w=.065, bz=1., pup=.62), k), t, 1, gz=-.75))
def pg1(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L, H = _casa(); n = Nico(); lz = luz((0, -1.5, .5), (0, .0, 1.0), 9, .4, '#FFC24A', sombra=False); tq = w('querías', .8); V = [llavero(), pato_(), boli('#FF5F7A'), calcetin(), ketchup(), boli('#3D7BFF')]; r = np.random.default_rng(5); pr = r.uniform(-1, 1, (6, 3))
    def f(t):
        q = E(t, tq-.05, tq+.15); _abre(n, t, H, 1., 1.)
        if q > 0: H.cajon(t, 1., 1.); s = np.sin(9*t); _pie(n, t, squash=resp(t)+.015*(1-q)*s, pecho=(10-8*q, 0, 0), cab=(12-10*q, 4*np.sin(3*t), 9*q), manoI=(.29, -.38, .75), manoD=(-.29, -.38, .75), cara=c_(dic(dict(SUSTO, open=.07, w=.065, bz=1., pup=.62), dict(CORTE, bz=.8), q), t, 1, gz=-.75*(1-q)))
        for i, o in enumerate(V): u = t-.02-.10*i; x = (-.62+.25*i)*(1+.25*u); suelta(o, (x, -1.0-.15*abs(pr[i, 1]), .62+3.0*max(0, u)-3.9*max(0, u)**2), (0, 260*u*pr[i, 0], 60*pr[i, 2]), 1.35 if 0 < u < 1.1 else 1e-3)
        lz.data.energy = 9+3*np.sin(9*t); z = E(t, 0, D); C.pon((0, -3.45+.18*z, 1.72), (0, 0, 1.06), t, .003*(1-q)+golpe(t, 0, .012)+golpe(t, tq, .008), foco=3.0)
    return f
def pe4(D, w):
    """jura que esta vez no... y vuelve a abrirlo: acaba como empieza"""
    global C; C = Cam(38, 3.8, yc=1010); L, H = _casa(); n = Nico(); lz = luz((0, -1.5, .5), (0, .0, 1.0), 9, .4, '#FFC24A', sombra=False); ta = w('abras', .3)
    def f(t):
        s = t-D; a = E(t, ta-.05, ta+.30); k = E(t, ta+.05, ta+.45); _abre(n, s, H, a, k)
        if a < 1: H.cajon(s, a, k); _pie(n, s, squash=resp(s)+.015*k*np.sin(9*s), pecho=(10*a, 0, 0), cab=(2+10*a, 4*np.sin(3*s), 0), manoI=(.29, -.38-.10*pulso(t, ta-.2, .5), .75), manoD=(-.29, -.38-.10*pulso(t, ta-.2, .5), .75), cara=c_(dic(dict(SILBA, lid=.1), dict(SUSTO, open=.07, w=.065, bz=1., pup=.62), k), s, 1, gz=-.75*a, gx=.4*(1-a)))
        lz.data.energy = (9+3*np.sin(9*s))*a; z = E(t, 0, D); C.pon((0, -3.75+.30*z, 1.72), (0, 0, 1.06), t, .003*E(t, D-.4, D)+golpe(t, ta+.25, .012), foco=3.3-.30*z)
    return f
def pg2(D, w):
    """salen uno a uno, como si fueran tesoros"""
    global C; C = Cam(40, 3.4, yc=1010); L, H = _casa(); n = Nico(); K_ = llavero(); B_ = [boli(c) for c in ('#3D7BFF', '#FF5F7A', '#22C07A')]; tl, tb = w('llavero', .2), w('bolígrafos', .6); [sinsombra(o) for o in [K_]+B_]
    def f(t):
        H.cajon(t, .85, .25); a = R(t, tl-.14, .3, 1.7); b = E(t, tb-.15, tb+.1); suelta(K_, (-.47, -.60, .75+.62*E(t, tl-.16, tl+.12)), (0, 12*np.sin(6*t), 12*np.sin(3*t)), max(1e-3, a*1.65));
        for i, o in enumerate(B_): q = tb-.12+.12*i; suelta(o, (.47+.11*(i-1), -.60, .75+.64*E(t, q-.02, q+.24)), (0, 14*(i-1)+5*np.sin(7*t+i), 0), max(1e-3, R(t, q, .28, 1.7)*1.55))
        _pie(n, t, cab=(0, 5*np.sin(3*t), -14*(1-b)*E(t, tl-.2, tl)+14*b), cara=c_(dic(dict(SONRIE, lid=.1), dict(VACILA, bz=.9), b), t, 1, gx=-.7*(1-b)+.7*b, gz=.1)); C.pon((-.10+.20*E(t, 0, D), -3.15+.15*E(t, 0, D), 1.55), (0, 0, 1.17), t, golpe(t, tl, .008)+golpe(t, tb, .008), foco=2.75)
    return f
def pg3(D, w):
    """la gorra de un banco ajeno, y el del banco mirando"""
    global C; C = Cam(40, 3.6, yc=1010); L, H = _casa(); n = Nico(); g = gorra_b(); b = Extra(3); tg, tu = w('gorra', .15), w('tuyo', .8)
    def f(t):
        H.cajon(t, .7, .15); k = E(t, tg-.20, tg+.06); c = golpe(t, tg+.06, 1, 9); u = E(t, tu-.25, tu); _pie(n, t, pos=(-.30, .20, .10), squash=1-.07*c, cab=(3, 5*np.sin(3*t), 20*u), manoI=(.25, -.38, .74), manoD=(-.27, -.38, .74), cara=c_(dic(dict(SONRIE, lid=.1), dict(CORTE, bz=.8, smile=-.1), u), t, 1, gx=.7*u, gz=.6*(1-u)*k)); g.matrix_world = Matrix.Translation((0, 0, .75*(1-k)))@n.M['cab']@Matrix.Translation((0, .0, 1.245))@Matrix.Rotation(np.radians(-7), 4, 'X')
        b.posa(pos=(1.30-.86*E(t, tu-.75, tu-.30), .26, .06), giro=-26, squash=resp(t, 1), cab=(0, 0, -10), **PIE, manoI=(.14, -.26, .70), manoD=(-.14, -.26, .74), cara=c_(dict(open=0, w=.055, smile=-.35, lid=.28, brol=-14), t, 2, gx=-.7, gz=.35)); C.pon((.05*np.sin(t), -3.30+.18*E(t, 0, D), 1.55), (0, 0, 1.22), t, golpe(t, tg+.06, .010), foco=2.95)
    return f
def pg4(D, w):
    """la palabra magica"""
    global C; C = Cam(42, 3.4, yc=1010); L, H = _casa(1.05, con='#FF5A8A'); n = Nico(); G_ = Gratis(.30); cf = confeti(44); h = halo((0, 1.2, 1.4), 1.25, '#FFC24A', '#F0305A', .9, 'hg4'); tg = w('gratis', .3)
    def f(t):
        H.cajon(t, .6, 1.); k = E(t, tg-.10, tg+.08); s = abs(np.sin(9*t)); _pie(n, t, pos=(0, .20, .10+.05*s*k), squash=1+.03*np.sin(18*t)*k, cab=(-6*k, 6*np.sin(9*t)*k, 0), manoI=tuple(AS(MES['manoI'])*(1-k)+AS((.40, -.10, 1.30))*k), dedI=(.2, 0, 1), palI=(0, -1, 0), manoD=tuple(AS(MES['manoD'])*(1-k)+AS((-.40, -.10, 1.30))*k), dedD=(-.2, 0, 1), palD=(0, -1, 0), cara=c_(dic(dict(CORTE), OJOS, k), t, 1)); G_.act(t, (0, -.95, .78+.03*s), R(t, tg-.08, .28, 1.9), 3*np.sin(7*t), 0, .3, .5+.5*np.sin(12*t)); lanza(cf, t, tg, (0, -.8, 1.6), 1.1); hal(h, k, .9); C.pon((0, -3.35+.28*E(t, 0, D), 1.50), (0, 0, 1.14), t, golpe(t, tg, .018), foco=2.7)
    return f
# ---------- el puesto ----------
def _pue(e=1., c=(0, -.2, 1.2), **k): L = luces(c, '#FFE0C0', **{**dict(con='#FF5A8A', con2='#6A7BFF', m='#5A4AA8'), **k}, e=e); return L, Puesto()
XT, XB = -.40, .40
def _precio(g, p, t, i, e=1.): suelta(g, p, (0, 5*np.sin(3*t+i), 0), max(1e-3, e))
def pc1(D, w):
    global C; C = Cam(36, 4.8, yc=1010); L, P_ = _pue(); c = Cer(1.35); T_, B_ = trufa(1.15), bombon(1.15); td = w('dos', .35); tv = w('venta', .8); ca = letrero('DOS CHOCOLATES', .13, '#FFF7E8'); g = vacio((0, -.70, 2.02)); caja((0, 0, 0), (1.42, .06, .27), mat('letp', '#8A1F4A', .5), g, .05); texto('DOS CHOCOLATES', (0, -.035, 0), .135, mat('letpt', '#FFE27A', .5, emis=.7), g, .003, 0)
    def f(t):
        s = abs(np.sin(6*t)); u = E(t, td-.1, td+.15); c.posa(pos=(0, .18, .58+.04*s), squash=1+.03*np.sin(12*t), cuerpo=(0, 5*np.sin(4*t), 0), manoI=(.20+.18*u, -.24, .42+.03*s), manoD=(-.20-.18*u, -.24, .42+.03*s), dedI=(.4, -.3, 1), dedD=(-.4, -.3, 1), cara=c_(dict(FELIZ, open=.05+.08*abs(np.sin(13*t)), brol=-8), t, 3)); suelta(T_, (XT, -.42, .795), (0, 0, 40*t), max(1e-3, R(t, td-.10, .3, 1.6)*1.15)); suelta(B_, (XB, -.42, .795), (0, 0, 20), max(1e-3, R(t, td+.08, .3, 1.6)*1.15)); g.location.z = 2.02+.01*np.sin(3*t); z = E(t, 0, D); C.pon((.55*(1-z), -4.55+.85*z, 1.72-.17*z), (0, 0, 1.30), t, golpe(t, td, .008), foco=4.1-.85*z)
    return f
def _macro(cual, D, w, precio, tp, bueno):
    global C; C = Cam(48, 2.6, yc=1010); L, P_ = _pue(.8, (0, -.4, 1.0)); L['clave'].data.energy *= .8; ob = trufa(2.2) if bueno else bombon(3.0); e_ = etiqueta(precio, '#FFD84A' if bueno else '#CFE0F5', tam=.080); h = halo((0, .15, 1.20), .75, '#FFC24A', '#F0305A', .8, 'hmac') if bueno else None; br = [coraz(9, .05, '#FFE27A', 1.2) for _ in range(0)]; mo = mosca() if not bueno else None; r = np.random.default_rng(2); ch = [bola((0, 0, 0), .012, mat('chisp', '#FFF3C0', .5, emis=4.), n=8) for _ in range(12 if bueno else 0)]
    def f(t):
        suelta(ob, (0, -.42, .795), (0, 0, (55 if bueno else 5)*t), (2.2 if bueno else 3.0)*(1+.03*np.sin(4*t)*bueno)); _precio(e_, (.0, -.72, .70), t, 0, R(t, tp-.12, .28, 1.8))
        if h: em(h, .55+.2*np.sin(4*t))
        for i, o in enumerate(ch): u = (t*.7+i/12) % 1; a = i*2.4; o.location = (.42*np.cos(a), -.42+.2*np.sin(a), .95+.75*u); o.scale = (.012*np.sin(np.pi*u)*(1+.6*np.sin(20*t+i)),)*3
        z = E(t, 0, D); C.pon(((-.28 if bueno else .20)*(1-z), -2.65+.25*z, 1.30), (0, 0, 1.13), t, golpe(t, tp, .006), foco=2.15)
    return f
def pc2(D, w): return _macro('t', D, w, '15 CÉNTIMOS', w('quince', .6), True)
def pc3(D, w): return _macro('b', D, w, '1 CÉNTIMO', w('uno.', .7), False)
def _gente(ex, t, k, x, salto=1.):
    """tres clientes miran a un lado (x) con entusiasmo k"""
    for i, e in enumerate(ex):
        s = abs(np.sin(8*t+i*1.1)); X = (-.62, 0, .62)[i]; e.posa(pos=(X, .32+.12*(i == 1), .05+.06*s*k*salto), giro=(x-X)*16*k, squash=resp(t, i)+.02*k*np.sin(16*t+i), cab=(6*k, 5*np.sin(3*t+i), (x-X)*14*k), **PIE, manoI=(.20, -.34, .84+.10*k*(x > X)), manoD=(-.20, -.34, .84+.10*k*(x <= X)), dedI=(.1, -.6, .8), dedD=(-.1, -.6, .8), cara=c_(dic(dict(open=0, w=.055, smile=.2), dict(OJOS), k), t, i, gx=.75*np.sign(x-X+1e-3)*k, gz=-.45))
def pc4(D, w):
    """todos al bueno. logico"""
    global C; C = Cam(37, 4.4, yc=1010); L, P_ = _pue(); ex = [Extra(i) for i in (1, 4, 5)]; T_, B_ = trufa(1.25), bombon(1.25); et = [etiqueta('15 CTS', tam=.105), etiqueta('1 CT', '#CFE0F5', tam=.105)]; te, tl = w('eligió', .25), w('lógico', .75); cs = [coraz(j, .10) for j in range(6)]
    def f(t):
        k = E(t, te-.10, te+.20); l = E(t, tl-.05, tl+.10); _gente(ex, t, k*(1-.35*l), XT); suelta(T_, (XT, -.42, .795), (0, 0, 40*t), 1.25*(1+.08*pulso(t, te, .3))); suelta(B_, (XB, -.42, .795), (0, 0, 20), 1.25); _precio(et[0], (XT, -.70, .70), t, 0); _precio(et[1], (XB, -.70, .70), t, 1); lluvia(cs, t, te, (XT, -.55, 1.15), .35, .8, 1., 1.6); C.pon((-.18*k+.05*np.sin(t), -3.75+.25*E(t, 0, D), 1.52), (-.04*k, 0, 1.20), t, golpe(t, te, .008), foco=3.2)
    return f
def pc5(D, w):
    """los dos bajan un centimo, y se arma"""
    global C; C = Cam(37, 4.4, yc=1010); L, P_ = _pue(); ex = [Extra(i) for i in (1, 4, 5)]; T_, B_ = trufa(1.25), bombon(1.25); E1 = [etiqueta('15 CTS', tam=.105), etiqueta('14 CTS', tam=.105)]; E2 = [etiqueta('1 CT', '#CFE0F5', tam=.105), etiqueta('GRATIS', '#FF2F5E', '#FFFFFF', .135)]; M_ = [titulo('-1', (0, 0, 0), .26, '#5BFFA0', None, .05, 1.2) for _ in range(2)]; tc, t4, tg = w('bajaron', .1), w('catorce', .5), w('gratis', .8); tbu, tno = w('bueno', .45)-.05, w('normalito', .7)-.05; h = halo((XB, .05, 1.0), .55, '#FFE08A', '#FF2F5E', 1., 'hc5'); lz = luz((XB, -1.0, 1.7), (XB, -.42, .9), 0, .15, '#FFE08A', sombra=False); cf = confeti(34); tm = tc+.35
    def f(t):
        a = E(t, t4-.10, t4+.05); g = E(t, tg-.06, tg+.08); r = E(t, tg+.02, tg+.28); x = XT*(1-r)+XB*r; _gente(ex, t, .75-.45*pulso(t, tg-.15, .3)+.25*r, x, .5+r); suelta(T_, (XT, -.42, .795), (0, 0, 40*t), 1.25*(1-.12*r)); suelta(B_, (XB, -.42, .795+.05*r*abs(np.sin(7*t))), (0, 0, 20+90*r*(t-tg)), 1.25*(1+.18*r)); v = lambda q: 1+.25*pulso(t, q-.1, .3)
        _precio(E1[0], (XT, -.70, .70), t, 0, 1-a); _precio(E1[1], (XT, -.70, .70), t, 0, a*v(t4)); _precio(E2[0], (XB, -.70, .70), t, 1, 1-g); _precio(E2[1], (XB+.04*np.sin(5*t)*r, -.74, .70), t, 1, g*v(tg)*(1+.04*np.sin(9*t)))
        for i, o in enumerate(M_): u = np.clip((t-tm-.10*i)/1.1, 0, 1); suelta(o, ((XT, XB)[i]*1.0, -.80, .92+.16*u), (90, 0, 6*np.sin(6*t)), max(1e-3, R(t, tm+.10*i, .25, 1.8)*(1-E(u, .75, 1))))
        hal(h, r, 1.1*(.8+.2*np.sin(10*t))); lz.data.energy = 22*r; lanza(cf, t, tg, (XB, -.7, 1.3), 1.); z = E(t, tg-.1, tg+.5); 
        if tbu <= t < tno: u = (t-tbu)/(tno-tbu); C.pon((XT*.55, -2.62+.14*u, 1.22), (XT*.92, 0, 1.03), t, golpe(t, t4, .012), foco=2.05)     # corte a primer plano del precio
        else: C.pon((.05*np.sin(t)+.16*z, -3.70+.10*E(t, 0, tg)+.25*z, 1.52-.03*z), (.06*z, 0, 1.20), t, golpe(t, tc, .006)+golpe(t, tg, .020), foco=3.15-.25*z)
    return f
# ---------- votacion ----------
class Duelo:
    """dos paneles: A el bueno, B el gratis"""
    def __init__(s):
        s.g = []; s.le = [letra('A', CL[0]), letra('B', CL[2])]; s.ob = [trufa(1.), bombon(1.)]
        for i in range(2): g = vacio(); caja((0, 0, 0), (.74, .06, .92), mat('pad%d' % i, ('#1E3F9A', '#8A1F58')[i], .5, emis=.14), g, .06); caja((0, .016, 0), (.79, .05, .97), mat('votb', '#FFFDF6', .6, emis=.1), g, .07); caja((0, -.12, -.17), (.58, .24, .035), mat('votb', '#FFFDF6', .6, emis=.1), g, .012); texto(('14 CTS', 'GRATIS')[i], (0, -.035, -.32), .135, mat('duet', '#FFE27A', .5, emis=.8), g, .003, 0); s.g.append(g)
    def pon(s, i, p, e, t, r=0.):
        suelta(s.g[i], p, (0, r, 0), max(1e-3, e)); suelta(s.le[i], (p[0], p[1]-.05, p[2]+.60*e), (0, 0, 0), max(1e-3, e*.85)); suelta(s.ob[i], (p[0], p[1]-.13*e, p[2]-.150*e), (0, 0, 40*t), max(1e-3, e*(1.02, 1.5)[i]))
def _plat(): limbo('#3A1F8A'); L = luces((0, 0, 1.2), '#FFF0E0', con='#FF4FA0', con2='#4F8CFF', m='#5A46C0'); cortinon('#4A2AA0', luces=True, zl=3.62); return L
XD = (-.46, .46)
def pc6(D, w):
    global C; C = Cam(38, 4.4, yc=1010); L = _plat(); V_ = Duelo(); c = Cer(1.15); m, _ = micro(); te, tv, tg = w('espera', .03), w('vota', .25), w('ganó', .45); ta, tb = w('bueno', .7), w('gratis', .9)
    def f(t):
        s = bota(t, .06, .8, .12, .4); u = E(t, tv-.1, tv+.2); c.posa(pos=(0, -.75+.10*u, .03+s), giro=0, squash=1-.10*golpe(t, .08, 1, 8), manoD=(-.24, -.36, .20), manoI=(.36, -.14, .44+.05*np.sin(9*t)), dedI=(.1, -.6, .8) if t < tv else (.2, -.2, 1), cara=c_(dict(FELIZ, open=.05+.08*abs(np.sin(13*t)), brol=-10), t, 3, gx=-.6*pulso(t, ta-.1, .6)+.6*pulso(t, tb-.1, .6))); en_micro(m, c.mano('D'), (-10, 14, 0), 1.0)
        for i, q in enumerate((ta, tb)): V_.pon(i, (XD[i], .10, 1.36), R(t, tv-.05+.14*i, .3, 1.6)*(1+.10*pulso(t, q-.05, .35)), t, 3*np.sin(4*t+i))
        C.pon((.08*np.sin(t), -3.95+.30*E(t, 0, D), 1.38), (0, 0, 1.18), t, golpe(t, .06, .020)+golpe(t, ta, .008)+golpe(t, tb, .008), foco=3.4)
    return f
def pc7(D, w):
    global C; C = Cam(38, 4.4, yc=1010); L = _plat(); V_ = Duelo(); c = Cer(1.0); T = [w('tres', .1), w('dos', .4), w('uno', .7)]
    def f(t):
        n = sum(t > q for q in T); v = float(np.tanh(4*np.sin(np.pi*(4*t+2*sum(max(0, t-q) for q in T)))))  # vaiven continuo, sin saltos de fase
        for i in range(2): V_.pon(i, (XD[i], .10, 1.22), 1.0+.07*v*(1-2*i), t, 3*np.sin(9*t+i))
        c.posa(pos=(0, -.75, .03), squash=1+.05*np.sin(14*t), manoI=(.18, -.28, .34), manoD=(-.18, -.28, .34), cara=c_(dict(SUSTO, open=.02, w=.06, smile=-.3), .3, 3, gx=-.9*v, gz=.5)); C.pon((0, -3.65+.25*E(t, 0, D), 1.36), (0, 0, 1.16), t, .003*n+sum(golpe(t, x, .012) for x in T), foco=3.0)
    return f
def pc8(D, w):
    """gana el gratis: siete de cada diez"""
    global C; C = Cam(40, 4.2, yc=1010); L = _plat(); H = halo((0, .9, 1.4), 1.2, '#FFC24A', '#F0307A', .8, 'hc8'); B_ = bombon(1.); cf = confeti(50); tg, ts = w('gratis', .1), w('siete', .5); G_ = Gratis(.40); g = titulo('7 DE 10', (0, 0, 0), .30, '#FFFFFF', None, .06, .6); r = [], []; ex = []
    si, no_ = mat('fsi', '#FF5A8A', .4, emis=1.1), mat('fno', '#3A2C78', .6)
    for i in range(10):
        for j, m in enumerate((si, no_)): q = vacio(); bola((0, 0, .105), .042, m, q, n=16); torno((0, 0, -.06), [(.018, 0), (.052, .02), (.050, .09), (.020, .12)], m, q, 18); r[j].append(q)
    def f(t):
        k = E(t, tg-.05, tg+.25); s = abs(np.sin(7*t)); suelta(B_, (0, -.10, 1.50+.05*s), (0, 0, 120*t), max(1e-3, R(t, tg-.05, .3, 1.7)*2.3)); G_.act(t, (0, -.55, 1.18), R(t, tg-.02, .3, 1.8), 3*np.sin(6*t), 0, .1, .5+.5*np.sin(9*t)); lanza(cf, t, tg, (0, -.6, 1.7), 1.2); em(H, .3+.6*k)
        for i in range(10): u = ts-.35+.055*i; z = R(t, u, .22, 1.8); p = (-.54+.27*(i % 5), -.70, .72-.30*(i//5)); on = i < 7 and t > u+.12; suelta(r[0][i], (p[0], p[1], p[2]+.05*pulso(t, u+.12, .25)), (0, 0, 0), max(1e-3, z*1.05*on)); suelta(r[1][i], p, (0, 0, 0), max(1e-3, z*1.05*(not on)))
        suelta(g, (0, -.66, .93), (90, 0, 0), max(1e-3, R(t, ts, .26, 1.8)*.80)); C.pon((.05*np.sin(t), -4.05+.25*E(t, 0, D), 1.36), (0, 0, 1.16), t, golpe(t, tg, .022)+golpe(t, ts, .010), foco=3.4)
    return f
# ---------- por que ----------
def pd1(D, w):
    """la balanza: los dos bajan lo mismo"""
    global C; C = Cam(38, 4.2, yc=1010); L, P_ = _pue(.95, (0, -.4, 1.15)); oro = mat('oroc', '#FFC23D', .3, metal=.7); torno((0, -.40, .795), [(.22, 0), (.22, .03), (.05, .06), (.030, .10), (.030, .82), (.05, .86), (0, .90)], oro); b = vacio((0, -.40, 1.60)); caja((0, 0, 0), (1.12, .05, .05), oro, b, .015); pl = [vacio(), vacio()]; [(torno((0, 0, 0), [(.0, 0), (.20, .02), (.24, .06), (.235, .065), (0, .03)], oro, g, 36), [cil((s*.11, 0, .27), .006, .50, oro, g, rot=(0, -s*25, 0), n=8) for s in (-1, 1)]) for g in pl]; ob = [trufa(1.), bombon(1.)]; e_ = [etiqueta('-1 CT', '#5BE39A', tam=.125) for _ in range(2)]; te, tm = w('diferencia', .1), w('misma', .75)
    def f(t):
        a = 9*np.exp(-2.6*t)*np.sin(7*t+.6)*(1-E(t, tm-.1, tm+.15)); b.rotation_euler = (0, np.radians(a), 0)
        for i, s in enumerate((-1, 1)): z = 1.60-s*.54*np.sin(np.radians(a)); suelta(pl[i], (s*.54, -.40, z-.50), (0, 2*np.sin(3*t), 0), 1.); suelta(ob[i], (s*.54, -.40, z-.455), (0, 0, 40*t), (.80, 1.15)[i]); _precio(e_[i], (s*.54, -.72, z-.66), t, i, R(t, te-.05+.14*i, .28, 1.8)*(1+.15*pulso(t, tm-.05, .35)))
        C.pon((.08*np.sin(t), -3.85+.25*E(t, 0, D), 1.42), (0, 0, 1.20), t, golpe(t, tm, .008), foco=3.3)
    return f
def _ctrl(**k): L = luces((0, 0, 1.0), **{**dict(con='#FF9A5A', con2='#8A5BFF', m='#5A3FC0'), **k}); return Control(), L
def pd2(D, w):
    global C; C = Cam(38, 3.8, yc=1010); K, L = _ctrl(); P_ = pantalla(K, '¡GRATIS!', .36, '#2B1450', '#FFC21A'); c = Cer(1.45); tg, ta = w('gratis', .1), w('alegría', .5); cf = confeti(50); gl = [bola((0, 0, 0), .11, mat('glo%d' % i, q, .25, emis=.12), n=22) for i, q in enumerate(('#FF5F7A', '#FFD84A', '#57E0C0', '#6A9BFF', '#FF8A3D', '#F08AB0'))]
    def f(t):
        k = E(t, ta-.1, ta+.05); s = abs(np.sin(8.5*t)); P_.scale = (max(1e-3, R(t, tg-.06, .26, 1.8)*(1+.05*np.sin(12*t))),)*3; c.posa(pos=(.04*np.sin(4*t), -.45, .03+.16*s), giro=14*np.sin(4*t), squash=1+.05*np.sin(17*t), cuerpo=(-5, 8*np.sin(8.5*t), 0), manoI=(.32, -.12, .44+.06*s), manoD=(-.32, -.12, .44+.06*s), dedI=(.2, 0, 1), dedD=(-.2, 0, 1), cara=c_(dict(FELIZ, open=.08+.07*s, bz=.9), t, 3)); lanza(cf, t, ta, (0, -.7, 1.7), 1.2)
        for i, o in enumerate(gl): u = max(0, t-tg-.08*i)*.62; o.location = ((-.80, .82, -.60, .62, -.98, .98)[i]+.04*np.sin(3*t+i), .25, .45+u*1.5); o.scale = (.11, .11, .13)
        C.pon((.06*np.sin(t), -3.70+.40*E(t, 0, D), 1.40), (0, 0, 1.16), t, golpe(t, tg, .010)+golpe(t, ta, .016), foco=3.0)
    return f
def calculadora():
    g = vacio(); caja((0, 0, 0), (.24, .05, .34), mat('calcu', '#3D5BC8', .45), g, .025); caja((0, -.028, .10), (.19, .012, .085), mat('pcal', '#BFF0C8', .4, emis=.7), g, .008); texto('1+1', (0, -.036, .10), .065, mat('pupm', '#1B1734', .3), g, .001, 0); [caja((-.066+.044*(i % 4), -.030, .025-.050*(i//4)), (.033, .016, .036), mat('tec%d' % (i % 4 == 3), ('#FFFDF6', '#FF8A3D')[i % 4 == 3], .5), g, .006) for i in range(16)]; return g
def pd3(D, w):
    """la calculadora, por la ventana"""
    global C; C = Cam(38, 3.8, yc=1010); K, L = _ctrl(con2='#4F8CFF'); P_ = pantalla(K, 'CUENTAS\nOFF', .29, '#FFFFFF', '#B80F30'); P2 = pantalla(K, '1 + 1 = ?', .32, '#FFFFFF', '#1E5AA8'); c = Cer(1.45); q = calculadora(); td, th = w('deja', .5), w('cuentas', .8)
    def f(t):
        k = E(t, td-.12, td+.02); u = max(0, t-td); h = E(t, th-.05, th+.1); P2.scale = (max(1e-3, 1-h),)*3; P_.scale = (max(1e-3, R(t, th-.03, .26, 1.8)),)*3; c.posa(pos=(0, -.45, .03), squash=resp(t)+.05*pulso(t, td-.05, .25), cuerpo=(8*(1-k)-10*pulso(t, td-.1, .35), 0, 0), manoD=tuple(AS((-.16, -.38, .34))*(1-k)+AS((-.36, .02, .60))*k), manoI=tuple(AS((.16, -.38, .34))*(1-k)+AS((.32, -.10, .24))*k), cara=c_(dic(dict(open=0, w=.05, smile=-.1, brol=-14, low=.1), dict(PICARO, lid=.15), k), t, 3, gz=-.7*(1-k))); K.sirena(t, .35*h)
        p = AS(c.mano('D')); p0 = AS((0, -.98, .34)); suelta(q, tuple(p0) if u <= 0 else (-.25-.55*u, -.75+.9*u, .95+2.9*u-3.6*u*u), (-20+0*t, 420*u, 200*u), 1.15*(1-E(u, .75, .95))+1e-3); C.pon((.06*np.sin(t), -3.55+.22*E(t, 0, D), 1.40), (0, 0, 1.16), t, golpe(t, td, .010)+golpe(t, th, .014), foco=2.9)
    return f
# ---------- test en el super ----------
def _sup(cartel='OFERTAS', e=1., c=(0, -.2, 1.15), **k): L = luces(c, '#FFE6CC', e=e, **{**dict(con='#FF5A7A', con2='#4FA0FF', m='#4A5CB0'), **k}); return L, Super(cartel)
def pt1(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L, S_ = _sup(None); c = Cer(1.25); m, _ = micro(); g = vacio(); caja((0, 0, 0), (1.10, .08, .44), mat('vot', '#FFC21A', .5, emis=.2), g, .07); caja((0, .014, 0), (1.17, .07, .51), mat('votb', '#FFFDF6', .6), g, .08); texto('TEST RÁPIDO', (0, -.055, 0), .155, mat('vott', '#2B1450', .6), g, .006, .001); cf = confeti(30); tt_ = w('test', .1); caja((0, -.40, .30), (.80, .55, .60), mat('mosu', '#3D5BC8', .5), None, .05); caja((0, -.40, .61), (.90, .62, .05), metal('balda', '#5A74A8', .42, 'x'), None, .02)
    def f(t): s = abs(np.sin(8*t)); c.posa(pos=(0, -.40, .64+.10*s), squash=1+.05*np.sin(16*t), manoD=(-.24, -.36, .17), manoI=(.32, -.10, .46+.05*np.sin(10*t)), dedI=(0, 0, 1), cara=c_(FELIZ, t, 3, open=.05+.09*abs(np.sin(13*t)))); en_micro(m, c.mano('D'), (-10, 14, 0), 1.0); suelta(g, (0, -.10, 1.84), (0, 3*np.sin(5*t), 0), max(1e-3, R(t, tt_-.05, .26, 1.9))); lanza(cf, t, tt_, (0, -.7, 1.8), 1.); C.pon((.08*np.sin(t), -3.55+.35*E(t, 0, D), 1.50), (0, 0, 1.28), t, golpe(t, tt_+.03, .016), foco=2.9)
    return f
def pt2(D, w):
    """carrito hasta arriba para ahorrarse el envio"""
    global C; C = Cam(37, 4.2, yc=1010); L, S_ = _sup(None); n = Nico(); me = metal('carr', '#C8D6F0', .3); g = vacio(); [caja((0, y, z), (.86, .018, .018), me, g, .004) for y in (-.26, .26) for z in (.42, .55, .68, .80)]; [caja((x, 0, z), (.018, .52, .018), me, g, .004) for x in (-.43, .43) for z in (.42, .55, .68, .80)]; [caja((x, y, .61), (.014, .014, .40), me, g, .003) for x in np.linspace(-.43, .43, 9) for y in (-.26, .26)]; caja((0, 0, .41), (.86, .52, .02), me, g, .004); [cil((x, y, .07), .065, .04, mat('goma', '#171430', .6), g, rot=(90, 0, 0), n=20) for x in (-.33, .33) for y in (-.2, .2)]; [cil((x, y, .24), .012, .32, me, g, n=8) for x in (-.33, .33) for y in (-.2, .2)]
    cj = ['#D98F45', '#FF7F66', '#C97A3A', '#57C9B2', '#E0A45A', '#7A6BD8', '#D98F45', '#FFC94D']; P = [(-.21, 0, .57), (.20, 0, .55), (-.22, 0, .84), (.22, 0, .82), (-.24, 0, 1.07), (.16, 0, 1.08), (-.05, 0, 1.30), (.0, 0, 1.52)]; S = [(.34, .34, .30), (.38, .36, .26), (.32, .32, .24), (.24, .26, .28), (.24, .24, .22), (.34, .30, .24), (.28, .26, .20), (.20, .20, .24)]; bx = []
    for c_l, s in zip(cj, S): q = vacio(); caja((0, 0, 0), s, mat('cjx'+c_l, c_l, .85, ruido=.05), q, .02); caja((0, 0, 0), (s[0]*.16, s[1]+.006, s[2]+.006), mat('cinx', '#FFE9C8', .5), q, .006); bx.append(q)
    e_ = etiqueta('ENVÍO: 0', '#22C07A', '#FFFFFF', .12); tc, tm, tv = w('comprado', .2), w('más', .35), w('envío', .85)
    def f(t):
        s = np.sin(9*t); x0 = .22; g.location = (x0, -.50, .012*abs(s)); n.posa(pos=(-.52, -.20, 0), giro=34, squash=resp(t)+.015*s, pecho=(8, 0, 0), cab=(-2, 5*np.sin(3*t), -16), **PIE, manoI=(.18, -.36, .74), manoD=(-.18, -.36, .74), cara=c_(dic(dict(SONRIE, lid=.1), dict(OJOS), E(t, tm, tm+.3)), t, 1, gx=.5, gz=.35))
        for i, (q, p) in enumerate(zip(bx, P)): T = tc-.32+.14*i; u = E(t, T, T+.20); a = golpe(t, T+.20, 1, 9); suelta(q, (x0+p[0], -.50, p[2]+.9*(1-u)-.03*a+.006*s), (0, (1.5-(i % 4))*u+.5*np.sin(4*t+i), 0), max(1e-3, u*(1+.05*a)))
        _precio(e_, (x0+.05, -.84, .60), t, 0, R(t, tv-.12, .28, 1.9)); C.pon((.05*np.sin(t), -4.20+.25*E(t, 0, D), 1.55), (.02, 0, 1.12), t, golpe(t, tv, .010), foco=3.65)
    return f
def pt3(D, w):
    """avalancha de ketchup"""
    global C; C = Cam(40, 3.6, yc=1010); L, H = _casa(); n = Nico(); N = 60; k_ = [ketchup() for _ in range(N)]; r = np.random.default_rng(9); pr = r.uniform(-1, 1, (N, 4)); ts, tk = w('sobres', .4), w('kétchup', .7); H.cajon(0, .0, 0, 1e-3)
    def f(t):
        a = E(t, .10, .35); H.c.location.y = -.52*a; [setattr(o, 'scale', (1e-3,)*3) for o in H.j]
        for i, o in enumerate(k_):
            T = .22+.022*i; u = t-T; x = .62*pr[i, 0]; v = 2.6+.8*pr[i, 1]; z = .60+v*max(0, u)-3.4*max(0, u)**2; fin = .60+.13*(i//18)+.03*pr[i, 3]; y = -.62-.17*pr[i, 2]
            if u > .3 and z < fin: z = fin
            suelta(o, (x*(.5+.5*min(1, max(0, u)/.6)), y, z), (0 if z > fin else -35, 300*min(u, .8)*pr[i, 3], 200*min(max(u, 0), .8)*pr[i, 1]), 1.35 if u > 0 else 1e-3)
        c = E(t, tk-.1, tk+.1); _pie(n, t, cab=(8*(1-c), 5*np.sin(3*t), 0), manoI=(.40, -.24, .84+.30*a*(1-c)), manoD=(-.40, -.24, .84+.30*a*(1-c)), cara=c_(dic(dict(SUSTO, open=.06, w=.06), dict(SONRIE, open=0, smile=.7, bz=.8, brol=12), c), t, 1, gz=-.6*(1-c), gx=.7*c*np.sin(5*t))); C.pon((.05*np.sin(t), -3.45+.2*E(t, 0, D), 1.66), (0, 0, 1.10), t, .004*pulso(t, .2, 1.2)+golpe(t, tk, .008), foco=2.95)
    return f
def pt4(D, w):
    """cola interminable por un calcetin suelto"""
    global C; C = Cam(36, 4.8, yc=1010); L, S_ = _sup('¡GRATIS!'); n = Nico(); ex = [Extra(i) for i in (1, 4, 2)]; ca = calcetin(); tc, tn = w('cola', .35), w('necesitabas', .8); g = vacio((.62, -.55, 0)); torno((0, 0, 0), [(.24, 0), (.24, .05), (.17, .08), (.17, .52), (.25, .56), (.25, .60), (0, .60)], mat('pedg', '#F0305A', .4), g, 40); h = halo((.62, .10, .98), .42, '#FFE08A', '#FF8A3A', .9, 'ht4'); e_ = etiqueta('1 CALCETÍN', tam=.082)
    def f(t):
        k = E(t, tn-.30, tn-.05); s = np.sin(6*t); suelta(ca, (.56, -.55, .84+.03*np.sin(3*t)), (0, 0, 40*np.sin(2*t)), 1.05); _precio(e_, (.50, -.86, .46), t, 0, R(t, tc-.1, .28, 1.8)); em(h, .7+.2*np.sin(6*t))
        n.posa(pos=(-.02, -.42, .03*abs(s)*(1-k)), giro=26, squash=resp(t), cab=(4*k, 5*s*(1-k), 14*(1-k)-26*k), **PIE, manoI=(.18, -.32, .66), manoD=(-.18, -.32, .66), cara=c_(dic(dict(OJOS), dict(CORTE, bz=.8), k), t, 1, gx=.7*(1-k)-.3*k, gz=-.35*(1-k)))
        for i, (e, p) in enumerate(zip(ex, ((-.52, .02), (-.90, .52), (-.46, .98)))): q = np.sin(6*t+1.2*(i+1)); e.posa(pos=(p[0], p[1], .03*abs(q)), giro=24, squash=resp(t, i), cab=(0, 6*q, 6), **PIE, manoI=(.24, -.12, .46+.2*(i == 1)), manoD=(-.24, -.14, .50), cara=c_((dict(OJOS), dict(open=0, w=.055, smile=-.2, lid=.35), dict(SONRIE))[i], t, i+2, gx=.7))
        C.pon((-.12+.22*E(t, 0, D), -4.65+.35*E(t, 0, D), 1.62), (0, 0, 1.18), t, golpe(t, tn, .008), foco=4.0)
    return f
def pt5(D, w):
    """empuja, empuja... y el cajon le gana"""
    global C; C = Cam(38, 3.8, yc=1010); L, H = _casa(); n = Nico(); tc, tn = w('cajón', .5), w('cierra', .75); V = [pato_(), llavero(), boli('#FFC21A'), ketchup(), calcetin()]
    def f(t):
        b = E(t, tn-.05, tn+.08); p = .55+.16*np.sin(9*t); a = p*(1-b)+1.05*b; H.cajon(t, a, .3+.7*b+.6*golpe(t, tn, 1, 3)); s = np.sin(9*t); _pie(n, t, pos=(0, .20+.05*b, .10+.05*golpe(t, tn, 1, 6)), squash=1-.04*s*(1-b), pecho=(18*(1-b)-6*b, 0, 0), cab=(6*(1-b)-5*b, 5*s*(1-b), 0), manoI=tuple(AS((.32, -.44, .80))*(1-b)+AS((.42, -.10, 1.15))*b), manoD=tuple(AS((-.32, -.44, .80))*(1-b)+AS((-.42, -.10, 1.15))*b), cara=c_(dic(dict(open=.03, w=.09, smile=-.5, brol=-20, lid=.30, low=.3), dict(SUSTO, open=.08, w=.07), b), t if b < .5 else .3, 1, gz=-.5))
        for i, o in enumerate(V): u = t-tn-.03*i; suelta(o, ((-.55+.28*i)*(1+.2*max(0, u)), -1.05, .68+3.0*max(0, u)-3.9*max(0, u)**2), (0, 300*u*(1-2*(i % 2)), 40*i), 1.45 if u > 0 else 1e-3)
        C.pon((.04*np.sin(t), -3.50+.2*E(t, 0, D), 1.70), (0, 0, 1.08), t, .003*(1-b)+golpe(t, tn, .018), foco=3.0)
    return f
# ---------- salida ----------
def moneda_():
    g = vacio(); cil((0, 0, 0), .24, .04, metal('oro', '#FFC23D', .28), g, rot=(90, 0, 0), n=48); cil((0, 0, 0), .18, .045, metal('acero', '#8FA6CF', .3), g, rot=(90, 0, 0), n=44); texto('1€', (0, -.026, 0), .20, mat('mont', '#2B3560', .4), g, .006, .001, inter=.85); return g
def pe1(D, w):
    """un euro o el llavero"""
    global C; C = Cam(40, 3.6, yc=1010); L, H = _casa(c=(0, -.2, 1.15)); n = Nico(); m = moneda_(); K_ = llavero(); q = interr(.26, '#FFD84A'); sinsombra(m); sinsombra(K_); tp, te, ts = w('pregúntate', .3), w('euro', .6), w('eso', .85); h = halo((.50, -.20, 1.36), .30, '#FFE08A', '#FF9A3A', .8, 'he1')
    def f(t):
        a, b = E(t, te-.15, te+.05), E(t, ts-.18, ts+.02); H.cajon(t, .25, 0.); suelta(m, (.50, -.55, 1.36+.02*np.sin(3*t)), (0, 0, 24*np.sin(2.2*t)), max(1e-3, R(t, te-.12, .3, 1.7)*.78)); suelta(K_, (-.50, -.55, 1.36+.02*np.sin(3*t+2)), (0, 9*np.sin(4*t), 0), max(1e-3, R(t, ts-.15, .3, 1.7)*1.5)); hal(h, a, .8); suelta(q, (0, -.10, 1.86), (90, 0, 12*np.sin(4*t)), max(1e-3, R(t, tp-.05, .28, 1.8)*(1-0*a)))
        x = a*(1-b)-b; _pie(n, t, cab=(-2, 5*np.sin(3*t), 13*x), manoI=(.36, -.30, .80), manoD=(-.16, -.30, .98), dedD=(.3, -.1, 1), palD=(.3, 1, 0), cara=c_(dic(dict(VACILA, bz=.7), dict(SONRIE, lid=.12), a), t, 1, gx=.75*x, gz=.5*(1-a))); C.pon((.05*np.sin(t), -3.35+.2*E(t, 0, D), 1.55), (0, 0, 1.24), t, golpe(t, te, .008)+golpe(t, ts, .008), foco=2.95)
    return f
def pe2(D, w):
    """no quieres el llavero: quieres a GRATIS"""
    global C; C = Cam(40, 3.6, yc=1010); L, H = _casa(c=(0, -.2, 1.15)); n = Nico(); K_ = llavero(); sinsombra(K_); G_ = Gratis(.29); r = np.random.default_rng(3); cs = [coraz(j, .11) for j in range(7)]; no_ = mat('nox', '#FF2F45', .4, emis=.9); X = vacio(); [caja((0, 0, 0), (.42, .05, .075), no_, X, .02, (0, s*45, 0)) for s in (-1, 1)]; tn, tq, tg = w('no,', .3), w('quieres.', .5), w('gratis', .85); h = halo((.0, .9, 1.45), 1.0, '#FFC24A', '#F0305A', .9, 'he2')
    def f(t):
        a = E(t, tn-.08, tn+.06); b = E(t, tq-.05, tq+.35); c = E(t, tg-.35, tg-.02); H.cajon(t, .25, 0.); u = max(0, t-tq); suelta(K_, (-.02-1.6*u, -.80, .80+1.1*u-2.2*u*u), (0, 9*np.sin(4*t)+400*u, 0), max(1e-3, 1.35*(1-E(u, .6, .8)))); suelta(X, (-.02, -.94, .80), (0, 0, 0), max(1e-3, R(t, tn-.06, .22, 2.)*(1-E(t, tq-.05, tq+.1))))
        s = abs(np.sin(6*t)); G_.act(t, (.02, -.86, .80+.03*s), R(t, tg-.30, .32, 1.6), 3*np.sin(5*t), -.1, .6, .5+.5*np.sin(8*t)); hal(h, c, .8); lluvia(cs, t, tg, (0, .55, 1.25), .7, .8, 1., 1.6)
        _pie(n, t, cab=(5*(1-c), 6*np.sin(3*t)+8*np.sin(14*t)*pulso(t, tn-.05, .6), 0), pos=(0, .20, .10+.04*s*c), manoI=tuple(AS((.36, -.30, .80))*(1-c)+AS((.32, -.34, .98))*c), manoD=tuple(AS((-.36, -.30, .80))*(1-c)+AS((-.32, -.34, .98))*c), cara=c_(dic(dic(VACILA, dict(CORTE, bz=.1, lid=.2), a), OJOS, c), t, 1, gz=-.35)); C.pon((.05*np.sin(t), -3.45+.3*E(t, 0, D), 1.52), (0, 0, 1.19), t, golpe(t, tn, .010)+golpe(t, tg, .014), foco=2.9)
    return f
def pe3(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L, S_ = _sup(None, 1.05, (0, -.3, 1.0)); n = Nico(); c = Cer(1.15); g = vacio((.0, -.60, .53)); caja((0, 0, 0), (.95, .12, .27), mat('bseg', '#FF2F5E', .35, emis=.25), g, .06); texto('+ SEGUIR', (0, -.075, 0), .155, mat('tseg', '#FFFFFF', .5, emis=.6), g, .004, 0); ts, tg = w('sígueme', .1), w('gratis', .8); cs = [coraz(j, .12) for j in range(6)]; caja((.40, -.35, .26), (.42, .36, .52), madera('mesac', '#A5623A', .32, 0), None, .03); e_ = etiqueta('ES GRATIS', tam=.10)
    def f(t):
        a = pulso(t, ts+.22, .28); u = golpe(t, ts+.36, 1, 7); g.scale = (max(1e-3, R(t, .02, .25, 1.8))*(1-.10*a),)*3; n.posa(pos=(-.30, -.10, 0), squash=resp(t), cab=(2, 7*np.sin(3*t), 0), **PIE, manoD=(-.38, -.12, .98+.05*np.sin(11*t)), dedD=(.15*np.sin(11*t), 0, 1), palD=(0, -1, 0), manoI=(.29, -.10, .42), cara=c_(FELIZ, t, 1)); c.posa(pos=(.40, -.35, .52+.14*pulso(t, ts+.02, .32)+.06*pulso(t, tg-.1, .3)), giro=-8, squash=1-.08*u, manoI=(.33, -.10, .24), manoD=(-.02, -.31, .17-.13*a), cara=c_(dic(dict(FELIZ, brol=-6), dict(PICARO, lid=.2), E(t, tg-.1, tg+.1)), t, 3, gx=-.2)); lluvia(cs, t, ts+.36, (.42, -.65, 1.10), .42, 1.0, 1.1, 1.4); suelta(e_, (-.10, -.74, .37), (0, 7*np.sin(5*t)*np.exp(-2*max(0, t-tg)), -0), max(1e-3, R(t, tg-.08, .28, 1.9))); C.pon((.10*np.sin(.8*t), -3.6+.2*E(t, 0, D), 1.36), (0, 0, 1.08), t, .012*u+golpe(t, tg, .008), foco=3.15)
    return f
