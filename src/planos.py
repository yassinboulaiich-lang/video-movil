"""Los 31 planos. Cada funcion monta la escena y devuelve f(t); w('palabra') = segundo en que suena dentro del plano."""
from escenarios import *
BUILD = os.path.join(RAIZ, 'build')
sal = lambda t, v=9., a=1., s=1: dict(manoI=(s*.52+.09*np.sin(v*t)*a, -.12, 1.24), dedI=(s*.12+.55*np.sin(v*t-.5)*a, 0, 1), palI=(0, -1, 0), codoI=(1, .2, -.7))
salD = lambda t, v=9., a=1.: dict(manoD=(-.52+.09*np.sin(v*t)*a, -.12, 1.24), dedD=(-.12+.55*np.sin(v*t-.5)*a, 0, 1), palD=(0, -1, 0), codoD=(-1, .2, -.7))
PELO = dict(manoI=(.40, -.10, 1.30), dedI=(-.50, .05, .9), palI=(-.9, .1, -.4), codoI=(1, -.1, -.3))
def mez(a, b, k): return {q: tuple(np.array(a[q], float)*(1-k)+np.array(b[q], float)*k) for q in a}
def c_(b, t=0, s=0, **o): r = {**BASE, **b, **o}; r['lid'] = max(r['lid'], parp(t, s)); return r
def paso(t, v=2.2, z=.26, h=.09):
    """ciclo de andar: pies, balanceo y brazos"""
    f = 2*np.pi*v*t/2; r = {}
    for n, s, d in (('I', 1, 0), ('D', -1, np.pi)):
        a = f+d; r['pie'+n] = (s*.09, -z*np.cos(a)*.9-.0, max(0, np.sin(a))*h); r['pr'+n] = -18*np.cos(a)*(np.sin(a) > 0)-14*np.sin(a)*(np.sin(a) > 0); r['mano'+n] = (s*.27, z*np.cos(a)*.95-.06, .47+.06*abs(np.cos(a)))
    r['hip'] = (0, 0, .018*np.cos(2*f)-.02); r['hipr'] = (4, 3*np.sin(f), 7*np.cos(f)); r['pecho'] = (3, 0, -12*np.cos(f)); return r
SIT = dict(hip=(0, .05, -.07), pieI=(.10, -.28, 0), pieD=(-.10, -.28, 0))
def deg(v): return float(np.degrees(v))
def pone(o, M, off=(0, 0, 0), r=(0, 0, 0)): o.matrix_world = M@Matrix.Translation(off)@Matrix(eul(*r).tolist()).to_4x4()
def suelta(o, p, r=(0, 0, 0), s=1.): o.matrix_world = Matrix.Translation(p)@Matrix(eul(*r).tolist()).to_4x4()@Matrix.Scale(s, 4)
def cama(n, t=0, sube_=45, cab=(30, 0, 0), x=0., z=.605, **k):
    """Nico en la cama; sube_ = grados que se incorpora"""
    n.posa(pos=(x, -.60, z), incl=tumbado(-86), pecho=(sube_, 0, 0), cab=cab, squash=1+.012*np.sin(2.4*t), **k)
def enpec(n, p):   # punto en espacio de Nico -> tupla
    return tuple(p)
def peli_mat(idx=True):
    d = os.path.join(BUILD, 'peli'); fs = sorted(os.listdir(d)) if os.path.isdir(d) else []
    if not fs: return mat('peli0', '#FFC94D', .8, emis=.6), lambda i: None
    m = mat_img('peli', os.path.join(d, fs[0]), emis=.8); nd = next(q for q in m.node_tree.nodes if q.type == 'TEX_IMAGE'); im = [bpy.data.images.load(os.path.join(d, f)) for f in fs]
    def pon(i): nd.image = im[int(i) % len(im)]
    return m, pon
def titulo(s, p, tam, c='#FFC24B', padre=None, prof=.03, emis=.55): return texto(s, p, tam, mat('tit'+c, c, .45, emis=emis), padre, prof, .008)

# ------------------------------------------------ 1, 30, 31: mismo encuadre
def _cam1(t, D, k=1.): C.pon((.30-.06*t*k, -3.75+.05*t*k, 1.18), (.10, 0, 1.02), lente=43)
def p1(D, w):
    global C; C = Camara(43, 2.4); calle(); banco((1.35, .9, 0), -65); n = nico()
    def f(t):
        b = abs(np.sin(9*t*.5)); n.posa(hip=(.02*np.sin(4.5*t), 0, .018*b), hipr=(0, 3*np.sin(4.5*t), 0), pecho=(-2, -4+3*np.sin(4.5*t), 0), cab=(-3, 5*np.sin(4.5*t+.6), 4), cara=c_(FELIZ, t, 1, open=.13+.02*np.sin(9*t)), pieI=(.1, 0, 0), pieD=(-.1, 0, 0), manoD=(-.30, -.04, .42), **sal(t)); _cam1(t, D)
    return f
def p2(D, w):
    global C; C = Camara(36, 5.6); calle(); n = nico(); a = extra(0); b = extra(5)
    ta = D*.62
    def f(t):
        q = E(t, D*.40, D*.60); n.posa(pos=(.02, .15, 0), giro=48-20*q, cab=(-3+4*q, 0, P(t, (D*.3, 0), (D*.62, -62))), pecho=(-2, -3, -14*q), cara=c_(dic(FELIZ, CORTE, E(t, D*.5, D*.66)), t, 3, gx=P(t, (D*.22, .1), (D*.5, -1.))), **sal(t if t < D*.55 else D*.55, 9))
        x = P(t, (-.4, 1.75), (ta, -.60)); an = t < ta; k = E(t, ta-.22, ta+.10); y = -.62*np.sin(np.pi*np.clip((1.75-x)/2.35, 0, 1))
        pz = paso(t, 4.2, .24) if an else dict(pieI=(.1, 0, 0), pieD=(-.1, .05, 0)); 
        if k < .98: s_ = sal(t, 11); pz['manoI'] = tuple(np.array(s_['manoI'])*(1-k)+np.array((.24, -.42, .86))*k); pz['dedI'] = s_['dedI'] if k < .5 else (-.6, -.8, .1); pz['palI'] = (0, -1, 0) if k < .5 else (-.7, .7, 0)
        else: pz.update(manoI=(.24, -.42, .86), dedI=(-.6, -.8, .1), palI=(-.7, .7, 0))
        if k > .02: pz['manoD'] = tuple(np.array((-.28, -.1, .5))*(1-k)+np.array((-.24, -.40, .80))*k)
        ap = .03*np.sin(9*max(0, t-ta)); a.posa(pos=(x, y, 0), giro=-58-16*k, cab=(0, 9*k, 0), cara=c_(dic(FELIZ, RIE, k), t, 2), incl=None, **{**pz, 'pecho': (6*k, 0, 0)})
        s2 = sal(t, 9); K = E(t, ta-.15, ta+.12); b.posa(pos=(-1.02+.05*K, .02, 0), giro=52+22*K, cab=(0, 8*K, 0), pecho=(5*K, 0, 0), cara=c_(FELIZ, t, 5), manoI=tuple(np.array(s2['manoI'])*(1-K)+np.array((.22, -.40, .84))*K), manoD=tuple(np.array((-.3, -.06, .45))*(1-K)+np.array((-.22, -.42, .72))*K), palI=(0, -1, 0) if K < .5 else (-.6, .7, 0), dedI=s2['dedI'] if K < .5 else (-.6, -.8, 0))
        C.pon((.05-.1*t, -5.15+.12*t, 1.25), (-.14, 0, .92), foco=4.9)
    return f
def p3(D, w):
    global C; C = Camara(58, 2.0); calle(); n = nico(); a = extra(0); b = extra(5)
    a.posa(pos=(-1.0, 2.6, 0), giro=-75, cara=RIE, manoI=(.22, -.4, .84), manoD=(-.22, -.4, .8), pecho=(5, 0, 0)); b.posa(pos=(-1.42, 2.6, 0), giro=75, cara=FELIZ, manoI=(.22, -.4, .84), manoD=(-.22, -.4, .72), pecho=(5, 0, 0))
    def f(t):
        k = P(t, (.05, 0), (.35, .10), (min(1.1, D*.55), 1)); r = 0 if k < .97 else .03*np.sin(t*16); m = mez(sal(0, 9, 0), PELO, k); m['manoI'] = tuple(np.array(m['manoI'])+(r*.4, 0, r))
        ca = dic(CORTE, SILBA, E(t, D*.45, D*.58)); n.posa(cab=(P(t, (D*.45, 0), (D*.65, -7)), 5*k, P(t, (0, -6), (D*.4, -4), (D*.62, 20))), pecho=(0, 2, 4*k), cara=c_(ca, t, 2, gx=P(t, (0, -.9), (D*.32, 0), (D*.45, .95)), gz=P(t, (D*.4, 0), (D*.55, .6))), **m)
        C.pon((-.18+.08*t/D, -3.45+.15*t/D, 1.28), (.05, 0, 1.18))
    return f
def p4(D, w):
    global C; C = Camara(41, 6.3); calle(); n = nico(); banco((.62, -1.15, 0), 0); p = paloma(); p.g.location = (.33, -1.30, .378); p.g.scale = (1.25,)*3
    def f(t):
        n.posa(pos=(-.50, 1.1, 0), giro=22, cab=(4, 4, P(t, (.1, -40), (.42, 10))), cara=c_(CORTE, t, 1, gx=P(t, (.0, -.6), (.25, .75)), gz=-.35, bz=.2+.7*E(t, .4, .6)), **PELO)
        g = 62*(1-R(t, D*.18, .12, 1.2))-18*R(t, D*.18, .12, 1.2)+(-32)*(R(t, D*.62, .10, 1.)); p.gira(g, -4+10*pulso(t, D*.78, .22), pulso(t, D*.48, .16)); p.g.rotation_euler[2] = np.radians(-12)
        C.pon((-.02, -3.55+.12*t, .86), (-.03, 0, .76), foco=2.25)
    return f
def p5a(D, w):
    global C; C = Camara(34, 6); G = calle(); n = nico(); hu = caja((0, 0, -.045), (1.1, .9, .1), mat('hueco', '#1A2B52', 1), None, .02); hu.location.z = -.052
    def f(t):
        for i, (q, s) in enumerate((('L', 1), ('R', -1))):
            for j, o in enumerate(G[q]): o.rotation_euler = (Matrix.Rotation(np.radians(90*s), 3, 'Z')@Matrix.Rotation(np.radians(-88*R(t, .08+.07*(3-j), .42, .5)), 3, 'X')).to_euler()
        G['F'][0].rotation_euler[0] = np.radians(-88*R(t, .02, .4, .5))
        for i, o in enumerate(G['at']): o.scale = (max(.001, 1-1.0*E(t, .05+.012*i, .25+.012*i)),)*3
        c = lin(t, D*.55, D*1.05); hu.location.z = -.052+.056*E(t, D*.42, D*.52)
        z = -3.6*c*c; te = E(t, D*.40, D*.5); n.posa(pos=(0, 0, z), squash=1-.08*pulso(t, D*.42, .2)+.12*E(t, D*.6, D*.8), cab=(6*te, 0, P(t, (.1, 0), (.3, 35), (.5, -35), (.7, 0))), cara=c_(dic(CORTE, SUSTO, te), 0, 1, gz=-.8*te, open=.09*te), manoD=(-.35-.2*te, -.05, .5+.5*te), **PELO)
        n.ver(bool(z > -2.0)); C.pon((.1, -5.2, 1.7), (0, 0, .95-.25*E(t, D*.6, D)))
    return f
def p5b(D, w):
    global C; C = Camara(38, 5); G = dormitorio(); n = nico()
    def f(t):
        tc = .24; h = 1.5*(1-lin(t, 0, tc)**2) if t < tc else .16*max(0, np.sin(np.pi*lin(t, tc, tc+.30)))
        re = pulso(t, tc-.02, .16); cama(n, t, 34, (26, 0, 0), z=.66, manoI=(.40, -.06, 1.30), dedI=PELO['dedI'], palI=PELO['palI'], codoI=(1, -.1, -.3), manoD=(-.42, -.18, .62), cara=c_(SUSTO, 0, 0, open=.05+.05*(t < tc), gz=0)); n.obj.location.z = 0
        for o in n.objs: o.delta_location = (0, 0, h) if o is n.obj else (0, 0, 0)
        for o in n.objs[1:]: o.matrix_world = Matrix.Translation((0, 0, h))@o.matrix_world
        G['manta'].pon(.12, cuerpo=0, bul=((0, -.3, .02, .7),)); G['alm'].scale = (1+.12*re, 1+.1*re, 1-.35*re)
        C.pon((.55-.05*t, -3.0, 1.95+.05*np.sin(40*t)*np.exp(-9*max(0, t-tc))*(t > tc)), (.12, .25, .92))
    return f
def p6a(D, w):
    global C; C = Camara(34, 5, 700); G = dormitorio(); G['techo'].hide_render = True; n = nico()
    for o in list(bpy.data.objects):
        if o.name.startswith('caja') and abs(abs(o.location.x)-1.72) < .01: o.hide_render = True
    G['reloj'].location = (.60, .62, .50); G['reloj'].rotation_euler = (np.radians(-68), 0, 0); G['reloj'].scale = (.26,)*3; caja((1.06, .72, .42), (.55, .5, .12), mat('madera_d', '#B87B4C', .7, ruido=.14)); bola((-1.25, -.5, .05), .001, None)
    def f(t):
        cama(n, t, 6, (4, 0, 0), manoI=(.30, -.27, .52), manoD=(-.30, -.27, .52), cara=c_(SUSTO, t, 4, open=0, w=.05, smile=-.35, pup=.8, gx=P(t, (D*.35, 0), (D*.5, .9), (D*.75, .9), (D*.85, 0)), gz=0)); G['manta'].pon(.16, cuerpo=1)
        C.pon((.12, .26, 3.45-.12*t), (.12, .28, .8), rol=0)
    return f
def p6b(D, w):
    global C; C = Camara(30, 8, 700); m, pon = peli_mat(); G = dormitorio(lampara=.55, peli=m); n = nico(); l = luz((0, -.9, 2.0), (0, .4, .7), 30, .8, '#FFE0A8', sombra=False)
    def f(t):
        pon(t*15); l.data.energy = 28+7*np.sin(t*23)*np.sin(t*7); cama(n, t, 40, (20+3*np.sin(t), 0, 0), manoI=(.28, -.27, .46), manoD=(-.28, -.27, .46), cara=c_(PENA, t, 1, gz=.9, bz=.8)); G['manta'].pon(.0, cuerpo=.8); C.pon((.35-.08*t, -3.3, 1.30), (.0, .2, 1.58))
    return f
def p7(D, w):
    global C; C = Camara(40, 4); G = dormitorio(); n = nico(); T = vacio((0, .62, 1.91)); titulo('¿Y POR QUÉ', (0, 0, .15), .25, padre=T); titulo('HACES ESO?', (0, 0, -.12), .25, '#FFF1D6', padre=T); luz((0, -1.2, 1.9), (0, .5, 1.5), 22, .8, '#FFD9A0')
    def f(t):
        s = max(.001, R(t, .02, .32, 2.)); T.scale = (s,)*3; T.rotation_euler = (np.radians(-6), 0, 0)
        cama(n, t, 34, (42, 0, -4), manoI=(.40, -.34, .70+.03*R(t, .1)), manoD=(-.40, -.34, .70+.03*R(t, .1)), dedI=(1, -.2, .3), dedD=(-1, -.2, .3), palI=(0, 1, .6), palD=(0, 1, .6), cara=c_(PENA, 0, 0, bz=.4+.6*R(t, .08), gx=0, smile=-.3, w=.055, open=.012)); G['manta'].pon(-.0, cuerpo=.8); C.pon((.0, -3.35+.10*t, 1.5), (0, .3, 1.40))
    return f
def p8(D, w):
    global C; C = Camara(46, 9); W = edificio(); n = nico(); es = [extra(i) for i in range(8)]; pos = [(0, 0), (0, 2), (1, 1), (0, 1), (-1, 0), (1, 0), (-1, 2), (1, 2), (-1, 1)]; q = {(0, 1): n}; it = iter(es)
    for p in pos:
        if p not in q: q[p] = next(it)
    [o.corta(.44) for o in q.values()]
    ord_ = [(0, 1)]+[p for p in pos if p != (0, 1)]; tl = {p: (0 if i == 0 else .25+(i-1)*.12) for i, p in enumerate(ord_)}
    def f(t):
        for i, ((r, c), (x, z, b, li)) in enumerate(W.items()):
            a = tl.get((r, c), .9+((r*5+c*3) % 7)*.13); k = float(t >= a)*(1+.6*np.exp(-(t-a)*14) if t >= a else 0); b.inputs['Emission Strength'].default_value = .62*k; li.data.energy = 5.5*k
        for i, p in enumerate(ord_):
            x, z, _, _ = W[p]; o = q[p]; t0 = .75+i*.1; k = E(t, t0, t0+.25); gx = -.8*np.sign(x) if x else (.8 if i % 2 else -.8); s_ = mez(dict(manoI=(.28, -.1, .5), dedI=(.2, -.1, -1), palI=(-1, 0, 0)), {a: v for a, v in sal(t, 9+i % 3).items() if a != 'codoI'}, k)
            if k < .01: s_ = {}
            o.posa(pos=(x, .36, z-1.02), giro=(-20 if x > 0 else 20)*(1 if x else 0)*k, cab=(-2, 5*np.sin(5*t+i)*k, -gx*-14*k), cara=c_(dic(dict(lid=.35, smile=-.1, w=.06), FELIZ if i % 2 else SONRIE, k), t, i, gx=gx*k, gz=-.3*k if p[0] > 0 else .3*k*(p[0] < 0)), **s_)
        C.pon((.25*(1-lin(t, 0, D)), P(t, (0, -4.2), (min(1.7, D*.7), -8.4), (D+.5, -8.8)), .25), (0, 0, .14))
    return f
def p9(D, w):
    global C; C = Camara(42, 3.2); G = calle(); n = nico(); caf = vacio(); torno((0, 0, 0), [(.032, 0), (.045, .13)], mat('vaso', '#FFF4E0', .7), caf); torno((0, 0, .045), [(.0385, 0), (.0425, .05)], mat('faja', '#C98B54', .8), caf); torno((0, 0, .13), [(.048, 0), (.045, .018)], mat('tapa', '#5A3A2A', .5), caf)
    mo = vacio(); caja((0, 0, 0), (.085, .015, .165), mat('movil', '#2B2340', .3), mo, .012); caja((0, -.009, 0), (.075, .004, .15), mat('pant_m', '#8FD3F0', .3, emis=.8), mo, .004); mc = vacio(); caja((0, .05, .0), (.33, .17, .38), mat('mochila', '#FF7F66', .85, ruido=.05), mc, .07); caja((0, .15, -.05), (.24, .06, .18), mat('moch2', '#E5634A', .85), mc, .03)
    for s in (-1, 1): caja((s*.105, -.12, .03), (.035, .30, .30), mat('moch2', '#E5634A', .85), mc, .015)
    go = [bola((0, 0, 0), .014+.004*(i % 3), mat('cafe', '#6B3F26', .3), n=10) for i in range(6)]; a = extra(3); b = extra(6)
    def f(t):
        yy = 5.0-2.2*t; p = paso(t, 5.0, .33, .16); ph = 2*np.pi*5*t; b_ = .05*abs(np.sin(ph/2)); lk = 1. if (t*1.1) % 1 < .5 else -1.; lk = P((t*1.1) % 1, (0, -1), (.12, 1), (.5, 1), (.62, -1))
        p.update(manoI=(.34, -.30, .84+.03*np.sin(ph)), dedI=(-.3, -.8, .25), palI=(-1, .1, 0), manoD=(-.30, -.36, .74+.02*np.sin(ph)), dedD=(.45, -.4, .8), palD=(.5, .7, .1), hip=(0, 0, b_-.01), pecho=(10, 3*np.sin(ph/2), 5*np.cos(ph/2)), hipr=(6, 0, 5*np.cos(ph/2)))
        n.posa(pos=(.04, yy, 0), cab=(-4, 5*np.sin(ph/2), 14*lk), cara=c_(SUSTO, t, 2, open=.055, w=.075, smile=-.5, brol=14, gx=.8*lk, gz=-.5, pup=.85), **p)
        m = n.mano('I', .075, .055, .0); caf.matrix_world = Matrix.Translation(m)@Matrix.Rotation(np.radians(10*np.sin(ph)), 4, 'Y')@Matrix.Translation((0, 0, -.06)); m = n.mano('D', .085, .045); mo.matrix_world = Matrix.Translation(m)@Matrix.Rotation(np.radians(150), 4, 'Z')@Matrix.Rotation(np.radians(18), 4, 'X'); pone(mc, n.M['pec'], (0, .185, .70+.02*np.sin(ph)))
        for i, g in enumerate(go): u = (t*2.3+i*.17) % 1; g.location = (.36+.10*(i % 3-1)*u+.02, yy-.30-.05*u, 1.0+.55*u-.95*u*u)
        for i, (o, x) in enumerate(((a, -1.15), (b, 1.2))): o.posa(pos=(x, yy+1.7-1.5*t*0+.7*i, 0), giro=(0, 180)[i], cara=c_(NEUTRO, t, i), **paso(t, 2.2))
        C.pon((.25, yy-3.55, 1.05), (.02, yy, .98))
    return f
def p10(D, w):
    global C; C = Camara(40, 4); G = dormitorio(); n = nico(); tc = max(w('luz'), D*.5); lamp = G['pant'].data.materials[0]; ib = next(q for q in lamp.node_tree.nodes if q.type == 'BSDF_PRINCIPLED').inputs['Emission Strength']
    def f(t):
        ti = .30; h = 1.2*(1-lin(t, 0, ti)**2) if t < ti else .12*max(0, np.sin(np.pi*lin(t, ti, ti+.28))); re = pulso(t, ti-.02, .18); on = t < tc; ib.default_value = 2.2 if on else 0; G['luzlamp'].data.energy = 26*on; G['luna'].data.energy = 62 if on else 95
        k = E(t, tc-.45, tc-.05)*(1-E(t, tc+.15, tc+.5)); hand = np.array((.34, -.24, .44))*(1-k)+np.array((.86, -.06, 1.16))*k; pz = E(t, tc+.05, tc+.4)
        cama(n, t, 30-14*pz, (22-10*pz, 0, 22*k), z=.66, manoI=tuple(hand), manoD=(-.34, -.24, .44), cara=c_(dic(dict(lid=.35, smile=-.3, open=.03 if t < .5 else 0, w=.06, gx=.8*k), DUERME, pz), 0, 0))
        for o in n.objs: o.matrix_world = Matrix.Translation((0, 0, h))@(o.matrix_world if o is not n.obj else Matrix.Identity(4))
        G['manta'].pon(.12, cuerpo=0); G['alm'].scale = (1+.12*re, 1+.1*re, 1-.35*re); C.pon((.5, -2.75, 1.95-.02*t), (.30, .40, .92))
    return f
def _dorm2(calido=0., lamp=0., peli=None): G = dormitorio(lampara=lamp, luna=1.5, calido=calido, peli=peli); G['relleno'] = luz((.4, -1.8, 1.7), (0, .5, .8), 24, 1.2, '#AFC3FF' if not calido else '#FFD0A0', sombra=False); return G
def p11(D, w):
    global C; C = Camara(36, 3.5); G = _dorm2(); n = nico(); c = Cerebrito(.92); m = mando(); m.scale = (1.35,)*3
    def f(t):
        k = R(t, .08, .38, 1.4); u = E(t, D*.5, D*.72); cama(n, t, 14, (12, 0, 0), x=-.26, manoI=(.30, -.12, .36), manoD=(-.30, -.12, .36), cara=c_(DUERME, 0, 0, lid=1-u*.95, gx=.95*u, gz=.1, smile=.7-1.2*u, bz=-.1+.5*u, w=.07-.015*u)); G['manta'].pon(.06, x=-.26)
        z = .52-.40*(1-k); a = .02*np.sin(7*t); c.posa(pos=(.36, .56, z), giro=-14, cuerpo=(0, 4*np.sin(5*t), 0), manoD=(-.30, -.20, .40+a), manoI=(.40, -.10, .50+.05*np.sin(9*t)), cara=c_(PICARO, t, 1, gx=-.55, gz=-.1, open=.05+.035*np.sin(17*t) if t > .3 else 0, lid=.08)); pone(m, Matrix.Translation(c.mano('D', -.06)), (0, -.02, .03), (62, 0, 18)); m.scale = (1.35,)*3
        C.pon((.12, -2.15+.05*t, 1.62), (.05, .50, .84))
    return f
def p12(D, w):
    global C; C = Camara(40, 4); G = _dorm2(); n = nico(); c = Cerebrito(.92)
    def f(t):
        k = R(t, .04, .30, 1.1); b = np.array; y = .0+.40*k; z = .10+.33*k; cama(n, t, 30, (22, 0, 6*np.sin(3*t)*0), x=-.16, manoI=tuple(b((.29, -.24-.22*k, .44+.60*k))), manoD=tuple(b((-.29, -.24-.22*k, .44+.60*k))), dedI=(-.15, .5, -.8), dedD=(.15, .5, -.8), palI=(-.1, .8, .5), palD=(.1, .8, .5), cara=c_(PENA, 0, 0, gx=.75*(1-k*.0), gz=.1, bz=.5+.3*k, brol=24, lid=.0+parp(t, 3), open=.02))
        tr = .006*np.sin(44*t)*k; G['manta'].pon(.02+.42*k, x=-.16+tr, bul=((-.16+tr, .10+.18*k, .30+.32*k, .52),)); c.posa(pos=(.42, .60, .52), giro=-28, manoI=(.36, 0, .16), cara=c_(PICARO, t, 1, gx=-.8)); C.pon((.0, -2.35+.35*E(t, 0, D), 1.55), (-.02, .45, .95))
    return f
def p13(D, w):
    global C; C = Camara(37, 3.2); m_, pon = peli_mat(); G = _dorm2(lamp=.0); n = nico(); c = Cerebrito(.95); m = mando(); pp = palomitas(); g = gafas(1.08); tp = D*.62; fl = luz((.2, -1.4, 2.1), (.1, .4, .7), 0, .6, '#FFD890'); vu = [bola((0, 0, 0), (.021, .018, .017), mat('maiz0', '#FFE9A8', .9), n=10) for _ in range(5)]
    def f(t):
        k = R(t, .02, .32, 1.2); pl = pulso(t, tp-.06, .16); y0 = (1-R(t, .30, .26, 1.0))*.42; cama(n, t, 24, (18, 0, 0), x=-.36, manoI=(.27, -.42, 1.0), manoD=(-.27, -.42, 1.0), dedI=(-.15, .5, -.8), dedD=(.15, .5, -.8), palI=(-.1, .8, .5), palD=(.1, .8, .5), cara=c_(PENA, t, 0, gx=.9, bz=.6, open=.0)); G['manta'].pon(.30, x=-.36, bul=((-.36, .24, .40, .48),))
        c.posa(pos=(.20, .02, .60-.3*(1-k)), giro=-6, cuerpo=(0, 5*np.sin(6*t), 0), squash=1-.07*pl, manoD=(-.33, -.17, .30+.09*pl), manoI=(.29, -.17, .19), pieI=(.10, -.12, 0), pieD=(-.10, -.12, 0), cara=c_(PICARO, 0, 0, open=.075 if t > tp else .02+.03*abs(np.sin(11*t)), w=.105, smile=1.1, lid=0)); M = c.M['cab']
        g.matrix_world = M@Matrix.Translation((0, -.248, .37+y0))@Matrix.Scale(1.12, 4); pone(m, Matrix.Translation(c.mano('D', -.06)), (0, -.02, .035), (52, 0, 8)); m.scale = (1.35,)*3; pone(pp, Matrix.Translation(c.mano('I', -.05)), (.0, -.06, -.06), (0, 0, 0)); pp.scale = (1.15,)*3
        for i, q in enumerate(vu): u = lin(t, tp+.03*i, tp+.55+.03*i); q.location = (.44+.09*(i-2)*u, -.16-.1*u, .82+.75*u-.95*u*u-(u in (0., 1.))*3)
        fl.data.energy = 0 if t < tp else 42+14*np.sin(t*31)*np.sin(t*11); C.pon((.26, -2.45+.06*t, 1.28), (.13, .1, .98))
    return f
def p14(D, w):
    global C; C = Camara(34, 3.5); m_, pon = peli_mat(); G = _dorm2(calido=.35, lamp=.5); n = nico(); c = Cerebrito(.95); m = mando()
    def f(t):
        k = E(t, .15, .8); cama(n, t, 40, (30, 0, 24), x=-.36, manoI=(.33, -.22, .40), manoD=(-.33, -.22, .40), cara=c_(NEUTRO, t, 0, gx=.75, smile=-.15, bz=.35, w=.055)); G['manta'].pon(-.02, x=-.36)
        c.posa(pos=(.34, .05, .56), giro=-10-8*k, cuerpo=(6*k, 5*np.sin(2.4*t)*k, 0), manoD=(-.27, -.20, .42-.26*k), manoI=(.20, -.23, .24+.015*np.sin(8*t)), cara=c_(dic(PICARO, dict(smile=.3, w=.05, brol=20, bz=.5), k), t, 2, gx=P(t, (.5, -.3), (.8, .7), (D*.65, .7), (D*.75, -.8)), gz=P(t, (.4, 0), (.8, -.7), (D*.65, -.6), (D*.75, .1)))); pone(m, Matrix.Translation(c.mano('D', -.06)), (0, -.02, .02), (62-120*k, 0, 10)); m.scale = (1.35,)*3
        C.pon((-.05+.06*t, -2.4, 1.42), (.0, .3, .98))
    return f
def album():
    g = vacio(); L, R_ = vacio(padre=g), vacio(padre=g); cu = mat('cuero', '#B5483E', .7, ruido=.08); pg = mat('pagina', '#FFF4DF', .9); d = os.path.join(BUILD, 'fotos'); k = 0
    for s, h in ((-1, L), (1, R_)):
        caja((s*.17, .012, 0), (.35, .02, .47), cu, h, .01); caja((s*.165, -.006, 0), (.32, .018, .44), pg, h, .006)
        for j in (1, -1):
            f = os.path.join(d, f'f{k}.png'); ma = mat_img(f'foto{k}', f, emis=.45) if os.path.exists(f) else mat(f'foto{k}', [AMAR, CORAL, CIELO, '#5DB6B0'][k], .8); o = caja((s*.165, -.019, j*.105), (.215, .006, .185), mat('borde_f', '#FFFFFF', .7), h, .003, (0, (j*s)*4, 0)); p = plano((s*.165, -.0235, j*.105+.006), .195, .148, ma, h); p.rotation_euler = (np.pi/2, np.radians(j*s*4), 0); k += 1
    def abre(a): L.rotation_euler[2] = np.radians(-a); R_.rotation_euler[2] = np.radians(a)
    return g, abre
def p15(D, w):
    global C; C = Camara(35, 4); G = _dorm2(calido=1., lamp=1.); n = nico(); c = Cerebrito(.95); g, abre = album(); go = [corazon(mat('corz', '#FF6F6A', .5, emis=.3), .07) for _ in range(4)]
    def f(t):
        k = R(t, .05, .4, .9); ab = E(t, 0.1, .5); em = E(t, D*.25, D*.55); cama(n, t, 44, (30, 5*em, 24), x=-.42, manoI=(.33, -.22, .40), manoD=tuple(np.array((-.33, -.22, .40))*(1-em)+np.array((-.02, -.33, .66))*em), cara=c_(dic(dict(smile=0, bz=.4, w=.055), dict(SONRIE, brol=16, bz=.7), em), t, 0, gx=.7, gz=-.55)); G['manta'].pon(-.02, x=-.42)
        c.posa(pos=(.36, .12, .56), giro=-6, cuerpo=(-2, 3*np.sin(3*t), 0), manoD=(-.30, -.26, .17), manoI=(.30, -.26, .17), cara=c_(SONRIE, t, 2, gx=P(t, (D*.3, -.7), (D*.4, 0), (D*.7, 0), (D*.78, -.7)), brol=12)); mid = (np.array(c.mano('I'))+np.array(c.mano('D')))/2; suelta(g, mid+(0, -.13, -.13+.02*k), (-20, 0, -4), 1.05*max(k, .01)); abre(78*(1-ab)+13)
        for i, q in enumerate(go): u = ((t-.9)*.5+i*.27) % 1; a = t > .9+i*.2; suelta(q, (.36+.16*(i-1.5)+.04*np.sin(6*u+i), -.1, 1.12+.42*u), (90, 0, 12*np.sin(5*u)), max(.001, np.sin(np.pi*u)*a))
        C.pon((-.02+.10*t/D, -2.75+.30*E(t, 0, D), 1.42), (.0, .2, .97))
    return f
def _telon(ks):
    o = [rejilla(70, 12, mat('telon', '#2C4480', .95, ruido=.05)) for _ in (0, 1)]; es = []
    for i in range(26): es.append(bola((0, 0, 0), .035, mat('estt', '#FFD27A', .6, emis=.8), n=8))
    def pon(k, y=-1.55):
        an = 1.68*(1-k)+.30*k; u = np.linspace(0, 1, 70); zs = np.linspace(.02, 3.6, 12); fr = .055+.05*k
        for i, s in enumerate((-1, 1)):
            X = np.stack([np.stack([s*(1.62-an*(1-u)-(1.62-1.55)*0+0*u) if False else s*(1.62-an*u), y+fr*np.sin(u*62)+0*u, np.full(70, z)], 1) for z in zs], 1); sube(o[i], X)
        for j, e in enumerate(es): s = 1 if j % 2 else -1; q = ((j*.37) % 1); e.location = (s*(1.62-min(an, 1.55)*q), y-.075-fr*.6, .9+(j*.61 % 1)*2.3); e.scale = (.03*(1-.4*k), .01, .03)
    return pon
def _clase(osc=False, sil=True):
    G = sala(osc); es = [extra(i) for i in (0, 1, 2, 3, 4, 5, 6, 7)]
    for p in G['sitios']: silla(p, c='#6C93B8' if not osc else '#4A4478')
    return G, es
def _sienta(e, p, giro=0, **k): e.posa(pos=p, giro=giro, **{**SIT, **k})
def p16(D, w):
    global C; C = Camara(38, 5.6); G, es = _clase(); tel = _telon(0); c = Cerebrito(1.5); cu = cil((0, 0, 0), .014, 1, mat('cuerda', '#E2B04A', .8)); bo = bola((0, 0, 0), (.04, .04, .07), mat('borla', '#FF7F66', .8)); luz((-.5, -4.2, 1.6), (-.6, -2.3, .5), 25, 1, '#FFE0B0')
    for i, e in enumerate(es): _sienta(e, G['sitios'][i], cara=c_(NEUTRO, .3, i, gx=[.6, -.6, .3, 0][i % 4]))
    torno((-.60, -2.35, 0), [(.30, 0), (.30, .42)], mat('puf', '#FFC94D', .9, ruido=.05))
    def f(t):
        ts = D*.42; ti = R(t, ts-.12, .25, .8); an = E(t, .05, ts-.15); k = E(t, ts, ts+.75); tel(k); z = 1.02+.10*an-.42*ti; x = -.60
        c.posa(pos=(x, -2.35, .42), giro=14, squash=1+.08*an-.16*pulso(t, ts-.1, .3), manoI=(.27, -.12, (z-.03)/1.5), manoD=(.18, -.14, (z-.16)/1.5), cara=c_(dic(PICARO, FELIZ, ti), t, 2, gx=.3, gz=.7*an*(1-ti))); m = c.mano('I', 0); cu.location = (m[0]-.02, m[1]-.03, (3.6+z+.17)/2); cu.scale = (1, 1, 3.6-z-.17); bo.location = (m[0]-.02, m[1]-.03, z+.14); C.pon((.0, -6.2+.5*k, 1.35), (0, 0, 1.12), foco=4.2)
    return f
def cara_tonta():
    from PIL import Image, ImageDraw; r = os.path.join(BUILD, 'camiseta.png')
    if os.path.exists(r): return r
    im = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0)); d = ImageDraw.Draw(im); N = (43, 27, 40, 255)
    d.ellipse((150, 210, 874, 930), fill=(255, 158, 196, 255), outline=N, width=26); d.ellipse((90, 90, 470, 480), fill=(255, 255, 255, 255), outline=N, width=26); d.ellipse((560, 200, 830, 480), fill=(255, 255, 255, 255), outline=N, width=26)
    d.ellipse((290, 300, 390, 400), fill=N); d.ellipse((590, 260, 670, 340), fill=N); d.rounded_rectangle((250, 610, 780, 770), 76, fill=(110, 26, 44, 255), outline=N, width=26); d.rectangle((400, 622, 500, 706), fill=(255, 255, 255, 255), outline=N, width=12); d.rectangle((620, 622, 700, 690), fill=(255, 255, 255, 255), outline=N, width=12)
    d.rounded_rectangle((560, 700, 730, 990), 80, fill=(239, 74, 92, 255), outline=N, width=24); d.ellipse((440, 460, 600, 590), fill=(94, 196, 120, 255), outline=N, width=24)
    for i, x in enumerate((420, 512, 604)): d.line((512, 225, x, 60+20*(i != 1)), fill=N, width=24); d.ellipse((x-28, 30+20*(i != 1), x+28, 86+20*(i != 1)), fill=(94, 196, 120, 255), outline=N, width=10)
    im.save(r); return r
def pardillo(): return Humano('Pol', piel='#E9BE98', pelo_c='#6B4A2E', estilo='punta', camisa='#FFD400', pant='#5A78A0', zap='#F7F1E6', manga=.18, bajo=.10, ribete='#E0A800', dibujo=cara_tonta(), iris='#3A5A3A')
ENC = dict(pecho=(9, 0, 0), manoI=(.30, -.12, .50), manoD=(-.30, -.12, .50))
def p17(D, w):
    global C; C = Camara(36, 6.3); G, es = _clase(); s = pardillo()
    def f(t):
        x = P(t, (0, -1.75), (D*.60, -.05)); an = t < D*.58; p = paso(t, 3.0, .15, .05) if an else dict(pieI=(.09, 0, 0), pieD=(-.09, 0, 0)); en = E(t, D*.6, D*.75); g = P(t, (D*.5, 62), (D*.68, 8)); p.update(ENC); p['pecho'] = (9, 0, 4*np.sin(9*t)*an); p['hip'] = (0, 0, -.03)
        tir = .03*np.sin(12*t)*en; p['manoI'] = (.30, -.14, .52); p['manoD'] = (-.30, -.14, .52); s.posa(pos=(x, -1.35, 0), giro=g, cab=(-4, 0, P(t, (D*.6, 0), (D*.72, 24), (D*.85, -20))), cara=c_(CORTE, t, 2, brol=20, gx=P(t, (0, -.4), (D*.3, .8), (D*.6, 0), (D*.68, .9), (D*.8, -.9)), lid=.0), **p)
        for i, e in enumerate(es): a = i in (1, 6) and t > D*.45; _sienta(e, G['sitios'][i], cab=(0, 0, 0), cara=c_(NEUTRO, t, i, gx=[.7, -.7, .4, 0, -.5, .5, 0, .8][i] if not a else np.clip((x-G['sitios'][i][0]), -1, 1), gz=-.2, bz=.5*a, lid=.15*(i % 3 == 0)))
        C.pon((.25-.08*t, -4.95, 1.25), (0, 0, .98), foco=3.6)
    return f
def _textoesc(l1, l2, z, y, c, tam=.22): T = vacio((0, y, z)); a = titulo(l1, (0, 0, .13), tam*.80, '#FFF7E8', T, .02, .5); b = titulo(l2, (0, 0, -.10), tam*1.22, c, T, .025, .5); return T
def p18(D, w):
    global C; C = Camara(35, 9); G, es = _clase(True); mundo('#2A2356', .5); luz((0, -4.4, 1.9), (0, -1.3, 1.1), 42, .8, '#FFE9C8', sombra=False); s = pardillo(); T = _textoesc('CREÍA:', '1 DE 2', 2.0, -1.6, '#FF8A70', .25); on = (1, 3, 4, 6); os_ = mat('silu', '#171230', .9)
    for i, e in enumerate(es):
        if i not in on:
            for o in e.objs: o.data.materials.clear(); o.data.materials.append(os_); o.hide_render = o.name.startswith('cara_')
    fo = [luz((x, -3.2, 3.3), (0, -1.35, .7), 0, .15, '#FFF3C8', 'SPOT', 24) for x in (-1.6, 1.6)]; li = {i: luz((G['sitios'][i][0], G['sitios'][i][1]-1.2, 2.9), (G['sitios'][i][0], G['sitios'][i][1], 1.0+G['sitios'][i][2]), 0, .1, '#FFB45E', 'SPOT', 34) for i in on}; luz((0, 3, 3), (0, 0, 1), 150, 2, '#8A74E8', sombra=False)
    haz = []
    m, N, L, b = nuevo('haz'); m.surface_render_method = 'BLENDED'; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Color'].default_value = hexc('#FFF3C8'); b.inputs['Emission Strength'].default_value = .35; b.inputs['Alpha'].default_value = .06
    for x in (-1.6, 1.6): a = Vector((x, -1.0, 3.3)); q = Vector((0, -1.3, .0)); o = torno((a+q)/2, [(.45, -(a-q).length/2), (.05, (a-q).length/2)], m); o.rotation_euler = (a-q).to_track_quat('Z', 'Y').to_euler(); haz.append(o)
    def f(t):
        for i, l in enumerate(fo): a = t > .06+.14*i; l.data.energy = 420*a; haz[i].hide_render = bool(not a)
        T.scale = (max(.001, R(t, D*.30, .28, 1.6)),)*3; tr = .008*np.sin(50*t)
        s.posa(pos=(tr, -1.35, 0), giro=0, cab=(-11, 0, 12*np.sin(5*t)), hip=(0, 0, -.05), pecho=(12, 0, 0), manoI=(.20, -.24, .60), manoD=(-.20, -.24, .60), pieI=(.07, 0, 0), pieD=(-.07, 0, 0), cara=c_(SUSTO, 0, 0, brol=18, gx=.9*np.sin(5*t), gz=.1, open=.04))
        for i, e in enumerate(es):
            k = on.index(i) if i in on else 0; a = i in on and t > .30+.11*k
            if i in li: li[i].data.energy = 150*a
            x, y, z = G['sitios'][i]; _sienta(e, (x, y, z), giro=-x*8 if a else 0, cab=(4, 0, -x*10), manoI=(.10-.30*0, -.50, .80) if a else None, dedI=(-x*.5, -1, 0) if a else None, palI=(0, 0, -1) if a else None, cara=c_(RIE if (i % 2 and a) else dict(SUSTO, bz=1, open=.08, w=.07), 0, 0, gx=-x*.5, gz=-.3, lid=.25 if (i % 2) else 0, low=.2))
        C.pon((0, -5.1+.18*t, 1.42), (0, -1.3, 1.45), foco=3.8)
    return f
def p19(D, w):
    global C; C = Camara(35, 8); G, es = _clase(); s = pardillo(); T = _textoesc('LA VERDAD:', '1 DE 4', 2.0, -1.6, '#FFFFFF', .25); T.children[1].data.materials.clear(); T.children[1].data.materials.append(mat('tverde', '#1FA37A', .5, emis=.25)); T.children[0].data.materials.clear(); T.children[0].data.materials.append(mat('tosc', '#2B3A5E', .5, emis=.1)); tx = D*.52
    cu = {i: vacio() for i in (0, 4)}; [(caja((0, 0, 0), (.24, .18, .02), mat('cuad%d' % i, ['#FF7F66', '#5DB6B0'][i > 0], .8), g, .006), caja((0, 0, .012), (.21, .16, .008), mat('pagina', '#FFF4DF', .9), g, .003)) for i, g in cu.items()]; la = {i: cil((0, 0, 0), .009, .15, mat('lapiz', '#FFC94D', .6), n=10) for i in cu}
    rng = np.random.default_rng(4); cf = [(plano((0, 0, 0), .045, .028, mat('cf%d' % (i % 4), [AMAR, CORAL, '#5DB6B0', '#6C93B8'][i % 4], .8, emis=.2)), rng.normal(size=3), rng.uniform(0, 6, 3)) for i in range(46)]
    def f(t):
        T.scale = (max(.001, R(t, tx, .30, 1.8)),)*3; rl = E(t, tx, tx+.4)
        s.posa(pos=(0, -1.35, 0), giro=0, cab=(3-5*rl, 6*rl, P(t, (.2, 0), (.5, 26), (D*.4, -26), (tx, 0))), hip=(0, 0, -.04*(1-rl)), pecho=(9*(1-rl), 0, 0), manoI=(.30, -.14, .52), manoD=(-.30, -.14, .52), pieI=(.08, 0, 0), pieD=(-.08, 0, 0), cara=c_(dic(CORTE, SONRIE, rl), t, 1, gx=P(t, (.1, 0), (.4, .8), (D*.35, -.8), (tx, 0))))
        for i, e in enumerate(es):
            x, y, z = G['sitios'][i]; k = dict(cara=c_(NEUTRO, t, i))
            if i in (1, 6): k = dict(cab=(3, 0, -x*9), giro=-x*5, cara=c_(NEUTRO, t, i, gx=-x*.5, gz=-.35, bz=.6, smile=.6))
            if i in (0, 4): u = np.sin(13*t+i); k = dict(cab=(24, 0, 0), manoI=(.12+.02*u, -.27, .60+.008*u), dedI=(-.5, -.8, -.4), palI=(-.6, .2, -.8), manoD=(-.17, -.26, .56), dedD=(.3, -.9, 0), palD=(0, 0, 1), cara=c_(NEUTRO, t, i, gz=-.9, smile=.1, lid=.25))
            if i == 2: b = pulso((t+.2) % 2.6, .1, 1.7); k = dict(cab=(-10*b, 6*b, 0), manoI=(.17, -.36, .80+.12*b), dedI=(-.7, -.2, .6), palI=(0, 1, 0), cara=c_(NEUTRO, 0, 0, open=.13*b, w=.06+.02*b, smile=-.2, lid=.35+.65*(b > .3), teeth=0, bz=.7*b))
            if i in (3, 7): k = dict(giro=26, cab=(-6, 8, 38), manoD=(-.12, -.32, .74), dedD=(.3, -.1, 1), palD=(0, 1, 0), cara=c_(dict(smile=.5, w=.06, lid=.15), t, i, gx=.9, gz=.5))
            if i == 5: k = dict(cab=(22+3*np.sin(2*t), 14, 0), cara=c_(DUERME, 0, 0, open=.03, smile=0, w=.04, teeth=0))
            _sienta(e, (x, y, z), **k)
            if i in cu: M = np.array(e.mano('D', .10, -.02)); suelta(cu[i], (x+.0, M[1]-.03, M[2]+.04), (28, 0, 0)); h = e.mano('I', .10, .03); suelta(la[i], h, (30, 25, 0))
        for o, v, r in cf: u = t-tx; suelta(o, (.62*v[0], -1.75+.12*v[1], 2.0+.30*v[2]+1.0*u-1.15*u*u), (r[0]*60+300*u, r[1]*60+200*u, r[2]*60), 1. if 0 < u < 1.9 else .001)
        C.pon((0, -5.1-.08*t, 1.42), (0, -1.3, 1.45), foco=4.2)
    return f
def p20(D, w):
    global C; C = Camara(34, 11, 740); calle(True, False); n = nico(); es = [extra(i) for i in range(8)]; m = mat('mancha', '#7A3F28', .5); R0 = np.random.default_rng(2); ca = []
    # cada uno con lo suyo: (x, y, giro, accion)
    L = [(-1.25, -1.2, 40, 'mancha'), (1.32, -.75, -35, 'pelo'), (-1.55, .55, 10, 'mancha'), (1.55, .75, -10, 'pelo'), (-.75, 1.75, 150, 'pelo'), (.85, 2.1, 205, 'mancha'), (-.10, 3.3, 20, 'pelo'), (.95, 3.9, 190, 'mancha')]
    ma = [bola((0, 0, 0), (.052, .012, .042), m, n=16) for _ in range(8)]; mo = vacio(); caja((0, 0, 0), (.085, .015, .165), mat('movil', '#2B2340', .3), mo, .012); p = paloma(); p.g.scale = (1.1,)*3
    def f(t):
        r = P(t, (D*.55, 0), (D*.80, 1)); b = E(t, D*.18, D*.40); h = mez(PELO, dict(manoI=(.27, -.08, .46), dedI=(.2, -.1, -1), palI=(-1, 0, 0), codoI=(.8, .4, -.4)), b); n.posa(pos=(0, .1, 0), giro=0, cab=(-22, 0, P(t, (.2, 0), (D*.16, 40), (D*.34, -40), (D*.5, 0))), cara=c_(dic(CORTE, SONRIE, r), t, 2, gx=P(t, (.1, 0), (D*.14, .9), (D*.3, -.9), (D*.45, 0)), gz=.35), **h)
        for i, (x, y, g, a) in enumerate(L):
            v = .30; d = np.radians(g); X = x+np.sin(d)*v*(t-D/2); Y = y-np.cos(d)*v*(t-D/2); q = paso(t+i*.3, 2.0, .15, .05); q['hipr'] = (2, 0, 2*np.cos(6*t+i))
            if a == 'mancha': q.update(manoI=(.10+.012*np.sin(15*t+i), -.27, .60), dedI=(-.9, -.2, .15), palI=(0, 1, 0)); k = dict(cab=(24, 0, 0), cara=c_(CORTE, t, i, gz=-.9))
            else: q.update(PELO); q['manoI'] = (.40, -.10+.02*np.sin(9*t+i), 1.33+.02*np.sin(9*t+i)); k = dict(cab=(-6, 4, 14), cara=c_(CORTE, t, i, gx=.7, gz=.6))
            es[i].posa(pos=(X, Y, 0), giro=g, **{**q, **k}); 
            if a == 'mancha': ma[i].matrix_world = es[i].M['pec']@Matrix.Translation((-.045, -.152, .665))@Matrix.Diagonal((.052, .012, .042, 1))
            else: ma[i].location = (0, 0, -5)
        p.g.location = (.55, -.45, .0); p.g.rotation_euler[2] = 2.4; p.gira(20*np.sign(np.sin(3*t)), 14*(np.sin(7*t) > .5)); C.pon((.35-.25*t/D, -4.6-.55*E(t, 0, D), 4.0+.55*E(t, 0, D)), (0, .15, .55), foco=6.2)
    return f
def _apunta(k, x=.0): return dict(manoI=(.17+x, -.30-.26*k, .86), dedI=(-.12, -1, .06), palI=(-.5, 0, -1), codoI=(1, .2, -.5))
def archivador():
    g = vacio((0, 0, 0)); m = mat('arch', '#5DA399', .6, ruido=.05); caja((0, 0, .46), (.92, .5, .92), m, g, .03); D_ = vacio((0, -.25, .62), g); caja((0, -.02, 0), (.82, .04, .36), mat('arch2', '#74B8AC', .6), D_, .02); caja((0, .20, -.14), (.76, .40, .02), mat('arch3', '#4A857C', .8), D_, .002); caja((0, -.048, .05), (.70, .012, .20), mat('eti', '#FFF7E8', .8), D_, .006); texto('VERGÜENZAS\nDE OTROS', (0, -.057, .05), .088, mat('etit', '#5A1A22', .7), D_, .002, 0)
    for s in (-1, 1): caja((s*.37, .18, -.03), (.02, .38, .24), mat('arch3', '#4A857C', .8), D_, .002)
    caja((0, -.07, -.10), (.22, .035, .035), mat('laton', '#E2B04A', .3, metal=.7), D_, .012); caja((0, -.26, .22), (.82, .04, .32), mat('arch2', '#74B8AC', .6), g, .02); caja((0, -.30, .24), (.22, .035, .035), mat('laton', '#E2B04A', .3, metal=.7), g, .012); return g, D_
def p21(D, w):
    global C; C = Camara(33, 3.2); G = _dorm2(calido=1., lamp=1.); G['manta'].pon(.3, cuerpo=0); n = nico(); c = Cerebrito(1.15); tb = torno((.52, -2.12, 0), [(.22, 0), (.22, .40)], mat('puf', '#FFC94D', .9, ruido=.05))
    def f(t):
        k = R(t, .25, .32, 1.4); av = E(t, 0, .5); n.posa(pos=(-.30, -1.75-.35*av, 0), giro=6, pecho=(8*k, 0, -8*k), cab=(4, -5*k, 6), cara=c_(PICARO, t, 1, open=.05*(1-E(t, .6, .8)), lid=.18, brol=-14, bz=.4), manoD=(-.27, -.10, .52), **mez(dict(manoI=(.30, -.10, .60), dedI=(0, -.4, -1), palI=(-1, 0, 0), codoI=(1, .2, -.5)), _apunta(k), float(np.clip(k, 0, 1))))
        c.posa(pos=(.52, -2.12, .40+.10*pulso(t, .1, .3)), giro=-8, cuerpo=(8*k, 0, 0), manoD=(-.17, -.24-.10*k, .33), manoI=(.34, -.02, .22), cara=c_(PICARO, t, 2, open=.06, w=.10)); C.pon((.10, -4.85+.12*t, 1.22), (.05, -2, 1.0))
    return f
def _arch(G):
    G['manta'].pon(.3, cuerpo=0); g, d = archivador(); g.location = (.18, -1.75, 0); return g, d
def p22(D, w):
    global C; C = Camara(34, 4); G = _dorm2(calido=1., lamp=1.); g, d = _arch(G); n = nico(); c = Cerebrito(1.0); r = vacio(); cil((0, 0, 0), .10, .035, mat('laton', '#E2B04A', .3, metal=.7), r, rot=(90, 0, 0)); cil((0, -.012, 0), .085, .03, mat('esf', '#FFF4E0', .6), r, rot=(90, 0, 0)); ag = vacio(padre=r); caja((0, -.03, .032), (.010, .006, .065), mat('neg', '#2B2340', .6), ag, .002); ag2 = caja((.02, -.03, 0), (.04, .006, .010), mat('neg', '#2B2340', .6), r, .002)
    def f(t):
        tm = [max(0, np.sin(18*t-.9*i)) for i in range(3)]; n.posa(pos=(-.62, -1.72, 0), giro=22, hipr=(0, -5, 0), cab=(2, 9, 6), manoI=(.35, -.16, 1.0+.016*tm[0]), dedI=(.75, -.5, -.05+.30*(tm[1]-.4)), palI=(0, 0, -1), codoI=(1, .5, .1), manoD=(-.27, -.06, .46), cara=c_(dict(smile=.05, w=.05, bz=.25, bx=.01), t, 2, gx=P(t, (D*.25, 0), (D*.35, .9), (D*.6, .9), (D*.7, 0)), gz=0, bzp=.6))
        to = np.floor(t*2)/2; c.posa(pos=(.20, -1.75, .92), giro=-8, cuerpo=(0, 4*np.sin(np.pi*t*2), 0), manoI=(.27, -.23, .30), manoD=(-.31, -.06, .20), pieD=(-.10, -.02, .0), cara=c_(dict(smile=-.1, w=.05), t, 1, gx=P(t, (D*.2, .8), (D*.3, 0), (D*.55, 0), (D*.62, .8)), gz=-.35, lid=.15)); m = c.mano('I', -.09); suelta(r, tuple(m+Vector((.05, -.03, .01))), (0, 0, 4), 1.15); ag.rotation_euler[1] = np.radians(60*np.floor(t*4)); C.pon((.10, -4.75+.10*t, 1.42), (-.04, -1.7, 1.10))
    return f
def polilla():
    g = vacio(); bola((0, 0, 0), (.016, .045, .016), mat('pol', '#B59A7A', .9), g, n=12); al = []
    for s in (-1, 1): h = vacio(padre=g); o = bola((s*.05, .0, 0), (.055, .042, .004), mat('pola', '#E6D3B0', .9, ruido=.15), h, n=16); bola((s*.055, .0, .004), (.014, .012, .003), mat('polb', '#8A6A4A', .9), h, n=10); al.append((s, h))
    for s in (-1, 1): bola((s*.009, -.044, .010), .008, mat('pupp', '#1A1420', .2), g, n=8)
    return g, al
def p23(D, w):
    global C; C = Camara(34, 4); G = _dorm2(calido=1., lamp=1.); g, d = _arch(G); n = nico(); c = Cerebrito(1.0); q, al = polilla(); q.scale = (1.5,)*3; ld = luz((.18, -2.1, 1.25), (.18, -2.0, .6), 5, .3, '#FFE9B8')
    def f(t):
        a = .36*R(t, .10, .28, 1.); d.location.y = -.25-a; tv = t-.42; fz = 1.0+.30*min(tv, 1.6) if tv > 0 else .6; X = -.10+.12*np.sin(4.2*tv)*min(1, max(tv, 0)*2); Y = -2.36-.05*np.cos(5*tv); q.location = (X, Y, fz+.05*np.sin(9*tv)) if tv > 0 else (.18, -2.1, .60); q.rotation_euler = (np.radians(35), 0, np.radians(25*np.cos(4.2*tv)))
        for s, h in al: h.rotation_euler[1] = np.radians(-s*(15+50*np.sin(42*t)))
        gx = np.clip((X-.0)*2, -1, 1); gz = np.clip((fz-1.15)*2.2, -1, .8) if tv > 0 else -.9; k = E(t, D*.55, D*.75); enc = R(t, D*.6, .3, 1.)*k
        n.posa(pos=(-.62, -1.72, 0), giro=26, pecho=(10, 0, 0), cab=(18-22*max(0, gz), 0, 14), manoI=(.36, -.22, 1.0), dedI=(.8, -.5, 0), palI=(0, 0, -1), codoI=(1, .5, .1), manoD=(-.27, -.06, .46), cara=c_(dict(SUSTO, pup=.95, open=.035), t, 2, gx=.55+.4*gx, gz=gz))
        c.posa(pos=(.30, -1.75, .92+.02*enc), giro=-10, cuerpo=(8*(1-k), 0, 0), manoI=(.34, -.10, .22+.12*enc), manoD=(-.34, -.10, .22+.12*enc), cara=c_(dic(dict(smile=.1, w=.05), PICARO, k), t, 1, gx=(-.4+.5*gx)*(1-k), gz=gz*(1-k))); C.pon((.08, -4.75+.2*E(t, 0, D), 1.42), (-.06, -1.75, 1.0))
    return f
def _cita():
    global C; C = Camara(37, 5); calle(); n = nico(); m = extra(2); g = vacio((0, -.35, 0)); torno((0, 0, .60), [(.34, 0), (.35, .02), (.34, .04)], mat('mesa', '#FFF4E0', .6), g); cil((0, 0, .3), .03, .6, mat('hierro', '#2F5560', .5), g); torno((0, 0, 0), [(.2, 0), (.18, .03)], mat('hierro', '#2F5560', .5), g); ta = []
    for x, c in ((-.13, CORAL), (.14, '#5DB6B0')): torno((x, -.06, .642), [(.03, 0), (.052, .03), (.055, .085), (.048, .085), (.045, .02)], mat('taza'+c, c, .5), g)
    for x, r in ((-.66, 62), (.66, -62)): silla((x, 0, 0), r, '#FFC94D')
    H = vacio((0, .15, 2.05)); mc, N, L, b = nuevo('cor_ll'); tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sp.inputs[0]); no = N.new('ShaderNodeMath'); no.operation = 'SINE'; mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 26; L.new(sp.outputs['X'], mu.inputs[0]); L.new(mu.outputs[0], no.inputs[0]); m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY_ADD'; m2.inputs[1].default_value = -.012; L.new(no.outputs[0], m2.inputs[0]); L.new(sp.outputs['Y'], m2.inputs[2]); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; L.new(m2.outputs[0], lt.inputs[0]); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(lt.outputs[0], mx.inputs[0]); A, B = [i for i in mx.inputs if i.type == 'RGBA']; A.default_value = hexc('#FFF1E4'); B.default_value = hexc('#F0394B'); o_ = next(q for q in mx.outputs if q.type == 'RGBA'); L.new(o_, b.inputs['Base Color']); L.new(o_, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .22; b.inputs['Roughness'].default_value = .35
    co = corazon(mc, .72); co.parent = H; bor = corazon(mat('borc', '#8E1F32', .5), .78); bor.parent = H; bor.scale = (1, 1, .55)
    def lab(s, r): p = vacio(padre=H); caja((0, 0, 0), (1.10, .05, .20), mat('cart', '#FFF7E8', .7), p, .02); texto(s, (0, -.032, 0), .135, mat('cartt', '#5A1A22', .6), p, .003, 0); p.rotation_euler[2] = r; p.location = (0, -.10 if r == 0 else .10, -.42); return p
    l1 = lab('LO QUE CREES', 0); l2 = lab('LA VERDAD', np.pi)
    return n, m, H, lt.inputs[1], l1, l2
def _charla(n, m, t, a=0., b=1.):
    n.posa(pos=(-.64, -.02, 0), giro=62, cab=(2, 3*np.sin(3*t), -20), manoI=(.16, -.42, .74+.04*np.sin(8*t)), dedI=(-.2, -1, .5), palI=(-.4, .2, 1), manoD=(-.20, -.36, .66), dedD=(.3, -1, 0), palD=(0, 0, -1), **SIT, cara=c_(dict(dic(CORTE, FELIZ, a)), t, 1, gx=.5, open=(.02+.045*abs(np.sin(10*t)))*(1-a)+.11*a, brol=14*(1-a), smile=.1+a))
    m.posa(pos=(.64, -.02, 0), giro=-62, cab=(3, -4*np.sin(2.4*t), 20), manoI=(.17, -.36, .86), dedI=(-.3, -.1, 1), palI=(0, 1, 0), manoD=(-.18, -.38, .66), dedD=(.3, -1, 0), palD=(0, 0, -1), **SIT, cara=c_(dic(SONRIE, FELIZ, a), t, 4, gx=-.5, low=.25))
def p24(D, w):
    n, m, H, nv, l1, l2 = _cita()
    def f(t): nv.default_value = -.27+.012*np.sin(5*t); H.scale = (max(.001, R(t, .25, .35, 1.6)),)*3; H.rotation_euler = (0, 0, np.radians(5*np.sin(2*t))); _charla(n, m, t); C.pon((.05*np.sin(t), -4.75+.05*t, 1.42), (0, 0, 1.47))
    return f
def p25(D, w):
    n, m, H, nv, l1, l2 = _cita(); cs = [corazon(mat('corz2', '#F0394B', .45, emis=.25), .11+.05*(i % 3)) for i in range(22)]; rg = np.random.default_rng(5).normal(size=(22, 2)); tl = D*.55
    def f(t):
        g = R(t, .05, .45, 1.); H.rotation_euler = (0, 0, np.pi*g); nv.default_value = P(t, (.35, -.27), (tl, .42)); pu = 1+.05*np.sin(14*t)*E(t, tl-.2, tl)+.10*pulso(t, tl-.05, .3); H.scale = (pu,)*3; a = E(t, tl-.1, tl+.3); _charla(n, m, t, a)
        for i, o in enumerate(cs): u = t-tl-.045*i; suelta(o, (.12*rg[i, 0]+.55*np.sign(rg[i, 0])*u*abs(rg[i, 0]+.3), -.12-.05*(i % 3), 2.28+(.75+.15*rg[i, 1])*u-1.25*u*u), (90, 0, 60*rg[i, 0]*u), min(1., u*9) if u > 0 else .001)
        C.pon((0, -4.6-.10*t, 1.42), (0, 0, 1.47))
    return f
def p26(D, w):
    global C; C = Camara(30, 8, 700); m, pon = peli_mat(); G = dormitorio(lampara=.8, calido=.7, peli=m); n = nico(); c = Cerebrito(.9); l = luz((0, -.9, 2.0), (0, .4, .7), 30, .8, '#FFE0A8', sombra=False)
    def f(t):
        pon(t*15); k = E(t, D*.28, D*.42); j = abs(np.sin(15*t))*k; l.data.energy = 30+6*np.sin(t*23); cama(n, t, 42+4*j, (22-6*k+5*j, 4*k, 8*k), x=-.24, manoI=(.34, -.24, .42+.02*j), manoD=(-.10, -.31, .46+.02*j), cara=c_(dic(dict(PENA, gz=.9), RIE, k), 0, 0, gz=.9, open=.15*k+.03*j, lid=.55*k)); G['manta'].pon(.0, x=-.24, cuerpo=.8)
        c.posa(pos=(.40, .20, .54+.03*j), giro=-4, cuerpo=(-12, 5*np.sin(9*t)*k, 0), manoI=(.22+.1*k, -.18, .24+.05*j), manoD=(-.20, -.20, .20+.05*j), cara=c_(dic(SONRIE, RIE, k), 0, 0, gz=.8, open=.12*k, lid=.4*k)); C.pon((-.32+.08*t, -3.3, 1.30), (.03, .2, 1.58))
    return f
def p27(D, w):
    global C; C = Camara(37, 2.8); G = _dorm2(calido=1., lamp=1.); n = nico(); c = Cerebrito(1.05); tc = D*.42; ch = [bola((0, 0, 0), .014, mat('chis', '#FFE9A8', .5, emis=2.5), n=8) for _ in range(14)]
    def f(t):
        a = P(t, (0, 0), (tc*.55, -.35), (tc, 1), (tc+.10, .96), (D*.75, .98)); z = 1.10; k = float(np.clip(a, 0, 1)); cama(n, t, 46, (26, 0, 26), x=-.42, manoI=(.40+.12*a, -.46, .86+.10*a), dedI=(.30-.1*a, -1, .15), palI=(1, .1, .1), codoI=(.7, .2, -.9), manoD=(-.33, -.24, .42), cara=c_(dic(SONRIE, FELIZ, k), t, 0, gx=.7, gz=-.05, lid=.0+.35*E(t, tc, tc+.3), low=.35)); G['manta'].pon(-.02, x=-.42)
        h = np.array(n.mano('I', .085, .045)); pc = np.array((.46, .02, .60)); sc = 1.05; loc = rot('Z', 18).T@(h-pc)/sc; ob = loc+np.array((.03, .0, -.01)); ini = np.array((-.34, -.10, .42)); m_ = tuple(ini*(1-k)+ob*k+np.array((.05, 0, 0))*min(a, 0)*-1)
        c.posa(pos=tuple(pc+np.array((0, 0, .03*k))), giro=18*0-0, cuerpo=(0, -5*k, 0), manoD=tuple((ini*(1-k)+(h-pc-np.array((0, 0, .03*k)))/sc*k+np.array((.012, 0, 0)))), manoI=(.32, -.04, .20+.06*k), cara=c_(dic(SONRIE, FELIZ, k), t, 2, gx=-.6, gz=.1, low=.3, lid=.35*E(t, tc, tc+.3)))
        for i, o in enumerate(ch): u = t-tc; an = i*2*np.pi/14; q = .34*(1-np.exp(-3.5*max(u, 0))); o.location = (h[0]+q*np.cos(an), h[1]-.03, h[2]+q*np.sin(an)-.05*max(u, 0)); o.scale = (max(.0001, .015*np.clip(1-u/1.3, 0, 1)*(u > 0)),)*3
        C.pon((.10-.05*t/D, -2.55+.16*E(t, 0, D), 1.36), (.03, .1, 1.04))
    return f
def p28(D, w):
    global C; C = Camara(46, 7); W = edificio(); n = nico(); a = extra(4); n.corta(.44); a.corta(.44); v = avion(); v.scale = (1.35,)*3
    for i, ((r, c), (x, z, b, li)) in enumerate(W.items()): on = (r, c) in ((0, 0), (1, 1)); b.inputs['Emission Strength'].default_value = .65 if on else (.10 if (r*3+c) % 4 == 0 else 0); li.data.energy = 6 if on else 0
    x0, z0 = W[(0, 0)][:2]; x1, z1 = W[(1, 1)][:2]; ts = D*.20; tf = D*.74
    def f(t):
        q = P(t, (0, 0), (ts-.08, -.4), (ts+.08, 1), (ts+.5, .8)); n.posa(pos=(x0, .28, z0-1.02), giro=22, pecho=(6*q, 0, 0), cab=(-6, 0, 12), manoI=(.36+.03*q, -.16-.34*max(q, 0)+.1*min(q, 0), 1.15-.05*q), dedI=(.1, -.6, .8), palI=(-.8, -.4, 0), manoD=(-.24, -.24, .62), cara=c_(SONRIE, t, 1, gx=.8, gz=.45))
        u = lin(t, ts, tf); e = u*u*(3-2*u)*.5+u*.5; p0 = np.array(n.mano('I', .11, .05, .02)); p1 = np.array((x1-.20, -.36, z1-.20)); 
        def tr(e): return p0*(1-e)+p1*e+np.array((0, -.75*np.sin(np.pi*e), .30*np.sin(2*np.pi*e)*.55-.25*np.sin(np.pi*e)))
        pp = tr(e); d = tr(min(1, e+.02))-tr(max(0, e-.02)); M = Vector(-d).to_track_quat('Y', 'Z').to_matrix().to_4x4(); v.matrix_world = Matrix.Translation(pp)@M@Matrix.Rotation(np.radians(-25*np.sin(np.pi*e)), 4, 'Y')@Matrix.Scale(1.35, 4)
        k = E(t, tf-.45, tf); s = E(t, tf-.05, tf+.25); a.posa(pos=(x1, .28, z1-.96), giro=-20*(1-s), cab=(4*s, 0, -10*(1-s)), manoD=(-.22-.0*k, -.42, .62+.30*k), dedD=(.2, -.5, .8), palD=(.6, .1, .2), manoI=(.24, -.42*k-.1, .62+.30*k), dedI=(-.2, -.5, .8), palI=(-.6, .1, .2), cara=c_(dic(dict(lid=.4, smile=-.4, w=.06, brol=10), FELIZ, s), t, 3, gx=-.6*(1-s), gz=-.35)); C.pon((-.60, -5.6, .75+.12*t/D), (-.65, 0, .74))
    return f
def p29(D, w):
    global C; C = Camara(33, 9); G = sala(); n = nico(); c = Cerebrito(1.15); es = [extra(i) for i in (0, 1, 2, 3, 4, 5)]; po = pardillo(); p = paloma(); fr = [(-.95, -1.0), (-.42, -1.05), (.95, -1.0), (-1.05, .1), (-.38, .15), (.34, .15), (1.02, .1)]; q = [es[0], n, es[2], es[3], es[1], es[5], po]; caja((0, .1, .16), (3.0, .75, .32), mat('tarima_x', '#C99B66', .8, ruido=.08), None, .03); p.g.location = (-.04, -1.62, .0); p.g.scale = (1.15,)*3
    es[4].ver(False)
    def f(t):
        for i, (o, (x, y)) in enumerate(zip(q, fr)):
            t0 = .08+.09*((i*3) % 7); k = R(t, t0, .28, 1.5); kk = float(np.clip(k, 0, 1)); an = .045*np.sin(10*t+i)*kk; o.posa(pos=(x, y, .32 if y > -.5 else 0), hip=(0, 0, .02*abs(np.sin(5*t+i))), cab=(-3, 5*np.sin(3*t+i), -x*8), manoI=(.28+.10*kk+an*.6, -.10, .47+.86*k), dedI=(.05+an*3, 0, 1) if kk > .3 else None, palI=(0, -1, 0) if kk > .3 else None, codoI=(1, .1, -.3), cara=c_([FELIZ, SONRIE, RIE][i % 3], t, i, lid=.1 if i % 3 == 2 else 0))
        k = R(t, .2, .28, 1.5); c.posa(pos=(.40, -1.05, .10*pulso((t*2) % 1, 0, .5)*(t > .5)), manoI=(.34, -.03, .26+.42*k), manoD=(-.34, -.03, .26+.42*k*(t > .5)), cara=c_(FELIZ, t, 2)); p.gira(8*np.sin(2*t), 0, pulso(t, D*.5, .16)); C.pon((.1-.1*t/D, -5.1-.06*t, 1.38), (.02, 0, .98), foco=4.3)
    return f
def p30(D, w):
    global C; C = Camara(43, 2.4); calle(); banco((1.35, .9, 0), -65); n = nico(); a = extra(4)
    def f(t):
        k = E(t, D*.55, D*.75); n.posa(cab=(0, 0, P(t, (.1, 14), (.5, -4))), hip=(.01*np.sin(3*t), 0, 0), manoI=(.28, -.06, .44), manoD=(-.28, -.06, .44), cara=c_(dic(SONRIE, dict(open=.02, w=.045, smile=0, bz=.8), k), t, 2, gx=P(t, (.2, .5), (.5, -.15))))
        e = P(t, (.1, -.55), (.55, 0)); a.posa(pos=(-.73+e, -1.45, -.08), giro=172, cab=(-3, 4*np.sin(5*t), 0), **salD(t, 10), cara=FELIZ); _cam1(t, D)
    return f
def p31(D, w):
    global C; C = Camara(43, 2.4); calle(); banco((1.35, .9, 0), -65); n = nico(); a = extra(4); tv = D-.95
    def f(t):
        g = P(t, (.10, 0), (.45, 128), (max(.75, tv-.45), 128), (tv-.08, 0)); u = R(t, tv, .26, 1.5); k = float(np.clip(u, 0, 1)); T = t-D; b = k*abs(np.sin(9*T*.5)); s_ = {q: v for q, v in sal(T).items() if q != 'codoI'}; h = mez(dict(manoI=(.28, -.06, .44), dedI=(.25, -.1, -1), palI=(-1, 0, 0)), s_, k)
        gi = g*.55; e = E(t, tv-.1, tv+.15); ca = dic(dict(open=.02, w=.045, smile=0, bz=.8), FELIZ, e); hz = .10*pulso(t, tv, .30)
        n.posa(pos=(0, 0, hz), giro=gi, hip=(.02*np.sin(4.5*T)*k, 0, .018*b), hipr=(0, 3*np.sin(4.5*T)*k, 0), pecho=(-2*k, (-4+3*np.sin(4.5*T))*k, g*.15), cab=(-3*k, 5*np.sin(4.5*T+.6)*k, g*.30+4*k), cara=c_(ca, 0, 0, lid=pulso(t, tv-.45, .16), gx=P(t, (.02, 0), (.2, .95), (max(.7, tv-.5), .95), (tv-.2, 0)), open=ca['open']+.02*np.sin(9*T)*k), pieI=(.1, 0, 0) if gi < 2 else None, pieD=(-.1, 0, 0) if gi < 2 else None, manoD=(-.30, -.04, .42), **h)
        a.posa(pos=(-.73, -1.45, -.08), giro=172, cab=(-3, 4*np.sin(5*t), 0), **salD(t, 10), cara=FELIZ); fu = E(t, tv+.1, tv+.5); a.obj.location = (0, 0, 0)
        if fu > 0: a.posa(pos=(-.73-1.2*fu, -1.45, -.08), giro=172, **salD(t, 10), cara=FELIZ)
        _cam1(0 if t > tv else 0, D)
    return f
# ---------- material previo: pelicula del techo y fotos del album
def peli(D, w):
    f = p2(1.9, w); 
    def g(t): f(t); C.c.shift_y = 0; C.pon((.0, -4.9, 1.2), (-.05, 0, .95), lente=62)
    return g
def fotos(D, w):
    global C; C = Camara(50, 8, 960); calle(); n = nico(); e = [extra(i) for i in (0, 1, 2, 5)]
    def f(t):
        i = int(t+.5); [q.ver(j in ((0, 1), (2,), (1, 3), (0, 1, 2, 3))[i]) for j, q in enumerate(e)]
        if i == 0: n.posa(cara=FELIZ, manoI=(.42, -.1, .92), manoD=(-.42, -.1, .92), dedI=(1, 0, 0), dedD=(-1, 0, 0)); e[0].posa(pos=(-.62, .08, 0), giro=14, cab=(0, -8, 0), cara=RIE); e[1].posa(pos=(.64, .08, 0), giro=-14, cab=(0, 8, 0), cara=FELIZ); C.pon((0, -4.6, 1.2), (0, 0, 1.08), lente=48)
        if i == 1: n.posa(pos=(-.34, 0, 0), giro=10, cab=(0, 9, 0), cara=dict(FELIZ, lid=.0), manoD=(-.5, -.1, 1.2), dedD=(-.1, 0, 1), palD=(0, -1, 0)); e[2].posa(pos=(.34, 0, 0), giro=-10, cab=(0, -9, 0), cara=RIE); C.pon((0, -3.2, 1.25), (0, 0, 1.17), lente=52)
        if i == 2: n.posa(pos=(0, 0, .28), cara=RIE, **sal(0, 9, 0), **salD(0, 9, 0), pieI=(.18, .1, .1), pieD=(-.18, .15, .05)); e[1].posa(pos=(-.85, .1, .18), cara=FELIZ, **sal(0, 9, 0), **salD(0, 9, 0)); e[3].posa(pos=(.85, .1, .2), cara=FELIZ, **sal(0, 9, 0), **salD(0, 9, 0)); C.pon((0, -5.4, .9), (0, 0, 1.05), lente=48)
        if i == 3: n.posa(cara=FELIZ, manoI=(.18, -.4, 1.0), dedI=(0, -.3, 1), palI=(0, -1, 0)); [q.posa(pos=(x, y, 0), giro=-x*12, cab=(0, x*8, 0), cara=[FELIZ, RIE, SONRIE, FELIZ][j]) for j, (q, x, y) in enumerate(zip(e, (-.66, .66, -.36, .38), (.12, .12, .8, .8)))]; C.pon((0, -4.6, 1.35), (0, 0, 1.13), lente=48)
    return f
