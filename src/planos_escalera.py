"""La escalera que esta parada. Metro de noche, laboratorio con plataforma y sala de mandos de Cerebrito."""
from planos_alarma import *
ZONA = {}
HU, AL = .42, .20        # huella y alto de cada escalon
class Escalera:
    """escalera mecanica de perfil: sube hacia +x. mueve(u) = escalones recorridos"""
    def __init__(s, n=12, x=0., y0=-.10, y1=.95, mano=True):
        s.x, s.n = x, n; s.g = []; me = metal('pelda', '#7E8794', .38); am = mat('borde', '#FFC400', .5); ac = metal('acero', '#A8B0BC', .28); y = (y0+y1)/2; an = y1-y0; s.y = y
        for i in range(n):
            g = vacio((0, y, 0)); caja((HU/2, 0, -.30), (HU-.006, an, .60), me, g, .004); [caja((.03+.036*k, 0, .004), (.016, an-.03, .012), me, g, 0) for k in range(11)]; caja((.012, 0, .006), (.026, an, .014), am, g, .003); s.g.append(g)
        caja((x-1.1, y, -.03), (2.2, an+.5, .06), ac, None, .004); [caja((x-.08-.09*k, y, .004), (.03, an, .008), me, None, 0) for k in range(8)]
        pv = mat('vidrioB', '#9FD0D8', .1); b = bs(pv); b.inputs['Alpha'].default_value = .22; go = mat('goma', '#15171C', .55); L_ = 4.4; an_ = np.arctan2(AL, HU)
        lad = ((y1+.07, 1),)+(((y0-.07, 0),) if mano else ())
        for yy, _ in lad:
            P = redondea([(x-1.15, yy, .08), (x-1.15, yy, .86), (x+.75, yy, .86), (x+.75+L_, yy, .86+L_*AL/HU)], .30, 9); tubo3(P, .045, go); Q = redondea([(x-1.15, yy, .05), (x+.75, yy, .05), (x+.75+L_, yy, .05+L_*AL/HU)], .2); tubo3(Q, .07, ac)
            me_ = bpy.data.meshes.new('vid'); me_.from_pydata([(x-1.1, yy, .08), (x+.75, yy, .08), (x+.75+L_, yy, .08+L_*AL/HU), (x+.75+L_, yy, .84+L_*AL/HU), (x+.75, yy, .84), (x-1.1, yy, .84)], [], [(0, 1, 4, 5), (1, 2, 3, 4)]); o = enl(bpy.data.objects.new('vid', me_)); me_.materials.append(pv)
        s.mueve(0)
    def alto(s, u):
        """altura de la huella del escalon que esta a u escalones del principio"""
        q = np.clip(u-1.0, 0, None); return AL*(q if u > 2 else (q*q/2 if u > 1 else 0))
    def mueve(s, u):
        for i, g in enumerate(s.g): k = (i+u) % s.n; g.location = (s.x+k*HU, s.y, s.alto(k))
def metro(luz_=1., mano=True):
    apaga_todo(); G = {}; az = tex('long_white_tiles', .8, '#2F7F86'); su = tex('square_tiles_02', .6, '#8A9094'); b = next(q for q in su.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); [su.node_tree.links.remove(l) for l in list(b.inputs['Roughness'].links)]; b.inputs['Roughness'].default_value = .12
    caja((0, 1.55, 2), (14, .1, 4.4), az, None, 0); caja((0, 1.48, 1.95), (14, .03, .10), mat('franja', '#FFC94D', .5), None, .004); plano((0, -1.5, -.005), 16, 9, su).rotation_euler = (0, 0, 0)
    for x, c, t in ((-3.3, '#E4572E', 'FIN\nDEL MES'), (-1.35, '#F2C14E', 'LUNES\nOTRA VEZ')): caja((x, 1.47, 1.12), (.95, .05, 1.25), metal('marcoP', '#4A4F58', .4), None, .01); caja((x, 1.44, 1.12), (.85, .02, 1.15), mat('pos'+c, c, .6, emis=.25), None, 0); texto(t, (x, 1.425, 1.15), .17, mat('posT', '#FFF7E8', .6, emis=.4), None, .002, 0)
    for x in (-4, -1.2, 1.6, 4.4): caja((x, .9, 3.25), (1.7, .16, .08), mat('tuboL', '#FFF2D8', .5, emis=8.), None, .02)
    G['key'] = luz((-2.2, -2.4, 3.0), (0, .4, .8), 130*luz_, .6, '#FFD9A8'); G['rell'] = luz((2.6, -2.8, 1.5), (0, .4, .8), 24, 1.5, '#6FB0E8', sombra=False); G['contra'] = luz((1.4, 1.35, 2.7), (-.2, .2, .9), 60, .4, '#7FE0E0'); mundo('#16303A', .35); G['e'] = Escalera(mano=mano); return G
def aviso(txt='AVERIADA'):
    g = vacio((0, 0, 0)); am = mat('avA', '#FFC400', .5); me = bpy.data.meshes.new('pie'); [caja((0, s*.13, .36), (.50, .025, .78), am, g, .02, (s*17, 0, 0)) for s in (-1, 1)]; caja((0, -.152, .42), (.44, .01, .30), mat('avN', '#1B1B22', .7), g, .008, (-17, 0, 0)); t = texto(txt, (0, -.160, .42), .082, mat('avT', '#FFC400', .7, emis=.4), g, .002, 0); t.rotation_euler = (np.radians(73), 0, 0); return g
def cinta(x, y0=-.17, y1=1.02):
    m = mat('cinR', '#E0352B', .5); [caja((x, y0+(y1-y0)*(i+.5)/10, .62), (.01, (y1-y0)/10, .07), m if i % 2 else mat('cinB', '#FFF7E8', .5), None, 0) for i in range(10)]
def vasito():
    g = vacio((0, 0, 0)); torno((0, 0, 0), [(0, 0), (.046, 0), (.062, .15), (.056, .15), (.042, .01), (0, .01)], mat('vasoC', '#F4EAD8', .7), g); torno((0, 0, .04), [(.0525, 0), (.058, .065)], mat('faja', '#8A5A36', .8), g); return g
def andar(t, v=2.0):
    s = np.sin(2*np.pi*v*t/2); c_2 = np.cos(2*np.pi*v*t/2); return dict(pieI=(.09, -.20*s, .07*max(0, c_2)), pieD=(-.09, .20*s, .07*max(0, -c_2)), hip=(0, 0, .015*abs(c_2)-.02), hipr=(3, 0, 6*s))
def de_lado(a=0., r=90): return rot('Z', r)@rot('X', a)
class Cafe:
    """chorro de cafe que sale volando: gotas que se estiran"""
    def __init__(s, n=46):
        r = np.random.default_rng(9); m = mat('cafeL', '#3B1D0E', .12); s.o = [bola((0, 0, 0), .5, m, n=14) for _ in range(n)]; s.v = np.stack([r.normal(1.5, .45, n), r.normal(-.05, .22, n), r.normal(2.1, .5, n)], 1); s.r = r.uniform(.020, .062, n); s.d = r.uniform(0, .05, n)
    def pon(s, p, u):
        for o, v, r, d in zip(s.o, s.v, s.r, s.d): q = max(0, u-d); o.location = (p[0]+v[0]*q, p[1]+v[1]*q, max(.01, p[2]+v[2]*q-4.9*q*q)); k = r if u > d else 1e-3; o.scale = (k*1.5, k, k) if o.location[2] > .02 else (k*2.2, k*2.2, k*.3)
# ---------- planos ----------
def pa1(D, w):
    """zapatos muy dignos camino de una escalera con cinta"""
    global C; C = Cam(38, 2.4, yc=900); G = metro(); cinta(-.30, -.3, 1.1); av = aviso(); suelta(av, (-.62, -.42, 0), (0, 0, -14), 1.05); n = nic(); va = vasito()
    def f(t):
        k = t/D; x = -2.55+1.45*k; n.posa(pos=(x, .38, 0), incl=de_lado(0), **andar(t, 2.1), manoI=(.20, -.34, .74), manoD=(-.25, .10*np.sin(6.6*t), .46), cara=c_(dict(SONRIE, lid=.28, bz=.5), t, 1)); suelta(va, tuple(n.M['manI']@Vector((.33, -.05, .33))), (0, 0, 0), 1.1); z = E(t, 0, D); C.pon((-2.45+1.45*z, -2.55-.15*z, .34+.55*z), (-2.05+1.30*z, .4, .66+.10*z), t, 0, foco=2.75)
    return f
def pa2(D, w):
    """lo lee, lo entiende, le da igual"""
    global C; C = Cam(44, 2.4, yc=920); G = metro(); av = aviso(); suelta(av, (-.27, -.30, 0), (0, 0, -8), .95); n = nic(); va = vasito(); tc = w('cartel', .3); tv = w('viendo', .8)
    def f(t):
        k = E(t, tc-.15, tc+.1); v = E(t, tv-.2, tv+.05); n.posa(pos=(-.92, .38, 0), giro=42-30*v, squash=resp(t)-.03*pulso(t, tc+.15, .3), **PIE, cab=(10*k*(1-v)+6*pulso(t, tc+.15, .3), 0, 14*(1-v)), manoI=(.20, -.34, .76), manoD=(-.25, -.08, .46), cara=c_(dic(dict(open=0, w=.05, smile=.1, bz=.2, lid=.15), dict(SONRIE, lid=.25, brol=-8), v), t, 1, gx=.5*(1-v), gz=-.6*(1-v))); suelta(va, tuple(n.M['manI']@Vector((.33, -.05, .33))), (0, 0, 0), 1.1); z = E(t, 0, D); C.pon((-.34, -2.60+.25*z, 1.05), (-.58, .2, .80), t, golpe(t, tc, .006), foco=2.75-.25*z)
    return f
def _tropiezo(n, t, t0, x, y=.38, fuerte=1.):
    """el cuerpo se va hacia delante en el primer escalon; devuelve el angulo"""
    u = t-t0; a = 0 if u < 0 else (44*fuerte*np.exp(-2.2*max(0, u-.22))*E(u, 0, .22)*(1-.0*u)-7*golpe(t, t0+.9, 1, 4)); return a
def pa3(D, w):
    """pisa y la fisica se rie de el"""
    global C; C = Cam(36, 2.8, yc=920); G = metro(mano=False); n = nic(); va = vasito(); cf = Cafe(); t0 = w('escalón', .55); te = w('esto', .9)
    def tl(t): return t if t < t0+.10 else t0+.10+(t-t0-.10)*.42        # camara lenta al perder el equilibrio
    def f(t):
        s = tl(t); u = s-t0; k = min(1, t/max(.1, t0)); x = -1.15+1.12*k+(.55*E(u, 0, .5) if u > 0 else 0); a = 46*E(u, 0, .30) if u > 0 else 0; n.posa(pos=(x, .38, 0+.02*pulso(s, t0, .3)), incl=de_lado(a), **(andar(t, 2.1) if u < 0 else dict(pieI=(.09, -.30, .10), pieD=(-.09, .26+.10*E(u, 0, .4), .10+.20*E(u, 0, .4)), hip=(0, 0, -.03))), manoI=tuple(AS((.20, -.34, .76))*(1-E(u, 0, .2))+AS((.34, -.52, 1.16))*E(u, 0, .2)), manoD=tuple(AS((-.25, 0, .46))*(1-E(u, 0, .2))+AS((-.50, .18, 1.0))*E(u, 0, .2)), cara=c_(dic(dict(SONRIE, lid=.25), dict(SUSTO, open=.10, w=.08), E(u, 0, .12)), .3, 1))
        p = np.array(n.M['manI']@Vector((.33, -.05, .33))); f.p0 = getattr(f, 'p0', None); q = E(u, .06, .10); p1 = np.array((x+.42, .25, 1.28)); v = max(0, u-.08); suelta(va, tuple(p*(1-q)+(p1+np.array((1.35*v, -.1*v, 1.3*v-4.9*v*v)))*q), (0, 0, 0) if u < .08 else (0, 260*v, 40*v), 1.1); cf.pon(tuple(p1), v); cx = -.70+1.45*E(t, .1, t0+1.3); C.pon((cx-.15, -2.95+.2*E(t, t0, D), .95), (cx, .35, .88), t, golpe(t, t0, .018), foco=3.05-.3*E(t, t0, D))
    return f
def pa4(D, w):
    """la mirada: el escalon sabe lo que ha hecho"""
    global C; C = Cam(50, 2.4, yc=900); G = metro(mano=False); n = nic(); va = vasito(); te = w('escalón', .85); tc = w('culpa', .55); m = mat('mancha', '#4A2716', .8); [caja((.0, 0, 0), (.001, .001, .001), m, None, 0)]
    def f(t):
        k = E(t, .15, .50); n.posa(pos=(.34, .38, .0), giro=78-150*k*.62, squash=resp(t), **PIE, cab=(14*k, 0, -34*k), manoI=(.26, -.22, .56), manoD=(-.25, -.05, .46), cara=c_(dic(dict(SUSTO), dict(open=0, w=.05, smile=-.6, brol=-24, lid=.32, low=.3), k), t, 1, gx=-.75*k, gz=-.75*k)); suelta(va, tuple(n.M['manI']@Vector((.33, -.05, .31))), (0, 150, 0), 1.1); z = E(t, 0, D); C.pon((.20-.1*z, -2.35+.35*z, 1.05), (.34, .35, .98), t, golpe(t, te, .004), foco=2.7-.35*z)
    return f
# ---------- laboratorio de la plataforma ----------
def labp():
    apaga_todo(); G = {}; caja((0, 1.55, 2), (14, .1, 4.4), tex('painted_concrete', .7, '#C98A5A'), None, 0); caja((0, 1.49, .5), (14, .03, 1.0), tex('long_white_tiles', .9, '#E8DCC4'), None, 0); plano((0, -1.5, 0), 16, 9, tex('old_wood_floor', .6)).rotation_euler = (0, 0, 0); ac = metal('rail', '#8A93A8', .35); [caja((.4, y, .03), (4.4, .05, .06), ac, None, .005) for y in (.05, .70)]
    p = vacio((0, .38, 0)); caja((0, 0, .09), (.95, .86, .08), tex('blue_metal_plate', 1.2), p, .01); caja((0, 0, .135), (.90, .80, .012), mat('antides', '#20242C', .95), p, .003); [cil((x, y, .05), .045, .05, ac, p, rot=(90, 0, 0)) for x in (-.35, .35) for y in (-.33, .33)]; G['p'] = p
    objeto('drawer_cabinet', (-2.1, 1.25, 0), 0, 1.); objeto('vintage_radio_transceiver', (1.75, 1.15, .69), 0, 1.); objeto('side_table_01', (1.75, 1.15, 0), 0, 1.25); G['reloj'] = objeto('wall_clock', (-.6, 1.5, 2.1), 0, 1.5)
    s = vacio((.55, 1.46, 1.62)); caja((0, 0, 0), (1.05, .06, .40), mat('cajaS', '#1B1B22', .6), s, .02); G['on'] = texto('EN MARCHA', (0, -.035, 0), .145, mat('letV', '#4DF08A', .5, emis=3.5), s, .004, 0); G['off'] = texto('PARADA', (0, -.035, 0), .19, mat('letR', '#FF4A3A', .5, emis=3.5), s, .004, 0)
    G['key'] = luz((-2.1, -2.3, 3.0), (0, .4, .8), 125, .6, '#FFDDB0'); G['rell'] = luz((2.6, -2.6, 1.5), (0, .4, .8), 24, 1.5, '#8FB8F0', sombra=False); G['contra'] = luz((1.2, 1.35, 2.8), (0, .3, .9), 50, .4, '#FFC98A'); mundo('#3A2E2A', .35); return G
def enciende(G, v): G['on'].hide_render = not v; G['off'].hide_render = bool(v)
def casco():
    f = lambda q: smax(np.abs(elip(q, (0, 0, 0), (.415, .375, .37)))-.014, -(q[..., 2]-.06), .02); o = esculpe('casco', f, (-.46, -.42, -.05), (.46, .42, .42), .014, mat('cascoM', '#E4572E', .35)); return o
def _plat(D, w, modo):
    global C; C = Cam(36, 2.8, yc=920); G = labp(); n = nic(pelo=False); n.pelo.hide_render = True; ca = casco(); return G, n, ca
def _casco(ca, n): ca.matrix_world = n.M['cab']@Matrix.Translation((0, .015, 1.27))
def _viaje(G, n, ca, t, T0, Tv, chulo, cara):
    """un viaje: entra por la izquierda, sube a la plataforma en marcha y sale"""
    u = (t-T0)/Tv; x = -1.10+2.27*u; d = .5*np.sin(0); G['p'].location.x = float(-.35+.80*np.clip((u-.35)/.4, 0, 1)); on = .33 < u < .80; xn = G['p'].location.x if on else (x if u < .33 else G['p'].location.x+(u-.8)*3.2); k = E(u, .30, .40)*(1-E(u, .74, .82)); a = (26*(1-chulo)*np.sin(np.pi*np.clip((u-.33)/.2, 0, 1))-10*chulo*k)
    n.posa(pos=(xn, .38, .14*k), incl=de_lado(a, 70), **(andar(t, 2.6) if not on else dict(pieI=(.09, -.14, 0), pieD=(-.09, .12, 0))), manoI=(.30, -.10, .50) if chulo < .5 else (.24, -.16, .50), manoD=(-.44, .0, .8) if (chulo < .5 and on) else (-.27, -.06, .48), cara=cara); _casco(ca, n)
def pb1(D, w):
    G, n, ca = _plat(D, w, 0); tp = w('plataforma', .5)
    def f(t): enciende(G, True); _viaje(G, n, ca, t, .15, D-.05, .1, c_(dic(dict(open=0, w=.05, smile=-.1, bz=.5), dict(SUSTO), E(t, D*.35, D*.42)*(1-E(t, D*.7, D*.8))), t, 1)); manecillas(G['reloj'], 3, 10, 0, MUR); C.pon((0, -3.75, 1.10), (0, .4, .95), t, 0, foco=4.15)
    return f
def pb2(D, w):
    """cada vez mas chulo; mismo encuadre"""
    G, n, ca = _plat(D, w, 0); T = D/2
    def f(t): i = min(1, int(t/T)); enciende(G, True); _viaje(G, n, ca, t, i*T, T, .6+.4*i, c_(dict(open=0, w=.07, smile=.7+.4*i, brol=-10*i, lid=.25+.2*i), t, 1)); manecillas(G['reloj'], 3, 25+20*i, 0, MUR); C.pon((0, -3.75, 1.10), (0, .4, .95), t, 0, foco=4.15)
    return f
def pb3(D, w):
    G, n, ca = _plat(D, w, 0); ta = w('apagaban', .25); tp = w('parada', .6); td = w('puedes', .8)
    def f(t):
        v = t < ta; enciende(G, v or (t < ta+.35 and int(t*18) % 2)); G['p'].location.x = -.35; k = E(t, tp-.1, tp+.1); n.posa(pos=(-.90, .38, 0), giro=62-20*k*(1-E(t, td, td+.2)), squash=resp(t), **PIE, cab=(8*pulso(t, tp+.15, .3)+8*pulso(t, tp+.5, .3)-8, 0, 0), manoI=(.28, -.12, .48), manoD=(-.28, -.12, .48), cara=c_(dict(open=0, w=.06, smile=.55, lid=.42, brol=-6), t, 1, gz=.45*(1-k), gx=.4)); _casco(ca, n); manecillas(G['reloj'], 4, 5, 0, MUR); C.pon((-.22, -3.25+.15*t/D, 1.10), (-.22, .4, .95), t, 0, foco=3.65)
    return f
def pb4(D, w):
    G, n, ca = _plat(D, w, 0); t0 = w('pisarla', .25); ti = w('igual', .9)
    def f(t):
        enciende(G, False); G['p'].location.x = -.35; u = t-t0; k = min(1, t/max(t0, .05)); a = 78*E(u, 0, .42); x = -1.0+.42*k+(.02*E(u, 0, .45)); h = .14*E(u, -.05, .03)*(1-E(u, .25, .42)); b = golpe(t, t0+.42, .05, 8); n.posa(pos=(x, .38, h+.02*abs(b)+.10*E(u, .2, .42)), incl=de_lado(a), **(andar(t, 2.6) if u < 0 else dict(pieI=(.09, -.10, .05), pieD=(-.09, .25, .22))), manoI=tuple(AS((.25, -.1, .48))*(1-E(u, 0, .2))+AS((.36, -.35, 1.18))*E(u, 0, .2)), manoD=tuple(AS((-.25, -.1, .48))*(1-E(u, 0, .2))+AS((-.36, -.35, 1.18))*E(u, 0, .2)), cara=c_(dict(SUSTO, open=.09, w=.08) if u < .5 else dict(open=0, w=.05, smile=-.5, lid=.45, brol=14), .3, 1)); _casco(ca, n); C.pon((0, -3.75, 1.10), (0, .4, .95), t, golpe(t, t0+.42, .03), foco=4.15); manecillas(G['reloj'], 4, 6, 0, MUR)
    return f
# ---------- sala de mandos ----------
def palanca(p):
    g = vacio(p); caja((0, 0, .10), (.30, .34, .20), tex('green_metal_rust', 1.5), g, .02); b = vacio((0, 0, .18), g); cil((0, 0, .24), .024, .48, metal('barraP', '#B8BECA', .3), b); bola((0, 0, .50), .062, mat('pomo', '#E0352B', .25), b); g['b'] = b.name; return g, b
def cartelon(x=.0, y=1.36, z=1.60):
    g = vacio((x, y, z)); caja((0, 0, 0), (1.9, .05, .72), mat('ctlR', '#C0261E', .5), g, .02); texto('PARADA', (0, -.03, -.01), .42, mat('ctlT', '#FFF7E8', .6, emis=.8), g, .006, 0); [bola((sx*.86, -.04, sz*.28), .035, mat('ctlB', '#FFD36A', .4, emis=5.), g) for sx in (-1, 1) for sz in (-1, 1)]; return g
def mandos():
    G = guardia(); [setattr(o, 'hide_render', True) for o in mesa_().g.children_recursive]; objeto('modular_industrial_pipes_01', (-2.0, 1.32, 1.3), 0, 1.); cartelon(); G['pl'], G['b'] = palanca((.34, .55, 0)); return G
def pc1(D, w):
    """el cartel enorme... y el encargado, de espaldas a el"""
    global C; C = Cam(36, 2.6, yc=930); G = mandos(); c = cer(1.15); n = None; tl = w('leído', .4); tn = w('no', .6); tm = w('mueve', .75)
    def f(t):
        k = E(t, tl, tn+.25); G['b'].rotation_euler = (0, np.radians(-28), 0); c.posa(pos=(-.12, .40, .03), giro=8, squash=resp(t, 2), manoI=(.33, -.06, .46), manoD=(-.31, -.05, .2), cuerpo=(0, 0, 0), cara=c_(dict(open=.05*abs(np.sin(8*t))*(t < tl), w=.055, smile=.5, lid=.3*k, bz=.3), t, 3, gx=.3*np.sin(2*t)*(1-k))); C.pon((.1-.05*k, -2.1-.15*k, 1.55-.45*k), (0, .9, 1.58-.70*k), t, 0, foco=3.0-.45*k)
    return f
def pc2(D, w):
    """esta me la se"""
    global C; C = Cam(44, 2.2, yc=930); G = mandos(); c = cer(1.15); ts = w('sé', .5); ti = w('inclinamos', .6); ty = w('ya', .9)
    def f(t):
        k = E(t, ti-.1, ti+.25); y = E(t, ty-.05, ty+.07); a = -28+62*y-6*k*(1-y); G['b'].rotation_euler = (0, np.radians(a), 0); r = np.radians(a); ph = AS((.34+.46*np.sin(r), .48, .18+.46*np.cos(r))); p0 = AS((-.02+.05*y, .46, .03)); hI = tuple((ph-p0)/1.15*np.array((1, 1, 1))); c.posa(pos=tuple(p0), giro=0, squash=1-.08*k*(1-y)+.08*pulso(t, ty, .3), cuerpo=(0, -8*k+18*y, 0), manoI=hI if k > .3 else (.24, -.2, .36), manoD=(-.30, -.14, .30+.18*pulso(t, ts-.1, .4)), dedD=(-.1, -.3, 1), cara=c_(dic(dict(open=parla(t, 0, ts+.1), w=.08, smile=.8, lid=.2, brol=-10), dict(open=.02+.11*y, w=.09, smile=.5, brol=-20, lid=.1), k), t, 3, gx=.5*k)); z = E(t, 0, D); C.pon((.22, -2.35+.2*z, 1.05), (.06, .6, .86), t, golpe(t, ty+.05, .03), foco=2.85-.2*z)
    return f
def pc3(D, w):
    """el empujon que no llega"""
    global C; C = Cam(40, 2.6, yc=920); G = metro(mano=False); n = nic(); tp = w('pises', .4); tl = w('llega', .65); ts = w('tú', .92); pu = punio()
    def f(t):
        k = E(t, tp-.45, tp-.05); g = E(t, tl, ts-.1); u = t-ts+.18; z_ = E(u, 0, .28); a = 16*k+42*z_; n.posa(pos=(-.42+1.0*z_, .38, .10*np.sin(np.pi*min(1, max(0, u/.4)))), incl=de_lado(a), **(dict(pieI=(.09, -.02, 0), pieD=(-.09, .02, 0)) if u < 0 else dict(pieI=(.09, -.2, .12), pieD=(-.09, .25, .22))), manoI=tuple(AS((.27, -.10, .46))+AS((.1, -.3, .5))*z_), manoD=tuple(AS((-.27, -.10, .46))+AS((-.1, -.3, .5))*z_), cara=c_(dic(dict(open=0, w=.05, smile=.4, lid=.35), dict(SUSTO, open=.09, w=.08), z_) if g < .2 or z_ > 0 else dict(open=0, w=.05, smile=-.1, bz=.5, pup=.8), t, 1, gx=-.0)); pu((-.84+.75*z_-.30*(1-k), .36, .80), .25+.75*z_); z = E(t, 0, D); C.pon((-.42+.40*z, -2.65+.15*z, 1.0), (-.42+.42*z, .36, .88), t, golpe(t, ts-.02, .02), foco=3.05-.15*z)
    return f
def punio():
    """guante de boxeo sobre un muelle, que sale de la pared izquierda"""
    f = lambda q: smin(elip(q, (0, 0, 0), (.15, .14, .15)), smin(elip(q, (.02, -.10, .07), (.085, .065, .07)), caps(q, (-.10, 0, 0), (-.20, 0, 0), .085, .095), .04), .03); o = esculpe('guante', f, (-.34, -.24, -.22), (.22, .2, .24), .012, mat('guR', '#D9302A', .32)); P = None; m = metal('muelle', '#C9CED8', .25); u = np.linspace(0, 1, 160); co = tubo3([(q, .08*np.cos(22*np.pi*q), .08*np.sin(22*np.pi*q)) for q in u], .014, m)
    def pon(p, k): o.location = p; L_ = .35+.75*k; co.location = (p[0]-.20-L_, p[1], p[2]); co.scale = (L_, 1, 1)
    return pon
def _coro(D, w, t0, paso, cam, n0=5):
    G = metro(mano=False); H = [nic()]+[extra_(i, 8000) for i in (1, 2, 4, 5)]
    def f(t):
        for i, h in enumerate(H):
            T = t0+paso*i; u = t-T; k = min(1, max(0, (u+1.3)/1.3)); y = .62-.36*(i % 2)
            if u < 0: x = -2.4+2.35*k; a = 0
            else: q = u; x = -.05+HU*1.0*E(u, 0, .35)+HU*2.0*min(1.9, max(0, u-1.0)/.55); a = 40*E(u, 0, .14)*np.exp(-5*max(0, u-.18))
            m = E(u, .42, .58)*(1-E(u, .85, 1.0)); z = np.interp(x, [G['e'].x+j*HU for j in range(12)], [G['e'].alto(j) for j in range(12)]); an = andar(t+i*.3, 2.6); h.posa(pos=(x, y, z), incl=rot('Z', 90-130*m)@rot('X', a), **(an if (u < 0 or u > 1.0) else dict(pieI=(.09, -.12, 0), pieD=(-.09, .12, .05*E(u, 0, .1)*(1-m)))), manoI=(.27+.14*(a > 5), -.08-.2*(a > 5), .48+.35*(a > 5)), manoD=(-.27-.14*(a > 5), -.08-.2*(a > 5), .48+.35*(a > 5)), cara=c_(dict(SUSTO) if a > 6 else (dict(open=0, w=.05, smile=-.5, brol=-22, lid=.3) if m > .2 else dict(open=0, w=.05, smile=.1)), t, i, gz=-.7*m))
        cam(t)
    return f
def pd1(D, w):
    global C; C = Cam(32, 4., yc=930); return _coro(D, w, .18, .46, lambda t: C.pon((-.25, -3.75, 1.45), (-.05, .4, .98), t, 0, foco=4.2))
def pd2(D, w):
    """y tu, que lo estas viendo, tambien"""
    global C; C = Cam(50, 2.4, yc=900); G = metro(mano=False); n = nic(); E_ = [extra_(i, 8000) for i in (1, 2)]; tv = w('vídeo', .85); ts = w('servir', .4)
    def f(t):
        k = E(t, ts-.1, ts+.15); [h.posa(pos=(.55+.62*i, .62, G['e'].alto(1.3+1.48*i)), giro=-38, squash=resp(t, i), **PIE, **BRC, cara=c_(dict(open=0, w=.05, smile=-.4, brol=-16, lid=.25), t, i+3, gx=-.4, gz=-.5)) for i, h in enumerate(E_)]; n.posa(pos=(-.18, .30, 0), giro=-4+20*(1-k), squash=resp(t), **PIE, cab=(0, 9*pulso(t, ts, .25)-9*pulso(t, ts+.22, .25), 0), manoI=(.26, -.1, .46), manoD=tuple(AS((-.26, -.10, .46))*(1-k)+AS((-.14, -.50, .96))*k), dedD=(.1, -1, .15), cara=c_(dic(dict(open=0, w=.05, smile=-.3), dict(open=0, w=.06, smile=.5, brol=-12, lid=.3), k), t, 1)); z = E(t, 0, D); C.pon((-.03, -2.30+.25*z, 1.22), (-.12, .3, 1.04), t, 0, foco=2.55-.25*z)
    return f
def pe1(D, w):
    """manos arriba, lejos de la palanca"""
    global C; C = Cam(43, 2.0, yc=920); G = mandos(); c = cer(1.15); tn = w('no', .7); te = w('entendido', .45)
    def f(t):
        k = E(t, tn-.15, tn+.05); v = .012*np.sin(38*t)*k; G['b'].rotation_euler = (0, np.radians(-28), 0); c.posa(pos=(-.18+v, .50, .03), giro=6, squash=1-.05*pulso(t, te, .3)-.05*k, manoI=tuple(AS((.20, -.26, .32))*(1-k)+AS((.33, -.10, .52))*k), manoD=tuple(AS((-.20, -.26, .32))*(1-k)+AS((-.33, -.10, .52))*k), dedI=(.1, -.2, 1), dedD=(-.1, -.2, 1), cara=c_(dic(dict(open=parla(t, 0, te+.5), w=.055, smile=.0, lid=.15), dict(open=parla(t, tn, D-.1), w=.045, smile=-.2, bz=.9, pup=.75), k), t, 3, gx=.75*k*(np.sin(7*t) > 0), gz=-.1)); z = E(t, 0, D); C.pon((.10, -2.45+.2*z, 1.0), (.02, .6, .88), t, 0, foco=2.95-.2*z)
    return f
def pe2(D, w):
    """lo consigue. y entonces arranca"""
    global C; C = Cam(34, 3., yc=920); G = metro(mano=False); n = nic(); va = vasito(); te = w('enciende', .6)
    def f(t):
        k = E(t, 0, te-.15); u = max(0, t-te+.02); s = .5*2.4*min(u, .3)**2/.3+2.4*max(0, u-.3) if u > 0 else 0; G['e'].mueve(s); j = 1.15+s; x = -.45+k*(HU*1.15+.68)+s*HU; z = np.interp(j, range(12), [G['e'].alto(i) for i in range(12)])*(k > .9); b = E(u, 0, .22); g = E(t, te-.45, te-.2)
        n.posa(pos=(x-.0, .38, z), incl=rot('Z', 90-62*g)@rot('X', 6*(1-g)-20*b*np.exp(-2*u)), pieI=(.09, -.10-.16*np.sin(np.pi*k), .16*np.sin(np.pi*k)), pieD=(-.09, .08*(1-g), 0), manoI=tuple(AS((.40, -.12, .66))*(1-b)+AS((.50, -.10, 1.12))*b), manoD=tuple(AS((-.40, -.12, .66))*(1-b)+AS((-.50, .05, 1.10))*b), cab=(12*(1-g), 0, 0), cara=c_(dic(dic(dict(open=0, w=.045, smile=-.1, bz=.5, gz=-.8), dict(FELIZ), g), dict(SUSTO, open=.10, w=.08), b), .3, 1)); suelta(va, (-.55, .1, .04), (0, 90, 30), 1.1); C.pon((.0+.75*E(t, te, D), -3.05, 1.05+.35*E(t, te, D)), (.15+1.0*E(t, te, D), .38, .92+.35*E(t, te, D)), t, .004*(u > 0), foco=3.35)
    return f
