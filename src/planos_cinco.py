"""Planos de "A las 5 empiezo". Cada funcion monta la escena y devuelve f(t); w('palabra') = segundo en que suena."""
from cinco_sets import *
import util
AS = np.array
H0 = lambda t: dict(cara=c_(dict(lid=1., smile=1.1, w=.10, bz=.3), 0, 0), pecho=(-7, 0, 0), cab=(-5, 5, 0), **NUCA)
CAM0 = ((.02, -3.35, 1.32), (-.02, -.2, 1.02))
def _mesa(h='tarde', **k):
    E_ = Estudio(h, **k); silla((0, .02, 0), c='#FF7F66'); return E_, nico()
def ph1(D, w):
    global C; C = Cam(35, 5.6); S, n = _mesa(); S.pc.abre(20); T = romper('A LAS 5', .185, '#FFF7E8', 1); T2 = romper('EMPIEZO', .185, '#FFC24B', 2); g = vacio((0, -1.05, 0)); fl = luz((0, -2.8, 1.8), (0, 0, 1.1), 0, 1.5, '#FFFFFF', sombra=False); w0 = S.w.inputs[1].default_value
    for o, *_ in T+T2: o.parent = g
    tj, tr = .10, .56
    def f(t):
        dz = .30*pulso(t, tj, .22)+.08*pulso(t, tj+.22, .12); S.rel.pon('4:59' if t < tj else '5:07', dz, 1+.35*pulso(t, tj+.02, .12)-.35*pulso(t, tj+.20, .12), 14*np.sin(40*(t-tj))*golpe(t, tj, 1., 5)); e = np.exp(-max(0, t-tj)*13)*(t >= tj); fl.data.energy = 520*e; S.w.inputs[1].default_value = w0+1.2*e
        k = R(t, tj+.01, .13, .8); h = H0(t); b = AS; m = CARAS(1.)
        if t < tj: sent(n, 0, **h)
        else: q = mez({a: NUCA[a] for a in m}, m, float(np.clip(k, 0, 1))); q.update(codoI=(1, -.1, -.2), codoD=(-1, -.1, -.2)); sent(n, 0, pecho=(-7+9*k, 0, 0), cab=(-5+3*k, 5*(1-k), 2*np.sin(45*t)*golpe(t, tj, 1, 4)), cara=c_(dic(h['cara'], dict(SUSTO, open=.10, w=.075, lid=0), min(1, k)), 0, 0, lid=1-min(1, k)), **q)
        z = E(t, tj, tj+.13); C.pon(tuple(b(CAM0[0])*(1-z)+b((-.05, -2.72, 1.42))*z), tuple(b(CAM0[1])*(1-z)+b((-.05, -.1, 1.36))*z), t, .045*np.exp(-6*max(0, t-tj))*(t >= tj)+.02*golpe(t, tr, 1, 9), foco=3.0-.5*z)
        s = R(t, tj+.03, .13, 2.2)
        for L, z0 in ((T, 1.705), (T2, 1.535)):
            for i, (o, c0, r, l) in enumerate(L):
                u = t-tr-.012*i; X = b((c0[0], 0, z0+c0[1])); v = b((c0[0]*1.1+.5*r[0], -.5-.4*abs(r[1]), 1.1+.7*r[2])); gr = .012*l*E(t, tr-.10, tr)
                if u > 0: X = X+v*u+b((0, 0, -5.2*u*u))
                rr = r[3:]*260*max(u, 0); o.location = tuple(X+b((gr, 0, 0))); o.rotation_euler = (np.pi/2+np.radians(rr[0]), np.radians(rr[1]*.6), np.radians(rr[2])); o.scale = (max(s, .001),)*3; o.hide_render = bool(s < .02)
    return f
def _reloj_vivo(S, t, h, per=.5):
    u = (t/per) % 1; k = pulso(u, 0, .35); S.rel.pon(h, .05*k, 1+.12*k-.12*pulso(u, .3, .25), 6*np.cos(np.pi*np.floor(t/per))*k)
def ph2(D, w):
    global C; C = Cam(40, 5.6); S, n = _mesa(horas=('5:07',)); S.pc.abre(20); r = np.random.default_rng(5); le = [titulo(q, (0, 0, 0), .26, c) for q, c in zip('A5EMPIZO', ['#FFF7E8']*2+['#FFC24B']*6)]; O = Onom(C, '¿EH?', 830, 330, 95, D*.42, .8, '#FFF7E8', '#8B7BD8', 8)
    def f(t):
        _reloj_vivo(S, t, '5:07'); k = E(t, .5, .75); mir = P(t, (.15, 0), (.3, -.95), (.75, -.95), (.9, .0), (D*.62, 0), (D*.72, .95)); sil = E(t, D*.55, D*.68); q = mez(CARAS(.9), dict(manoI=(.30, -.38, .66), dedI=(-.3, -1, -.1), palI=(0, 0, -1), manoD=(-.30, -.38, .66), dedD=(.3, -1, -.1), palD=(0, 0, -1)), k)
        sent(n, t, pecho=(2, 0, 4*mir), cab=(-2, 0, 20*mir), cara=c_(dic(dic(SUSTO, CORTE, k), SILBA, sil), t, 2, gx=.8*mir, gz=.6*sil), **q)
        for i, o in enumerate(le): a = r_ = .03*i; h = bota(t, a, 1.6-.1*i, .20); x = -.72+.21*i; o.location = (x, -1.12-.05*(i % 3), .72+h if abs(x) < .78 else .1+h); o.rotation_euler = (np.pi/2-.25, 0, np.radians((40+30*i)*min(1, h*1.5)*(-1)**i+(i*37 % 30)-15)); o.location.z = .06+h*1.4; o.location.y = -1.22-.08*(i % 3)
        C.pon((.16-.10*t, -3.25+.30*E(t, 0, D), 1.28), (-.04, -.2, 1.03), t, golpe(t, .22, .02, 8))
    return f
def ph3(D, w):
    global C; C = Cam(46, 5.6); S, n = _mesa(horas=('5:07',)); S.pc.abre(20); O = [Onom(C, s, x, y, 130, .10+.42*i, .40, c, c2, ro) for i, (s, x, y, c, c2, ro) in enumerate((('¡TIC!', 260, 420, '#FFF7E8', '#FF5D4A', -10), ('¡TAC!', 480, 340, '#2B2340', '#FFC94D', 9), ('¡TIC!', 260, 420, '#FFF7E8', '#FF5D4A', -10), ('¡TAC!', 480, 340, '#2B2340', '#FFC94D', 9)))]
    def f(t):
        _reloj_vivo(S, t-.08, '5:07', .42); sent(n, t, cab=(4, 0, -22), cara=c_(CORTE, 0, 0, gx=-.9, gz=-.7), manoI=(.30, -.38, .66), manoD=(-.30, -.38, .66)); z = np.floor(t/.42)*.10+.10*R((t % .42), .02, .12, 1.5); C.pon((-.40, -2.45+z, .98), (-.36, -.7, .84), t, 0, foco=1.75-z)
    return f
def ph4(D, w):
    global C; C = Cam(38, 5.6); S, n = _mesa(horas=('5:07',)); S.pc.abre(20); no = vacio(); caja((0, 0, 0), (.42, .012, .30), mat('postit', '#FFE27A', .9, emis=.15), no, .004); texto('A LAS 6', (0, -.010, .0), .098, mat('ptx', '#C23B2E', .8), no, .001, 0); tp = w('seis', .7)-.18; O = Onom(C, '¡PLAF!', 300, 420, 110, tp+.03, .55, '#FFF7E8', '#FF5D4A', -8)
    def f(t):
        k = R(t, .12, .28, 1.2); enc = pulso(t, .15, .55); a = E(t, tp-.35, tp-.12); g = E(t, tp-.10, tp); re = E(t, tp+.18, tp+.5); p0 = AS((-.24, -.52, .98))*(1-a)+AS((-.20, -.46, 1.10))*a; p1 = AS((-.36, -.66, .80)); m = p0*(1-g)+p1*g
        q = dict(manoD=tuple(m), dedD=(-.1, -.9, .5), palD=(0, -.5, -1), manoI=(.34+.06*enc, -.26, .66+.18*enc), dedI=(.9, -.4, .5), palI=(0, 0, 1)); q = mez(q, {a_: v for a_, v in NUCA.items() if a_ in q}, re) if re > 0 else q
        sent(n, t, pecho=(-7*re+4*g*(1-re), 0, -8*g*(1-re)), cab=(-5*re, 10*enc, -10*g*(1-re)), cara=c_(dic(dic(CORTE, PICARO, E(t, .3, .6)), dict(lid=1, smile=1.1, w=.10), re), t, 3, gx=-.5*(1-re), bzp=.5*enc), **q)
        S.rel.pon('5:07', 0, 1-.25*pulso(t, tp, .16), 10*np.sin(30*(t-tp))*golpe(t, tp, 1, 7)); X = m+(0, -.17, .12) if t < tp else AS((-.40, -.865, .755)); suelta(no, tuple(X), (0 if t >= tp else -10, 5+6*np.sin(30*(t-tp))*golpe(t, tp, 1, 7), 10)); C.pon((-.08, -3.05+.15*g, 1.28), (-.13, -.2, 1.03), t, golpe(t, tp, .025, 9))
    return f
def pn1(D, w):
    global C; C = Cam(37, 5.6); S = Estudio('tarde', mueble='mesa', reloj_=False); n = nico(); tm = w('mañana', .75)-.12; te = w('entrega', .55); O = Onom(C, 'NICO', 540, 345, 170, .12, te-.15, '#FFC24B', '#2B3A5E', -3); O2 = Onom(C, '¡PUM!', 790, 640, 100, tm+.02, .5, '#FFF7E8', '#FF5D4A', 10); b = vacio(); b.scale = (.92,)*3; caja((0, 0, 0), (1.05, .06, .46), mat('cart_e', '#FF5D4A', .7), b, .03); caja((0, -.03, 0), (.98, .02, .39), mat('cart_e2', '#FFF7E8', .8), b, .015); texto('ENTREGA:\nMAÑANA', (0, -.043, 0), .155, mat('ptx', '#C23B2E', .8), b, .003, 0)
    def f(t):
        s_ = sal(t, 10, 1 if t < te else 0); k = E(t, te-.1, te+.15); a = pulso(t, tm, .22); h = bota(t, tm-.14, 1.5, .14, .40); mir = E(t, te, te+.2); re = E(t, tm+.35, tm+.6)
        q = mez(dict(manoI=s_['manoI'], dedI=s_['dedI'], palI=(0, -1, 0), codoI=(1, .2, -.7)), dict(manoI=(.30, -.12, .62), dedI=(.6, -.6, .2), palI=(0, -.3, 1), codoI=(1, .2, -.7)), k); n.posa(pos=(0, -1.45, 0), squash=1-.22*a+.05*pulso(t, tm+.2, .2), cab=(-6*mir*(1-re)+4*re, 6*re, 0), cara=c_(dic(dic(FELIZ, dict(NEUTRO, open=0, w=.05), mir), dict(CORTE, lid=.35), re), t, 1, gz=.9*mir*(1-re)), pieI=(.10, 0, 0), pieD=(-.10, 0, 0), manoD=(-.30, -.05, .44), **q)
        zc = (1.97-.32*a+h) if t > tm-.2 else 5; b.location = (.0, -1.50, zc); b.rotation_euler = (0, np.radians(6*np.sin(22*(t-tm))*golpe(t, tm, 1, 4)-2*(t > tm)), 0); C.pon((.10-.08*t, -5.25+.25*E(t, 0, D), 1.15), (0, -1.4, 1.22), t, golpe(t, tm, .035, 8))
    return f
def _rev(h='tarde', **k):
    S = Estudio(h, rev=True, reloj_=False, **k); silla((-.55, .05, 0), 150, c='#FF7F66'); S.pc.g.location.x = .20; return S, nico()
ESP = dict(x=-.55, y=.05, giro=146)
def pn2(D, w):
    global C; C = Cam(33, 5.6); S, n = _rev(pc=1.6); cu = S.pc.txt('|', -.20, .19, .06); ti = S.pc.txt('Trabajo final', 0, .27, .042, '#6C5BB0', 'CENTER'); O = Onom(C, '¡TACHÁN!', 690, 400, 84, .28, .55, '#FFF7E8', '#8B7BD8', 6); tm = w('mira', .6); br = luz((0, .55, 1.1), (-.6, .0, 1.1), 0, .4, '#EAF2FF', sombra=False)
    def f(t):
        a = R(t, .05, .30, 1.0); S.pc.abre(8+97*a); br.data.energy = 9*min(a, 1); cu.hide_render = bool((t*2.4) % 1 > .5); k = E(t, tm, tm+.5); sent(n, t, **ESP, pecho=(4+10*k, 0, 0), cab=(6*k, 0, -34*(1-k)-8), cara=c_(NEUTRO, t, 1, gx=-.6, gz=-.2, bz=.6), manoI=(.16, -.42, .72), manoD=(-.16, -.42-.05*a, .70+.30*(1-a)*(t > .02))); z = E(t, 0, D); C.pon((-.10+.18*z, -2.35+.75*z, 1.58-.08*z), (-.10+.22*z, .95, .98+.04*z), t, golpe(t, .34, .012, 9), foco=3.2-.75*z)
    return f
def pn3(D, w):
    global C; C = Cam(42, 5.6); S, n = _mesa(reloj_=False); th = w('hambre', .65); O = Onom(C, '¡GRRRR!', 560, 1010, 120, .30, D-.45, '#FFF7E8', '#FF7F3D', -4, tiem=2.5); O2 = Onom(C, '¡TILÍN!', 760, 360, 80, th, .6, '#2B2340', '#FFC94D', 9)
    def f(t):
        g = np.sin(46*t)*pulso(t, .28, D*.62); k = R(t, th, .2, 1.8); sent(n, t, hip=(.012*g, .05, -.07), pecho=(3+2*g, 2*g, 0), cab=(16*E(t, .25, .45)*(1-k)-6*k, 0, 0), cara=c_(dic(dict(NEUTRO, open=0, w=.05), dict(FELIZ, open=.09, brol=-6), min(1, k)), t, 2, gz=-1.*E(t, .22, .34)*(1-min(1, k)), gx=.8*min(1, k)), manoI=(.16, -.17, .60), dedI=(-1, 0, 0), palI=(0, 1, 0), manoD=(-.16, -.17, .60), dedD=(1, 0, 0), palD=(0, 1, 0)); C.pon((-.25, -2.75+.35*E(t, .2, th), 1.25), (0, -.1, 1.04), t, .010*pulso(t, .28, D*.62))
    return f
def _nevera(cer=False):
    g, P_, l = cocina(); n = nico(); li = limon(); li.scale = (1.35,)*3; return g, P_, l, n, li
def _cam_nev(t, z=0): C.pon((.0, 1.32-.12*z, 1.34), (0, -.85, 1.14), t, foco=2.1)
def pk1(D, w):
    global C; C = Cam(30, 5.6); g, P_, l, n, li = _nevera(); tn = w('nada', .7); O = Onom(C, '¡CLAC!', 760, 390, 90, .02, .42, '#FFF7E8', '#4FB5A2', 8)
    def f(t):
        a = E(t, .03, .30); P_.rotation_euler[2] = np.radians(118*a); l[0].data.energy = 26*a; k = E(t, tn-.25, tn+.1); mir = P(t, (.35, 0), (.55, -.9), (.85, .9), (tn-.2, 0)); n.posa(pos=(0, -.92+.10*a, 0), giro=180, pecho=(8, 0, 0), cab=(6*k, 6*k, 12*mir), cara=c_(dic(dict(FELIZ, bz=.9), dict(PENA, w=.05, brol=14), k), t, 3, gx=.8*mir, gz=-.5-.25*k), manoI=(.32, -.14, .72), manoD=(-.52, -.20, 1.0))
        li.location = (.12+.05*np.sin(3*t)*(1-k), .10, .815); li.rotation_euler = (0, np.radians(25*np.sin(3*t)*(1-k)), .3); _cam_nev(t, E(t, 0, D))
    return f
def pk2(D, w):
    global C; C = Cam(30, 5.6); g, P_, l, n, li = _nevera(); c = Cerebrito(.62); tb = w('cinco', .45); tc = max(w('por', .7), tb+.5); O = Onom(C, '¡CLAC!', 760, 390, 90, .05, .42, '#FFF7E8', '#4FB5A2', 8); O2 = Onom(C, '+5 MIN', 540, 560, 150, tb-.22, .40, '#FFC24B', '#2B3A5E', -4, d=.42); O3 = Onom(C, '¡CLAC!', 300, 380, 100, tb+.22, .42, '#FFF7E8', '#FF7F3D', -8)
    def f(t):
        a = 1-E(t, .30 if tb > 1. else .1, tb-.24)*1.; a = E(t, .02, .22)*(1-E(t, tb-.45, tb-.25)) if t < tb+.1 else E(t, tb+.18, tb+.40); P_.rotation_euler[2] = np.radians(118*a); l[0].data.energy = 26*a+6*(t > tb); k = E(t, tc+.15, tc+.35); s2 = t > tb
        n.posa(pos=(0, -.92+.16*a*s2, 0), giro=180, pecho=(8+4*s2, 0, 0), cab=(4+4*k, -8*k, 10*np.sin(5*t)*(1-k)), cara=c_(dic(dict(FELIZ, bz=1.), dict(CORTE, w=.05), k), t, 3, gx=.6*np.sin(5*t)*(1-k), gz=-.55), manoI=(.32, -.14, .72), manoD=(-.52, -.20, 1.0)); li.location = (.16, .06, .815); li.rotation_euler = (0, 0, .3); c.ver(bool(s2)); e = pulso(t, tc, .8); c.posa(pos=(-.18, .10, .815), giro=160+20*k, cuerpo=(0, 6*e, 0), manoI=(.33, -.10, .22+.16*e), manoD=(-.33, -.10, .22+.16*e), cara=c_(PICARO, t, 1, gz=.4, lid=.1)); _cam_nev(t, E(t, 0, D))
    return f
PIELN = dict(camisa='#E3B98F', pant='#E3B98F', ribete='#E3B98F')
def _cort(dx=0.):
    o = rejilla(60, 8, mat('corti', '#FF8FA0', .85), 'corti'); u = np.linspace(0, 1, 60); sube(o, [(-1.25+dx+2.5*a, -.27+.05*np.sin(a*70), z) for a in u for z in np.linspace(.06, .86, 8)]); o.modifiers.new('s', 'SOLIDIFY').thickness = .012; cil((0, -.27, .87), .018, 2.6, mat('cromo', '#DDE6EE', .15, metal=.9), rot=(0, 90, 0)); return o
def pd1(D, w):
    global C; C = Cam(36, 5.6); bano(); n = nico(); _cort(); p = pato(); p.scale = (1.15,)*3; to = vacio(); caja((0, 0, 0), (.42, .07, .10), mat('toalla', '#FFC94D', .95, ruido=.06, escala=30), to, .035); caja((.0, -.04, -.14), (.36, .03, .26), mat('toalla', '#FFC94D', .95, ruido=.06, escala=30), to, .012); tc = w('concentro', .75); O = Onom(C, '¡CUAC!', 300, 300, 84, tc, .6, '#2B2340', '#FFD23F', -9)
    def f(t):
        x = P(t, (0, -1.35), (D*.42, .0)); an = t < D*.40; q = paso(t, 3.2, .2, .08) if an else dict(pieI=(.1, 0, 0), pieD=(-.1, 0, 0)); k = E(t, D*.40, D*.55); q.update(manoI=(.26, -.30, .84+.03*np.sin(20*t)*an), dedI=(-.7, -.6, .1), palI=(0, 0, 1), manoD=(-.30, -.28, .98+.16*k), dedD=(.3, -.9, .2), palD=(0, 0, 1)); n.posa(pos=(x, -1.0, 0), giro=62*(1-k), cab=(-4, 0, 6*k), cara=c_(dict(PICARO, open=.0, brol=-14, bz=.5), t, 2, gx=.2, open=.05*abs(np.sin(11*t))*(t < tc)), **q)
        m = AS(n.mano('I', .08, .06)); suelta(to, tuple(m+(-.04, -.05, .05)), (0, 0, 62*(1-k))); m = AS(n.mano('D', .09, .06)); sq = pulso(t, tc-.02, .2); suelta(p, tuple(m+(0, -.03, .0)), (0, 8*np.sin(9*t), 62*(1-k)+15*k), 1.15*(1+.25*sq)); C.pon((.12, -4.3+.45*E(t, 0, D), 1.22), (.0, -.9, 1.08), t, golpe(t, tc, .012))
    return f
def _ducha(barba=False):
    bano(); n = nico(**{}) if False else Humano('Nico', **PIELN); _cort(); es = mat('espuma', '#FFFFFF', .6, emis=.10); r = np.random.default_rng(4); A = []
    for i in range(20): a = i*.62; A.append(((.30*np.cos(a), -.02+.18*np.sin(a), .80+.035*(i % 3)), .075+.02*(i % 3)))
    he = [bola((0, 0, 0), q, es, n=16) for _, q in A]; P_ = [((0, 0, 1.62), .19), ((.16, -.02, 1.56), .14), ((-.16, -.02, 1.56), .14), ((0, -.06, 1.80), .15), ((.03, -.05, 1.95), .10), ((.05, -.06, 2.06), .06), ((.22, .08, 1.46), .11), ((-.22, .08, 1.46), .11)]; hp = [bola((0, 0, 0), q, es, n=18) for _, q in P_]; ll = Lluvia(46); pom = [bola((0, 0, 0), .02+.012*(i % 4), mat('pompa', '#E8FCFF', .08, alfa=.35), n=14) for i in range(14)]
    def pon(t, **k):
        n.posa(pos=(.12, .30, .10), **k); n.pelo.hide_render = True
        for o, (p, q) in zip(he, A): o.location = tuple(Vector((.12, .30, .10+.012*np.sin(5*t+p[0]*9)))+Vector(p))
        for o, (p, q) in zip(hp, P_): o.matrix_world = n.M['cab']@Matrix.Translation(p)@Matrix.Scale(q*(1+.05*np.sin(7*t+p[0]*20)), 4)
        ll.pon(t, (.46, .72, 2.34), .16, .7)
        for i, o in enumerate(pom): u = (t*.35+i*.137) % 1; o.location = (-1.1+(i*.37 % 1)*2.2+.05*np.sin(5*t+i), .0-.3*(i % 3), .8+1.7*u)
    return n, pon
def pd2(D, w):
    global C; C = Cam(36, 6.3); n, pon = _ducha(); g = vacio((-.62, 1.12, 2.06)); cil((0, 0, 0), .30, .06, mat('laton', '#E2B04A', .3, metal=.7), g, rot=(90, 0, 0)); cil((0, -.02, 0), .265, .05, mat('esf', '#FFF4E0', .6), g, rot=(90, 0, 0)); a1, a2 = vacio((0, -.055, 0), g), vacio((0, -.065, 0), g); caja((0, 0, .09), (.026, .01, .20), mat('neg', '#2B2340', .6), a1, .004); caja((0, 0, .07), (.034, .01, .14), mat('ptx', '#C23B2E', .8), a2, .004); O = Onom(C, '40 MIN', 480, 1035, 125, min(w('minutos', .35), D*.5), D, '#FFF7E8', '#FF5D4A', -4)
    def f(t):
        s = np.sin(9*t); a1.rotation_euler = (0, 9*t, 0); a2.rotation_euler = (0, 9*t/6, 0); g.scale = (1+.06*abs(np.sin(9*t)),)*3; pon(t, giro=6*s, pecho=(0, 6*s, 0), cab=(-6, 9*s, 0), cara=c_(dict(lid=1, smile=.9, w=.09, bz=.5), 0, 0, open=.06+.05*abs(np.sin(14*t))), manoI=(.26, -.06, 1.50+.03*s), dedI=(-.6, 0, .8), palI=(-1, 0, 0), manoD=(-.26, -.06, 1.50-.03*s), dedD=(.6, 0, .8), palD=(1, 0, 0)); C.pon((.15-.2*t, -3.6+.12*t, 1.62), (0, .35, 1.44), t)
    return f
def pd3(D, w):
    global C; C = Cam(37, 6.3); n, pon = _ducha(); bs = [bote_champu(c, d, h) for c, d, h in (('#FF8FA0', '#FFF7E8', .34), ('#8B7BD8', '#FFC94D', .42), ('#5DB6B0', '#FF7F66', .30))]; p = pato(); ca = vacio(); caja((0, 0, 0), (.17, .012, .17), mat('cart_e2', '#FFF7E8', .8), ca, .02); texto('10', (0, -.008, 0), .11, mat('ptx', '#C23B2E', .8), ca, .001, 0); cil((0, 0, -.13), .008, .12, mat('lapiz', '#FFC94D', .6), ca, n=8); ta = w('año', .75); O = Onom(C, '¡Y PUNTO!', 600, 330, 100, .75*ta, .75, '#FFF7E8', '#FF5D4A', 6)
    def f(t):
        s = np.sin(13*t); g = pulso(t % .7, .1, .3); pon(t, giro=-34, pecho=(8*g, 0, 0), cab=(-3+6*g, 0, -6), cara=c_(dict(open=.05+.08*abs(np.sin(15*t)), w=.10, smile=.2, brol=-22, bz=.1), t, 2, gx=-.35), manoI=(.20, -.44-.08*g, 1.02+.10*g), dedI=(-.1, -1, .45), palI=(-1, 0, .1), manoD=(-.36, -.10, .92), dedD=(.6, -.6, .2), palD=(0, 0, 1))
        for i, b in enumerate(bs): k = pulso(t, .28+.22*i, .35)+R(t, ta, .2, 1)*.35*(1+np.sin(24*t+i)*.4); b.location = (-1.30+.27*i, 1.0, 1.54+.05*k); b.rotation_euler = (np.radians(-14*k), np.radians(6*np.sin(12*t+i)), np.radians(38))
        p.location = (-.58, .98, 1.54); p.rotation_euler = (0, 0, np.radians(40)); u = R(t, ta, .22, 1.6); ca.scale = (1.9,)*3; ca.location = (-.62, .80, 1.45+.72*u); ca.hide_render = False; [setattr(o, 'hide_render', bool(u < .05)) for o in ca.children]; ca.rotation_euler = (0, np.radians(6*np.sin(10*t)), np.radians(18)); C.pon((-.25+.06*t, -3.25, 1.62), (-.28, .5, 1.42), t, foco=3.9)
    return f
def _sofa(k=0., horas=('5:59', '11:00')):
    S = Estudio('tarde', mueble='sofa'); S.hora(k); n = nico(); to = vacio(); m = mat('toalla', '#FFC94D', .95, ruido=.06, escala=30); n.pelo.hide_render = True; bola((0, .03, 1.46), (.385, .365, .235), m, to); bola((.03, .02, 1.70), (.20, .20, .17), m, to); bola((.12, .0, 1.83), (.11, .11, .09), m, to); mo = movil(); L = luz((0, -.75, .95), (0, -.1, 1.15), 0, .25, '#8FD3F0', sombra=False); return S, n, to, mo, L
SOF = dict(x=0, y=.02)
def _con_movil(n, to, mo, t, **k):
    q = dict(manoI=(.10, -.44, .70), dedI=(-.5, -.5, .8), palI=(-.5, .8, 0), manoD=(-.10, -.44, .70), dedD=(.5, -.5, .8), palD=(.5, .8, 0)); q.update(k); hip = tuple(AS(q.pop('hip', (0, .02, .05)))+(0, 0, .06)); n.posa(pos=(0, .02, 0), hip=hip, pieI=(.13, -.52, 0), pieD=(-.13, -.52, 0), squash=resp(t), **q); to.matrix_world = n.M['cab']
def pc1(D, w):
    global C; C = Cam(37, 5.6); S, n, to, mo, L = _sofa(.25); tg = w('celular', .7)-.12; O = Onom(C, '¡ZUUUP!', 760, 340, 100, tg-.22, .5, '#FFF7E8', '#6C5BB0', 7); mo.scale = (1.35,)*3
    def f(t):
        h = .55*(1-min(1, t/.22)**2) if t < .22 else .06*pulso(t, .22, .2); a = E(t, tg-.4, tg-.2); g = E(t, tg-.16, tg); q = dict(manoI=tuple(AS((.32, -.24, .62))*(1-a)+AS((.44, -.42, 1.02))*a), dedI=(.3, -.8, .5), palI=(-1, 0, 0), manoD=(-.34, -.18, .56)); _con_movil(n, to, mo, t, hip=(0, .02, .05+h), pecho=(4, 0, -10*a), cab=(-3, 0, 14*a), cara=c_(dic(SONRIE, dict(PICARO, open=.05), a), t, 2, gx=.9*a, gz=-.3*a), **q)
        m = AS(n.mano('I', .085, .05)); X = AS((1.35, -.9, .30))*(1-g)+(m+(0, -.03, .05))*g+AS((0, 0, .35))*np.sin(np.pi*g); suelta(mo, tuple(X), (0, 720*(1-g)+8, 15), 1.35); C.pon((.08, -3.55+.2*t, 1.18), (.10, 0, 1.0), t, golpe(t, .22, .02)+golpe(t, tg, .015))
    return f
def pc2(D, w):
    global C; C = Cam(44, 5.6); S, n, to, mo, L = _sofa(.3); ic = [(corazon(mat('corz3', '#FF4D67', .45, emis=.5), .13), 0), (corazon(mat('corz4', '#FF8FB0', .45, emis=.5), .10), 1)]+[(titulo(s, (0, 0, 0), .15, c), i+2) for i, (s, c) in enumerate((('JA', '#FFC24B'), ('¡JA!', '#8FE3D0'), ('¿?', '#FFF7E8')))]; ic += [(corazon(mat('corz3', '#FF4D67', .45, emis=.5), .08), 5), (titulo('+1', (0, 0, 0), .13, '#FFC24B'), 6)]
    def f(t):
        k = E(t, .1, .5); L.data.energy = 9*k+3*np.sin(19*t)*k; r = abs(np.sin(9*t)); _con_movil(n, to, mo, t, cab=(9, 0, 3*np.sin(5*t)), pecho=(6, 0, 0), cara=c_(dic(SONRIE, dict(FELIZ, open=.06+.05*r, w=.10), k), 0, 0, gz=-.65, lid=0, pup=1.12)); m = (AS(n.mano('I', .06, .06))+AS(n.mano('D', .06, .06)))/2; suelta(mo, tuple(m+(0, -.02, .06)), (30, 0, 180), 1.25); S.hora(.3+.15*t/D)
        for o, i in ic: u = (t*1.25+i*.29) % 1; s = (-1)**i; suelta(o, (s*(.35+.03*(i % 3))+.03*np.sin(8*u+i), -.50-.12*u, .95+1.05*u), (90, 0, 10*np.sin(7*u+i)), max(.001, min(1, u*5)*min(1, (1-u)*5))*k+.0001)
        C.pon((.0, -3.15+.40*E(t, 0, D), 1.22), (0, 0, 1.15), t)
    return f
def pc3(D, w):
    global C; C = Cam(38, 5.6); S, n, to, mo, L = _sofa(.45); tb = min(w('parpadea', .1)+.42, D*.4); th = max(w('once', .8)-.10, tb+.45); rl = Reloj((0, 0, 0), .31, ('11:00',), 0); O = Onom(C, '¡ZAS!', 270, 330, 92, th, .55, '#FFF7E8', '#FF5D4A', -9); te = mat('tela', '#F2F4FF', .8, emis=.25); tl = vacio(); q0 = AS((.60, -.02, 1.92))
    for a in np.linspace(np.pi*1.0, np.pi*1.5, 5): p1 = AS((np.cos(a)*.62, 0, np.sin(a)*.62)); o = cil(tuple(p1/2), .0035, .62, te, tl, n=6); o.rotation_euler = Vector(p1).to_track_quat('Z', 'Y').to_euler()
    for r_ in (.2, .36, .52):
        A = np.linspace(np.pi, np.pi*1.5, 5); P_ = [AS((np.cos(a)*r_, 0, np.sin(a)*r_)) for a in A]
        for a, b in zip(P_, P_[1:]): o = cil(tuple((a+b)/2*.98), .003, np.linalg.norm(b-a), te, tl, n=6); o.rotation_euler = Vector(b-a).to_track_quat('Z', 'Y').to_euler()
    ar = bola((0, 0, 0), .028, mat('neg', '#2B2340', .6), n=14); hi = cil((0, 0, 0), .003, 1, te, n=6)
    def f(t):
        no = t > tb+.05; S.hora(1. if no else .45); L.data.energy = (12 if no else 9)+2*np.sin(19*t); li = pulso(t, tb-.12, .34); k = E(t, th, th+.12); _con_movil(n, to, mo, t, cab=(9-12*k, 0, -8*k), pecho=(6, 0, 0), cara=c_(dic(dict(FELIZ, open=.05) if not no else dict(smile=.1, w=.05, low=.25), dict(SUSTO, open=.10, w=.08), k), 0, 0, gz=-.65*(1-k)+.3*k, gx=0, lid=max(1.25*li, .30*no*(1-k))), manoI=(.10+.25*k, -.44+.14*k, .70+.26*k), manoD=(-.10, -.44, .70)); m = (AS(n.mano('I', .06, .06))*(1-k)+AS(n.mano('D', .06, .06))*k+AS(n.mano('D', .06, .06))*(1-k)*0+(0 if k else 0)); m = AS(n.mano('D', .08, .06))+(.06*(1-k), -.02, .05); suelta(mo, tuple(m), (30, 0, 180), 1.25)
        tl.location = (.62, .05, 1.98); [setattr(o, 'hide_render', not no) for o in list(tl.children)+[ar, hi]]; z = 1.55+.10*np.sin(3*t); ar.location = (.50, -.12, z); hi.location = (.50, -.12, (z+1.95)/2); hi.scale = (1, 1, 1.95-z)
        h = bota(t, th-.16, 1.6, .16, .4); rl.p = AS((-.31, -.62, .60)); rl.r = 14; rl.pon('11:00', h if t > th-.18 else 9, 1-.25*pulso(t, th, .14)); C.pon((.02, -3.15+.35*E(t, tb, th), 1.30), (-.02, 0, 1.13), t, golpe(t, th, .035, 8))
    return f
def _noche(**k):
    S, n = _mesa('noche', **k); S.pc.abre(105); L = luz((.36, -.58, .95), (0, 0, 1.15), 9, .3, '#DDE8FF', sombra=False); return S, n, L
def pe1(D, w):
    global C; C = Cam(45, 4.5); S, n, L = _noche(reloj_=False); c = Cerebrito(.55)
    def f(t):
        k = E(t, .3, .9); sent(n, t, pecho=(9, 0, 0), cab=(9, 5*k, 12-20*k), cara=c_(dict(PENA, bz=.5), t, 1, gx=.6-1.1*k, gz=-.5), manoI=(.26, -.38, .67), manoD=(-.20, -.40, .67)); u = E(t, .45, 1.0); c.posa(pos=(-.38, -.60, .625), giro=52, cuerpo=(6*u, 0, 0), manoI=(.40, -.18, .24+.10*u), cara=c_(PENA, t, 3, gx=.5, gz=.6)); C.pon((-.06, -3.0+.32*t/D, 1.20), (-.09, -.1, 1.03), t)
    return f
def pe2(D, w):
    global C; C = Cam(35, 5.6); limbo('#5A4FA8'); n = nico(); h = hoja(w=1.75, h=2.45); h.location = (.10, .55, 0); co = corazon(mat('corE', '#FF4D5E', .4, emis=.45), .30); b = vacio(); r = mat('boli', '#E5382E', .35); cil((0, 0, .50), .075, .80, r, b); torno((0, 0, 0), [(.004, 0), (.055, .10)], mat('laton', '#E2B04A', .3, metal=.7), b); cil((0, 0, .93), .06, .09, mat('blanco_e', '#FFF6E6', .75), b); caja((.075, 0, .66), (.02, .03, .34), mat('laton', '#E2B04A', .3, metal=.7), b, .006); tm = w('miedo', .55); tx = max(w('mal', .9)-.15, tm+.5)
    tr = [caja((0, 0, 0), (.10, .03, .82), mat('rojo_x', '#E5382E', .6, emis=.2), None, .02, (0, a, 0)) for a in (45, -45)]; O = Onom(C, '¡GLUPS!', 270, 315, 88, tm, .75, '#FFF7E8', '#FF7F3D', -8)
    def f(t):
        k = E(t, tm-.2, tm+.2); tr_ = .010*np.sin(55*t)*k; lat = pulso((t*2.2) % 1, 0, .4); n.posa(pos=(-.12+tr_, -1.0, 0), giro=12*k, pecho=(10*k, 0, 0), hip=(0, 0, -.05*k), cab=(4-16*k, 0, 12*k), cara=c_(dic(dict(SONRIE, brol=14), dict(SUSTO, open=.04, w=.07, brol=20, smile=-.7), k), t, 2, gx=.7*k, gz=-.7+1.6*k), pieI=(.09, 0, 0), pieD=(-.09, 0, 0), manoI=(.13, -.31, .62), dedI=(-.7, -.4, .5), palI=(-.4, .8, 0), manoD=(-.13, -.31, .62), dedD=(.7, -.4, .5), palD=(.4, .8, 0)); suelta(co, (-.12+tr_+.05*k, -1.36, .70), (90, 0, 6*np.sin(5*t)), 1.+.12*lat)
        a = R(t, tm-.25, .4, .8); X = AS((.95, -.35, 2.9))*(1-a)+AS((.58, .30, 1.62+.04*np.sin(7*t)))*a
        for i, o in enumerate(tr): j = E(t, tx+.13*i, tx+.12+.13*i); o.location = (.50, .50, 1.95); o.scale = (1, 1, max(j, .001)); o.hide_render = bool(j < .02); X = X+AS((.0, 0, .30-.6*j))*(0 < j < 1)
        suelta(b, tuple(X), (18, 24, 0)); C.pon((.12-.05*t, -4.3+.45*E(t, 0, D), 1.02), (.08, 0, 1.18), t, golpe(t, tx+.1, .015), foco=3.7)
    return f
def pe3(D, w):
    global C; C = Cam(42, 5.0); S, n, L = _noche(reloj_=False); nu = nubecilla(); tf = w('siente', .5); ll = Lluvia(26, '#9FC4FF', (.006, .006, .035)); O = Onom(C, '¡PLIC!', 270, 520, 78, tf+.25, .5, '#FFF7E8', '#3E63B8', -8); O2 = Onom(C, '¡PLOC!', 790, 560, 78, tf+.55, .5, '#FFF7E8', '#3E63B8', 8)
    def f(t):
        k = E(t, tf-.1, tf+.35); a = R(t, tf-.15, .35, 1.2); z = 1.0; L.data.energy = 14-5*k; sent(n, t, pecho=(6+8*k, 0, 0), cab=(4+10*k, 0, 14-10*k), cara=c_(dic(dict(NEUTRO, open=.0, w=.045, bz=.6, pup=.8), dict(PENA, w=.07, smile=-1, brol=24), k), t, 1, gx=.75, gz=-.45-.3*k), manoI=(.24, -.38, .67), manoD=(-.24, -.38, .67)); nu.location = (.0+.02*np.sin(3*t), -.08, 1.86+.9*(1-a)); nu.scale = (max(a, .001)*1.15,)*3; ll.pon(t, (0, -.12, 1.82 if k > .5 else -3), .24, .85 if k > .5 else -4); C.pon((.10, -2.85+.35*E(t, 0, D), 1.30), (.02, -.1, 1.20), t)
    return f
def puerta_salida(p=(0, 0, 0)):
    g = vacio(p); m = mat('marcop', '#FFF6E6', .7); caja((0, .02, 1.02), (1.06, .10, 2.10), m, g, .02); gl = mat('luzp', '#FFF3C0', .5, emis=2.4); plano((0, -.034, 1.0), .90, 1.96, gl, g); H = vacio((-.45, -.05, 0), g); caja((.45, -.02, 1.0), (.90, .05, 1.96), mat('hojap', '#3FB07A', .55), H, .02); bola((.80, -.07, .98), .045, mat('laton', '#E2B04A', .3, metal=.7), H); [caja((.45, -.05, z), (.62, .02, .66), mat('hojap2', '#53C48D', .6), H, .015) for z in (.55, 1.42)]
    c = vacio((0, -.05, 2.28), g); caja((0, 0, 0), (.92, .10, .30), mat('salg', '#12A060', .5, emis=.7), c, .03); texto('SALIDA', (0, -.055, 0), .20, mat('salt', '#FFFFFF', .5, emis=1.5), c, .004, 0); return g, H, c
def pe4(D, w):
    global C; C = Cam(35, 5.6); limbo('#3B3486'); g, H, ca = puerta_salida((.32, .55, 0)); c = Cerebrito(1.55); ts = w('salida', .75); L = luz((.25, .2, 1.1), (.0, -1.4, .6), 0, .8, '#FFF0B0')
    def f(t):
        a = R(t, ts-.12, .3, .8); L.data.energy = 160*min(a, 1); H.rotation_euler[2] = np.radians(-112*a); bl = 1 if (t*5) % 1 < .6 else .35; ca.scale = (1+.10*a+.03*np.sin(14*t),)*3; x = P(t, (0, -.55), (ts-.15, -.28)); an = t < ts-.15; mir = np.sin(9*t); c.posa(pos=(x, -.95, .04*abs(np.sin(12*t))*an+.22*pulso(t, ts, .3)), giro=60*(1-min(a, 1))*np.sign(mir)*.5+14*min(a, 1), cuerpo=(0, 5*np.sin(12*t)*an, 0), manoI=(.36, -.06, .22+.24*a), manoD=(-.36, -.06, .22+.24*a), cara=c_(dic(dict(SUSTO, open=.02, w=.05), FELIZ, min(a, 1)), t, 2, gx=.9*np.sin(9*t)*(1-min(a, 1))+.5*min(a, 1), gz=.4*min(a, 1))); C.pon((.05, -5.05+.35*E(t, 0, D), 1.25), (.10, 0, 1.22), t, golpe(t, ts, .02), foco=4.2)
    return f
def _almohadon():
    f = lambda q: smax(elip(q, (0, 0, 0), (.50, .27, .13)), np.abs(q[..., 0])-.44, .10)+.004*np.sin(q[..., 0]*18+q[..., 1]*9); g = vacio(); o = esculpe('almohada3', f, (-.6, -.35, -.2), (.6, .35, .2), .016, mat('almohada2', '#CFE3FF', .9)); o.parent = g; o.rotation_euler = (np.pi/2, 0, 0); return g
def pe5(D, w):
    global C; C = Cam(36, 5.6); limbo('#8B7BD8'); c = Cerebrito(1.5); G = _telon2(); p = torno((0, -.55, 0), [(.62, 0), (.62, .16)], mat('puf', '#FFC94D', .9, ruido=.05)); ch = vacio(); torno((0, 0, 0), [(.20, 0), (.20, .02), (.115, .025), (.125, .24)], mat('chis', '#2B2340', .5), ch); cil((0, 0, .055), .122, .05, mat('ptx', '#C23B2E', .8), ch); st = [bola((0, 0, 0), .028, mat('estt2', '#FFE27A', .5, emis=1.2), n=10) for _ in range(14)]; O = Onom(C, '¡TA-CHÁN!', 540, 350, 96, D*.45, D, '#2B2340', '#FFC94D', 4)
    def f(t):
        k = R(t, .05, .35, 1.4); b = R(t, D*.42, .25, 1.5); G(E(t, 0, .4)); c.posa(pos=(0, -.55, .16+.12*pulso(t, D*.42, .3)), cuerpo=(12*pulso(t, .3, .5), 0, 0), giro=0, squash=.7+.3*k, manoI=(.36, -.10, .22+.26*b), manoD=(-.36+.10*(1-b), -.10-.1*(1-b), .26+.20*b), cara=c_(dict(PICARO, open=.07*min(1, b), w=.11), 0, 0)); pone(ch, c.M['cab'], (0, .02, .555), (0, 8, 0)); ch.scale = (.8,)*3
        for i, o in enumerate(st): u = t-D*.42-.01*i; a = i*2.4; o.location = (np.cos(a)*(.5+1.1*max(u, 0)), -.5, .8+.55*np.sin(a)+max(u, 0)*.9-1.1*max(u, 0)**2) if u > 0 else (0, 0, -3)
        C.pon((0, -4.4+.3*E(t, 0, D), 1.02), (0, -.5, .92), t)
    return f
def _telon2():
    o = [rejilla(60, 10, mat('telon2', '#E2483D', .9, ruido=.05)) for _ in (0, 1)]
    def pon(k):
        an = 1.6-.62*k; u = np.linspace(0, 1, 60)
        for i, s in enumerate((-1, 1)): sube(o[i], [(s*(1.6-an*a), .25+.06*np.sin(a*58), z) for a in u for z in np.linspace(.02, 3.4, 10)])
    return pon
def pe6(D, w):
    global C; C = Cam(40, 5.0); S, n, L = _noche(reloj_=False); c = Cerebrito(.98); luz((-1.2, -3., 1.6), (-.5, -1, .8), 26, .8, '#FFE3C4', sombra=False); al = _almohadon(); texto('MAÑANA', (0, -.135, .0), .15, mat('altx', '#1D2A78', .8), al, .004, 0); td = w('descansado', .7); Z = [titulo('Z', (0, 0, 0), .16+.05*i, '#CFE3FF') for i in range(3)]; pu = torno((-.48, -1.05, 0), [(.24, 0), (.24, .50)], mat('puf', '#FFC94D', .9, ruido=.05))
    def f(t):
        k = R(t, .08, .3, 1.2); d = E(t, td-.15, td+.3); of = .04*np.sin(8*t); c.posa(pos=(-.46, -1.05, .50), giro=38, cuerpo=(4, 5*np.sin(8*t), 0), manoI=(.33, -.24, .30+of), manoD=(-.20, -.30, .30+of), cara=c_(PICARO, t, 1, gx=.5, gz=.3, open=.03+.05*abs(np.sin(13*t))*(t < td+.4)))
        X = AS((-.32, -1.42, .73))*(1-d)+AS((.50, -.16, 1.02))*d; suelta(al, tuple(X+(0, 0, of)), (0, -6+66*d, 8*(1-d)), .60*max(k, .01)); sent(n, t, x=.12, pecho=(6, 6*d, 0), cab=(4+4*d, 26*d, -18*(1-d)), cara=c_(dic(dict(PENA, w=.05), dict(smile=.9, w=.08, lid=.0), d), t, 2, gx=-.7*(1-d), gz=-.2, lid=.35*E(t, .7, 1.1)*(1-d)+1.*d), manoI=(.22, -.36, .68+.18*d), manoD=(-.18, -.38, .68+.14*d))
        for i, o in enumerate(Z): u = (t*.8+i*.33) % 1; suelta(o, (.22+.18*u, -.6, 1.42+.42*u), (90, 0, 12*np.sin(5*u+i)), max(.001, np.sin(np.pi*u)*d))
        C.pon((-.06, -3.55+.25*E(t, 0, D), 1.25), (-.08, -.3, 1.03), t)
    return f
def pb1(D, w):
    global C; C = Cam(34, 5, 700); G = dormitorio(hora='', color='#4F7BD0'); G['reloj'].scale = (.001,)*3; ba = vacio((.60, .62, .50)); ba.rotation_euler = (np.radians(-68), 0, 0); rl = Reloj((0, 0, 0), .26, ('12:00', '1:00', '2:00', '3:00')); rl.g.parent = ba; G['techo'].hide_render = True; n = nico(); tt = w('tres', .85)
    for o in list(bpy.data.objects):
        if o.name.startswith('caja') and abs(abs(o.location.x)-1.72) < .01: o.hide_render = True
    caja((1.06, .72, .42), (.55, .5, .12), mat('madera_d', '#B87B4C', .7, ruido=.14)); luz((.1, -.1, 3.0), (0, .3, .7), 20, 1.2, '#D9DEFF', sombra=False); mo = movil(); L = luz((0, .0, 1.35), (0, .5, .7), 7, .3, '#8FD3F0', sombra=False); O = Onom(C, '¡RIIING!', 280, 330, 84, tt, .7, '#FFF7E8', '#FF5D4A', 6, tiem=2); ov = [cil((.12+.0*i, .1, -1), .001, .001, mat('neg', '#2B2340', .6)) for i in range(1)]
    def f(t):
        k = E(t, tt-.05, tt+.1); r = np.sin(60*t)*k; T_ = [D*.27, D*.50, tt]; i = sum(t >= q for q in T_); rl.pon(('12:00', '1:00', '2:00', '3:00')[i], .10*sum(pulso(t, q, .22) for q in T_), 1, 5*r); L.data.energy = 7+3*np.sin(17*t); cama(n, t, 6, (4, 0, 3*np.sin(2*t)), manoI=(.10+.05*0, -.40, .74), manoD=(-.10, -.40, .74), dedI=(-.3, -.6, .8), dedD=(.3, -.6, .8), cara=c_(dic(dict(smile=.2, w=.055, open=0, low=.12), dict(SUSTO, open=.04, w=.06), k), t, 4, gx=.9*k, gz=-.5*(1-k), pup=.9)); G['manta'].pon(.10, cuerpo=1); m = (AS(n.mano('I', .06, .06))+AS(n.mano('D', .06, .06)))/2; suelta(mo, (m[0], m[1]+.02, m[2]+.06), (-62, 0, 0), 1.35); C.pon((.12, .26, 3.45-.16*t), (.12, .28, .8), t)
    return f
def _maquina():
    g = vacio((0, 0, 0)); caja((0, .1, .42), (1.9, .85, .84), mat('maq', '#6C93B8', .5, ruido=.03), g, .06); caja((0, .1, .86), (2.0, .95, .06), mat('blanco_s', '#FFFBF2', .7), g, .02); caja((.48, .34, 1.32), (.72, .40, .90), mat('maq2', '#8FB6D8', .5), g, .05); caja((.48, .13, 1.12), (.40, .06, .30), mat('hueco_m', '#2B3A5E', .9), g, .03); caja((.48, .02, .92), (.46, .30, .05), mat('blanco_s', '#FFFBF2', .7), g, .02); caja((.48, .13, 1.55), (.56, .03, .20), mat('etim', '#FFC94D', .7), g, .02); texto('PREMIO', (.48, .11, 1.55), .115, mat('ptx', '#C23B2E', .8), g, .002, 0)
    cil((-.42, -.05, .92), .27, .07, mat('laton', '#E2B04A', .3, metal=.7), g); b = cil((-.42, -.05, .99), .21, .13, mat('boton', '#F03A2E', .35, emis=.12), g); caja((-.34, -.345, .73), (.82, .03, .24), mat('etib2', '#FFF7E8', .8), g, .02); texto('ESCAPAR', (-.34, -.365, .73), .155, mat('ptx', '#C23B2E', .8), g, .003, 0); lu = [bola((.22+.13*i, .13, 1.70), .035, mat('lum%d' % i, ['#FF7F66', '#5DE0A0', '#FFC94D', '#8FD3F0', '#FF9FB0'][i], .4, emis=1.2), g, n=14) for i in range(5)]; return g, b, lu
def _lab():
    sala(); g, b, lu = _maquina(); g.location = (0, -.55, 0); c = Cerebrito(1.12); return g, b, lu, c
def pt1(D, w):
    global C; C = Cam(36, 5.6); g, b, lu, c = _lab(); tt = w('trampa', .7); O = Onom(C, '¡OJO!', 540, 340, 110, tt, .7, '#2B2340', '#FFC94D', -9)
    def f(t):
        k = E(t, .2, .7); h = bota(t, 0, .9, .2, .4); c.posa(pos=(-.86, -.62, .89+h), giro=20, squash=1-.15*pulso(t, .2, .15), manoI=(.36, -.10, .24+.16*k), manoD=(-.33, -.02, .20), cara=c_(dic(SUSTO, dict(PICARO, bz=.8), k), t, 1, gx=.9*k, gz=-.3)); C.pon((.20-.40*E(t, 0, D), -4.5+.55*E(t, 0, D), 1.45), (-.20, -.5, 1.16), t, golpe(t, .2, .015))
        for i, o in enumerate(lu): o.scale = (.035*(1+.5*(int(t*7) % 5 == i)),)*3
    return f
def pt2(D, w):
    global C; C = Cam(40, 5.6); g, b, lu, c = _lab(); ga = galleta(); tp = min(.42, D*.25); tc = tp+.30; O = Onom(C, '¡CLIC!', 270, 330, 88, tp, .42, '#FFF7E8', '#FF5D4A', -8); O2 = Onom(C, '¡ÑAM!', 700, 380, 112, tc+.42, .7, '#2B2340', '#FFC94D', 7)
    def f(t):
        p = pulso(t, tp-.05, .2); b.location.z = .99-.05*p; sa = bota(t, tp-.12, .35, .12) if t > tp-.3 else .35*E(t, .02, tp-.2); co = E(t, tc+.25, tc+.45); f_ = E(t, tc+.5, tc+.8); c.posa(pos=(-.42 if True else 0, -.62, .89+.14+sa*(t < tc)), giro=12+20*co, squash=1-.12*p, cuerpo=(0, 6*np.sin(5*t)*f_, 0), manoI=tuple(AS((.36, -.08, .22))*(1-co)+AS((.12, -.30, .27))*co), manoD=tuple(AS((-.36, -.08, .22))*(1-co)+AS((-.10, -.30, .27))*co), cara=c_(dic(dict(PICARO, gx=.5), dict(lid=1, low=.4, smile=1.2, w=.10, bz=.5), f_), t, 1, open=.05*abs(np.sin(16*t))*(f_ > 0)*(t < tc+1.1)))
        u = lin(t, tp+.10, tc); X = AS((.48, -.55+.10-.1*u, 1.02+.12*(1-u)**2+.10*np.sin(np.pi*u))); M = (AS(c.mano('I'))+AS(c.mano('D')))/2+(0, -.05, .0); X = X*(1-co)+M*co+AS((0, 0, .25))*np.sin(np.pi*co); ga.location = tuple(X) if t > tp+.1 else (0, 0, -3); ga.rotation_euler = (np.radians(75), 0, np.radians(12)); ga.scale = (1.35*(1-.45*E(t, tc+.5, tc+.75)),)*3; C.pon((-.14, -4.05+.25*E(t, 0, D), 1.55), (-.06, -.5, 1.26), t, golpe(t, tp, .012)); 
        for i, o in enumerate(lu): o.scale = (.035*(1+.6*(int(t*12) % 5 == i)*(t > tp)),)*3
    return f
def pt3(D, w):
    global C; C = Cam(36, 5.6); g, b, lu, c = _lab(); r = np.random.default_rng(8); G = [(galleta(), r.uniform(-1, 1, 3), .10+D*.8*i/26) for i in range(26)]; O = [Onom(C, '¡CLIC!', x, y, 74, .10+.30*i, .32, '#FFF7E8', ['#FF5D4A', '#6C5BB0'][i % 2], ro) for i, (x, y, ro) in enumerate([(250, 325, -9), (590, 340, 5), (270, 330, 8), (600, 350, -6), (250, 325, 9), (590, 340, -8), (270, 330, 6)]) if .10+.30*i < D-.25]
    def f(t):
        v = 2*np.pi*(2.6+1.2*t); s = np.sin(v*t/1.3); p = max(0, s); b.location.z = .99-.05*p; c.posa(pos=(-.42, -.62, .90+.16*(1-p)*1.), giro=8, squash=1-.12*p, cuerpo=(0, 5*np.sin(v*t/2.6), 0), manoI=(.37, -.04, .26+.14*(1-p)), manoD=(-.37, -.04, .26+.14*(1-p)), cara=c_(dict(FELIZ, open=.11, pup=1.25), 0, 0, lid=0, gx=.2*np.sin(20*t), gz=.1))
        for i, (o, q, t0) in enumerate(G): u = t-t0; o.location = (.48+q[0]*.9*min(max(u, 0), 1.2), -.50-.45*min(max(u, 0), 1.)-.12*q[1], 1.10+1.5*u-3.6*u*u) if u > 0 else (0, 0, -3); o.location.z = max(o.location.z, .90+.02*(i % 4) if abs(o.location.x) < .95 and o.location.y > -1.0 else .03) if u > 0 else -3; o.rotation_euler = (np.radians(80+300*max(0, min(u, .7))*q[2]), np.radians(200*min(max(u, 0), .7)*q[0]), 0); o.scale = (1.25,)*3
        for i, o in enumerate(lu): o.scale = (.035*(1+.7*(int(t*20) % 5 == i)),)*3
        C.pon((-.05, -4.2+.3*E(t, 0, D), 1.55), (-.05, -.5, 1.28), t, .012)
    return f
def pm1(D, w):
    global C; C = Cam(37, 5.6); S, n, L = _noche(reloj_=False); b = Bicho(); bar = caja((0, 0, 0), (.9, .3, .02), mat('alfe2', '#E58A6A', 1), None, .01); bar.location.z = -2; O = Onom(C, '¡PST!', 270, 430, 100, .55, .6, '#FFF7E8', '#FF5D4A', -8)
    def f(t):
        k = R(t, .15, .4, 1.3); m = E(t, .75, 1.0); b.posa((-.62-.35*(1-k), .42, .48-.55*(1-k)), .72, t, 14, .5, .6*k, gx=.8, gz=-.3); sent(n, t, x=.14, pecho=(4, 0, -6*m), cab=(4*(1-m), 0, 10-34*m), cara=c_(dic(dict(PICARO, lid=.1), dict(SUSTO, open=.03), m), t, 1, gx=.6-1.5*E(t, .62, .75), gz=-.5*(1-m)), manoI=(.24, -.38, .67), manoD=(-.24, -.38, .67)); C.pon((-.05, -3.3+.15*t, 1.32), (-.12, -.1, 1.10), t)
    return f
def pm2(D, w):
    global C; C = Cam(30, 6.3); S, n, L = _noche(reloj_=False); b = Bicho(); R_ = luz((0, .9, .4), (0, .5, 1.6), 30, .5, '#FF6A4A', sombra=False); O = Onom(C, '¡GROAR!', 470, 1040, 112, .20, D, '#FFF7E8', '#FF3D2E', -3, tiem=2.5)
    def f(t):
        t = t if t < .22 else .22+(t-.22)*.5   # camara lenta
        k = R(t, .02, .42, 1.1)*.92+.08*lin(t, .4, D); b.posa((.0, .95, .10+.42*k), .72+1.60*k, t, 0, .5+1.4*k, 1., 1+.08*pulso(t, .1, .3), 0, -.7); m = 1; tr = .012*np.sin(58*t); sent(n, t, x=tr, pecho=(10, 0, 0), hip=(0, .05, -.10), cab=(4, 0, 0), cara=c_(dict(SUSTO, open=.09, w=.085, brol=18, smile=-.5), 0, 0, gz=.7), **{**CARAS(.8), 'manoI': (.30, -.22, 1.02), 'manoD': (-.30, -.22, 1.02)}); C.pon((0, -3.6-.6*E(t, 0, .4), .95), (0, .1, 1.22+.16*E(t, 0, .4)), t, .02*pulso(t, .0, D+.3), foco=3.3)
    return f
def ps1(D, w):
    global C; C = Cam(34, 6.3); limbo('#FF9A6B'); n = nico(); r = np.random.default_rng(2); T = [hoja(w=.62, h=.44, lineas=0) for _ in range(26)]; J = r.normal(size=(26, 6)); tt = w('terminarlo', .8); tn = min(w('no', .5), tt-.35); O = Onom(C, '¿LA SALIDA?', 540, 330, 0.001, 9, .1); O1 = Onom(C, '¡FUUU!', 280, 480, 100, tt-.05, .6, '#FFF7E8', '#4BA49C', -8); fl = vacio(); m = mat('papelb', '#FFFDF6', .85, emis=.12); et = vacio(); caja((0, 0, 0), (.60, .02, .22), mat('cart_e', '#FF5D4A', .7), et, .02); texto('TODO', (0, -.013, 0), .17, mat('salt2', '#FFF7E8', .6, emis=.3), et, .003, 0); una = hoja(lineas=4, w=.34, h=.44)
    def f(t):
        k = E(t, tt-.12, tt+.15); tb = np.sin(7*t)*(1-k); pes = .05*np.sin(22*t)*(1-k); n.posa(pos=(.05*tb, -.9, 0), hip=(0, 0, -.12*(1-k)+.01*pes), pecho=(4*(1-k), 3*tb, 0), cab=(6*(1-k), 4*tb, 0), pieI=(.14, 0, 0), pieD=(-.14, 0, 0), cara=c_(dic(dict(SUSTO, open=.05, w=.10, smile=-1, brol=18, lid=.2), dict(FELIZ, open=.08), k), t, 2, gz=.8*(1-k)-.5*k, gx=.0), **mez(dict(manoI=(.32, -.05, 1.44), dedI=(.2, -.2, 1), palI=(-.2, 0, 1), manoD=(-.32, -.05, 1.44), dedD=(-.2, -.2, 1), palD=(.2, 0, 1)), dict(manoI=(.17, -.38, .68), dedI=(-.3, -.8, .3), palI=(-1, .2, 0), manoD=(-.17, -.38, .68), dedD=(.3, -.8, .3), palD=(1, .2, 0)), k))
        for i, o in enumerate(T): h = 1.58+.050*i; X = AS((.05*tb+.0045*i*i*tb*.12, -.95, h+pes*.1)); u = max(0, t-(tt-.06)-.006*(26-i)); u = u if u < .16 else .16+(u-.16)*.35; v = AS((1.8+.9*J[i, 0]+(.8 if J[i, 0] > 0 else 0), .4*J[i, 1], .8+.8*J[i, 2])); X = X+v*u*1.6-AS((0, 0, 1.6*u*u)); suelta(o, tuple(X), (90+8*tb+u*90*J[i, 3], 4*tb*i*.12+u*160*J[i, 4], J[i, 5]*8+u*160*J[i, 5]))
        z0 = 1.58+.05*26; et.location = (.05*tb+.0, -1.42, 2.10) if t < tt-.06 else (0, 0, -3); et.rotation_euler = (0, np.radians(4*tb), 0); p = R(t, tt+.06, .25, 1.5); una.location = (0, -1.32, .56); una.scale = (max(p, .001),)*3; C.pon((.0, -4.75+.45*k, 1.35), (0, -.6, 1.32-.12*k), t, golpe(t, tt, .015))
    return f
def ps2(D, w):
    global C; C = Cam(40, 5.6); S, n = _mesa('tarde', reloj_=False); S.pc.g.location = (0, 0, -5); T = temporizador(); tx = {s: texto(s, (0, -.258, .175), .125, mat('reld2', '#8FF0C0', .5, emis=2.6), T, .003, 0) for s in ('2:00', '1:59', '1:58')}; td = w('dos', .6)-.10; O = Onom(C, '¡PUM!', 800, 700, 90, td, .5, '#FFF7E8', '#FF5D4A', 9); O2 = Onom(C, '2 MIN', 540, 325, 115, td+.32, D, '#2B2340', '#FFC94D', -4)
    def f(t):
        h = bota(t, td-.16, 1.7, .16, .38); u = t-td; [setattr(o, 'hide_render', s != ('2:00' if u < .7 else '1:59' if u < 1.4 else '1:58')) for s, o in tx.items()]; j = pulso(t, td, .28); T.location = (0, -.78, .625+(h if t > td-.17 else 9)); q = 1-.25*pulso(t, td, .14)+.05*np.sin(30*u)*golpe(t, td+.1, 1, 6); T.scale = (1.05/np.sqrt(q), 1.05/np.sqrt(q), 1.05*q); k = E(t, td+.25, td+.5); n.posa(pos=(0, 0, .14*j), squash=1+.06*j, **SIT, cab=(-6*j+8*k, 0, 0), cara=c_(dic(dict(NEUTRO, gx=0), dic(dict(SUSTO, open=.07), dict(SONRIE, brol=-8), k), E(t, td-.05, td+.05)), t, 2, gz=.8*(t < td)*E(t, .1, td-.1)-.75*k), manoI=(.40, -.40, .67+.14*j), manoD=(-.40, -.40, .67+.14*j)); C.pon((0, -3.05+.35*E(t, td, D), 1.28), (0, -.2, 1.02), t, golpe(t, td, .04, 8))
    return f
FRASE = ['El tema es...', 'un tema.']
def ps3(D, w):
    global C; C = Cam(35, 5.6); S, n = _rev('tarde', pc=1.75); tot = FRASE[0]+FRASE[1]; t1 = D*.70; L1 = [S.pc.txt(FRASE[0][:i], -.20, .215, .054) for i in range(len(FRASE[0])+1)]; L2 = [S.pc.txt(FRASE[1][:i], -.20, .135, .054) for i in range(len(FRASE[1])+1)]; S.pc.txt('Trabajo final', 0, .285, .026, '#6C5BB0', 'CENTER'); O = [Onom(C, 'TEC', 780-90*(i % 2), 400+110*(i % 3), 62, .12+.24*i, .28, '#2B2340', ['#FFC94D', '#A9E3CF', '#FF9FB0'][i % 3], 9*(-1)**i) for i in range(int((t1-.2)/.24))]; O2 = Onom(C, '¡OLÉ!', 740, 420, 100, t1+.08, 1., '#FFF7E8', '#FF5D4A', 8)
    def f(t):
        c = int(len(tot)*lin(t, .08, t1)); a, b = min(c, len(FRASE[0])), max(0, c-len(FRASE[0]))
        for i, o in enumerate(L1): o.hide_render = i != a
        for i, o in enumerate(L2): o.hide_render = i != b
        k = E(t, t1, t1+.2); v = np.sin(34*t)*(1-k); sent(n, t, **ESP, pecho=(8*(1-k), 0, -10*k), cab=(4, 0, -20*(1-k)-62*k), cara=c_(dic(dict(CORTE, brol=-10, w=.05), dict(PICARO, open=.04), k), t, 1, gx=-.5-.3*k), manoI=(.18, -.42, .74+.03*v), manoD=(-.16, -.42, .74-.03*v)); C.pon((-.06, -2.05+.25*E(t, 0, D), 1.58), (-.06, .95, 1.02), t, foco=2.9)
    return f
def _letras(txt, tam, x0, z, cs, y=0.):
    L = []; x = x0
    for i, q in enumerate(txt):
        if q == ' ': x += tam*.36; continue
        o = titulo(q, (0, 0, 0), tam, cs[i % len(cs)], None, .06); bpy.context.view_layer.update(); a = o.dimensions.x; L.append((o, x+a/2, z, y)); x += a+tam*.09
    return L, x
def ps4(D, w):
    global C; C = Cam(37, 6.3); limbo('#55BDB0'); c = Cerebrito(1.3); c1, a = _letras('FRASE', .40, 0, 1.52, ['#FFF7E8']); c2, b = _letras('MALA', .40, 0, 1.06, ['#FFC24B']); L = [(o, x-a/2, z) for o, x, z, _ in c1]+[(o, x-b/2, z) for o, x, z, _ in c2]; r = np.random.default_rng(6).uniform(-1, 1, (9, 3)); ta = w('arreglar', .8)-.05; m = vacio(); cil((0, 0, .20), .025, .42, mat('madera_e', '#C98F5A', .65, ruido=.12), m); caja((0, 0, .42), (.26, .13, .13), mat('hierro', '#5A6C86', .35, metal=.4), m, .03); ca = vacio(); bola((0, 0, 0), (.27, .26, .17), mat('casco', '#FFC94D', .4), ca); caja((0, -.16, -.03), (.36, .26, .03), mat('casco', '#FFC94D', .4), ca, .012); gs = [.20+.26*i for i in range(9) if .20+.26*i < ta]+[ta]; ti = vacio(); ve = mat('tic', '#1FAE62', .5, emis=.4); caja((-.10, 0, -.02), (.11, .07, .32), ve, ti, .03, (0, -45, 0)); caja((.12, 0, .10), (.11, .07, .58), ve, ti, .03, (0, 38, 0)); O = [Onom(C, '¡TOC!', 760-120*(i % 2), 380+60*(i % 2), 74, g, .24, '#2B2340', '#FFC94D', 9*(-1)**i) for i, g in enumerate(gs[:-1:2])]
    def f(t):
        k = R(t, ta, .22, 1.6); gol = max(pulso(t, g-.10, .20) for g in gs)
        for i, (o, x, z) in enumerate(L): mal = (1-min(k, 1.15))*(1-.06*len([g for g in gs if g < t])); o.location = (x+.05*r[i, 0]*mal, -.35, z+.12*r[i, 1]*mal+.03*gol*(1-min(k, 1))*np.sin(30*t+i)+.10*pulso(t, ta+.03*i, .25)); o.rotation_euler = (np.pi/2, np.radians(38*r[i, 2]*mal), 0)
        c.posa(pos=(.28, -1.05, .03*gol), giro=-22, cuerpo=(8*gol, 0, 0), manoD=(-.30, -.18, .34+.26*(1-gol)), manoI=(.33, -.10, .24+.18*min(k, 1)), cara=c_(dic(dict(PICARO, open=0, brol=-18), FELIZ, min(k, 1)), t, 1, gx=-.6*(1-min(k, 1)), gz=.5*(1-min(k, 1)))); pone(m, Matrix.Translation(c.mano('D')), (0, 0, -.06), (-10+95*gol, 0, -20)); pone(ca, c.M['cab'], (0, 0, .54)); ti.location = (.62, -.70, 1.68); ti.scale = (max(.001, R(t, ta+.12, .22, 2))*1.0,)*3; C.pon((.05, -4.75+.25*t/D, 1.15), (0, -.5, 1.12), t, .008*gol+golpe(t, ta, .02))
    return f
def ps5(D, w):
    global C; C = Cam(37, 6.3); limbo('#F2C14E'); n = nico(); h = hoja(w=.95, h=1.30); h.location = (.38, -.45, .02); h.rotation_euler = (0, 0, np.radians(-14)); ll = vacio(); cil((0, 0, .20), .025, .42, mat('madera_e', '#C98F5A', .65, ruido=.12), ll); caja((0, 0, .42), (.26, .13, .13), mat('hierro', '#5A6C86', .35, metal=.4), ll, .03); tu = vacio(); r = np.random.default_rng(1); mt = mat('plantar', '#A8763E', .9); [torno((0, 0, 0), [(.20, -.006), (.206, -.006), (.206, .006), (.20, .006)], mt, tu, 26, tuple(r.uniform(0, 180, 3))) for _ in range(13)]; tn = w('no', .85); O = Onom(C, 'CRI, CRI...', 380, 380, 84, .25, D-.35, '#FFF7E8', '#4BA49C', -5)
    def f(t):
        k = E(t, tn-.1, tn+.12); s = np.sin(6*t); g = P(t, (0, 20), (.35, 34), (.7, 34)); n.posa(pos=(-.42, -.75, 0), giro=g*(1-k), cab=(2, 10*np.sin(3.5*t)*(1-k), 8*(1-k)), cara=c_(dic(dict(CORTE, w=.045, brol=6), dict(PENA, brol=10, lid=.2), k), t, 2, gx=.6*(1-k), gz=-.1, bzp=.6), manoI=(.36, -.22, .64+.02*s), dedI=(-.2, -.9, .4), palI=(-1, 0, 0), manoD=(-.20, -.12, 1.28) if k < .5 else (-.42, -.18, .78), dedD=(.5, 0, .8) if k < .5 else (-.8, -.5, .1), palD=(.8, .3, 0) if k < .5 else (0, 0, 1), codoD=(-1, .1, -.4)); pone(ll, Matrix.Translation(n.mano('I', .08, .05)), (0, 0, -.12), (24+14*s, 0, 20)); u = lin(t, .15, D+.2); tu.location = (-1.6+3.1*u, -1.35, .21+.22*abs(np.sin(9*u))); tu.rotation_euler = (0, 14*u, 0); C.pon((0, -4.55+.2*t/D, 1.12), (0, -.5, 1.02), t)
    return f
def ps6(D, w):
    global C; C = Cam(36, 6.3); limbo('#F07F8F'); n = nico(); g, H, ca = puerta_salida((.52, .45, 0)); g.scale = (-1, 1, 1); [setattr(o, 'hide_render', True) for o in ca.children]; m = movil(e=1.4); caras = [bola((s*.022, -.018, .035), (.013, .005, .016), mat('ojo_blanco', '#FBF6EC', .25), m, n=14) for s in (-1, 1)]+[bola((s*.022, -.023, .035), (.006, .004, .008), mat('pupp', '#1A1420', .2), m, n=10) for s in (-1, 1)]+[bola((0, -.018, -.022), (.022, .005, .014), mat('boca_dentro', '#5A1A22', .6), m, n=14)]; tl = max(w('otra', .5)-.05, .5); tc = tl+.42; O = Onom(C, '¡NOOO!', 700, 300, 74, tl+.05, .42, '#FFF7E8', '#6C5BB0', 8); O2 = Onom(C, '¡PLAM!', 700, 380, 96, tc, .6, '#2B2340', '#FFC94D', -6); vb = vacio()
    def f(t):
        a = pulso(t, tl-.45, .5); u = lin(t, tl, tl+.32); k = E(t, tl-.08, tl+.06); ce = E(t, tc-.14, tc); H.rotation_euler[2] = np.radians(-105*(1-ce)+2*np.sin(60*t)*(t > tc+.35)*pulso((t-tc) % .8, .3, .35)); f_ = E(t, tc+.05, tc+.3); mI = AS((.34, -.44, 1.08))*(1-k)+AS((.36, -.42, 1.02))*k; n.posa(pos=(-.55, -.80, 0), giro=44*(1-f_), pecho=(-6*(1-k)+8*k*(1-f_), 0, 14*(1-k)-16*k*(1-f_)), cab=(0, 0, 0), cara=c_(dic(dict(PICARO, brol=-16, open=0), dict(FELIZ), f_), t, 2, gx=.5*(1-f_)), manoI=tuple(mI*(1-f_)+AS((.30, -.20, .80))*f_), dedI=(.1, -.3, 1) if f_ < .5 else (.2, -.6, .7), palI=(-.3, -1, 0), manoD=(-.30, -.16, .60+.2*f_), pieI=(.12, 0, 0), pieD=(-.12, 0, 0)); p0 = AS(n.mano('I', .10, .06)); X = p0*(1-u)+AS((.52, .75, 1.05))*u+AS((0, 0, .35))*np.sin(np.pi*u); suelta(m, tuple(X) if t < tc else (0, 0, -3), (0, 520*u, 0), 2.1); C.pon((.05, -4.95+.2*t/D, 1.2), (.02, -.2, 1.10), t, golpe(t, tc, .035, 8), foco=4.6)
    return f
def pq1(D, w):
    global C; C = Cam(33, 6.3); limbo('#6A5ACD'); n = nico(); c = Cerebrito(.95); X = (-.62, 0, .62); tt = [w('comida', .4)-.1, w('ducha', .6)-.1, w('celular', .85)-.1]; cs = ['#FF9A4D', '#5DC9D8', '#FF6F91']; pe = []; ob = []
    for i in range(3): g = vacio(); torno((0, 0, -.62), [(.27, 0), (.27, .62)], mat('ped%d' % i, cs[i], .6), g); torno((0, 0, -.02), [(.30, 0), (.30, .05)], mat('blanco_e', '#FFF6E6', .75), g); caja((0, -.275, -.26), (.24, .02, .28), mat('cart_e2', '#FFF7E8', .8), g, .02); texto(str(i+1), (0, -.29, -.26), .22, mat('ptx', '#C23B2E', .8), g, .003, 0); pe.append(g)
    pz = vacio(); me = mat('queso', '#FFC23D', .6, emis=.08); v = [(-.17, .0, .34), (.17, .0, .34), (0, 0, -.06)]; o = bpy.data.meshes.new('pz'); o.from_pydata([(x, y, z) for y in (-.025, .025) for x, _, z in v], [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]); q = enl(bpy.data.objects.new('pz', o)); util._fin(q, me, pz, .012); cil((0, 0, .35), .035, .40, mat('masa', '#D9924E', .8), pz, rot=(0, 90, 0)); [cil((x, -.03, z), .038, .015, mat('pepe', '#D9382E', .6), pz, rot=(90, 0, 0)) for x, z in ((-.06, .27), (.07, .24), (0, .13))]
    pd = pato(); mo = movil(e=1.4); vu = np.ones(3)
    fo = [luz((x, -2.4, 3.4), (x, -.9, .9), 0, .15, '#FFF3C8', 'SPOT', 26) for x in X]; O = [Onom(C, s, 540+x*430, 420, 70, a, .7, '#2B2340' if i != 2 else '#FFF7E8', cs[i], (-6, 4, 7)[i]) for i, (s, x, a) in enumerate(zip(('¡ÑAM!', '¡CUAC!', '¡RIN!'), (-.62, 0, .62), tt))]
    def f(t):
        for i in range(3): k = R(t, tt[i], .28, 1.5); z = -.05+.70*k; pe[i].location = (X[i], -.95, z); fo[i].data.energy = 140*min(k, 1); o = (pz, pd, mo)[i]; b = .10*pulso(t, tt[i]+.12, .3)+.03*abs(np.sin(7*t+i)); suelta(o, (X[i], -.95, z+.05+b+(.06 if i == 0 else .22 if i == 2 else 0)), (0, 8*np.sin(5*t+i), 14*np.sin(3*t+i)), max(.001, k)*(1.15, 2.0, 2.2)[i])
        a = sum(t > q for q in tt); g = (0, -.8, 0, .8)[a]; s = R(t, tt[max(a-1, 0)], .25, 1) if a else 0; n.posa(pos=(-.36, .35, 0), giro=0, cab=(2, 0, 14*g), cara=c_(dict(PICARO, open=.03+.05*abs(np.sin(12*t))), t, 1, gx=g, gz=-.4*(a > 0), bzp=.4), manoI=(.40, -.18, .98+.12*pulso(t, tt[1], .4)), dedI=(.6, -.4, .6), palI=(0, 0, 1), manoD=(-.40, -.18, .98+.12*pulso(t, tt[0], .4)), dedD=(-.6, -.4, .6), palD=(0, 0, 1)); c.posa(pos=(.42, .15, .78+.05*abs(np.sin(6*t))), giro=0, manoI=(.36, -.08, .34), manoD=(-.36, -.08, .34), cara=c_(FELIZ, t, 2, gx=g)); z = E(t, tt[0]-.35, tt[0]+.08); C.pon((.02*(1-z), -3.05-.12*t*(1-z)-1.30*z, 1.45-.09*z), (.04*(1-z), .2-.7*z, 1.24-.19*z), t, foco=3.4+.6*z)
    p_ = torno((.42, .15, 0), [(.26, 0), (.26, .78)], mat('puf', '#FFC94D', .9, ruido=.05)); return f
def pq2(D, w):
    global C; C = Cam(46, 5.0); limbo('#FF8FA0'); n = nico(); c = Cerebrito(1.0); g = vacio(); m = mat('gafl', '#2B2340', .3)
    for s in (-1, 1): bpy.ops.mesh.primitive_torus_add(major_radius=.125, minor_radius=.014, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.location = (s*.135, 0, 0); o.parent = g; o.data.materials.append(m)
    caja((0, 0, 0), (.05, .015, .015), m, g, .004); torno((.42, -.30, 0), [(.25, 0), (.25, .72)], mat('puf', '#FFC94D', .9, ruido=.05))
    def f(t):
        k = R(t, .04, .22, 1.4); n.posa(pos=(-.13, -.2, 0), pecho=(12*k, 0, 0), cab=(-4, 0, 5), cara=c_(dict(SONRIE, bz=.8, open=0), t+.5, 1, pup=1.1), manoI=(.27, -.20, .66), manoD=(-.27, -.20, .66)); pone(g, n.M['cab'], (0, -.375+.0*k, 1.215+.30*(1-k))); c.posa(pos=(.44, -.30, .72), giro=-8, cuerpo=(10*k, 0, 0), manoI=(.34, -.08, .30), manoD=(-.17, -.28, .20), cara=c_(dict(FELIZ, open=.05, pup=1.15), t, 2)); C.pon((.10, -3.45+.35*E(t, 0, D), 1.28), (.12, -.2, 1.14), t)
    return f
def pq3(D, w):
    global C; C = Cam(35, 5.6); S, n = _mesa(horas=('4:59', '5:07', '11:00', '3:00', '9:24', '7:40')); S.pc.abre(20); ts = D*.52; tj = D-.62; O = Onom(C, '¡ÑIIIIC!', 690, 380, 92, ts-.30, .5, '#FFF7E8', '#6C5BB0', 7); O2 = Onom(C, '¡RÁPIDO!', 540, 340, 98, .12, ts-.55, '#2B2340', '#FFC94D', -4); hs = ['3:00', '11:00', '9:24', '7:40', '5:07']; po = [bola((0, 0, 0), .06, mat('polvo', '#F2E3CB', 1, alfa=.75), n=12) for _ in range(9)]
    def f(t):
        q = t < ts
        if q:
            u = lin(t, 0, ts); x = 2.1*(1-u)**1.0; p = paso(t, 7., .34, .16); p.update(manoI=(.30, -.30+.2*np.sin(22*t), .78), manoD=(-.30, -.30-.2*np.sin(22*t), .78), pecho=(16, 0, 0)); n.posa(pos=(x, .10, .0), giro=-78+70*E(t, ts-.12, ts), cab=(-10, 0, 0), cara=c_(dict(SUSTO, open=.09, w=.09, brol=16), 0, 0), **p)
        else:
            k = E(t, ts+.35, D-.10); h = H0(t); a = CARAS(.2); a.update(codoI=(1, -.1, -.2), codoD=(-1, -.1, -.2)); m = mez({**a}, NUCA, k); sq = pulso(t, ts, .25); n.posa(pos=(0, 0, .10*sq), giro=-8*(1-E(t, ts, ts+.15)), squash=1, **SIT, pecho=(10*(1-k)-7*k, 0, 0), cab=(-5*k, 5*k, 0), cara=c_(dic(dict(FELIZ, open=.06), h['cara'], k), 0, 0, lid=k), **m)
        if t < tj: i = int(max(0, t-ts)*9) % 5 if t > ts else 0; S.rel.pon(hs[i], .02*abs(np.sin(30*t)))
        else: S.rel.pon('4:59', .10*pulso(t, tj, .2), 1-.15*pulso(t, tj+.18, .12))
        for i, o in enumerate(po): u = t-.05*i-.05; x = 2.1*(1-lin(max(u, 0), 0, ts)); v = max(0, 1-(t-(.05*i+.05))*2.2) if u > 0 else 0; o.location = (x+.35, .15, .10+.25*max(u, 0)); o.scale = (.06*(1+2*max(u, 0))*max(v, .001),)*3
        k = E(t, ts, D-.2); C.pon(tuple(AS((.45, -4.1, 1.30))*(1-k)+AS(CAM0[0])*k), tuple(AS((.45, 0, .98))*(1-k)+AS(CAM0[1])*k), t, golpe(t, ts, .03, 9), foco=(3.9*(1-k)+3.0*k))
    return f

def pportada(D, w):
    global C; C = Cam(36, 5.6); S, n = _mesa('noche', horas=('11:00',)); S.hora(1.); b = Bicho(); luz((.9, -2.6, 2.3), (0, 0, 1.2), 95, .8, '#FFE3C4', sombra=False); luz((0, -1.2, 2.6), (0, .9, 1.9), 60, .8, '#B9A8FF', sombra=False)
    O = [Onom(C, s_, 540, y, h, -1, 9, c, None, 0, star=False) for s_, y, h, c in (('¿POR QUÉ LO DEJAS', 320, 84, '#FFF7E8'), ('PARA MAÑANA?', 425, 108, '#FFC24B'))]
    def f(t):
        S.rel.pon('11:00', 0, 1, 0); b.posa((.62, .55, .62), 1.0, .3, -14, 1., 1., gx=-1, gz=-.4); sent(n, 0, cab=(-2, 0, 0), cara=c_(dict(SUSTO, open=.08, w=.075), 0, 0, lid=0, gx=0), **{**CARAS(1.), 'codoI': (1, -.1, -.2), 'codoD': (-1, -.1, -.2)}); C.pon((.03, -3.55, 1.50), (.03, -.1, 1.30), 1.)
    return f
