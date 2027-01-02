"""Has escrito «jajajaja» con esta cara. Salon de noche, parque con espia, una despedida eterna y el negociado de la risa."""
from planos_escalera import *
from planos_escalera import _casco
from planos_ducha import SOFA, confeti, lanza
ZONA = {}
SERIO = dict(open=0, w=.045, smile=-.08, lid=.34, brol=0)
def reir(t, s=0, f=1.):
    """carcajada con todo el cuerpo: devuelve la pose y la cara"""
    q = np.sin(2*np.pi*3.1*t+s*1.7); g = np.sin(2*np.pi*.42*t+s*2.1)
    return dict(squash=1+.028*q*f, hip=(0, 0, .010*abs(q)*f), pecho=((-9+13*g)*f, 0, 3*np.sin(t*2+s)), cab=((-13-9*g)*f+3*q, 6*np.sin(1.6*t+s), 0)), c_(dict(RIE, open=.11+.05*q, lid=1. if g > -.35 else .35), .3, s+1)
# ---------- decorados ----------
def salon(noche=1., calida=0.):
    """salon de noche: sofa de pana, estanteria, planta y la luz de la calle"""
    apaga_todo(); G = {}; caja((0, 1.55, 1.7), (9, .1, 3.5), tex('beige_wall_001', .8, '#3E6A70', 1.), None, 0); caja((0, 1.48, .08), (9, .04, .16), mat('rodS', '#D9CDB8', .45), None, .008); plano((0, -1.3, 0), 9, 8, tex('wood_floor', .7)).rotation_euler = (0, 0, 0)
    so = objeto('sofa_03', (0, .98, 0), 0, .86); objeto('wooden_bookshelf_worn', (-1.75, 1.22, 0), 0, .98); objeto('potted_plant_02', (1.50, 1.12, 0), 20, 1.5); objeto('hanging_picture_frame_01', (.55, 1.48, 1.95), 0, .9); plano((.55, 1.455, 1.95), .45, .65, mat_img('cuadro', CUADRO))
    G['key'] = luz((-2.0, -2.2, 2.6), (0, .5, 1.1), 20*noche+120*calida, .5, '#7FA6FF' if not calida else '#FFC98F'); G['rell'] = luz((2.2, -2.4, 1.6), (0, .5, 1.), 9, 1.4, '#5F86D8', sombra=False); G['contra'] = luz((1.6, 1.25, 2.5), (0, .5, 1.1), 40, .4, '#FF9A4A'); mundo('#121C34', .30); return G
SOFJ = dict(hip=(0, .0, 0), pieI=(.12, -.36, .20), pieD=(-.12, -.36, .20)); YS = .66; ZS = .14
def tel_(emis=1.6): return movil('#BFE0FF', emis)
def _mano_tel(n, tel, t=0., v=0.):
    """movil entre las dos manos, pantalla hacia su cara"""
    a = n.mano('D', .08, .05); b = n.mano('I', .08, .05); suelta(tel, tuple((AS(a)+AS(b))/2+(0, -.01, .07)), (-22, 0, 180), 1.35)
TEC = lambda t, v=1.: dict(manoI=(.10, -.42, .63+.010*np.sin(31*t)*v), manoD=(-.10, -.42, .63-.010*np.sin(31*t)*v), dedI=(-.3, -.5, .9), dedD=(.3, -.5, .9), palI=(-.6, .6, 0), palD=(.6, .6, 0))
def verde():
    """sala de espera: banco largo, zocalo de madera, plantas y lamparas colgantes"""
    apaga_todo(); G = {}; caja((0, 1.55, 2), (10, .1, 4.2), tex('painted_concrete', .7, '#D9A648'), None, 0); caja((0, 1.485, .5), (10, .03, 1.0), tex('dark_paneled_wood', .9, '#6B4028'), None, .004); caja((0, 1.47, 1.02), (10, .06, .05), tex('wood_table_001', 1.2), None, .01); plano((0, -1.3, 0), 10, 8, tex('square_tiles_02', .6, '#B9C4BE')).rotation_euler = (0, 0, 0)
    ma = tex('wood_table_001', 1.1, '#A8683A'); hi = metal('hierro', '#23262E', .5); [caja((0, .50+.11*i, .40), (2.9, .09, .04), ma, None, .008) for i in range(4)]; [caja((0, .97, .58+.14*i), (2.9, .035, .11), ma, None, .008, (-8, 0, 0)) for i in range(3)]; [caja((x, .68, .20), (.06, .46, .40), hi, None, .01) for x in (-1.25, 1.25)]
    objeto('potted_plant_02', (-1.85, 1.0, 0), 70, 1.7); objeto('potted_plant_02', (1.85, 1.0, 0), 200, 1.5); objeto('wall_clock', (.95, 1.49, 2.02), 0, 1.7); [objeto('hanging_industrial_lamp', (x, .85, 3.05), 0, .62) for x in (-.95, .95)]; objeto('hanging_picture_frame_01', (.28, 1.49, 1.90), 0, .8); plano((.28, 1.465, 1.90), .40, .58, mat_img('cuadro', CUADRO))
    G['key'] = luz((-2.4, -2.4, 3.1), (0, .5, .9), 150, .6, '#FFD3A0'); G['rell'] = luz((2.6, -2.8, 1.8), (0, .5, .9), 30, 1.6, '#8FB8F0', sombra=False); G['contra'] = luz((1.6, 1.35, 2.7), (0, .5, 1.), 65, .5, '#FFB070'); mundo('#2E3A46', .40); return G
def espia():
    """quien apunta risas ajenas: gabardina, sombrero y libreta"""
    e = extra_(3); s = vacio(); m = mat('fieltro', '#6B4A34', .9); torno((0, 0, 0), [(0, .24), (.20, .24), (.27, .20), (.30, .04), (.47, .025), (.47, 0), (.28, 0)], m, s); torno((0, 0, .03), [(.305, 0), (.297, .07)], mat('cintaS', '#2B1B16', .8), s); return e, s
def _somb(s, e): s.matrix_world = e.M['cab']@Matrix.Translation((0, .03, 1.42))@Matrix.Rotation(np.radians(-4), 4, 'X')
def libreta(cara=''):
    g = vacio(); caja((0, 0, 0), (.30, .03, .38), mat('tapaL', '#B8372E', .6), g, .012); caja((0, -.018, 0), (.27, .012, .35), mat('hojaL', '#F6EFD9', .9), g, .004); [cil((-.11+.055*i, -.01, .195), .008, .05, metal('espir', '#C9CED8', .3), g) for i in range(5)]; cara and texto(cara, (0, -.027, .06), .062, mat('tinta', '#1E2A4A', .8), g, .001, 0); return g
def portal():
    """recibidor: puerta abierta, la noche fuera y un grupo que no acaba de irse"""
    apaga_todo(); G = {}; pa = tex('beige_wall_001', .8, '#B5563F', 1.); caja((-2.15, 1.3, 1.7), (3.1, .1, 3.5), pa, None, 0); caja((2.15, 1.3, 1.7), (3.1, .1, 3.5), pa, None, 0); caja((0, 1.3, 2.85), (1.3, .1, 1.3), pa, None, 0); mc = tex('dark_paneled_wood', .9, '#8A5A3A'); [caja((s*.64, 1.25, 1.1), (.10, .18, 2.2), mc, None, .01) for s in (-1, 1)]; caja((0, 1.25, 2.22), (1.38, .18, .10), mc, None, .01)
    plano((0, -1.2, 0), 9, 8, tex('wood_floor', .7)).rotation_euler = (0, 0, 0); caja((0, 4.5, 2), (12, .1, 6), mat('nocheP', '#22386E', 1., emis=.5), None, 0); [bola((x, 4.3, z), .03, mat('estr', '#FFF2C8', .5, emis=4.), n=10) for x, z in ((-.5, 2.1), (.2, 2.5), (.7, 1.8), (-.15, 1.6))]; pu = caja((-1.02, .92, 1.08), (.06, .82, 2.1), mc, None, .01); bola((-.97, .60, 1.05), .035, metal('pomoP', '#D9B25A', .25)); plano((0, .2, .006), 1.5, .8, tex('wool_boucle', 2.2, '#3E6A70')).rotation_euler = (0, 0, 0)
    objeto('side_table_01', (1.35, .98, 0), 0, 1.2); objeto('ceramic_vase_02', (1.35, .98, .66), 0, 1.); G['key'] = luz((-2.0, -2.3, 2.9), (0, .3, 1.), 125, .5, '#FFCB94'); G['rell'] = luz((2.4, -2.6, 1.6), (0, .3, 1.), 24, 1.5, '#8FB0F0', sombra=False); G['contra'] = luz((0, 2.6, 2.6), (0, .2, 1.1), 90, .5, '#6F9CFF'); mundo('#2A2230', .35); return G
def boton():
    """el boton oficial de la risa"""
    g = vacio((0, 0, 0)); caja((0, 0, .22), (.46, .36, .44), tex('green_metal_rust', 1.5), g, .02); cil((0, 0, .45), .15, .03, metal('aroB', '#C9CED8', .3), g); b = vacio((0, 0, .47), g); cil((0, 0, .025), .12, .07, mat('botR', '#E0352B', .3), b); t = texto('JA', (0, -.01, .066), .10, mat('botT', '#FFF7E8', .6, emis=.3), b, .002, 0, r=(0, 0, 0)); return g, b
def ja_(c='#FFC94D', k=.26): return texto('JA', (0, 0, 0), k, mat('ja'+c, c, .4, emis=.25), None, .035, .010)
def corbata(c):
    o = esculpe('corb', lambda q: smin(elip(q, (0, 0, 0), (.035, .02, .03)), elip(q, (0, 0, -.11), (.048, .016, .10)), .02), (-.09, -.05, -.24), (.09, .05, .06), .007, mat('corbM', '#24407A', .7)); return o
def corb_en(o, c): o.matrix_world = c.M['cab']@Matrix.Translation((0, -.262, .115))@Matrix.Scale(.62, 4)@Matrix.Rotation(np.radians(12), 4, 'X')
# ---------- planos ----------
def _cara(D, t, n, tel, G, cara, v=1., lej=0.):
    n.posa(pos=(0, YS, ZS), **SOFJ, cab=(15, 0, 0), squash=resp(t), **TEC(t, v), cara=cara); _mano_tel(n, tel)
def pa1(D, w):
    """la cara exacta con la que se escribe jajajaja"""
    global C; C = Cam(48, 3.2, yc=930); G = salon(.55); n = nic(); tel = tel_(2.2); tl = luz((0, -.06, 1.06), (0, .5, 1.38), 1.1, .16, '#BFE0FF'); te = w('cara', .6)
    def f(t):
        _cara(D, t, n, tel, G, c_(dict(SERIO), t+1.2, 1, gz=-.55), 1. if t < te else .2); z = E(t, 0, D); C.pon((.42-.20*z, -1.75+.32*z, 1.20), (.0, .5, 1.10), t, 0, foco=2.2-.3*z)
    return f
def pa2(D, w):
    """en la pantalla: otro ja, por si se nota"""
    global C; C = Cam(50, 2., yc=940); G = salon(.5); G['key'].data.energy = 60; luz((-1.4, -2.2, 1.9), (0, 0, .8), 46, .5, '#FFD9B0'); g = vacio((0, 0, 1.1)); caja((0, 0, 0), (1.02, .09, 1.90), mat('movG', '#1B1B26', .3), g, .07); caja((0, -.047, 0), (.94, .01, 1.80), mat('panG', '#16323C', .6, emis=.55), g, .05); caja((0, -.054, .78), (.94, .01, .22), mat('cabG', '#24505C', .6, emis=.5), g, .0); cil((-.34, -.060, .77), .065, .008, mat('avaG', '#FFC94D', .6, emis=.5), g, rot=(90, 0, 0)); texto('Leo', (-.22, -.064, .775), .085, mat('txN', '#F2FBFF', .7, emis=.8), g, .001, 0, alin='LEFT'); pass_ = None; caja((-.16, -.055, .44), (.56, .012, .20), mat('bubA', '#FFFFFF', .7, emis=.5), g, .05); texto('he pisado un Lego', (-.16, -.066, .44), .058, mat('txB', '#26324A', .8), g, .001, 0)
    bu = caja((0, 0, 0), (1, .012, 1), mat('bubV', '#35B98A', .6, emis=.5), g, .0); tx = [texto('ja'*k, (.0, -.066, .10), .115, mat('txC', '#FFFFFF', .7, emis=.8), g, .001, 0) for k in (4, 5)]; dd = [esculpe('pulgar', lambda q: caps(q, (0, 0, 0), (0, 0, -.9), .115, .17), (-.25, -.25, -1.2), (.25, .25, .2), .02, mat('pielP', '#E9C39A', .6)) for _ in (0, 1)]; tj = w('ja', .5); tn = w('notara', .5); ho = w('otro', .8)
    def f(t):
        k = t > tj; b = pulso(t, tj-.03, .22); an = (.44+.115*(1 if k else 0))*(1+.10*b); bu.scale = (an*1.0, 1, .21*(1+.10*b)); bu.location = (.40-an/2, -.055, .10); [setattr(o, 'hide_render', (i == 1) != k) for i, o in enumerate(tx)]; [setattr(o.location, 'x', .40-an/2) for o in tx]
        for s, o in zip((-1, 1), dd): p = max(0, np.sin(17*t+(0 if s > 0 else 2.2)))*(t < ho) + (pulso(t, tj-.13, .24) if s > 0 else 0); o.location = (s*.27-.10*s*p, -.20+.07*p, .62+.06*p); o.rotation_euler = (np.radians(-14+6*p), np.radians(s*-16), 0)
        z = E(t, 0, D); C.pon((.12-.1*z, -2.95+.25*z, 1.20), (.0, 0, 1.13), t, golpe(t, tj, .006), foco=2.9-.25*z)
    return f
def pb1(D, w):
    """negociado de la risa: un funcionario, un boton y nula emocion"""
    global C; C = Cam(40, 2.6, yc=930); G = guardia(); [setattr(o, 'hide_render', True) for o in mesa_().g.children_recursive]; c = cer(1.15); g, b = boton(); g.location = (.36, .36, 0); cf = confeti(26, 7); J = [ja_(k=.20) for _ in range(3)]; T = [w('tranquilo', .7), w('mala', .5), w('solos', .8)]; tr = w('reímos', .6)
    def f(t):
        p = max(pulso(t, q-.10, .26) for q in T); b.location.z = .47-.035*p; c.posa(pos=(-.10, .42, .03), giro=10, squash=resp(t, 2)-.03*p, manoI=tuple(AS((.33, -.10, .40))*(1-p)+AS((.38, -.10, .335))*p+AS((0, 0, .10))*(1-p)), manoD=(-.31, -.05, .2), cara=c_(dict(open=0, w=.05, smile=-.05, lid=.45, low=.25, brol=2), t, 3, gx=.5*p, gz=-.3*p+.1))
        for i, (o, q) in enumerate(zip(J, T)): u = t-q; o.location = (.30+.10*(i-1), .30, .62+.70*u-.14*u*u); o.scale = (max(1e-3, E(u, 0, .12)*(1-E(u, 1.1, 1.5))),)*3; o.rotation_euler = (np.pi/2, np.radians(10*np.sin(3*u+i)), 0)
        lanza(cf, t, T[0], (.36, .30, .60), .35, .55); z = E(t, 0, D); C.pon((.35-.15*z, -2.15+.2*z, 1.05), (.08, .5, .72), t, 0, foco=2.6-.2*z)
    return f
def _banco(D, w, llena):
    global C; G = verde(); n = nic(); E_ = [extra_(i, 7000) for i in ((0, 1, 2, 4, 5) if llena else ())]; e, so = espia(); li = libreta(); pl = objeto('potted_plant_02', (1.02, -1.0, 0), 40, 1.35); return G, n, E_, e, so, li
SBAN = dict(hip=(0, 0, 0), pieI=(.11, -.36, .20), pieD=(-.11, -.36, .20)); ZB_ = .14
def pc1(D, w):
    """alguien escondido detras de una maceta apunta risas ajenas"""
    global C; G, n, E_, e, so, li = _banco(D, w, False); C = Cam(36, 2.8, yc=930); ta = w('apuntando', .4); tr = w('risas', .4)
    def f(t):
        k = E(t, .15, .5); n.posa(pos=(-.45, .66, ZB_), **SBAN, squash=resp(t), cab=(6, 0, 8*np.sin(.9*t)), manoI=(.16, -.28, .55), manoD=(-.16, -.28, .55), cara=c_(dict(open=0, w=.05, smile=.0, lid=.15), t, 1, gx=.4*np.sin(.9*t))); v = np.sin(26*t)*(t > ta); e.posa(pos=(.66, -.42, -.12-.5*(1-k)), giro=-38, **PIE, pecho=(8, 0, 0), cab=(6, 0, 34*pulso(t, tr+.3, 1.1)), squash=resp(t, 2), manoI=(.16, -.36, .72), manoD=(-.05+.012*v, -.42, .80), cara=c_(dict(open=0, w=.05, smile=.1, lid=.3, brol=-14), t, 4, gx=-.5*(1-E(t, ta-.1, ta+.05)), gz=-.5*E(t, ta-.1, ta+.05))); _somb(so, e); q = e.mano('I', .05, .04); suelta(li, tuple(AS(q)+(-.06, -.03, .10)), (-28, 0, 142), .9); z = E(t, 0, D); C.pon((.10+.1*z, -3.25+.2*z, 1.25), (.10, .2, .92), t, 0, foco=2.9-.2*z)
    return f
def pc2(D, w):
    """el mismo banco, treinta veces mas lleno de risa"""
    global C; G, n, E_, e, so, li = _banco(D, w, True); C = Cam(36, 3.2, yc=930); t3 = w('treinta', .2); tg = w('gente', .3); ts = w('solas', .5); X = (-1.12, .12, -.75, .62, 1.10); Y = (.66, .66, 1.18, 1.18, .66); ma = Digital((-.62, 1.44, 1.92), 0, 2.1, ('x1', 'x30'), '#FFC24B', True); ma.g.rotation_euler = (0, 0, 0)
    def f(t):
        ma.pon('x30' if t > t3 else 'x1'); m = E(t, tg-.5, tg-.2)*1.; u0 = t-t3; p, ca = reir(t, 0, 1.); ca0 = c_(dict(open=0, w=.05, smile=.05, lid=.15), t, 1); k = E(u0, .25, .5)
        n.posa(pos=(-.45, .66, ZB_), **{**SBAN, 'hip': (0, 0, p['hip'][2]*k)}, squash=1+(p['squash']-1)*k, pecho=tuple(AS(p['pecho'])*k), cab=tuple(AS(p['cab'])*k), manoI=(.16, -.28, .55), manoD=(-.16, -.28, .55), cara=ca if k > .5 else ca0)
        for i, h in enumerate(E_):
            u = u0-.09*i; r = R(u, .05, .26, 1.4); q, cc = reir(t, i+1, 1.); al = ZB_ if i in (0, 1, 4) else .10; sb = SBAN if i in (0, 1, 4) else dict(PIE, hip=(0, 0, 0)); h.posa(pos=(X[i], Y[i], al-2.1*(1-min(1, max(0, r)))+.05*max(0, r-1)), **{**sb, 'hip': tuple(AS(sb['hip'])+(0, 0, q['hip'][2]))}, squash=q['squash'], pecho=q['pecho'], cab=q['cab'], manoI=(.18, -.26, .58), manoD=(-.18, -.26, .58), cara=cc)
        e.posa(pos=(0, -30, 0), giro=168, **PIE, squash=1, cab=(0, 0, 20*np.sin(3*t)), cara=dict(SERIO)); _somb(so, e); suelta(li, (0, -30, 0)); z = E(t, 0, D); C.pon((-.02, -3.55-.25*E(t, t3-.1, t3+.4), 1.35), (0, .3, .98), t, golpe(t, t3+.1, .012), foco=3.9)
    return f
def pd1(D, w):
    """la libreta: chistes, cero"""
    global C; C = Cam(46, 2.4, yc=920); G = verde(); e, so = espia(); li = libreta('CHISTES'); m = mat('boli', '#D9302A', .6, emis=.1); xs = [caja((0, -.030, -.02), (.016, .004, .30), m, li, 0, (0, s*52, 0)) for s in (-1, 1)]; tc = w('chiste', .5); te = w('esto', .6); li2 = None
    def f(t):
        k = E(t, tc-.5, tc-.25); [setattr(o, 'scale', (1, 1, max(1e-3, E(t, tc-.05+.16*i, tc+.07+.16*i)))) for i, o in enumerate(xs)]; g = E(t, te-.35, te-.1); e.posa(pos=(0, .30, 0), giro=-10+26*g, squash=resp(t), **PIE, cab=(5*pulso(t, te, .25), 0, 16*g), manoI=(.10, -.44, .74), manoD=(-.16, -.42, .74), cara=c_(dic(dict(open=0, w=.05, smile=-.15, brol=-10, lid=.2, bz=.3), dict(open=0, w=.045, smile=-.3, bz=1., pup=.8), g), t, 4, gx=.9*g, gz=-.7*(1-g))); _somb(so, e); q = (AS(e.mano('I', .05))+AS(e.mano('D', .05)))/2; suelta(li, tuple(q+(-.0, -.11, .12)), (-16, 0, 6*np.sin(t)), 1.25); z = E(t, 0, D); C.pon((-.1+.1*z, -2.20+.2*z, 1.15), (0, .2, 1.04), t, 0, foco=2.35-.2*z)
    return f
def _adios(D, w, t_risa, mir, frase):
    G = portal(); n = nic(); H = [extra_(i, 8000) for i in (1, 2, 5)]; P = ((.70, .30, -46), (.62, 1.05, -30), (-.72, .34, 48))
    def g(t):
        k = E(t, t_risa, t_risa+.12); n.posa(pos=(.02, .62, 0), giro=mir, squash=resp(t), **PIE, cab=(0, 0, 10*np.sin(2*t)), manoI=(.30, -.16, .50), manoD=(-.44, -.10, 1.05+.05*np.sin(9*t)) if frase else (-.28, -.10, .48), dedD=(0, -.1, 1), palD=(0, -1, 0), cara=c_(dict(SERIO, open=parla(t, .02, t_risa-.1), lid=.25), t, 1))
        for i, (h, (x, y, a)) in enumerate(zip(H, P)):
            q, cc = reir(t, i, 1.25); h.posa(pos=(x, y, 0), giro=a, **{**PIE, 'hip': tuple(AS(q['hip'])*k)}, squash=1+(q['squash']-1)*k, pecho=tuple(AS(q['pecho'])*k+(14*k*(i == 0), 0, 0)), cab=tuple(AS(q['cab'])*k), manoI=(.14, -.24, .62) if k > .5 else (.26, -.10, .48), manoD=(-.14, -.24, .58) if k > .5 else (-.26, -.10, .48), cara=cc if k > .5 else c_(dict(open=0, w=.06, smile=.4), t, i+2))
    return g
def pd2(D, w):
    """bueno, pues me voy a ir yendo"""
    global C; tr = w('risas', .0); g = _adios(D, w, tr-.12, 8, False); C = Cam(38, 2.8, yc=930)
    def f(t): g(t); z = E(t, 0, D); C.pon((.0, -3.35+.2*z, 1.25), (.05, .4, 1.02), t, golpe(t, tr-.1, .012), foco=3.8-.2*z)
    return f
def pd3(D, w):
    """nos vemos, eh"""
    global C; tr = w('risas', .0); g = _adios(D, w, tr-.12, -6, True); C = Cam(48, 2.4, yc=930)
    def f(t): g(t); z = E(t, 0, D); C.pon((-.85+.2*z, -2.95+.1*z, 1.15), (.10, .45, 1.04), t, golpe(t, tr-.1, .014), foco=3.55)
    return f
def pd4(D, w):
    """zoom de culebron a una frase que no tenia ninguna gracia"""
    global C; C = Cam(50, 2.4, yc=930); G = portal(); n = nic(); G['key'].data.energy = 60; G['rell'].data.energy = 6; lz = luz((.3, -1.6, 2.7), (0, .5, 1.1), 120, .25, '#FFF0D8'); T = [w('cabeza', .2), w('ninguna', .2), w('gracia', .3)]
    def f(t):
        j = sum(E(t, q-.05, q+.07) for q in T); n.posa(pos=(0, .55, 0), squash=resp(t), **PIE, cab=(0, 0, 0), manoI=(.28, -.08, .46), manoD=(-.28, -.08, .46), cara=c_(dict(SERIO, brol=-4*j, lid=.28), t if t < T[2] else .3, 1, gx=.8*pulso(t, T[2]+.25, .5))); C.pon((.0, -2.55+.50*j, 1.14), (0, .5, 1.10+.03*j), t, sum(golpe(t, q, .008) for q in T), foco=3.0-.50*j)
    return f
def pe1(D, w):
    """dos cabezas, dos funcionarios y un puente de letras"""
    global C; C = Cam(34, 3., yc=930); G = guardia(); objeto('modular_industrial_pipes_01', (-1.6, 1.32, 1.3), 0, 1.); a = cer(1.05); b = cer(1.05); b.obj.data.materials[0] = mat('carneB', '#8FC6D8', .62); J = [texto(s, (0, 0, 0), .34, mat('puente', '#FFC94D', .4, emis=.35), None, .05, .012) for s in 'JAJAJA']; tg = w('gracioso', .5); tc = w('estoy', .3); tt_ = w('contigo', .5); lz = luz((0, -.6, 1.9), (0, .5, .5), 0, .5, '#FFC27A')
    def f(t):
        k = E(t, tc-.05, tt_); h = R(t, tt_-.02, .25, 1.4); d = .60-.30*k; s = np.sin(2*np.pi*3*t)*(0 < k < 1); lz.data.energy = 60*h
        for c, sg in ((a, -1), (b, 1)): c.posa(pos=(sg*d, .55, .03+.03*abs(s)), giro=-sg*(34+22*k), squash=resp(t, sg)+.03*pulso(t, tt_, .25), manoI=tuple(AS((.31, -.05, .2))*(1-k)+AS((.24, -.34, .34))*k), manoD=tuple(AS((-.31, -.05, .2))*(1-k)+AS((-.24, -.34, .34))*k), cara=c_(dic(dict(open=0, w=.05, smile=.0, bz=.3), dict(FELIZ) if h < .6 else dict(SONRIE, lid=1.), k), t if h < .5 else 0., 3+sg, gz=.5*(1-k)*(t < tg)))
        for i, o in enumerate(J): q = R(t, .12+.10*i, .28, 1.5)*(1-.0*k); ar = (i-2.5)/2.5; o.location = (ar*.62*(1-.30*h), .50, 1.02+.16*(1-ar*ar)+.10*h+.02*np.sin(5*t+i)); o.rotation_euler = (np.pi/2, np.radians(13*ar), 0); o.scale = (max(1e-3, q),)*3
        z = E(t, 0, D); C.pon((0, -2.75+.45*z, 1.10), (0, .5, .74), t, 0, foco=3.3-.45*z)
    return f
def _sofa2(D, w, dos):
    G = salon(1. if not dos else 0., 0. if not dos else 1.); n = nic(); e = extra_(1) if dos else None; tel = tel_(2.0); tl = luz((0, -.06, 1.06), (0, .5, 1.38), .9, .16, '#BFE0FF', sombra=False); return G, n, e, tel, tl
def pf1(D, w):
    """solo: aire por la nariz y gracias"""
    global C; G, n, e, tel, tl = _sofa2(D, w, False); C = Cam(42, 2.8, yc=930); ts = w('soplar', .5); m = mat('aire', '#DCEBFF', 1., emis=.25); P = [bola((0, 0, 0), .5, m, n=14) for _ in range(6)]
    def f(t):
        b = pulso(t, ts-.05, .28); n.posa(pos=(-.42, YS, ZS), **SOFJ, cab=(15-5*b, 0, 0), squash=resp(t)+.018*b, **TEC(t, 0), cara=c_(dict(SERIO, smile=-.05+.35*b, lid=.34+.2*b), t, 1, gz=-.55)); _mano_tel(n, tel); tl.location = (-.42, -.06, 1.06); p = n.M['cab']@Vector((0, -.40, 1.10))
        for i, o in enumerate(P): u = t-ts-.03*(i//2); s = 1 if i % 2 else -1; r = .030*E(u, 0, .1)*(1-E(u, .25, .5)); o.location = (p[0]+s*(.03+.22*u), p[1]-.28*u, p[2]-.10*u); o.scale = (max(1e-3, r),)*3
        z = E(t, 0, D); C.pon((.05, -2.75+.15*z, 1.20), (-.05, .5, .98), t, 0, foco=3.0)
    return f
def pf2(D, w):
    """mismo video, mismo sofa, con alguien al lado"""
    global C; G, n, e, tel, tl = _sofa2(D, w, True); C = Cam(42, 2.8, yc=930); tl.data.energy = .4; m = mat('lagr', '#9FD8FF', .1, emis=.2); L_ = [bola((0, 0, 0), .5, m, n=12) for _ in range(6)]
    def f(t):
        for i, (h, x, g) in enumerate(((n, -.42, 10), (e, .42, -10))):
            q, cc = reir(t, i, 1.5); q = dict(q); hp = q.pop('hip'); h.posa(pos=(x, YS, ZS), giro=g, **{**SOFJ, 'hip': (0, 0, 1.6*hp[2])}, **q, manoI=(.14, -.30, .62) if i else (.10, -.40, .76), manoD=(-.30, -.28, .58+.08*abs(np.sin(9*t))) if i else (-.10, -.40, .76), cara=cc)
        _mano_tel(n, tel)
        for i, o in enumerate(L_): h = (n, e)[i % 2]; s = 1 if i < 3 else -1; u = (t*1.5+i*.37) % 1; p = h.M['cab']@Vector((s*.27, -.24, 1.12)); o.location = (p[0]+s*.35*u, p[1]-.1*u, p[2]+.35*u-1.1*u*u); o.scale = (.017, .017, .024)
        z = E(t, 0, D); C.pon((.05, -2.75+.15*z, 1.20), (0, .5, .98), t, .004*abs(np.sin(9*t)), foco=3.0)
    return f
def pg1(D, w):
    """en vez de mandarlo, llama"""
    global C; C = Cam(46, 2.6, yc=930); G = salon(.9); n = nic(); tel = tel_(1.8); tl = luz((0, -.06, 1.06), (0, .5, 1.38), 1.0, .16, '#BFE0FF'); ca = luz((1.7, -1.5, 2.1), (0, .5, 1.1), 0, .45, '#FFB46B'); tm = w('mentira', .6); tf = w('faltaba', .5); tp = w('persona', .4)
    def f(t):
        k = E(t, tm-.1, tm+.25); r = E(t, tf+.35, tf+.65); q, cc = reir(t, 0, .8); ca.data.energy = 130*E(t, tf-.1, tp+.3); tl.data.energy = 1.0*(1-k); oj = dict(manoD=(-.335, -.14, 1.10), dedD=(.1, -.1, 1), palD=(1, 0, 0)); tc = TEC(t, 0); md = AS(tc['manoD'])*(1-k)+AS(oj['manoD'])*k
        n.posa(pos=(0, YS, ZS), **{**SOFJ, 'hip': (0, 0, q['hip'][2]*r)}, squash=1+(q['squash']-1)*r, pecho=tuple(AS(q['pecho'])*r), cab=tuple(AS((14, 0, 0))*(1-k)+AS((0, -6, 8))*k+AS(q['cab'])*r*.8), manoI=tuple(AS(tc['manoI'])*(1-k)+AS((.17, -.28, .58))*k), manoD=tuple(md), dedD=oj['dedD'] if k > .5 else tc['dedD'], palD=oj['palD'] if k > .5 else tc['palD'], cara=cc if r > .5 else c_(dic(dict(SERIO), dict(open=0, w=.06, smile=.55, bz=.4), k), t, 1, gz=-.5*(1-k), gx=.3*k))
        a = _pt(n, k); suelta(tel, a[0], a[1], 1.35); z = E(t, 0, D); C.pon((.34-.2*z, -2.15+.15*z, 1.22), (0, .5, 1.06), t, 0, foco=2.6-.15*z)
    return f
def _pt(n, k):
    a = (AS(n.mano('D', .08, .05))+AS(n.mano('I', .08, .05)))/2+(0, -.01, .07); b = AS(n.mano('D', .06, .02))+(.02, -.02, .07); p = a*(1-k)+b*k; return tuple(p), (-22*(1-k)+8*k, 0, 180*(1-k)+80*k)
def pg2(D, w):
    """ponle otro, por si acaso"""
    global C; C = Cam(46, 2.2, yc=920); G = guardia(); [setattr(o, 'hide_render', True) for o in mesa_().g.children_recursive]; G['key'].data.energy = 135; c = cer(1.15); g, b = boton(); g.location = (.38, .26, 0); J = ja_('#FFC94D', .24); to = w('otro', .6); tj = w('ja', .4, ) ; ta = w('acaso', .5)
    def f(t):
        p = pulso(t, tj-.10, .30); m = E(t, to-.3, to); b.location.z = .47-.035*p; c.posa(pos=(-.10, .34, .03), giro=6, squash=resp(t, 2)-.04*p, cuerpo=(8*m*(1-E(t, ta, ta+.3)), 0, 0), manoI=tuple(AS((.33, -.10, .48-.14*p))), manoD=tuple(AS((-.31, -.05, .2))*(1-m)+AS((-.16, -.40, .36))*m), cara=c_(dict(open=parla(t, 0, to+.5)+parla(t, ta-.9, ta+.15), w=.06, smile=.35, lid=.30, low=.3, brol=-6), t, 3, gx=.8*pulso(t, tj-.1, .5), guino=E(t, ta+.3, ta+.42)))
        u = t-tj; J.location = (.36, .20, .62+.75*E(u, 0, .9)); J.scale = (max(1e-3, R(u, 0, .22, 1.6)*(1-E(u, 1.5, 1.8))),)*3; J.rotation_euler = (np.pi/2, np.radians(8*np.sin(4*u)), 0); z = E(t, 0, D); C.pon((.12, -1.95+.25*z, 1.0), (.06, .4, .74), t, golpe(t, tj, .008), foco=2.3-.25*z)
    return f
