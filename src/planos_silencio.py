"""Planos de "El silencio incomodo". Azul = calma, rojo = incomodo."""
from calidad import *
BR = dict(manoI=(.25, -.06, .42), manoD=(-.25, -.06, .42))
def mueve(L, x): [setattr(v, 'location', AS(v.location)+(x, 0, 0)) for v in L.values()]; return L
# ---------- ascensor ----------
def _asc(c=(0, 0, 1.15), **k): L = luces(c, **k); A = Ascensor(); return A, L
def _tenso(n, v, A, t, k=1., mira_=0.):
    """dos personas callando: miradas que se esquivan"""
    f = np.sin(1.9*t); a = np.tanh(6*f); A.piso(3); n.posa(pos=(-.36, -.05, 0), squash=resp(t)-.012*k*abs(np.sin(6*t)), cab=(2, 0, 9*a*k), **PIE, manoI=(.07, -.30, .60), manoD=(-.07, -.30, .60), dedI=(-.8, -.5, 0), dedD=(.8, -.5, 0), cara=c_(dic(dict(CORTE), dict(open=0, w=.075, smile=-.25, bz=.9, brol=16, pup=.75, low=.1), k), t, 1, gx=.85*a, gz=.05)); v.posa(pos=(.41, .10, 0), giro=-2, squash=resp(t, 1), cab=(0, 0, -9*np.tanh(6*np.sin(1.9*t+1.4))), **PIE, **BR, cara=c_(dict(open=0, w=.055, smile=-.15, lid=.12, bz=.2), t, 2, gx=-.8*np.tanh(6*np.sin(1.9*t+1.4))))
def ps1(D, w):
    global C; C = Cam(38, 3.6, yc=1010); A, L = _asc(); n, v = Nico(), Extra(3); S_ = Sudor(); tt_ = w('tonterías', .8); p = pato(); cs, cu = w('silencio', .2), w('cuatro', .4); ro = luz((0, -2.0, 2.4), (0, 0, 1.1), 0, .8, '#FF3A55', sombra=False)
    def f(t):
        k = E(t, tt_-.05, tt_+.08); _tenso(n, v, A, t); S_.act(n, t, 1.)
        if k > 0: n.posa(pos=(-.36, -.05, 0), squash=1-.06*golpe(t, tt_, 1, 8), cab=(-6*k, 0, 14*k), **PIE, **BR, cara=c_(dict(open=.15*k, w=.10, smile=.1, bz=1., pup=.7), .3, 1, gx=.5)); S_.act(n, t, 1.); v.posa(pos=(.41, .10, 0), giro=-2, cab=(0, 0, -22*k), **PIE, **BR, cara=c_(dict(SUSTO, open=.04), .3, 2, gx=-.8, gz=-.1))
        u = max(0, t-tt_); m = n.M['cab']@Vector((0, -.34, 1.03)); r = R(t, tt_, .22, 1.8); suelta(p, (m[0]+.34*min(u*2.4, 1), m[1]-.50*min(u*2.4, 1), m[2]-.10+.9*u-1.9*u*u), (0, 18*np.sin(14*u), 25-10*u), max(1e-3, r*1.45)); ro.data.energy = 26*E(t, 0, .8)*(.6+.4*np.sin(9*t)); A.alarma(.5*k); z = E(t, 0, D); C.pon((-.02, -3.20+.14*z, 1.47), (0, 0, 1.24), t, .010*pulso(t, -.12, .3)+golpe(t, tt_, .022), foco=2.95)
    return f
def pe5(D, w):
    """el final: Nico tan tranquilo hasta que se queda en blanco; acaba justo como empieza el video"""
    global C; C = Cam(38, 3.6, yc=1010); A, L = _asc(); n, v = Nico(), Extra(3); S_ = Sudor(); tb = w('blanco', .4); ro = luz((0, -2.0, 2.4), (0, 0, 1.1), 0, .8, '#FF3A55', sombra=False); q = interr(.42)
    def f(t):
        s = t-D; k = E(t, tb-.05, tb+.12); j = E(t, D-.75, D-.30)
        if j < 1:
            A.piso(3 if t > .7 else 2); a0 = dict(pos=(-.36, -.05, 0), squash=resp(s), **PIE); x = (1-E(t, tb-.35, tb))
            n.posa(**a0, cab=(2-4*k*(1-j), 10*np.sin(4*t)*x, 9*np.tanh(6*np.sin(1.9*s))*j), manoI=tuple(AS((.25, -.06, .42))*(1-j)+AS((.07, -.30, .60))*j), manoD=tuple(AS((-.25, -.06, .42))*(1-j)+AS((-.07, -.30, .60))*j), cara=c_(dic(dic(dict(SILBA, lid=.2), dict(open=.05, w=.05, smile=-.1, bz=1., pup=.55), k), dict(open=0, w=.075, smile=-.25, bz=.9, brol=16, pup=.75, low=.1), j), .3 if t > tb else t, 1, gx=.85*np.tanh(6*np.sin(1.9*s))*j, gz=.5*(1-k)*(1-j)))
            y = np.tanh(6*np.sin(1.9*s+1.4)); v.posa(pos=(.41, .10, 0), giro=-2, squash=resp(s, 1), cab=(0, 0, -20*(1-j)*k-9*y*j), **PIE, **BR, cara=c_(dic(dict(SONRIE), dict(open=0, w=.055, smile=-.15, lid=.12, bz=.2), max(j, .0)), t if s < -.3 else .3, 2, gx=-.8*k*(1-j)-.8*y*j))
        else: _tenso(n, v, A, s)
        S_.act(n, s, j); suelta(q, (-.36, -.20, 1.86), (90, 0, 10*np.sin(5*t)), max(1e-3, R(t, tb, .25, 2.)*(1-E(t, D-.6, D-.45)))); ro.data.energy = 0; z = E(t, 0, D); C.pon((-.02, -3.50+.30*z, 1.47), (0, 0, 1.24), t, .010*pulso(s, -.12, .3)*(s > -.12), foco=3.25-.30*z)
    return f
def ps12(D, w):
    """cuatro segundos de silencio de verdad: la mosca"""
    global C; C = Cam(42, 3.2, yc=1030); A, L = _asc(); n, v = Nico(), Extra(3); S_ = Sudor(); g, al = mosca(); c = Cer(.9); ro = luz((-.2, -2.0, 2.0), (-.1, 0, 1.2), 0, .8, '#FF3A55', sombra=False); T0, T1 = .9, D-.85
    def f(t):
        A.piso(3); k = lin(t, 0, D); n.posa(pos=(-.05, -.25, 0), squash=1+.006*np.sin(20*t)*k, cab=(2+1.0*np.sin(23*t)*k*k, 1.2*np.sin(27*t)*k*k, 0), **PIE, **BR, cara=c_(dict(open=0, w=.05-.012*k, smile=-.1-.5*k, bz=.5+.5*k, pup=1-.35*k, brol=14*k, low=.1), .3 if t > T0 else t, 1, gx=(1.0*np.sin(5*t) if t < T0 else 0) if t < T1 else .8*np.sin(6*(t-T1)), gz=.0 if t < T0 or t > T1 else -.75)); S_.act(n, t, k)
        nz = n.M['cab']@Vector((0, -.415, 1.165)); a = AS(nz); u, x = E(t, T0-.35, T0), E(t, T1, T1+.3); vuel = AS((.55*np.cos(5*t), -.35+.15*np.sin(7*t), 1.45+.22*np.sin(6.3*t))); vuel2 = AS((.6*np.sin(5*(t-T1)), -.45, 1.45+.4*(t-T1))); p = vuel*(1-u)+a*u if t < T1 else a*(1-x)+vuel2*x; suelta(g, tuple(p+(0, 0, .012)), (0 if u > .9 and x < .1 else 20*np.sin(9*t), 0, 25*np.sin(3*t)), 1.25); [setattr(o, 'rotation_euler', (0, np.radians(-s*(22+45*np.sin(90*t)*(1-u+x))), np.radians(s*20))) for s, o in zip((-1, 1), al)]
        v.posa(pos=(.72, .42, 0), giro=-24, squash=resp(t, 1), **PIE, **BR, cara=c_(dict(open=0, w=.05, smile=-.1, lid=.2), t, 2, gx=-.7)); c.posa(pos=(-.74, .30, .03), giro=14, squash=resp(t, 2), manoI=(.10, -.30, .27), manoD=(-.10, -.30, .27), cara=c_(dict(SUSTO, open=0, w=.05), t, 3, gx=.7, gz=.5)); ro.data.energy = 34*k*k; C.pon((.0, -2.75+.55*k, 1.42), (-.02, 0, 1.25), t, .0025*k, foco=2.45-.55*k)
    return f
def ps13(D, w):
    global C; C = Cam(40, 3.6, yc=1010); A, L = _asc(); n = Nico(); c = Cer(1.25); V_ = Soplo(10); cf = confeti(30); ta, tm = w('aguantado', .3), w('mirado', .6); tc = w('comentarios', .85)
    def f(t):
        A.piso(4); k = E(t, tm-.30, tm-.02); b = E(t, .05, .25)*(1-E(t, ta+.35, ta+.7)); n.posa(pos=(-.38, -.02, 0), squash=1-.07*b, pecho=(14*b, 0, 0), cab=(10*b-4*k, 0, 14*k), **PIE, manoI=(.20, -.22, .40), manoD=(-.20, -.22, .40), cara=c_(dic(dict(open=.05, w=.045, smile=.1, lid=.85, bz=.6), dict(SUSTO, open=.05), k), t, 1, gx=.7*k)); V_.act(t, (-.38, -.42, 1.02), b*1.2, 1.7); lanza(cf, t, .06, (-.3, -.6, 1.5), .8)
        j = pulso(t, tm-.05, .3); c.posa(pos=(.42, -.62, .03+.10*j), giro=-8, squash=1-.10*golpe(t, tm+.2, 1, 9), cuerpo=(8*k, 0, 0), manoI=(.30, -.12, .22), manoD=(-.34, -.10-.06*k, .24+.04*np.sin(5*t)), cara=c_(dic(dict(SONRIE), dict(open=0, w=.075, smile=.7, brol=-22, lid=.30, low=.25), k), t, 3)); C.pon((.05+.10*k, -3.35+.30*k, 1.32), (.02+.09*k, 0, 1.08-.04*k), t, golpe(t, tm, .012), foco=3.2-.55*k)
    return f
def pt2(D, w):
    global C; C = Cam(38, 3.6, yc=1010); A, L = _asc(); n, a = Nico(), Extra(4); B = [bocadillo(.40, .36, '#FFFDF6', -1, k) for k in (sol_, lambda g: copo(g, .95), None)]; nb = nubecilla('#8FA0C8'); nb.parent = B[2]; nb.location = (0, -.07, .0); nb.scale = (.55, .4, .55); th, ti, ta = w('hablado', .3), w('tiempo', .5), w('ascensor', .85)
    def f(t):
        A.piso(2+min(3, int(t*1.6))); q = (th-.15, ti-.05, ti+.35); [suelta(o, (.02, -.12, 1.86+.02*np.sin(4*t)), (0, 4*np.sin(6*t), 0), max(1e-3, R(t, x, .22, 1.9)*(1-E(t, y-.08, y)))) for o, x, y in zip(B, q, q[1:]+(D+1,))]
        n.posa(pos=(-.42, -.02, 0), giro=20, squash=resp(t), cab=(3*np.sin(9*t), 0, 6), **PIE, manoI=(.30, -.22, .98+.05*np.sin(9*t)), dedI=(.1, -.1, 1), palI=(0, -1, 0), manoD=(-.25, -.06, .42), cara=c_(dict(FELIZ, open=.05+.09*abs(np.sin(12*t))), t, 1, gx=.6)); k = E(t, ti, ti+.3); a.posa(pos=(.46, .04, 0), giro=-6, squash=resp(t, 1), cab=(0, 6*k, 0), **PIE, **BR, cara=c_(dict(open=0, w=.055, smile=-.25, lid=.38+.12*k, low=.2), t, 2, gx=-.5+.9*k, gz=.6*k)); C.pon((.10*np.sin(.8*t), -3.35+.25*E(t, 0, D), 1.46), (0, 0, 1.24), t, golpe(t, ti, .008), foco=3.1)
    return f
def pt5(D, w):
    global C; C = Cam(36, 4.2, yc=1010); A, L = _asc(); n = Nico(); ex = [Extra(3), Extra(4)]; tp, ta = w('peligro', .6), w('ascensor', .9); g = vacio(); caja((0, 0, 0), (1.15, .07, .30), mat('pel', '#FFC21A', .5, emis=.2), g, .04); caja((0, .012, 0), (1.22, .06, .37), mat('pel2', '#1B1430', .6), g, .05); texto('¡PELIGRO!', (0, -.045, 0), .20, mat('pelt', '#1B1430', .6), g, .004, 0); ci = []
    for z, r in ((.62, 7), (.40, -5)): h = vacio((0, -.62, z)); caja((0, 0, 0), (3.2, .02, .13), mat('cin', '#FFC21A', .5, emis=.12), h, .004); [caja((-1.5+.25*i, -.006, 0), (.09, .02, .13), mat('cin2', '#1B1430', .6), h, 0, (0, 32, 0)) for i in range(13)]; h.rotation_euler = (0, np.radians(r), 0); ci.append(h)
    ro = luz((0, -2.0, 2.3), (0, 0, 1.), 0, .8, '#FF3A55', sombra=False)
    def f(t):
        A.piso(8); k = E(t, tp-.12, tp+.05); n.posa(pos=(0, -.12, 0), squash=resp(t), cab=(0, 7*np.sin(5*t), 0), **PIE, manoI=(.34, -.16, .96+.05*np.sin(10*t)), dedI=(.1, 0, 1), palI=(0, -1, 0), manoD=(-.34, -.16, .96-.05*np.sin(10*t)), dedD=(-.1, 0, 1), palD=(0, -1, 0), cara=c_(dic(FELIZ, dict(CORTE, lid=.1), k), t, 1, gz=.6*k))
        for i, e in enumerate(ex): s = (-1, 1)[i]; e.posa(pos=(s*(.70+.14*k), .55, 0), giro=-s*20, hip=(0, 0, 0), squash=resp(t, i), cab=(0, 0, s*8), **PIE, manoI=(.18, -.30, .86), manoD=(-.18, -.30, .86), dedI=(0, -.2, 1), dedD=(0, -.2, 1), palI=(0, -1, 0), palD=(0, -1, 0), cara=c_(dic(CORTE, dict(SUSTO, open=.07), k), t, i+2, gx=-s*.7))
        suelta(g, (.10, -.35, 1.90), (0, 4*np.sin(7*t), 0), max(1e-3, R(t, tp-.08, .26, 2.))); [setattr(h, 'location', ((3.2*s*(1-R(t, tp+.10+.12*i, .22, .5))), -.62, z)) for i, (h, s, z) in enumerate(zip(ci, (-1, 1), (.62, .40)))]; A.alarma(k*(.5+.5*np.sin(12*t))); ro.data.energy = 30*k*(.5+.5*np.sin(12*t)); C.pon((.08*np.sin(t), -3.95+.3*E(t, 0, D), 1.45), (0, 0, 1.16), t, golpe(t, tp, .018), foco=3.6)
    return f
# ---------- cafeteria ----------
def _cafe(sol=False, lado=-1, c=(0, 0, 1.1), quien=2, **k):
    L = luces(c, '#FFDDB8', con='#FFB04A', con2=RO, m='#7A4A9A', **k); cafeteria(sol); n, a = Nico(), Extra(quien); mesita((0, -.28, 0)); taza((-.24, -.40, .73)); taza((.24, -.40, .73), '#5DB6B0'); V1, V2 = Vaho(4), Vaho(4)
    def v(t): V1.act(t, (-.24, -.40, .82)); V2.act(t+.5, (.24, -.40, .82))
    return L, n, a, v
SOBRE = dict(manoI=(.17, -.36, .77), manoD=(-.17, -.36, .77), dedI=(-.5, -.8, -.1), dedD=(.5, -.8, -.1), palI=(0, 0, -1), palD=(0, 0, -1))
def ps2(D, w):
    global C; C = Cam(38, 3.6, yc=1010); L, n, a, v = _cafe(); B = [bocadillo(.42, .26, c, l) for c, l in (('#FFFDF6', -1), ('#FFD84A', 1))]; [[caja((0, -.055, .05-.07*i), (.28-.08*i, .012, .028), mat('rayb', '#8B7BC8', .7), g, .006) for i in range(2)] for g in B]; ta, tt_ = w('acaba', .6), w('tema', .85); rs = ruedaseca()
    def f(t):
        q = int(t*3.4) % 2; h = t < ta-.1; k = E(t, ta-.1, ta+.10); n.posa(pos=(-.60, .05, 0), giro=26, squash=resp(t), cab=(3*np.sin(11*t)*(h and q == 0)+6*k, 0, 0), **PIE, **SOBRE, cara=c_(dic(dict(FELIZ, open=.04+.10*abs(np.sin(12*t))*(q == 0)), dict(CORTE, bz=.7), k), t, 1, gx=.5-.2*k, gz=-.5*k)); a.posa(pos=(.60, .05, 0), giro=-26, squash=resp(t, 1), cab=(3*np.sin(11*t)*(h and q == 1)+4*k, 0, 0), **PIE, **SOBRE, cara=c_(dic(dict(FELIZ, open=.04+.10*abs(np.sin(12*t))*(q == 1)), dict(open=0, w=.055, smile=-.2, bz=.3), k), t, 2, gx=-.5-.4*k, gz=.3*k)); v(t)
        for i, g in enumerate(B): suelta(g, ((-.30, .30)[i], -.05, 1.84), (0, 4*np.sin(9*t), 0), max(1e-3, (1. if h and q == i else 0)*min(1, .55+(t*3.4 % 1)*3)))
        u = t-ta; suelta(rs, (-1.35+1.75*u, -.42, .875+.09*abs(np.sin(6.5*u))), (0, 460*u, 0), 1. if u > -.05 else 1e-3); C.pon((.08*np.sin(.8*t), -3.5+.25*E(t, 0, D), 1.48), (0, 0, 1.20), t, foco=3.3)
    return f
def ps4(D, w):
    global C; C = Cam(40, 3.2, yc=1010); L, n, a, v = _cafe(); S_ = Sudor(); g = bocadillo(.98, .40, '#FFFDF6', -1, None); texto('PARECE QUE\nREFRESCA', (.08, -.055, 0), .115, mat('letr', '#2B5BD0', .6), g, .004, 0); g.name = 'boc4'; copo(g, .75, (-.36, -.06, 0)); tp, tr = w('parece', .35), w('refresca', .7)
    def f(t):
        k = E(t, tp-.12, tp+.05); n.posa(pos=(-.36, -.02, 0), giro=14, squash=resp(t), cab=(-3*k, 5*np.sin(6*t)*k, 0), **PIE, manoI=(.26, -.26, .92+.05*np.sin(10*t)), dedI=(0, -.2, 1), palI=(.3, -1, 0), manoD=(-.17, -.36, .77), cara=c_(dic(dict(CORTE, bz=.8), dict(open=.03+.09*abs(np.sin(11*t))*(t < tr+.55), w=.12, smile=1.1, bz=.9, pup=.8), k), t, 1, gx=.35)); S_.act(n, t, 1.); a.posa(pos=(.66, .18, 0), giro=-28, squash=resp(t, 1), cab=(0, 9*E(t, tr, tr+.3), 0), **PIE, **SOBRE, cara=c_(dict(open=0, w=.05, smile=-.15, bz=.6*E(t, tr, tr+.2)), t, 2, gx=-.6)); v(t); suelta(g, (.16, -.20, 1.84), (0, 3*np.sin(5*t), 0), .86*max(1e-3, R(t, tp-.05, .26, 1.8))); C.pon((-.05, -3.05+.25*E(t, 0, D), 1.48), (0, 0, 1.27), t, golpe(t, tp, .008), foco=2.85)
    return f
def ps5(D, w):
    global C; C = Cam(36, 4.0, yc=1010); L, n, a, v = _cafe(True, e=1.25); mundo('#FFB070', .75); S_, S2 = Sudor(), Sudor(); h1, h2 = helado(), helado(); ta = w('agosto', .5); g = vacio(); caja((0, 0, 0), (.78, .06, .56), mat('cale', '#FFFDF6', .7, emis=.12), g, .03); caja((0, -.012, .20), (.78, .06, .17), mat('caler', '#FF4A4A', .6), g, .03); texto('AGOSTO', (0, -.05, .20), .115, mat('blt', '#FFFFFF', .6, emis=.3), g, .002, 0); texto('41°', (.0, -.04, -.08), .27, mat('cal41', '#FF5A2A', .6, emis=.2), g, .003, 0); gf = gafas(1.); ch = [grano(.02, mat('fresa', '#FF7FA8', .35), 12) for _ in range(4)]
    def f(t):
        q = golpe(t, 0, 1, 7); n.posa(pos=(-.52, -.02, 0), giro=12, squash=resp(t), cab=(4, 6, 0), **PIE, manoI=(.20, -.38, .74), dedI=(0, -.4, 1), palI=(-1, 0, 0), manoD=(-.25, -.06, .42), cara=c_(dict(open=0, w=.10, smile=-.15, lid=.42, low=.2, brol=14), t, 1, gx=.1)); a.posa(pos=(.56, .04, 0), giro=-12, squash=resp(t, 1), cab=(0, -5, 0), **PIE, manoI=(.18, -.38, 1.02+.05*np.sin(14*t)), dedI=(-.5, -.2, 1), palI=(0, 1, 0), manoD=(-.20, -.38, .76), dedD=(0, -.4, 1), palD=(1, 0, 0), cara=c_(dict(open=0, w=.05, smile=-.4), .3, 2, gx=-.6)); S_.act(n, t*1.5, 1.2); S2.act(a, t*1.5+.3, 1.); v(t)
        for (o, x, y), h, m in zip((h1, h2), (n, a), ('I', 'D')): p = AS(h.mano(m, .06, .05)); suelta(o, tuple(p+(0, -.03, -.03)), (8, 6, 0), 1.05); y.location = (.05*E(t, .1, D), 0, .325-.05*E(t, .1, D))
        for i, o in enumerate(ch): u = (t*1.3+i*.25) % 1; p = AS(n.mano('I', .06, .05)); suelta(o, (p[0]+.05*np.cos(i), p[1]-.09, p[2]+.12-.35*u*u), (0, 0, 0), 1-.4*u)
        gf.matrix_world = a.M['cab']@Matrix.Translation((0, -.375, 1.225))@Matrix.Scale(1.7, 4); suelta(g, (0, -.05, 1.90), (0, 3*np.sin(4*t), 0), max(1e-3, R(t, ta-.18, .24, 2.))); C.pon((.04, -3.55+.2*E(t, 0, D), 1.46), (0, 0, 1.24), t, .014*q+golpe(t, ta-.05, .014), foco=3.3)
    return f
def pt3(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L, n, a, v = _cafe(quien=0); tr, tn = w('reído', .3), w('nadie', .6); J = [titulo('JA', (0, 0, 0), .24, c, None, .05, .4) for c in ('#FFD84A', '#FF6FA8', '#5DE0C8')]; te = w('nada', .85)
    def f(t):
        k = E(t, tr-.15, tr+.02)*(1-E(t, tn, tn+.15)); z = E(t, tn, tn+.15); n.posa(pos=(-.55, .02, 0), giro=20, squash=1+.05*abs(np.sin(11*t))*k, cab=(-14*k+4*z, 5*np.sin(11*t)*k, 0), **PIE, **SOBRE, cara=c_(dic(dic(dict(CORTE), dict(RIE), k), dict(open=0, w=.09, smile=.35, bz=.9, pup=.7), z), t, 1, gx=.3+.5*z)); a.posa(pos=(.58, .05, 0), giro=-24, squash=resp(t, 1), cab=(0, 10*z, 0), **PIE, **SOBRE, cara=c_(dic(dict(open=0, w=.05, smile=-.1), dict(open=0, w=.05, smile=-.35, bz=.8, brol=-6, pup=.8), max(k, z)), t, 2, gx=-.7)); v(t)
        for i, o in enumerate(J): u = t-tr-.13*i; s = R(t, tr+.13*i, .2, 2.)*(1-E(t, tn-.05, tn+.08)); suelta(o, (-.22+.36*i, -.15, 1.88+.10*(i % 2)+.03*np.sin(12*t+i)), (90, 0, (-12, 0, 12)[i]), max(1e-3, s))
        C.pon((.08*np.sin(t), -3.4+.3*z, 1.46), (0, 0, 1.23), t, .004*k, foco=3.2)
    return f
def pt4(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L, n, a, v = _cafe(quien=5); mo = movil('#A8D0FF', 2.2); ts, th = w('sacado', .3), w('hora.', .85); g = vacio(); cil((0, 0, 0), .33, .07, metal('laton2', '#E08A3A', .3), g, rot=(90, 0, 0), n=48); cil((0, -.02, 0), .285, .06, mat('esf', '#FFFDF6', .5, emis=.25), g, rot=(90, 0, 0), n=48); [caja((.235*np.sin(q), -.055, .235*np.cos(q)), (.016, .01, .05), mat('neg', '#2B2340', .6), g, .002, (0, np.degrees(q), 0)) for q in np.arange(12)*np.pi/6]; ag = [vacio((0, -.06, 0), g) for _ in (0, 1)]; caja((0, 0, .065), (.022, .012, .15), mat('neg', '#2B2340', .6), ag[0], .004); caja((0, -.005, .10), (.014, .012, .22), mat('neg', '#2B2340', .6), ag[1], .004); lm = luz((-.4, -1.0, 1.1), (-.45, -.1, 1.25), 0, .2, '#A8D0FF', sombra=False)
    def f(t):
        k = E(t, ts-.2, ts+.12); z = E(t, th-.12, th+.08); n.posa(pos=(-.52, -.02, 0), giro=14, squash=resp(t), cab=(8*k*(1-z)-2*z, 0, 6*z), **PIE, manoD=tuple(AS((-.20, -.20, .50))*(1-k)+AS(TELD['manoD'])*k), dedD=TELD['dedD'], palD=TELD['palD'], manoI=(.17, -.36, .77), cara=c_(dic(dict(open=0, w=.05, smile=.1, lid=.25*k, brol=-8*k), dict(CORTE, bz=.9), z), t, 1, gz=-.6*k*(1-z)+.75*z, gx=.55*z)); telf(n, mo, 1.1); mo.scale = (max(1e-3, k)*1.1,)*3; lm.data.energy = 4*k; a.posa(pos=(.60, .05, 0), giro=-22, squash=resp(t, 1), **PIE, manoD=tuple(AS((-.17, -.36, .77))*(1-z)+AS((-.24, -.22, 1.05))*z), dedD=(.3, 0, 1), palD=(0, -1, 0), manoI=(.17, -.36, .77), cara=c_(dic(dict(open=0, w=.055, smile=-.2, lid=.3), dict(CORTE, lid=.35), z), t, 2, gx=-.5, gz=.7*z)); v(t)
        ag[0].rotation_euler = (0, np.radians(310), 0); ag[1].rotation_euler = (0, np.radians(60+6*int(t*4)), 0); suelta(g, (.08, .10, 1.90), (0, 5*np.sin(20*t)*z, 0), max(1e-3, R(t, th-.18, .26, 2.)*.80)); C.pon((.08*np.sin(t), -3.4+.25*E(t, 0, D), 1.46), (0, 0, 1.24), t, golpe(t, th-.05, .014), foco=3.1)
    return f
def pe1(D, w):
    global C; C = Cam(42, 3.0, yc=1010); L, n, a, v = _cafe(); H = halo((-.25, .75, 1.30), .75, '#8FD0FF', '#3A5FE0', .7, 'hres'); tr = w('respira', .5); V_ = Soplo(8)
    def f(t):
        i = E(t, .1, tr+.10); o = E(t, tr+.15, D); n.posa(pos=(-.25, -.05, 0), squash=1+.05*i-.06*o, cab=(-8*i+10*o, 0, 0), pecho=(-6*i+6*o, 0, 0), **PIE, manoI=(.20, -.30, .60+.18*i-.18*o), manoD=(-.20, -.30, .60+.18*i-.18*o), dedI=(-.8, -.3, 0), dedD=(.8, -.3, 0), palI=(0, 0, 1), palD=(0, 0, 1), cara=c_(dict(open=.03*o, w=.05+.02*(1-o), smile=.5, lid=1.*E(t, .05, .25), bz=.4*i), .3, 1)); em(H, .15+.75*i); V_.act(t, (-.25, -.42, 1.02), o*(1-E(t, D-.2, D)), 1.1); a.posa(pos=(.66, .20, 0), giro=-28, squash=resp(t, 1), **PIE, **SOBRE, cara=c_(dict(open=0, w=.05, smile=0), t, 2, gx=-.6)); v(t); C.pon((-.10, -3.0+.22*E(t, 0, D), 1.42), (-.08, 0, 1.22), t, foco=2.85)
    return f
def pe2(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L, n, a, v = _cafe(); q = bocadillo(.56, .34, '#FFFDF6', -1, letrero('¿Y TÚ?', .15, '#7A1FB0')); tp, to = w('pregunta', .2), w('otra', .6); B = [bocadillo(.30, .20, c, 1) for c in ('#FFD84A', '#FF9FD0', '#5DE0C8')]; [[caja((0, -.055, .035-.055*i), (.20-.06*i, .012, .022), mat('rayb', '#6B5BA8', .7), g, .005) for i in range(2)] for g in B]; cs = [coraz(j, .10) for j in range(6)]
    def f(t):
        k = E(t, to-.1, to+.15); n.posa(pos=(-.60, .05, 0), giro=26, squash=resp(t), cab=(2+4*np.sin(5*t)*k, 6, 0), **PIE, manoI=(.24, -.34, .84), dedI=(.3, -.8, .3), palI=(0, 0, 1), manoD=(-.17, -.36, .77), cara=c_(dict(SONRIE, open=.05*abs(np.sin(11*t))*(1-k), lid=.12*k), t, 1, gx=.5)); a.posa(pos=(.60, .05, 0), giro=-22, squash=1+.015*abs(np.sin(9*t))*k, cab=(-4*k+3*np.sin(10*t)*k, 0, 0), **PIE, manoI=(.30, -.24, .82+.14*k+.06*np.sin(10*t)*k), manoD=(-.28, -.26, .82+.12*k-.06*np.sin(10*t)*k), dedI=(.2, -.2, 1), dedD=(-.2, -.2, 1), cara=c_(dic(dict(open=0, w=.05, smile=-.1), dict(FELIZ, open=.05+.09*abs(np.sin(12*t))), k), t, 2, gx=-.5)); v(t)
        suelta(q, (-.36, -.10, 1.90), (0, 3*np.sin(5*t), 0), max(1e-3, R(t, tp-.05, .25, 2.)*(1-.0*k))); [suelta(g, ((.22, .58, .42)[i], -.10, (1.78, 1.86, 2.06)[i]+.02*np.sin(5*t+i)), (0, 4*np.sin(5*t+i), 0), max(1e-3, R(t, to+.05+.16*i, .24, 2.))) for i, g in enumerate(B)]; lluvia(cs, t, to+.1, (.45, -.2, 1.45), .4, .6, .9, 1.4); C.pon((.08*np.sin(t), -3.45+.25*E(t, 0, D), 1.47), (0, 0, 1.22), t, golpe(t, to, .008), foco=3.2)
    return f
def pe4(D, w):
    global C; C = Cam(38, 3.8, yc=1010); L = luces((0, 0, 1.0), '#FFDDB8', con='#FFB04A', con2=RO, m='#7A4A9A'); cafeteria(); H = halo((0, .9, 1.30), .95, '#FFC24A', '#F0508A', .7, 'h16'); n = Nico(); c = Cer(1.15); g = vacio((.0, -.45, .56)); caja((0, 0, 0), (.95, .12, .27), mat('bseg', '#FF2F5E', .35, emis=.25), g, .06); texto('+ SEGUIR', (0, -.075, 0), .155, mat('tseg', '#FFFFFF', .5, emis=.6), g, .004, 0); ts, tc = w('sígueme', .1), w('cabeza', .8); cs = [coraz(j, .12) for j in range(6)]; caja((.40, -.22, .18), (.42, .36, .36), madera('mesac', '#A5623A', .32, 0), None, .03)
    def f(t):
        a = pulso(t, ts+.22, .28); u = golpe(t, ts+.36, 1, 7); g.scale = (max(1e-3, R(t, .02, .25, 1.8))*(1-.10*a),)*3; n.posa(pos=(-.30, .05, 0), squash=resp(t), cab=(2, 7*np.sin(3*t), 0), **PIE, manoD=(-.38, -.12, .98+.05*np.sin(11*t)), dedD=(.15*np.sin(11*t), 0, 1), palD=(0, -1, 0), manoI=(.29, -.10, .42), cara=c_(FELIZ, t, 1)); c.posa(pos=(.40, -.22, .36+.14*pulso(t, ts+.02, .32)), giro=-8, squash=1-.08*u, manoI=(.33, -.10, .24), manoD=(-.20, -.30, .30-.16*a), cara=c_(dict(FELIZ, brol=-6), t, 3, gx=-.2)); lluvia(cs, t, ts+.36, (.42, -.5, .95), .42, 1.0, 1.1, 1.4); C.pon((.10*np.sin(.8*t), -3.5+.2*E(t, 0, D), 1.34), (0, 0, 1.06), t, .012*u, foco=3.2)
    return f
# ---------- la cabeza por dentro ----------
def _control(**k): L = luces((0, 0, 1.0), **{**dict(con='#FF9A5A', con2='#8A5BFF', m='#5A3FC0'), **k}); return Control(), L
def pantalla(K, s, tam=.30, c='#FFFFFF', c2='#B80F30'): g = vacio((0, 1.235, 1.72)); caja((0, .0, 0), (1.74, .02, .90), mat('pt'+c2, c2, .5, emis=.16), g, .05); texto(s, (0, -.02, 0), tam, mat('ptx'+c, c, .5, emis=.9), g, .004, 0, inter=.85); return g
def _grita(K, c, m, t, td, k=1.):
    a = np.sin(17*t); c.posa(pos=(.03*a, -.45, .03+.10*abs(np.sin(8.5*t))), squash=1+.05*np.sin(17*t), cuerpo=(-6, 5*a, 0), manoD=(-.13, -.36, .30), manoI=(.32, -.12, .36+.08*a), cara=c_(dict(open=.13+.04*a, w=.11, smile=-.1, bz=.4, brol=-22), .3, 3)); suelta(m, tuple(c.M['cab']@Vector((-.02, -.33, .245))), (0, 0, 14), 1.15)
def ps3(D, w):
    global C; C = Cam(38, 3.8, yc=1010); K, L = _control(); P_ = pantalla(K, '¡DI\nALGO!', .40); c = Cer(1.45); m = megafono(); td = w('di', .6); tg = w('grita', .4); r = np.random.default_rng(8); pa = [caja((0, 0, 0), (.16, .004, .21), mat('papl', '#FFFDF6', .8, emis=.1), None, 0) for _ in range(12)]; pr = r.uniform(-1, 1, (12, 3))
    def f(t):
        _grita(K, c, m, t, td); k = R(t, td-.08, .22, 1.6); P_.scale = (max(1e-3, k),)*3; K.sirena(t, 1.); P_.location = (.012*np.sin(50*t)*k, 1.235, 1.72)
        for i, o in enumerate(pa): u = (t*.7+i/12) % 1; suelta(o, (1.1*pr[i, 0]+.2*np.sin(5*u+i), -.1+.5*pr[i, 1], .3+1.7*np.sin(np.pi*u)*(.6+.4*pr[i, 2])), (200*u*pr[i, 2], 160*u, 90*pr[i, 0]), 1.)
        C.pon((.05*np.sin(3*t), -3.65+.45*E(t, 0, D), 1.42), (0, 0, 1.16), t, .006+golpe(t, td, .026), foco=2.95, rol=2.5*np.sin(4*t))
    return f
def ps10(D, w):
    global C; C = Cam(38, 3.8, yc=1010); K, L = _control(con2='#4F8CFF'); P_ = pantalla(K, 'RETO', .42, '#2B1450', '#FFC21A'); P2 = pantalla(K, '4\nSEGUNDOS', .28, '#FFFFFF', '#7A2FD0'); c = Cer(1.5); tp, tc, th = w('probar', .3), w('cuatro', .5), w('hablar', .85)
    def f(t):
        k = E(t, tc-.1, tc+.05); h = E(t, th-.15, th+.05); s = bota(t, .10, .9, .12, .4); P_.scale = (max(1e-3, R(t, tp-.10, .25, 1.8)*(1-k)),)*3; P2.scale = (max(1e-3, R(t, tc-.08, .25, 1.8)),)*3; c.posa(pos=(0, -.50, .03+s), squash=1-.10*golpe(t, .12, 1, 8), cuerpo=(-4*k, 5*np.sin(6*t)*(1-h), 0), manoI=(.30-.24*h, -.16-.20*h, .34+.10*k-.12*h), dedI=(0, -.2, 1), manoD=(-.32, -.12, .24+.18*(1-k)), cara=c_(dic(dict(FELIZ, brol=-12, open=.05+.08*abs(np.sin(12*t))), dict(SILBA, lid=.1, brol=-8), h), t, 3)); C.pon((.08*np.sin(t), -3.75+.35*E(t, 0, D), 1.40), (0, 0, 1.16), t, golpe(t, .12, .016)+golpe(t, tc, .010), foco=3.1)
    return f
def ps11(D, w):
    global C; C = Cam(44, 3.2, yc=1010); K, L = _control(con2='#4F8CFF'); P_ = pantalla(K, '¡NO\nTE RÍAS!', .30, '#2B1450', '#FFC21A'); c = Cer(1.6); tr = w('rías', .6)
    def f(t):
        P_.scale = (max(1e-3, R(t, tr-.25, .25, 1.8)),)*3; k = E(t, .05, .3); c.posa(pos=(0, -.55, .03), cuerpo=(7*k, 0, 0), squash=resp(t), manoI=(.35, -.14, .40+.05*np.sin(11*t)*k), dedI=(.15*np.sin(11*t), -.1, 1), manoD=(-.31, -.03, .20), cara=c_(dict(open=0, w=.055, smile=.4, lid=.32, brol=-20, low=.25), .3, 3)); C.pon((0, -3.35+.35*E(t, 0, D), 1.36), (0, 0, 1.13), t, foco=2.6)
    return f
def ps14(D, w):
    global C; C = Cam(38, 3.8, yc=1010); K, L = _control(con2='#4F8CFF'); P1 = pantalla(K, '· · ·', .60, '#FFFFFF', '#2F6FE0'); P2 = pantalla(K, 'NO LE\nCAIGO BIEN', .25); tc, tn = w('confunde', .3), w('no', .6); c = Cer(1.4); pl = vacio((.62, -.05, .66)); cil((0, 0, .17), .02, .34, metal('acero', '#5E77A8', .34), pl, n=14); bola((0, 0, .36), .06, mat('pomo', '#FF2F45', .25, emis=.4), pl, n=20); ll = [gota() for _ in range(6)]
    def f(t):
        k = E(t, tn-.18, tn-.02); a = E(t, tc-.1, tc+.25); P1.scale = (max(1e-3, 1-k),)*3; P2.scale = (max(1e-3, R(t, tn-.08, .24, 1.7)),)*3; pl.rotation_euler = (np.radians(-30+70*k), 0, 0); K.sirena(t, k); z = E(t, tn+.25, tn+.55); c.posa(pos=(.02+.10*a*(1-z), -.50, .03), giro=18*(1-z)*a, squash=1-.09*z+.03*np.sin(20*t)*z, cuerpo=(-6*a+12*z, 0, 0), manoI=tuple(AS((.32, -.06, .28))*(1-a)+AS((.36, .10, .46-.14*k))*a*(1-z)+AS((.14, -.30, .36))*z*a), manoD=(-.32+.18*z, -.08-.22*z, .24+.12*z), cara=c_(dic(dict(CORTE, brol=16, bz=.6), dict(open=.07+.03*np.sin(22*t), w=.09, smile=-1., lid=.35, brol=24, bz=.6), z), t, 3, gz=.5*(1-z)))
        for i, o in enumerate(ll): u = (t*1.7+i/6) % 1; s = 1 if i % 2 else -1; m = c.M['cab']@Vector((s*(.12+.14*u), -.30-.10*u, .36+.08*u-.42*u*u)); suelta(o, tuple(m), (0, s*40, 0), max(1e-3, 1.4*z*(1-u*.4)))
        C.pon((.08*np.sin(t), -3.75+.4*E(t, 0, D), 1.42), (0, 0, 1.16), t, golpe(t, tn-.03, .022), foco=3.0)
    return f
def ps15(D, w):
    global C; C = Cam(38, 3.8, yc=1010); K, L = _control(); P_ = pantalla(K, 'SILENCIO', .30); ca = vacio((0, -.62, 0)); m = madera('cajq', '#B5743F', .6, 0); [caja(p, d, m, ca, .015) for p, d in (((0, -.24, .22), (.92, .04, .44)), ((0, .24, .22), (.92, .04, .44)), ((-.45, 0, .22), (.04, .5, .44)), ((.45, 0, .22), (.04, .5, .44)))]; caja((0, -.27, .23), (.80, .02, .20), mat('eti', '#FFFDF6', .7, emis=.1), ca, .02); texto('LO PRIMERO QUE PILLE', (0, -.285, .23), .064, mat('letr', '#2B1450', .6), ca, .001, 0); c = Cer(1.4); ts, tp = w('suelta', .5), w('pilla', .85); n47 = [pato(), limon(), taza((0, 0, 0)), pato(), vacio(), taza((0, 0, 0), '#5DB6B0')]; copo(n47[4], 1.1, (0, 0, .08)); t0 = .15; q = max(.22, (D-.45)/6)
    def f(t):
        a = np.sin(2*np.pi*(t-t0)/(2*q)); K.sirena(t, .8); c.posa(pos=(0, -.24, .16+.05*abs(a)), squash=1+.05*a, cuerpo=(10, 8*a, 0), manoI=(.32, -.26, .22+.24*max(0, a)), manoD=(-.32, -.26, .22+.24*max(0, -a)), cara=c_(dict(SUSTO, open=.07, w=.08, brol=12), .3 if t > .5 else t, 3, gz=-.5+.9*abs(a), gx=.5*a))
        for i, o in enumerate(n47):
            u = (t-t0-q*i)/.62; s = 1 if i % 2 == 0 else -1; suelta(o, (s*(.40+.10*min(u, 1)+.20*max(0, u-.4)), -.65-1.35*max(0, u)**1.4, .45+1.75*u-1.25*u*u), (260*u, 160*u*s, 0), 1.35 if 0 < u < 1.35 else 1e-3)
        P_.scale = (1+.03*np.sin(20*t),)*3; C.pon((.08*np.sin(t), -3.95+.3*E(t, 0, D), 1.52), (0, 0, 1.12), t, .004+golpe(t, tp, .014), foco=3.3)
    return f
def pt1(D, w):
    global C; C = Cam(38, 3.8, yc=1010); K, L = _control(con='#FFC24A', con2='#FF4FA0', m='#7A3FB0'); P_ = pantalla(K, 'TEST\nRÁPIDO', .34, '#2B1450', '#FFC21A'); c = Cer(1.45); m, _ = micro(); tt_ = w('test', .1); cf = confeti(30)
    def f(t): P_.scale = (max(1e-3, R(t, tt_-.05, .25, 2.)),)*3; c.posa(pos=(0, -.50, .03+.12*abs(np.sin(8*t))), squash=1+.05*np.sin(16*t), manoD=(-.24, -.36, .17), manoI=(.32, -.10, .48+.05*np.sin(10*t)), dedI=(0, 0, 1), cara=c_(FELIZ, t, 3, open=.05+.09*abs(np.sin(13*t)))); en_micro(m, c.mano('D'), (-10, 14, 0), 1.05); lanza(cf, t, tt_, (0, -.5, 1.7), 1.); C.pon((.08*np.sin(t), -3.75+.35*E(t, 0, D), 1.40), (0, 0, 1.16), t, golpe(t, tt_+.03, .018), foco=3.0)
    return f
def pe3(D, w):
    """dentro de la cabeza de la otra persona pasa lo mismo"""
    global C; C = Cam(38, 3.8, yc=1010); K, L = _control(con='#5DE0C8', con2='#4F8CFF', m='#2F6FA0'); P_ = pantalla(K, '¡DI\nALGO!', .40, '#FFFFFF', '#1FA58A'); c = Cer(1.45); m = megafono(); tb = w('buscando', .5);
    lz = vacio(); [torno((s*.075, 0, 0), [(.015, -.07), (.055, -.02), (.055, .02), (.015, .07)], mat('lazo', '#2FD0B0', .5, emis=.15), lz, 20, (0, 90, 0)) for s in (-1, 1)]; bola((0, -.02, 0), .032, mat('lazo', '#2FD0B0', .5, emis=.15), lz, n=16);
    def f(t):
        _grita(K, c, m, t, tb); lz.matrix_world = c.M['cab']@Matrix.Translation((.13, -.09, .60))@Matrix.Rotation(np.radians(18), 4, 'Y')@Matrix.Scale(1.25, 4); P_.scale = (max(1e-3, R(t, .10, .22, 1.6)),)*3; K.sirena(t, .8); C.pon((.05*np.sin(3*t), -3.75+.45*E(t, 0, D), 1.42), (0, 0, 1.16), t, .004+golpe(t, .12, .02), foco=3.0, rol=-2.0*np.sin(4*t))
    return f
# ---------- el experimento ----------
def _exp():
    L = luces((0, -.1, 1.0), '#FFE0C0', con='#FF9A5A', con2='#6A7BFF', m='#6A4AA8'); salita(); T_ = Tele(); ex = [Extra(1), Extra(4), Extra(5, pant='#3E5A86')]; [butaca(x) for x in (-.74, 0, .74)]; pp = [palomitas() for _ in range(3)]; return L, T_, ex, pp
SENTA = dict(hip=(0, .0, -.02), pieI=(.12, -.36, 0), pieD=(-.12, -.36, 0))
def _publico(ex, pp, t, x0=0., **k):
    for i, e in enumerate(ex):
        o = {q: (v(i) if callable(v) else v) for q, v in k.items()}; e.posa(**{**dict(pos=((i-1)*.74, -.12, .16), squash=resp(t, i), **SENTA, manoI=(.13, -.36, .62), manoD=(-.13, -.36, .62), dedI=(-.4, -.8, .1), dedD=(.4, -.8, .1), palI=(0, 0, 1), palD=(0, 0, 1)), **o}); suelta(pp[i], ((i-1)*.74, -.50, .70), (0, 0, 0), .95)
def ps6(D, w):
    global C; C = Cam(36, 4.6, yc=1010); L, T_, ex, pp = _exp(); tu, tn = w('unas', .5), w('normal', .85)
    def f(t): T_.act(t, 1.); _publico(ex, pp, t, cab=lambda i: (3*np.sin(6*t+i), 4*np.sin(3*t+2*i), 0), cara=lambda i: c_(dic(SONRIE, dict(FELIZ, open=.05), E(t, tn-.1, tn+.1)), t, i+1, gz=.35, gx=.25*np.sin(2*t+i))); C.pon((.10*np.sin(.7*t), -4.75+.45*E(t, 0, D), 1.62), (0, 0, 1.32), t, foco=4.3)
    return f
def ps7(D, w):
    global C; C = Cam(36, 4.6, yc=1010); L, T_, ex, pp = _exp(); ts = w('silencio', .5); la = luz((0, -.4, 2.6), (0, -.4, .9), 0, .6, '#4F8CFF', sombra=False)
    def f(t):
        k = E(t, ts-.12, ts+.10); T_.act(t, 1-k); _publico(ex, pp, t if k < 1 else ts+.1, cab=lambda i: (3*np.sin(6*t+i)*(1-k), 4*np.sin(3*t+2*i)*(1-k), 0), cara=lambda i: c_(dic(SONRIE, dict(open=0, w=.05, smile=-.1), k), t, i+1, gz=.35)); la.data.energy = 50*k; L['clave'].data.energy = 120-70*k; q = E(t, ts-.02, ts+.28); C.pon((.10*np.sin(.7*t)-.10*(1-q), (-2.75-.10*t)*(1-q)+(-3.95+.12*(t-ts))*q, 1.98-.36*q), (0, .6*(1-q), 1.96-.60*q), t, golpe(t, ts+.28, .010), foco=3.3+.2*q)
    return f
def ps8(D, w):
    global C; C = Cam(38, 4.0, yc=1010); L, T_, ex, pp = _exp(); tn = w('no.', .7); O = [titulo('NO', (0, 0, 0), .24, c, None, .05, .4) for c in ('#FF5C7A', '#FFD84A', '#5DE0C8')]
    def f(t):
        T_.act(t, 1.); k = E(t, tn-.12, tn+.05); _publico(ex, pp, t, cab=lambda i: (0, 0, 20*np.sin(13*t+i*.6)*k), cara=lambda i: c_(dic(dict(open=0, w=.05, smile=.1, bz=.9*(i == 1), brol=8), dict(CORTE, smile=-.1, lid=.2), k), t, i+1, gz=.1, gx=(.7*(1-i))*(1-k))); [suelta(o, ((-.66, 0, .56)[i], -.50, (1.98, 1.80, 1.92)[i]+.03*np.sin(6*t+i)), (90, 0, 6*np.sin(8*t+i)), max(1e-3, R(t, tn-.06+.09*i, .22, 2.))) for i, o in enumerate(O)]; C.pon((-.75+.20*t, -3.75, 1.36), (0, -.05, 1.24), t, golpe(t, tn, .010), foco=3.6)
    return f
def ps9(D, w):
    global C; C = Cam(36, 4.2, yc=1010); L, T_, ex, pp = _exp(); tr = w('rechazadas', .6); nb = [nubecilla('#7F8FC0') for _ in range(3)]; ga = [[gota() for _ in range(7)] for _ in range(3)]; la = luz((0, -1.4, 2.8), (0, -.2, .9), 0, .8, '#4F7CFF', sombra=False)
    def f(t):
        k = E(t, tr-.65, tr-.05); T_.act(t, 0.); L['clave'].data.energy = 120-75*k; L['contra'].data.energy = 80*(1-.8*k); la.data.energy = 70*k; _publico(ex, pp, t, cab=lambda i: (20*k, (6, 0, -6)[i]*k, 0), pecho=(10*k, 0, 0), squash=1-.05*k, cara=lambda i: c_(dic(dict(open=0, w=.05, smile=0), dict(PENA, smile=-1., lid=.3), k), t, i+1, gz=-.4*k))
        for i in range(3):
            s = R(t, tr-.60+.10*i, .3, 1.4); p = AS(((i-1)*.74, -.30, 1.74+.02*np.sin(3*t+i))); suelta(nb[i], tuple(p), (0, 0, 0), max(1e-3, .95*s)); [suelta(o, tuple(p+(-.24+.08*j, -.06*(j % 2), -.12-.62*u)), (0, 0, 0), max(1e-3, .75*s*(1-u))) for j, o in enumerate(ga[i]) for u in [(t*1.6+j*.37+i*.2) % 1]]
        C.pon((.06*np.sin(t), -4.05+.35*E(t, 0, D), 1.52), (0, 0, 1.24), t, foco=3.7)
    return f
