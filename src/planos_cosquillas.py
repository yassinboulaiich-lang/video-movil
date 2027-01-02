"""Hazte cosquillas. Casa, centralita dentro de la cabeza y un taller con un robot que lleva una pluma."""
from planos_jajaja import *
ZONA = {}
def auris():
    """cascos de telefonista"""
    g = vacio(); m = mat('aurN', '#23262E', .45); r = mat('aurR', '#C9584A', .8); tubo3([(.345*np.cos(a), .0, .335*np.sin(a)) for a in np.linspace(.02, np.pi-.02, 30)], .016, m).parent = g; [cil((s*.335, 0, 0), .088, .075, r, g, rot=(0, 90, 0)) for s in (-1, 1)]; return g
def aur_en(o, c): o.matrix_world = c.M['cab']@Matrix.Translation((0, -.02, .215))
def pluma(L=.52, c='#F4F1E6'):
    """pluma de verdad: canon curvo y barbas sueltas, punta hacia -Y"""
    g = vacio(); m = mat('pluC', c, .85); r = np.random.default_rng(4); q = lambda u: np.array((.0, -L*u, .07*np.sin(1.6*u)-.02*u)); tubo3([tuple(q(u)) for u in np.linspace(-.25, .97, 16)], .0055, mat('canon', '#E8D9B8', .5)).parent = g; V_, F_ = [], []
    for s in (-1, 1):
        for u in np.linspace(.10, .97, 84):
            w = .088*np.sin(np.pi*min(1, .12+u*.86))**.55*(1+.10*r.normal()); a = q(u); d = np.array((s*w, -.055-.03*r.uniform(), .012*r.normal()+.012)); b = a+d*.6; c_2 = a+d+(0, -.012, -.01); h = np.array((0, .0058, 0)); i = len(V_); V_ += [a-h, a+h, b+h*.9, b-h*.9, c_2]; F_ += [(i, i+1, i+2, i+3), (i+3, i+2, i+4)]
    me = bpy.data.meshes.new('barbas'); me.from_pydata([tuple(v) for v in V_], [], F_); o = enl(bpy.data.objects.new('barbas', me)); me.materials.append(m); o.parent = g; return g
class Robot:
    """brazo de taller con dos tramos; lleva(p) pone la mano en p. La pluma sale de la pinza"""
    def __init__(s, base=(1.0, .75, 0), L=(.62, .60)):
        na = mat('robN', '#E8862E', .38); gr = metal('robG', '#8D949E', .35); ne = mat('robE', '#1E2127', .5); s.b = AS(base)+(0, 0, .62); s.L = L; x, y, z = base; cil((x, y, .05), .24, .10, ne); cil((x, y, .32), .13, .50, na); cil((x, y, .60), .15, .10, gr)
        def tramo(l, r): g = vacio(); caja((l/2, 0, 0), (l, .11*r, .13*r), na, g, .03); caja((l/2, -.062*r, 0), (l*.62, .01, .05*r), ne, g, .004); cil((0, 0, 0), .10*r, .17*r, gr, g, rot=(90, 0, 0)); cil((0, 0, 0), .05*r, .20*r, ne, g, rot=(90, 0, 0)); return g
        s.a, s.c = tramo(L[0], 1.), tramo(L[1], .78); s.m = vacio(); cil((0, 0, 0), .065, .12, gr, s.m, rot=(90, 0, 0)); [caja((-.07, k*.03, 0), (.10, .018, .035), ne, s.m, .005) for k in (-1, 1)]; s.p = pluma(); s.p.parent = s.m; s.p.location = (-.14, 0, 0); s.p.rotation_euler = (0, np.radians(68), np.radians(-90)); s.p.scale = (1.12,)*3
    def lleva(s, p, giro=0., cae=0.):
        p = AS(p); d = p-s.b; h = np.hypot(d[0], d[1]); az = np.arctan2(d[1], d[0]); r = min(np.hypot(h, d[2]), sum(s.L)*.995); el = np.arctan2(d[2], h); A = np.arccos(np.clip((s.L[0]**2+r*r-s.L[1]**2)/(2*s.L[0]*r), -1, 1)); t1 = el+A; co = s.b+s.L[0]*np.array((np.cos(t1)*np.cos(az), np.cos(t1)*np.sin(az), np.sin(t1))); v = p-co; t2 = np.arctan2(v[2], np.hypot(v[0], v[1]))
        for g, q, t in ((s.a, s.b, t1), (s.c, co, t2)): g.location = tuple(q); g.rotation_euler = (0, -t, az)
        s.m.location = tuple(p); s.m.rotation_euler = (0, np.radians(cae), np.radians(giro))
def taller(luz_=1.):
    apaga_todo(); G = {}; caja((0, 1.75, 2), (11, .1, 4.4), tex('painted_concrete', .7, '#4F7F8C'), None, 0); caja((0, 1.68, .45), (11, .03, .9), tex('blue_metal_plate', 1.1, '#56707A'), None, .004); plano((0, -1.3, 0), 11, 8, tex('old_wood_floor', .6)).rotation_euler = (0, 0, 0)
    objeto('drawer_cabinet', (-1.75, 1.35, 0), 0, 1.05); objeto('vintage_radio_transceiver', (-1.75, 1.3, .74), 0, 1.); objeto('wall_clock', (.35, 1.69, 2.05), 0, 1.5); objeto('ladder_sectioned_01', (2.1, 1.45, 0), 0, 1.1); [objeto('hanging_industrial_lamp', (x, .9, 3.15), 0, .7) for x in (-.9, 1.1)]
    G['key'] = luz((-2.2, -2.3, 3.0), (0, .3, .9), 135*luz_, .5, '#FFD3A0'); G['rell'] = luz((2.6, -2.6, 1.6), (0, .3, .9), 26, 1.5, '#8FB8F0', sombra=False); G['contra'] = luz((1.4, 1.45, 2.7), (0, .3, .9), 70, .45, '#FFB06A'); mundo('#22323C', .38)
    ma = vacio((-.36, -.02, 0)); caja((0, 0, .30), (.24, .24, .60), tex('green_metal_rust', 1.5), ma, .02); G['lev'] = b = vacio((0, 0, .60), ma); cil((0, 0, .09), .018, .18, metal('barraP', '#B8BECA', .3), b); bola((0, 0, .20), .045, mat('pomo', '#E0352B', .25), b); return G
LEV = lambda u: (-.36+.17*np.sin(u), -.02, .78)
def _taller(D, w, yc=930, lente=38):
    global C; C = Cam(lente, 2.8, yc=yc); G = taller(); n = nic(); R_ = Robot((.70, 1.05, 0)); return G, n, R_
def _roza(G, n, R_, t, om, ret, f=0., cae=8):
    """Nico mueve la palanca; la pluma repite el gesto 'ret' segundos mas tarde"""
    u, v = om*t, om*(t-ret); G['lev'].rotation_euler = (0, .75*np.sin(u), 0); q, cc = reir(t, 0, .9); k = f
    n.posa(pos=(0, .42, 0), squash=1+(q['squash']-1)*k, **{**PIE, 'hip': (0, 0, q['hip'][2]*k), 'pieI': (.10, -.05*k*np.sin(11*t), .05*k*max(0, np.sin(11*t)))}, pecho=tuple(AS(q['pecho'])*k+(0, 0, -6)), cab=tuple(AS(q['cab'])*k), manoD=(-.36+.155*np.sin(u), -.44, .80), dedD=(0, -.8, -.5), palD=(0, 0, -1), manoI=tuple(AS((.30, -.08, .46))*(1-k)+AS((.38, -.10, .84+.08*np.sin(13*t)))*k), cara=cc if k > .55 else c_(dic(dict(open=0, w=.05, smile=-.05, lid=.35), dict(open=.02, w=.07, smile=.5, bz=.6, lid=.1), min(1, k*2)), t, 1, gx=.3, gz=-.6)); R_.lleva((.74+.05*np.sin(v), .08,   .74+.075*np.sin(v)), 8*np.cos(v), cae)
# ---------- planos ----------
def _casa(): G = sala(); G['balda'].hide_render = True; objeto('potted_plant_02', (-1.25, .85, 0), 30, 1.35); objeto('hanging_picture_frame_01', (.95, 1.18, 1.62), 0, .9); plano((.95, 1.155, 1.62), .45, .65, mat_img('cuadro', CUADRO)); return G
def _auto(t, v=1.): return dict(manoI=(.17+.022*np.sin(21*t)*v, -.27, .70+.022*np.cos(19*t)*v), manoD=(-.17+.022*np.sin(20*t+1)*v, -.27, .69+.022*np.cos(22*t)*v), dedI=(-.9, .25, -.2), dedD=(.9, .25, -.2), palI=(0, 1, 0), palD=(0, 1, 0))
def pa1(D, w):
    """se hace cosquillas con cara de funcionario"""
    global C; C = Cam(44, 2.8, yc=930); _casa(); n = nic(); ts = w('serio', .2)
    def f(t): n.posa(pos=(0, .20, 0), squash=resp(t), **PIE, cab=(4, 3*np.sin(2*t), 0), **_auto(t), cara=c_(dict(open=0, w=.05, smile=-.05, lid=.36), t+1.1, 1, gz=-.7*(1-E(t, ts, ts+.15)))); z = E(t, 0, D); C.pon((.30-.2*z, -2.75+.35*z, 1.15), (0, .2, .92), t, 0, foco=3.0-.35*z)
    return f
def pa2(D, w):
    global C; C = Cam(58, 2.4, yc=920); _casa(); n = nic()
    def f(t): n.posa(pos=(0, .20, 0), **PIE, **_auto(0, 0), cara=c_(dict(open=0, w=.045, smile=-.12, lid=.36), .3, 1)); C.pon((0, -2.30, 1.14), (0, .2, 1.05), t, 0, foco=2.5)
    return f
def pa3(D, w):
    """un dedo ajeno: cae antes de que lo toquen"""
    global C; C = Cam(42, 2.8, yc=930); _casa(); n = nic(); e = extra_(1); td = w('dedo', .25)
    def f(t):
        k = E(t, .05, td); u = t-td+.10; a = E(u, 0, .32); q, cc = reir(t, 0, 1.2); p = E(t, td-.55, td-.1)
        n.posa(pos=(-.16-.16*a, .20, 0), incl=rot('Y', -24*a)@rot('X', 0), squash=1+(q['squash']-1)*a, **{**PIE, 'pieI': (.10+.14*a, -.05, .22*a)}, cab=tuple(AS(q['cab'])*a), manoI=tuple(AS((.26, -.10, .50))*(1-p)+AS((.14, -.30, .76))*p), manoD=tuple(AS((-.26, -.10, .50))*(1-p)+AS((-.14, -.30, .70))*p), cara=cc if a > .4 else c_(dic(dict(open=0, w=.05, smile=.0), dict(SUSTO, smile=.4), p), .3, 1, gx=.75, gz=-.6))
        e.posa(pos=(1.20-.34*k, .14, 0), giro=-82, squash=resp(t), **PIE, pecho=(8*k, 0, 0), manoD=(-.10, -.40-.16*k, .76), dedD=(0, -1, 0), manoI=(.26, -.05, .46), cara=c_(dic(dict(open=0, w=.05, smile=.5, lid=.3, brol=-12), dict(open=0, w=.05, smile=0, bz=.8), E(u, .3, .45)), t, 2)); z = E(t, 0, D); C.pon((.20-.30*a, -3.25, 1.12), (.20-.30*a, .2, .92), t, golpe(t, td+.25, .012), foco=3.3)
    return f
def pa4(D, w):
    """la misma barriga, mirada con mucha desconfianza"""
    global C; C = Cam(46, 2.4, yc=930); _casa(); n = nic(); tb = w('barriga', .3); tc = w('cambiado', .3)
    def f(t):
        k = E(t, .1, .4); z = E(t, tc-.35, D); n.posa(pos=(0, .20, 0), squash=resp(t)+.01*pulso(t, tb, .25), **PIE, cab=(16*k-3, 0, 0), pecho=(4*k, 0, 0), manoI=(.24, -.24, .74), manoD=(-.24, -.24, .74), dedI=(-.9, 0, -.2), dedD=(.9, 0, -.2), cara=c_(dict(open=0, w=.05, smile=-.35, brol=-14, lid=.2), t, 1, gz=-.9*k)); C.pon((.1-.1*z, -2.35+1.35*z**2, 1.10-.30*z), (0, .1, 1.0-.26*z), t, 0, foco=2.5-1.35*z**2)
    return f
def pb1(D, w):
    """el chivato sale de detras del pelo"""
    global C; C = Cam(50, 2.4, yc=960); _casa(); n = nic(); c = cer(.50); au = auris(); tc = w('chivato', .25)
    def f(t):
        k = R(t, tc-.25, .35, 1.5); n.posa(pos=(0, .20, 0), squash=resp(t), **PIE, cab=(3-5*E(t, tc, tc+.15), 0, 0), **_auto(t, 1-E(t, tc-.1, tc)), cara=c_(dict(open=0, w=.05, smile=-.1, lid=.2), t, 1, gz=.9*E(t, tc, tc+.15)-.5*(t < tc))); p = n.M['cab']@Vector((.10, .20, 1.30+.34*k)); c.posa(pos=tuple(p), cuerpo=(10*k, 0, 0), squash=resp(t, 2)+.04*pulso(t, tc+.1, .2), manoI=(.28, -.12, .34), manoD=(-.20, -.30, .22), cara=c_(dict(open=0, w=.05, smile=.4, bz=.3), t, 3, gx=.6*np.sin(5*t))); aur_en(au, c); au.scale = (.5,)*3; z = E(t, 0, D); C.pon((.25-.1*z, -2.45+.2*z, 1.35), (.02, .2, 1.22), t, 0, foco=2.65-.2*z)
    return f
def centralita(luz_=1.):
    """pupitre de telefonista con una silueta de Nico llena de bombillas"""
    G = guardia(); G['key'].data.energy = 95*luz_; G['rell'].data.energy *= luz_; G['contra'].data.energy *= max(luz_, .35); ma = tex('dark_paneled_wood', 1., '#7A4A2C'); caja((0, 1.18, .98), (1.75, .28, 1.62), ma, None, .02); caja((0, 1.03, 1.06), (1.55, .03, 1.34), mat('panC', '#1F3A3A', .7), None, .01); s = mat('silC', '#F0E2C0', .8, emis=.10*luz_); bola((-.34, 1.02, 1.42), (.20, .012, .20), s); caja((-.34, 1.015, 1.06), (.27, .012, .36), s, None, .08); [caja((-.34+q*.21, 1.015, 1.08), (.09, .012, .34), s, None, .04, (0, q*-14, 0)) for q in (-1, 1)]; [caja((-.34+q*.075, 1.015, .78), (.10, .012, .26), s, None, .04) for q in (-1, 1)]
    G['bom'] = {}
    for k, (x, z) in dict(izq=(-.24, 1.06), der=(-.44, 1.06), cab=(-.34, 1.44), pieI=(-.26, .70), pieD=(-.42, .70)).items(): m = mat('bo'+k, '#FF5A3A', .4, emis=.05); bola((x, 1.0, z), .030, m, n=18); G['bom'][k] = bs(m)
    r = np.random.default_rng(2); la = metal('latC', '#D9B25A', .3); [cil((.18+.13*i, 1.01, .62+.12*j), .022, .03, la, rot=(90, 0, 0)) for i in range(5) for j in range(3)]; [tubo3([(.18+.13*a, .99, .62+.12*b), (.18+.13*(a+c)/2, .86, .50+.05*r.uniform()), (.18+.13*c, .99, .62+.12*d)], .009, mat('cab%d' % i, x, .6)) for i, (a, b, c, d, x) in enumerate(((0, 0, 3, 1, '#C0392B'), (1, 2, 4, 0, '#E2B04A'), (2, 1, 0, 2, '#2F7F86')))]; return G
def megaf():
    """microfono de estacion"""
    g = vacio(); m = metal('micM', '#B8BECA', .3); cil((0, 0, .02), .09, .035, mat('micB', '#23262E', .5), g); cil((0, 0, .17), .012, .28, m, g); caja((0, 0, .36), (.10, .07, .14), m, g, .03); return g
def pb2(D, w):
    """megafonia: dedo llegando por la izquierda"""
    global C; C = Cam(42, 2.6, yc=930); G = centralita(); c = cer(1.15); au = auris(); au.scale = (1.15,)*3; mi = megaf(); mi.location = (.10, .02, .0); ti = w('izquierda', .2); ts = w('somos', .2); tt_ = w('tranquilos', .3); fl = texto('IZQUIERDA', (.36, 1.0, 1.50), .118, mat('izqT', '#FFC24B', .5, emis=2.2), None, .003, 0); caja((.36, 1.02, 1.50), (.76, .02, .20), mat('izqC', '#14181C', .6), None, .01)
    def f(t):
        k = E(t, tt_-.1, tt_+.2); on = t > ti and (int((t-ti)*7) % 2 == 0 or t > ti+.9); G['bom']['izq'].inputs['Emission Strength'].default_value = 7. if on else .05; fl.hide_render = not on; c.posa(pos=(-.12, .42, .03), giro=14*(1-k)-4, squash=resp(t, 2), cuerpo=(7, 0, 0), manoI=(.20, -.34, .34), manoD=tuple(AS((-.31, -.05, .2))*(1-k)+AS((-.33, -.12, .44+.02*np.sin(9*t)))*k), cara=c_(dict(open=parla(t, .05, w('barriga', .9))+parla(t, w('dedo', 0), ti+.4)+parla(t, ts, D-.15), w=.055, smile=.25+.4*k, lid=.25+.15*k, brol=-4), t, 3, gx=-.5*pulso(t, ti, .6))); aur_en(au, c); au.scale = (1.15,)*3; z = E(t, 0, D); C.pon((.30-.2*z, -2.25+.2*z, 1.10), (.03, .7, .90), t, .003*(ti < t < ti+.3), foco=2.7-.2*z)
    return f
def pb3(D, w):
    """la rueda del volumen de las cosquillas"""
    global C; C = Cam(44, 2.4, yc=940); G = guardia(); c = cer(1.15); au = auris(); tb = w('baja', .2); tv = w('volumen', .8); g = vacio((.16, 1.30, 1.02)); caja((0, 0, .06), (1.15, .10, 1.05), tex('green_metal_rust', 1.2), g, .02); texto('COSQUILLAS', (0, -.056, .48), .125, mat('cosT', '#FFF2D8', .6, emis=.6), g, .003, 0); k_ = vacio((0, -.07, -.02), g); cil((0, 0, 0), .20, .09, mat('ruedaN', '#23262E', .4), k_, rot=(90, 0, 0)); [cil((.20*np.sin(a), 0, .20*np.cos(a)), .022, .09, mat('ruedaN', '#23262E', .4), k_, rot=(90, 0, 0)) for a in np.linspace(0, 6.1, 14)]; caja((0, -.05, .12), (.028, .02, .13), mat('marcaR', '#FF7A3A', .5, emis=1.2), k_, .005); LED = []
    for i, a in enumerate(np.linspace(-130, 130, 11)): m = mat('led%d' % i, '#FFB347' if i < 7 else '#FF4A3A', .4, emis=3.); bola((.34*np.sin(np.radians(a)), -.06, -.02+.34*np.cos(np.radians(a))), .024, m, g, n=16); LED.append(bs(m))
    def f(t):
        k = E(t, tb-.1, tv); a = 118-240*k; k_.rotation_euler = (0, np.radians(a), 0); [setattr(b.inputs['Emission Strength'], 'default_value', 3. if -130+26*i <= a else .03) for i, b in enumerate(LED)]; u = E(t, tb-.5, tb-.1); ang = np.radians(a); m = AS((.16+.20*np.sin(ang+2.2), 1.12, 1.0+.20*np.cos(ang+2.2))); c.posa(pos=(-.42, .62, .03), giro=-4+34*u*(1-E(t, tv, tv+.3)), squash=resp(t, 2), manoI=tuple(AS((.33, -.05, .22))*(1-u)+AS((.40, -.16, .62-.16*k))*u), manoD=(-.31, -.05, .2), cara=c_(dic(dict(open=0, w=.05, smile=.1, lid=.3), dict(open=0, w=.07, smile=.8, lid=.45), E(t, tv, tv+.3)), t, 3, gx=.7*u*(1-E(t, tv, tv+.3)), gz=.4*u)); aur_en(au, c); au.scale = (1.15,)*3; z = E(t, 0, D); C.pon((-.05, -1.95+.25*z, 1.08), (-.06, .9, .84), t, 0, foco=2.95-.25*z)
    return f
def pc1(D, w):
    """la trampa: un robot con una pluma"""
    global C; G, n, R_ = _taller(D, w, 930, 34); C = Cam(34, 2.8, yc=930); d = extra_(3); d.posa(pos=(-.95, .95, 0)); te = w('engañaron', .2)
    def f(t): k = E(t, .2, te+.3); _roza(G, n, R_, 0, 1, 0, 0.); R_.lleva((.92-.18*k, .15-.07*k, 1.25-.50*k), 0, 30-22*k); n.posa(pos=(0, .42, 0), squash=resp(t), **PIE, manoD=(-.36, -.44, .80), dedD=(0, -.8, -.5), manoI=(.30, -.08, .46), cab=(0, 0, 14*k), cara=c_(dict(open=0, w=.05, smile=-.1, bz=.5*k), t, 1, gx=.8*k, gz=.3-.8*k)); d.posa(pos=(-.92, 1.0, 0), giro=26, squash=resp(t, 2), **PIE, manoI=(.14, -.28, .62), manoD=(-.14, -.28, .60), cara=c_(dict(open=0, w=.06, smile=.7, brol=-12, lid=.25), t, 4, gx=.5)); z = E(t, 0, D); C.pon((-.3+.35*z, -3.15+.1*z, 1.35), (.12, .5, .98), t, 0, foco=3.6)
    return f
def pc2(D, w):
    """mano y pluma, a la vez: aburrido"""
    global C; G, n, R_ = _taller(D, w); C = Cam(40, 2.8, yc=930); tv = w('vez', .0); tg = w('gran', .5)
    def f(t): _roza(G, n, R_, t, 2*np.pi*.55, 0, 0.); q = E(t, tv-.35, tv-.34); z = E(t, 0, tv); y = E(t, tv, D); C.pon((.25-.45*z, -2.95+.25*z, 1.15), (.10, .4, .92), t, 0, foco=3.3-.25*z) if q < .5 else C.pon((.50, -2.05+.1*y, 1.02), (.14, .35, .90), t, 0, foco=2.4)
    return f
def _ret(D, w, f0, f1, r0, r1, cam, txt):
    G, n, R_ = _taller(D, w); s = Digital((-.46, 1.62, 1.72), 0, 2.3, txt, '#FF7A3A', True)
    return G, n, R_, s
def pc3(D, w):
    """un pelin tarde... y la barriga se entera"""
    global C; G, n, R_, s = _ret(D, w, 0, 1, 0, .3, None, ('0,0 s', '0,1 s', '0,2 s')); C = Cam(40, 2.8, yc=930); tr = w('retrasarlo', .6); tm = w('menos', .2); tp = w('parpadeo', .5)
    def f(t): s.pon('0,0 s' if t < tr else ('0,1 s' if t < tm else '0,2 s')); re = .1*E(t, tr, tr+.1)+.1*E(t, tm, tm+.1); _roza(G, n, R_, t, 2*np.pi*.8, re*1.6, .22*E(t, tr, tr+.3)+.26*E(t, tm, tp)); z = E(t, 0, D); C.pon((-.10+.2*z, -3.15+.25*z, 1.25), (.05, .45, 1.0), t, 0, foco=3.5-.25*z)
    return f
def pc4(D, w):
    """carcajada"""
    global C; G, n, R_, s = _ret(D, w, 0, 1, 0, .3, None, ('0,2 s', '0,3 s')); C = Cam(46, 2.8, yc=930); tl = w('llegaba', .3)
    def f(t): s.pon('0,2 s' if t < tl else '0,3 s'); _roza(G, n, R_, t, 2*np.pi*.9, .5, .5+.5*E(t, 0, tl)); z = E(t, 0, D); C.pon((.35-.25*z, -2.85+.35*z, 1.18), (.06, .42, .98), t, .006*abs(np.sin(9*t))*E(t, tl, tl+.2), foco=3.2-.35*z)
    return f
def pd1(D, w):
    """centralita a oscuras: nadie ha avisado"""
    global C; C = Cam(42, 2.6, yc=930); G = centralita(.16); c = cer(1.15); au = auris(); li = luz((0, 0, 0), (0, 1, 0), 26, .03, '#FFE6B0', 'SPOT', 34); lt = vacio(); cil((0, 0, .06), .032, .15, metal('linN', '#8D949E', .35), lt); cil((0, 0, .15), .05, .05, mat('linA', '#FFC94D', .4), lt); ta = w('avisado', .3); tn = w('nadie', .2)
    def f(t):
        k = .16 if t > .35 else 1.; G['key'].data.energy = 95*k; G['rell'].data.energy = 16*k; li.data.energy = 60*(t > .55); a = 34*np.sin(2.1*t-1.); c.posa(pos=(-.05, .30, .03), giro=10*np.sin(2.1*t-1.), squash=resp(t, 2)+.03*pulso(t, .35, .2), manoI=(.26, -.26, .34), manoD=(-.31, -.05, .2), cara=c_(dict(open=.0, w=.045, smile=-.25, bz=.8, pup=.8), t, 3, gx=.7*np.sin(2.1*t-.7))); aur_en(au, c); au.scale = (1.15,)*3; p = c.mano('I', .05); li.location = (p[0]+.02, p[1]+.16, p[2]+.10); li.rotation_euler = (np.radians(97), 0, np.radians(-a*.9)); lt.location = (p[0], p[1]-.03, p[2]+.04); lt.rotation_euler = (np.radians(-82), 0, np.radians(-a*.9)); z = E(t, 0, D); C.pon((.2-.1*z, -2.25+.15*z, 1.08), (.03, .6, .86), t, .002, foco=2.5)
    return f
def pd2(D, w):
    """la pluma, quieta, a un dedo de la barriga"""
    global C; G, n, R_ = _taller(D, w, 930, 52); C = Cam(54, 2.0, yc=930); G['key'].data.energy = 42; G['rell'].data.energy = 9; lz = luz((-.5, -1.3, 1.9), (.2, .2, .7), 30, .12, '#FFE0B0'); td = w('dedo', .5); tc = w('cuándo', .1)
    def f(t): k = E(t, td-.3, td); n.posa(pos=(0, .42, 0), squash=resp(t)+.006*np.sin(25*t)*k, **PIE, cab=(12, 0, 8), manoI=(.34, -.02, .62), manoD=(-.34, -.02, .62), cara=c_(dict(SUSTO, smile=.15), t, 1, gx=.55, gz=-.85)); R_.lleva((.97-.05*E(t, tc-.1, D), .24, .74+.012*np.sin(3*t)), 0, 6); z = E(t, 0, D); C.pon((.25-.1*z, -2.05+.35*z, 1.05-.1*z), (.10, .35, .94-.1*z), t, 0, foco=2.35-.35*z)
    return f
def pe1(D, w):
    """como que cuando"""
    global C; C = Cam(46, 2.2, yc=930); G = guardia(); G['key'].data.energy = 13; G['rell'].data.energy = 5; G['contra'].data.energy = 30; lz = luz((-.7, -1.5, 1.5), (0, .4, .4), 22, .15, '#FFD9A0'); c = cer(1.15); au = auris(); R_ = Robot((1.25, 1.05, 0)); t2 = w('cómo', .1); tu = w('cuándo', .9, ) if False else D-1.05
    def f(t):
        k = E(t, t2+.25, D-.05); m = E(t, tu, tu+.15); c.posa(pos=(-.08, .45, .03), giro=4, squash=resp(t, 2), manoI=(.20, -.30, .30), manoD=(-.20, -.30, .30), cara=c_(dic(dict(open=parla(t, 0, .5)+parla(t, t2, tu), w=.05, smile=.0, bz=.4), dict(open=0, w=.045, smile=-.2, bz=1., pup=.68), m), t if t < tu else .3, 3, gx=.95*m)); aur_en(au, c); au.scale = (1.15,)*3; R_.lleva((1.50-.62*k, .34, .60-.14*k+.01*np.sin(4*t)), 0, 6); z = E(t, 0, D); C.pon((.10, -1.90+.35*z, .98), (.06, .5, .72), t, 0, foco=2.3-.35*z)
    return f
