"""Planos de "¿Le gustas o no?" (la duda engancha). Azul = tranquilo, rosa = enganchado."""
from planos_patata import *
from planos_puerta import barba
from planos_calma import cine, apaga_todo, halo, piel_viva
AZ, RO = '#4F8CFF', '#FF4FA0'
def bs(o): return next(q for q in o.active_material.node_tree.nodes if q.type == 'BSDF_PRINCIPLED')
def em(o, v): bs(o).inputs['Emission Strength'].default_value = v
def tinte(l, k): a, b = AS(hexc(AZ)[:3]), AS(hexc(RO)[:3]); l.data.color = tuple(a*(1-k)+b*k)
def teatro(m='#5A57B8', f=.75, c=(0, 0, 1.1), e=1.):
    """luz de cine: principal lateral, relleno debil y contraluz de color"""
    apaga_todo(); cine(); mundo(m, f); c = AS(c); bpy.context.scene.eevee.shadow_resolution_scale = .5
    return dict(clave=luz(tuple(c+(-1.6, -2.3, 1.3)), tuple(c), 125*e, .42, '#FFE6D2'), rell=luz(tuple(c+(1.9, -2.3, .1)), tuple(c), 24*e, 1.6, '#7C9BFF', sombra=False), contra=luz(tuple(c+(1.3, 1.1, .95)), tuple(c), 95*e, .5, RO, sombra=False), contra2=luz(tuple(c+(-1.4, 1.0, .9)), tuple(c), 45*e, .5, AZ, sombra=False))
def coraz(i=0, e=.16, c='#FF2F6E', em_=.5): return corazon(mat('coq%s' % c, c, .35, emis=em_), e)
def lluvia(cs, t, t0, p, dx=.5, v=.9, e=1., d=1.5):
    for i, o in enumerate(cs):
        u = (t-t0-.05*i)/d; q = ((i*.618) % 1-.5)*2; suelta(o, (p[0]+q*dx*(.35+u), p[1]+.03*(i % 3), p[2]+v*u+.05*np.sin(6*u+i)), (90, 0, 16*np.sin(5*u+i)), max(1e-3, e*np.sin(np.pi*min(max(u, 0), 1))**.6))
class Burbuja:
    """globo de chat con los tres puntos de "escribiendo" """
    def __init__(s):
        s.g = vacio(); m = mat('burb', '#FFFDF8', .6, emis=.25); caja((0, 0, 0), (.50, .07, .25), m, s.g, .06); bola((-.20, 0, -.13), (.055, .03, .045), m, s.g, n=14); bola((-.27, 0, -.185), (.028, .02, .024), m, s.g, n=12); s.p = [bola((x, -.045, 0), .037, mat('burp', '#8B4BD8', .5, emis=.3), s.g, n=16) for x in (-.13, 0, .13)]
    def act(s, t, p, k, r=0):
        suelta(s.g, p, (0, r, -6), max(1e-3, k)); [setattr(o, 'location', (x, -.045, .035*max(0, np.sin(9*t-i*.9)))) for i, (o, x) in enumerate(zip(s.p, (-.13, 0, .13)))]
def estrella():
    a = np.linspace(0, 2*np.pi, 11)[:10]+np.pi/2; c = bpy.data.curves.new('es', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; p = c.splines.new('POLY'); p.points.add(9); p.use_cyclic_u = True
    for i, q in enumerate(a): d = .085 if i % 2 == 0 else .038; p.points[i].co = (d*np.cos(q), d*np.sin(q), 0, 1)
    c.extrude = .012; c.bevel_depth = .008; c.materials.append(mat('estq', '#FFE27A', .4, emis=.9)); return enl(bpy.data.objects.new('es', c))
def interr(tam=.6, c='#FFD84A', padre=None, em_=.45): o = titulo('?', (0, 0, 0), tam, c, padre, .07, em_); return o
# ---------- la cama: empieza y acaba el video ----------
def _alcoba():
    G = dormitorio(hora='3:07', color='#6A3FA0'); T = dict(pared_d='#4A3F96', techo_d='#3A3280', madera_d='#8A4F4A', madera2='#6F3C44', tarima='#4A3560', cortina='#C0486E', ceram='#D0607A')
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and o.data.materials and o.data.materials[0].name.split('|')[0] in T: k = o.data.materials[0].name.split('|')[0]; liso(o, mat(k+'_q', T[k], .8, ruido=.05, escala=6))
    G['manta'].pon(.22, 0, 1.); L = teatro('#5862C8', .70, (0, .4, 1.15)); L['clave'].data.energy = 80; H = halo((0, 1.10, 1.42), .92, '#FF9AC0', '#7A2FD0', .8, 'haloq'); n = nico(); c = Cerebrito(1.05); mo = movil('#FFB0DC', 2.2); b = Burbuja(); lt = luz((0, -.12, 1.0), (0, .5, 1.3), 0, .2, '#FF8AD0', sombra=False); lt2 = luz((-.30, -.45, .95), (-.5, .2, .9), 0, .25, '#FF8AD0', sombra=False); q = interr(.42)
    luz((1.10, .55, 1.0), (.3, .4, .6), 10, .15, '#FFB45E', 'POINT', sombra=False)
    ESP = dict(open=.035, w=.085, smile=1.0, bz=.8, low=.05); TRI = dict(open=0, w=.055, smile=-.65, bz=.45, brol=18)
    def pon(t, on, k=1., du=0., kc=1.):
        """on: burbuja 0-1; k: movil en la mano 0-1; du: tamano del interrogante"""
        s = min(max(on, 0), 1); a = dict(MB); b_ = {**TELD, **TELI, 'manoD': (-.13, -.40, .66), 'manoI': (.15, -.41, .63)}; m_ = mez({q_: a[q_] for q_ in a}, {q_: b_[q_] for q_ in a}, k)
        ca = dic(TRI, ESP, s) if k > .5 else dic(dict(open=0, w=.06, smile=.1, lid=.55, low=.2), TRI, k*2)
        encama(n, t, 0, giro=4, cab=(9*k-3*(1-k), 2*np.sin(1.7*t), 5+3*np.sin(1.1*t)), **m_, cara=c_(ca, t if abs(t) > .3 else .3, 1, gz=-.55*k+.2*(1-k)+.35*pulso(on, .2, .6)*0, gx=.20*k+.45*(1-k)*0)); telf(n, mo)
        if k < 1: p1 = mo.matrix_world.translation.copy(); z = k; suelta(mo, tuple(AS(p1)*z+AS((.24, -.36, .735))*(1-z)), (-90+65*z, 0, 160), 1.2)
        c.posa(pos=(-.50, .26, .52+.02*abs(np.sin(5*t))*s), giro=22, cuerpo=(4, 5*np.sin(5*t)*s, 0), manoD=(-.30, -.12, .24+.12*s), manoI=(.28, -.16, .26+.16*s), cara=c_(dic(dict(PICARO, lid=.3), FELIZ, s*kc), t if abs(t) > .3 else .3, 3, gx=.6, gz=.1))
        b.act(t, (.385, -.02, 1.66), .82*on, 3*np.sin(2*t)); suelta(q, (.40, -.02, 1.62+.02*np.sin(5*t)), (90, 0, 10*np.sin(4*t)), max(1e-3, du)); lt.data.energy = 1.5+3.5*s*k; lt2.data.energy = 5*s; tinte(L['contra'], s); em(H, .35+.60*s)
    return pon, n, c
def _camq(t, k): C.pon((.03+.05*np.sin(.8*t), -2.95+.35*k, 1.46), (.0, .4, 1.13), t, 0, foco=3.2-.35*k)
def pq1(D, w):
    global C; C = Cam(40, 4.0, yc=900); pon, n, c = _alcoba(); te, tc, tg = w('engancha', .3), w('claro', .65), w('gustas', .9); cs = [coraz(i, .11) for i in range(7)]
    def f(t):
        on = 1-E(t, te-.05, te+.06)+R(t, tc-.35, .28, 1.8)*(1-E(t, tg+.02, tg+.12)); on = max(0, on); pon(t, on, 1., R(t, tg+.08, .25, 2.)); lluvia(cs, t, tc-.25, (-.10, -.08, 1.62), .62, .30, 1., 1.3); _camq(t, E(t, 0, D)); return
    return f
def pq17(D, w):
    global C; C = Cam(40, 4.0, yc=900); pon, n, c = _alcoba(); tv, tm, te = w('vuelves', .35), w('mirar', .45), w('escrito', .7)
    def f(t):
        k = E(t, tm-.35, tm+.10); on = R(t, te+.05, .30, 1.7); pon(t-D, on, k); a = E(t, 0, D); C.pon((.03+.05*np.sin(.8*(t-D)), -2.60-.35*a, 1.46), (.0, .4, 1.13), t, 0, foco=2.85+.35*a)
    return f
# ---------- el plato del experimento ----------
XS = (-.84, 0, .84)
def cortinon(c='#5B2FA8', y=1.75, luces=True):
    """telon de terciopelo con focos arriba: el fondo nunca queda vacio"""
    nx = 220; x = np.linspace(-4, 4, nx); o = rejilla(nx, 8, mat('telq'+c, c, .75), 'telq'); X = np.stack([np.stack([x, y+.10*np.sin(x*11+.5*np.sin(x*3))*(1-.25*z/4), np.full(nx, z)], 1) for z in np.linspace(0, 5, 8)], 1); sube(o, X); [solo(luz((q, y-1.1, .15), (q*.8, y, 2.2), e, .4, k, sombra=False), [o]) for q, e, k in ((-1.5, 60, AZ), (1.5, 60, RO), (0, 34, '#8B5BFF'))]
    if luces: a = np.linspace(-1.75, 1.75, 15); [bola((q, y-.35, 2.62+.16*(q/1.75)**2), .040, mat('bomq', '#FFD890', .4, emis=3.2), n=12) for q in a]; cil((0, y-.30, 2.72), .0001, .01, mat('neg', '#2B2340', .6))
def _plato(quien=(0, 1, 2)):
    limbo('#3A2E8C'); L = teatro('#4E50B4', .60, (0, 0, 1.1)); cortinon(); ex = {}; H = {}; S = {}
    for i in quien:
        ex[i] = extra((0, 4, 2)[i], **({'estilo': 'melena', 'pelo_c': '#3A2230'} if i == 0 else {})); x = XS[i]; cil((x, 0, .07), .37, .14, mat('podio', '#4B4FC0', .4)); cil((x, 0, .145), .38, .025, mat('aro%d' % i, '#8FB4FF', .4, emis=.6)); H[i] = halo((x, .9, 1.20), .60, '#7FA8FF', '#3A2FC0', .5, 'hq%d' % i); S[i] = luz((x-.2, -1.9, 3.0), (x, 0, 1.), 0, .15, '#FFF0DC', 'SPOT', 32, sombra=False); ex[i].mo = movil(['#A8D0FF', '#A9E3CF', '#FFB0DC'][i], 1.8)
    return L, ex, H, S
def de_pie(e, x, t, s=0, k=0., **o):
    """de pie con el movil; k = cuanto le gusta"""
    e.posa(**{**dict(pos=(x, 0, .155), squash=resp(t, s)), **PIE, **TELD, **TELI, **o}); telf(e, e.mo, 1.1)
def tono_h(H, k):   # el halo pasa de azul a rosa
    r = [q for q in H.active_material.node_tree.nodes if q.type == 'VALTORGB'][0].color_ramp.elements; mz = lambda a, b: tuple(AS(hexc(a))*(1-k)+AS(hexc(b))*k); r[0].color = mz('#7FA8FF', '#FFB0D0'); r[1].color = mz('#3A2FC0', '#F0307A'); em(H, .5+.45*k)
def ficha(x, cont, z=1.98):
    g = vacio((x, -.05, z)); caja((0, 0, 0), (.74, .05, .40), mat('fich', '#FFFDF6', .7, emis=.12), g, .05); caja((0, .012, 0), (.80, .045, .46), mat('fichb', '#8B4BD8', .6), g, .06); cont(g); return g
def tres_cor(n):
    def h(g):
        for i in range(n): o = coraz(i, .19); o.parent = g; o.location = ((i-(n-1)/2)*.22, -.045, 0)
    return h
def pq2(D, w):
    global C; C = Cam(36, 5.6, yc=1015); L, ex, H, S = _plato(); L['clave'].data.energy = 45; L['contra'].data.energy = 60; tg, tm = w('ganó', .6), w('menos', .8); m = mat('oro', '#FFC23D', .25, metal=.55, emis=.10); cu = vacio(); torno((0, 0, 0), [(.15, 0), (.15, .04), (.035, .08), (.035, .20), (.16, .30), (.21, .52), (.19, .52), (.0, .34)], m, cu); [torno((q*.21, 0, .40), [(.07, -.015), (.09, 0), (.07, .015)], m, cu, 20, (90, 0, 0)) for q in (-1, 1)]; q = interr(.30, '#7A2FD0', cu); q.location = (0, -.215, .39); cf = confeti(34)
    def f(t):
        for i, e in ex.items(): a = t > .12+.28*i; S[i].data.energy = 330*a; em(H[i], .8*a+.02); g = E(t, tg-.15, tg+.1); de_pie(e, XS[i], t, i, cab=(6-14*g, 0, (4-8*i*0)), cara=c_(dic(dict(open=0, w=.06, smile=.2), dict(SUSTO, open=.05), g), t, i, gz=-.6+1.4*g, gx=-.5*XS[i]*g)); e.mo.scale = (1e-3,)*3 if 0 else e.mo.scale
        h = bota(t, tg+.05, 1.2, .16, .4); suelta(cu, (0, -.35, 1.90+h if t > tg-.12 else 9), (0, 0, 22*np.sin(3*(t-tg))), .92); lanza(cf, t, tg+.10, (0, -.6, 2.2), .8); C.pon((.20*np.sin(.5*t), -4.75+.35*E(t, 0, D), 1.55), (0, 0, 1.25), t, golpe(t, tg+.05, .02), foco=4.7)
    return f
def pq3(D, w):
    global C; C = Cam(38, 4.5, yc=1015); L, ex, H, S = _plato((1,)); L['clave'].data.energy = 110; t4, tc, tv = w('cuarenta', .1), w('chicos', .6), w('visto', .8); n47 = titulo('47', (0, 0, 0), .52, '#FFD84A', None, .06, .5); al = [extra(0, estilo='melena', pelo_c='#3A2230'), extra(2), extra(6)]; L['clave'].location = (-.35, -3.0, 2.7); L['clave'].rotation_euler = (Vector((0, .3, 1.1))-L['clave'].location).to_track_quat('-Z', 'Y').to_euler(); L['clave'].data.energy = 150; oj = []; g = vacio(); caja((0, 0, -.03), (1.0, .05, .48), mat('fich', '#FFFDF6', .7, emis=.12), g, .06); caja((0, .012, -.03), (1.06, .045, .54), mat('fichb', '#8B4BD8', .6), g, .07); texto('HAN VISTO TU PERFIL', (0, -.03, -.19), .078, mat('txev', '#7A2FD0', .8), g, .002, 0); L_ = [ojitos(g, (x, -.03, .06), .062, .068) for x in (-.30, 0, .30)]
    def f(t):
        j = E(t, tv-.12, tv+.1); de_pie(ex[1], 0, t, 2, cab=(6-10*j, 0, 6*j), cara=c_(dic(dict(open=0, w=.06, smile=.3), dict(SUSTO, smile=.9, open=.07, w=.09), j), t, 2, gz=-.6+1.4*j))
        for i, e in enumerate(al): x = (-.62, .62, 0)[i]; r = R(t, t4+.08*i, .3, 1.2); e.posa(pos=(x*1.02, .62+.25*(i == 2), .02-1.0*(1-r) if i != 2 else -.02-1.6*(1-r)), **PIE, **TELD, **TELI, giro=-x*14, squash=resp(t, i), cara=c_(dict(open=0, w=.06, smile=.3), t, i+1, gz=-.6))
        r = R(t, t4, .28, 2.)*(1-E(t, tc-.2, tc-.05)); suelta(n47, (0, -.35, 1.92), (90, 0, -4+3*np.sin(5*t)), max(1e-3, r)); k = R(t, tc-.08, .3, 1.7); suelta(g, (0, -.35, 1.90), (0, 3*np.sin(4*t), 0), max(1e-3, k)); [mira(o, (x, -.03, .06), .062, .068, .8*np.sin(5*t+i*.5)*(1-j), -.9*j) for i, (o, x) in enumerate(zip(L_, (-.30, 0, .30)))]; S[1].data.energy = 140; em(H[1], .7)
        C.pon((.12-.2*E(t, 0, D), -3.75+.35*E(t, 0, D), 1.62), (0, 0, 1.38), t, golpe(t, t4, .012), foco=3.5)
    return f
def _una(i, cont, D, w, clave, gusta, cara1, sigue=0):
    """una chica recibe su ficha"""
    global C; C = Cam(40, 3.6, yc=1015); L, ex, H, S = _plato(); x = XS[i]; tk = w(clave, .55); g = ficha(x, cont); cs = [coraz(j, .10) for j in range(6 if gusta > .3 else 2)]; [setattr(v, 'location', AS(v.location)+(x, 0, 0)) for v in L.values()]
    def f(t):
        k = E(t, tk-.05, tk+.25)*gusta; j = E(t, tk-.05, tk+.12); r = R(t, tk-.28, .28, 1.8)
        for q, e in ex.items():
            if q == i: de_pie(e, x, t, q, cab=(7-10*j, 5*np.sin(7*t)*k, 0), cara=c_(dic(dict(open=0, w=.06, smile=.1), cara1, j), t, q+1, gz=-.6+1.35*j)); S[q].data.energy = 190
            else: de_pie(e, XS[q], t, q, cab=(8, 0, 0), cara=c_(dict(open=0, w=.06, smile=.1), t, q, gz=-.6)); S[q].data.energy = 0
            tono_h(H[q], k if q == i else 0); em(H[q], (.55+.35*k) if q == i else .05)
        suelta(g, (x, -.15, 1.98+.015*np.sin(4*t)), (0, 3*np.sin(3*t), 0), max(1e-3, r)); lluvia(cs, t, tk+.02, (x, -.1, 1.3), .45, .6); tinte(L['contra'], .25+.75*k); a = E(t, 0, .45); C.pon((x-.55*(1-a)*(i > 0)+.10*t/D, -3.35+.25*E(t, 0, D), 1.64), (x-.45*(1-a)*(i > 0), 0, 1.42), t, golpe(t, tk, .010), foco=3.2)
    return f
def pq4(D, w): return _una(0, tres_cor(3), D, w, 'mucho', .55, dict(FELIZ, open=.08))
def pq5(D, w): return _una(1, tres_cor(1), D, w, 'normal', .15, dict(open=0, w=.07, smile=.25, bz=.2, brol=5))
def pq6(D, w):
    global C; C = Cam(40, 3.6, yc=1015); L, ex, H, S = _plato(); x = XS[2]; e = ex[2]; tm, tn, ts = w('mucho', .4), w('normal', .6), w('sabe', .85); A, B = ficha(x, tres_cor(3)), ficha(x, tres_cor(1)); Q = ficha(x, lambda g: interr(.40, '#F0307A', g).__setattr__('location', (0, -.05, 0))); [setattr(v, 'location', AS(v.location)+(x, 0, 0)) for v in L.values()]; q = interr(.26)
    def f(t):
        a, b, c = t < tn-.12, tn-.12 <= t < ts-.22, t >= ts-.22; k = .25+.45*E(t, tm, tn)+.30*E(t, ts, ts+.3); [suelta(o, (x, -.15, 1.98), (0, 3*np.sin(3*t), 180*(1-E(t, t0, t0+.22)) if t0 > .1 else 0), max(1e-3, (R(t, tm-.28, .28, 1.8) if o is A else 1.) if v else 0)) for o, v, t0 in ((A, a, 0), (B, b, tn-.12), (Q, c, ts-.22))]
        s = np.sin(6*t); de_pie(e, x, t, 3, cab=(-3, 12*E(t, ts, ts+.25), 9*s*(tm < t < ts)), cara=c_(dic(dict(FELIZ, open=.05) if a and t > tm else dict(CORTE) if b else dict(SUSTO, open=.05), dict(SUSTO, smile=-.1, brol=12), E(t, ts-.1, ts+.1)), t, 3, gz=.75, gx=.25*s)); S[2].data.energy = 190; S[0].data.energy = 0
        for i in (0, 1): de_pie(ex[i], XS[i], t, i, cab=(0, 0, 25*E(t, tm, tm+.4)), cara=c_(dict(open=0, w=.06, smile=.1), t, i, gx=.8)); em(H[i], .05)
        tono_h(H[2], k); tinte(L['contra'], k); suelta(q, (x+.52, -.1, 1.45+.05*np.sin(5*t)), (90, 0, 14*s), max(1e-3, R(t, ts+.10, .25, 2.))); z = E(t, 0, .45); C.pon((x-.55*(1-z)+.10*t/D, -3.35+.40*E(t, tm, D), 1.64), (x-.45*(1-z), 0, 1.42), t, golpe(t, ts-.1, .012), foco=3.1)
    return f
def pq7(D, w):
    global C; C = Cam(36, 5.6, yc=1015); L, ex, H, S = _plato(); L['clave'].data.energy = 90; ta, tl, ts = w('atraídas', .5), w('las', .6), w('sabían', .85); K = [corazon(mat('cm%d' % i, '#FF2F6E', .35, emis=.45), .30) for i in range(3)]; cs = [coraz(j, .13) for j in range(14)]; ts = max(ts-.1, ta+.5)
    def f(t):
        g = E(t, ts-.1, ts+.2); bt = 1+.10*abs(np.sin(9*t))
        for i, e in ex.items():
            v = (.62, .36, .50+1.15*R(t, ts-.05, .35, 1.8))[i]*R(t, .1+.12*i, .3, 1.5); suelta(K[i], (XS[i], -.1, 1.95+.12*(v > 1)), (90, 0, 5*np.sin(5*t+i)), max(1e-3, v*(bt if i == 2 else 1.))); k = (.35, .1, .4+.6*g)[i]; tono_h(H[i], k); em(H[i], (.5-.4*g) if i < 2 else .5+.5*g); S[i].data.energy = (150*(1-.8*g) if i < 2 else 150+120*g)*(1 if t > ts-.2 else .4+.6*(int(t*6) % 3 == i))
            de_pie(e, XS[i], t, i, cab=(-4*(i == 2)*g, 7*np.sin(8*t)*g*(i == 2), 26*g*(1, .9, 0)[i]), cara=c_(dic(dict(open=0, w=.07, smile=.4), dict(FELIZ, open=.11) if i == 2 else dict(SUSTO, open=.05), g), t, i, gz=.6, gx=.8*g*(i < 2)))
        lluvia(cs, t, ts, (XS[2], -.1, 1.5), .55, .8, 1.1, 1.6); a = E(t, ts-.15, ts+.35); C.pon((.50*a, -4.75+1.0*a+.1*t, 1.58), (.48*a, 0, 1.32), t, golpe(t, ts, .022), foco=4.8-1.0*a)
    return f
def pq8(D, w):
    global C; C = Cam(40, 3.6, yc=1015); L, ex, H, S = _plato((2,)); x = XS[2]; e = ex[2]; [setattr(v, 'location', AS(v.location)+(x, 0, 0)) for v in L.values()]; tp, tq = w('más', .4), w('pensaban', .6); nu = []
    for i, (dx, z, s) in enumerate(((-.42, 1.86, .62), (.40, 2.02, .70), (-.08, 2.16, .55), (-.52, 1.42, .45), (.55, 1.52, .48))): g = nube_idea('#FFE3F0'); h = extra((5, 1, 5, 1, 5)[i]) if i < 2 else None; o = coraz(i, .24); o.parent = g; o.location = (0, -.14, .02); nu.append((g, dx, z, s, h, o))
    for g, dx, z, s, h, o in nu:
        if h: h.posa(pos=(9, 0, 0)); o.hide_render = True
    tm = [tp-.25, tp+.05, tq-.05, tq+.12, tq+.28]
    def f(t):
        for i, (g, dx, z, s, h, o) in enumerate(nu):
            r = max(1e-3, R(t, tm[i], .3, 1.8)*s); p = AS((x+dx, -.05-.05*i, z+.02*np.sin(3*t+i))); suelta(g, tuple(p), (0, 3*np.sin(2*t+i), 0), r*1.05)
            if h: h.posa(pos=tuple(p+AS((0, -.20*r, -.42*r-.02))), cabs=1.); [setattr(q, 'hide_render', True) for q in h.objs]
            o.hide_render = False
        de_pie(e, x, t, 3, manoI=(.20, -.24, .84), dedI=(-.3, -.3, 1), palI=(-.7, .5, 0), cab=(-5, 9+3*np.sin(3*t), 0), cara=c_(dict(open=0, w=.10, smile=1.1, bz=.5, lid=.28, low=.2), t, 3, gz=.8, gx=.5*np.sin(3*t))); tono_h(H[2], 1); S[2].data.energy = 160; tinte(L['contra'], 1); C.pon((x+.08*np.sin(t), -3.25-.25*E(t, tp, D), 1.64), (x, 0, 1.50), t, foco=3.2)
    return f
# ---------- dentro de la cabeza ----------
def _pliegues():
    """paredes de la mente: pliegues blandos y redondos alrededor"""
    m = mat('plieg', '#7A34B8', .7); r = np.random.default_rng(5)
    for a in np.linspace(-.15*np.pi, 1.15*np.pi, 13): [bola((q*np.cos(a), 1.55+.1*r.uniform(), 1.15+q*1.15*np.sin(a)), (.34, .22, .30+.08*r.uniform()), m, None, (0, 40*r.uniform(-1, 1), 0), n=20) for q in (1.45, 1.95)]
def _mente(k=0.):
    limbo('#54279A'); L = teatro('#5A3FC0', .70, (0, 0, .8)); _pliegues(); H = halo((0, 1.0, 1.25), 1.15, '#FF9AD0', '#7A2FE0', .6, 'hm'); c = Cerebrito(1.5); r = np.random.default_rng(3); ch = [(bola((0, 0, 0), .016, mat('chis', '#FFD0F0', .4, emis=2.5), n=8), r.uniform(-1.1, 1.1), r.uniform(.3, 2.6), r.uniform(.2, .8), r.uniform(0, 6)) for _ in range(16)]; return L, H, c, ch
def flota(ch, t): [setattr(o, 'location', (x+.06*np.sin(t+f), y, z+.10*np.sin(.9*t+f))) for o, x, z, y, f in ch]
def pq9(D, w):
    global C; C = Cam(38, 4.0, yc=1015); L, H, c, ch = _mente(); q = interr(1.0, '#FFD84A'); to, tr = w('odia', .35), w('respuesta', .85)
    def f(t):
        flota(ch, t); g = golpe(t, to, 1, 6); g2 = golpe(t, tr, 1, 6); suelta(q, (.38, .15, 1.02), (90, 0, 6*np.sin(3*t)+20*(g+g2)*np.sin(34*t)), 1+.10*(g+g2)); a = max(pulso(t, to-.22, .4), pulso(t, tr-.22, .4)); c.posa(pos=(-.40+.12*a, -.25, .03), giro=32, cuerpo=(10*a, 0, 0), manoI=(.30+.04*a, -.18-.22*a, .32+.10*a), manoD=(-.33, -.05, .22), cara=c_(dict(open=.04+.05*a, w=.08, smile=-.7, bz=-.45, brol=-22), t, 3, gx=.6, gz=.5)); C.pon((.12*np.sin(.7*t), -3.95+.25*E(t, 0, D), 1.12), (0, 0, .86), t, .016*(g+g2), foco=3.4)
    return f
def pq10(D, w):
    global C; C = Cam(38, 4.2, yc=1015); L, H, c, ch = _mente(); c = c; q = interr(.95, '#FFD84A'); tv, tm = w('vueltas', .5), w('más', .7); ra = cil((0, 0, .012), .80, .02, mat('pista', '#8B4BE8', .5, emis=.25), n=48); cil((0, 0, .016), .54, .02, mat('pista2', '#4A2390', .7), n=48)
    an = lambda t: 1.1+3.6*t+2.6*max(0, t-tv)**2*.9
    def f(t):
        flota(ch, t); a = an(t); v = 14; k = E(t, tm, tm+.3); suelta(q, (0, 0, .62+.05*np.sin(4*t)), (90, 0, 25*np.sin(2*t)), 1+.18*E(t, tv, D)); x, y = .66*np.cos(a), .66*np.sin(a); c.posa(pos=(x, y, .03+.05*abs(np.sin(v*t))), giro=float(np.degrees(a))+180, cuerpo=(12, 6*np.sin(v*t), 0), pieI=(.095, -.10*np.sin(v*t), .05*max(0, np.cos(v*t))), pieD=(-.095, .10*np.sin(v*t), .05*max(0, -np.cos(v*t))), manoI=(.32, -.10*np.cos(v*t), .26), manoD=(-.32, .10*np.cos(v*t), .26), cara=c_(dic(dict(CORTE, brol=-10), dict(SUSTO, open=.08), k), t, 3)); em(H, .5+.3*k); C.pon((.15*np.sin(.7*t), -4.45+.35*E(t, 0, D), 1.75), (0, 0, .62), t, .004*k, foco=3.9)
    return f
def pq11(D, w):
    global C; C = Cam(38, 4.0, yc=1015); L, H, c, ch = _mente(); q = interr(1.0, '#FFD84A'); co = corazon(mat('cog', '#FF2F6E', .3, emis=.45), .84); tp, tg = w('alguien', .5), w('gustándote', .75); cs = [coraz(j, .14) for j in range(12)]; hs = [coraz(j, .135, '#FF1F5E', .6) for j in range(2)]
    def f(t):
        flota(ch, t); a = E(t, .1, tg-.12); inf = 1+.35*a+.05*np.sin(18*t)*a; k = t > tg-.06; suelta(q, (.34, .15, 1.02), (90, 0, 8*np.sin((6+14*a)*t)), 1e-3 if k else inf); r = R(t, tg-.06, .35, 2.2); bt = 1+.09*abs(np.sin(7*t)); suelta(co, (.34, .10, 1.08), (90, 0, 5*np.sin(4*t)), max(1e-3, r*bt)); lluvia(cs, t, tg, (.3, -.42, 1.0), .7, .9, 1.1, 1.6); j = min(r, 1)
        c.posa(pos=(-.42, -.25, .03+.10*pulso(t, tg, .35)), giro=24, cuerpo=(-6*j, 6*np.sin(6*t)*j, 0), manoI=(.32, -.16, .24+.20*j), manoD=(-.32, -.14, .24+.20*j), cara=c_(dic(dict(open=0, w=.07, smile=-.2, brol=-10, lid=.2), dict(FELIZ, open=.09), j), t, 3, gx=.6, gz=.45)); M = c.M['cab']
        for s, o in zip((-1, 1), hs): o.matrix_world = M@Matrix.Translation((s*.085, -.315, .372))@Matrix.Rotation(np.pi/2, 4, 'X')@Matrix.Scale(max(1e-3, 1.0*R(t, tg+.12, .25, 2.)), 4)
        em(H, .5+.45*j); tinte(L['contra2'], j); C.pon((.12*np.sin(.7*t), -3.95+.25*E(t, 0, D), 1.12), (0, 0, .88), t, golpe(t, tg, .02), foco=3.4)
    return f
def pq12(D, w):
    global C; C = Cam(40, 3.6, yc=1015); limbo('#33308C'); L = teatro('#4E50B4', .65, (0, 0, 1.0)); H = halo((0, 1.0, 1.25), .95, '#FF9AC0', '#C02FA0', .8, 'h12'); n = nico(); g = vacio(); co = corazon(mat('cog', '#FF2F6E', .3, emis=.40), .74); co.parent = g; co.location = (0, 0, 0); cz = corazon(mat('coz', '#3F7BFF', .35, emis=.35), .74); cz.parent = g; cz.location = (0, .035, 0); q = interr(.52, '#FFE27A', g); q.location = (0, .11, 0); q.rotation_euler = (np.pi/2, 0, np.pi); ta, td = w('amor', .45), w('duda', .7)
    def f(t):
        k = E(t, td-.40, td+.02); j = E(t, ta-.05, ta+.15); suelta(g, (0, -.40, .70+.05*pulso(t, td-.4, .4)), (0, 0, 180*k+4*np.sin(3*t)), .80+.04*abs(np.sin(6*t))*(1-k)); a = dict(manoI=(.23, -.37, .66), dedI=(-.2, -.6, .7), palI=(-1, 0, 0), manoD=(-.23, -.37, .66), dedD=(.2, -.6, .7), palD=(1, 0, 0)); n.posa(pos=(0, 0, 0), squash=resp(t), cab=(6+6*k, 8*np.sin(2*t)*(1-j)+10*k, 0), **PIE, **a, cara=c_(dic(dic(dict(open=0, w=.10, smile=1.1, lid=.35, low=.2, bz=.4), dict(CORTE), j), dict(SUSTO, open=.05, w=.05), k), t, 1, gz=-.8)); tono_h(H, 1-k); em(H, .85-.25*k); tinte(L['contra'], 1-k); C.pon((.10*np.sin(.8*t), -2.95+.2*E(t, 0, D), 1.36), (0, 0, 1.10), t, golpe(t, td, .014), foco=2.6)
    return f
# ---------- la salida ----------
def pq13(D, w):
    global C; C = Cam(38, 4.5, yc=1015); limbo('#33308C'); L = teatro('#4E50B4', .65, (0, 0, 1.0)); H = halo((0, 1.0, 1.25), 1.05, '#FFD08A', '#F0508A', .8, 'h13'); n = nico(); T_ = Tel('TÚ SABES QUIÉN', '#E4DBFF'); T_.caja_txt(-.45); m = T_.escribe('¿Te gusto?', .115, '#7A2FD0'); b = T_.bur('¿TE GUSTO?', .02, .12, .115, '#FF4F92', '#FFFFFF', 1); tp = w('pregunta', .6); bt = cil((.30, -.075, -.45), .075, .02, mat('envia', '#FF4F92', .4, emis=.4), T_.g, rot=(90, 0, 0)); av = [bola((0, 0, 0), .0001, mat('neg', '#2B2340', .6))]
    def f(t):
        i = int(np.clip((t-.10)/max(tp-.25, .2), 0, 1)*len(m)); s = t > tp-.02; ver_n(m, 0 if s else i); esc(b, R(t, tp, .28, 1.9)); T_.g.location = (.30, .1, 1.18); T_.g.rotation_euler = (0, np.radians(2*np.sin(2*t)), np.radians(-12)); T_.g.scale = (.92+.04*pulso(t, tp-.05, .2),)*3; k = E(t, tp-.12, tp); u = E(t, tp+.15, tp+.4)
        n.posa(pos=(-.47, -.40, 0), giro=26, squash=resp(t), cab=(-3, 0, 6), **{**PIE}, manoI=tuple(AS((.24, -.36, .74))+AS((.10, -.12, .06))*k*(1-u)), dedI=(.3, -1, .2), palI=(0, 0, -1), manoD=(-.27, -.06, .42), cara=c_(dic(dict(open=0, w=.05, smile=-.3, brol=12, bz=.3), dict(open=.04, w=.10, smile=.9, bz=.7), u), t, 1, gx=.7, gz=.2)); C.pon((.10*np.sin(.8*t), -4.0+.4*E(t, 0, D), 1.42), (0, 0, 1.10), t, golpe(t, tp, .014), foco=3.5)
    return f
def pq14(D, w):
    global C; C = Cam(40, 4.0, yc=1150); limbo('#2C3C9A'); L = teatro('#4A5CC0', .65, (0, 0, 1.0)); H = halo((0, 1.0, 1.15), .95, '#8FC0FF', '#3A3FD0', .7, 'h14'); n = nico(); g = vacio(); a = titulo('NO', (0, 0, 0), .60, '#FF4A5E', g, .10, .35); tn = w('no', .3); td = w('duele', .7); O = Onom(C, '¡BONK!', 800, 760, 78, tn+.05, .55, '#2B2340', '#FFD84A', 8); es = [estrella() for _ in range(5)]; ti = [caja((0, 0, 0), (.17, .02, .055), mat('tir', '#F7D9B8', .8), None, .012, ) for _ in range(2)]
    def f(t):
        i = t-(tn+.06); q = golpe(t, tn+.06, 1, 5) if i > 0 else 0; z = 1.98+(1.5*(1-E(t, tn-.18, tn+.06)) if i < 0 else .25*pulso(t, tn+.06, .3)); x = 0 if i < .28 else .55*min((i-.28)/.35, 1); z = z if i < .28 else z-1.75*min((i-.28)/.35, 1)**2; suelta(g, (x, -.10-.3*(x > 0), max(z, .23)), (0, 60*min(x/.55, 1), 0), 1.); u = E(t, td, td+.3); sq = 1-.22*q
        n.posa(pos=(0, 0, 0), squash=sq*resp(t), cab=(4, 14*np.sin(16*t)*q, 0), **PIE, manoD=tuple(AS((-.27, -.06, .42))+AS((.10, -.02, .66))*pulso(t, tn+.35, 1.1)), dedD=(.3, 0, 1), palD=(.8, .3, 0), cara=c_(dic(dic(dict(SUSTO, open=.05), dict(open=.02, w=.10, smile=-.9, lid=.8, brol=20), E(t, tn, tn+.08)), dict(open=0, w=.08, smile=.45, brol=8, bz=.3), u), t, 1, gz=.9*(i < 0))); M = n.M['cab']
        for j, o in enumerate(es): b = 5*t+j*2*np.pi/5; suelta(o, (.44*np.cos(b), .10+.30*np.sin(b), 1.72), (90, 0, 0), max(1e-3, E(t, tn+.12, tn+.25)*(1-E(t, td+.35, td+.6))))
        for s, o in zip((-1, 1), ti): o.matrix_world = M@Matrix.Translation((.17, -.215, 1.415))@Matrix(eul(-32, s*42, 18).tolist()).to_4x4()@Matrix.Scale(max(1e-3, R(t, td-.05, .22, 2.)), 4)
        C.pon((.08*np.sin(.8*t), -3.25+.15*E(t, 0, D), 1.46), (0, 0, 1.22), t, .03*q, foco=3.1)
    return f
def pq15(D, w):
    global C; C = Cam(38, 4.5, yc=1070); limbo('#45258A'); L = teatro('#5648B8', .60, (0, 0, .9)); H = halo((.0, 1.0, 1.4), 1.0, '#C08AFF', '#5A2FD0', .7, 'h15'); n = nico(); c = Cerebrito(.95); g = vacio((0, .25, 1.98)); titulo('QUIZÁ', (0, 0, 0), .40, '#FFD84A', g, .07, .5); bb = barba(); tp, tm = w('quizá', .1), w('meses', .8); ho = [caja((0, 0, 0), (.30, .010, .34), mat('hj%d' % (i % 2), ['#FFFDF6', '#FFE3F0'][i % 2], .85, emis=.08), None, .004) for i in range(14)]; [texto(s, (0, -.008, -.03), .11, mat('txev', '#7A2FD0', .8), h, .001, 0) for s, h in zip(['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC', 'ENE', 'FEB'], ho)]; [caja((0, -.006, .13), (.30, .012, .08), mat('hjr', '#FF4F92', .7), h, .004) for h in ho]; ba = caja((0, .02, .24), (1.45, .42, .10), mat('ban', '#8A4F6A', .6, ruido=.1), None, .03); [caja((q, .02, .10), (.10, .36, .20), mat('ban2', '#5A3560', .6), None, .02) for q in (-.55, .55)]; t0 = tp+.45
    def f(t):
        k = E(t, t0, tm+.1); suelta(g, (0, .25, 1.98+.03*np.sin(2.2*t)), (0, 4*np.sin(1.6*t), 0), max(1e-3, R(t, tp-.12, .3, 1.8))); n.posa(pos=(-.18, 0, .02), hip=(0, .02, .02), pieI=(.12, -.40, 0), pieD=(-.12, -.40, 0), squash=resp(t), cab=(4+8*k, 7*k*np.sin(1.5*t), 0), pecho=(6*k, 0, 0), manoI=(.17, -.34, .50), manoD=(-.17, -.34, .50), dedI=(0, -1, -.3), dedD=(0, -1, -.3), palI=(0, 0, -1), palD=(0, 0, -1), cara=c_(dic(dict(open=.02, w=.09, smile=.8, bz=.6), dict(open=0, w=.06, smile=-.5, lid=.52, low=.25, brol=16), k), t, 1, gz=.5*(1-k)))
        M = n.M['cab']; bb.matrix_world = M@Matrix.Translation((0, -.285, 1.03)) if k > .45 else Matrix.Translation((0, 9, -9)); c.posa(pos=(.46, -.04, .29), giro=-12, cuerpo=(0, 14*k, 0), cara=c_(dic(dict(PICARO), dict(open=.05*abs(np.sin(2*t)), w=.05, smile=0, lid=1., low=.3), k), t, 3)); d = max(tm+.35-t0, .5)
        for i, h in enumerate(ho): u = (t-t0-(d-.5)*(i/len(ho))**.8)/.75; s = 1 if i % 2 else -1; suelta(h, (s*(.38+.55*u)+.1*np.sin(5*u+i), -.55-.30*u, 1.45+.25*np.sin(np.pi*min(max(u, 0), 1))-1.1*u*u), (60*u*s, 40*np.sin(4*u+i), 50*u*s), 1. if 0 < u < 1 else 1e-3)
        C.pon((.12*np.sin(.6*t), -3.7+.2*E(t, 0, D), 1.32), (0, 0, 1.05), t, foco=3.5)
    return f
def pq16(D, w):
    global C; C = Cam(38, 4.0, yc=1015); limbo('#5A2A9A'); L = teatro('#6A4FC8', .70, (0, 0, 1.)); H = halo((0, 1.0, 1.25), 1.1, '#FFC24A', '#F0508A', .85, 'h16'); n = nico(); c = Cerebrito(1.15); g = vacio((.0, -.45, .52)); caja((0, 0, 0), (.95, .12, .27), mat('bseg', '#FF2F5E', .4, emis=.25), g, .06); texto('+ SEGUIR', (0, -.075, 0), .155, mat('tseg', '#FFFFFF', .5, emis=.6), g, .004, 0); ts, tc = w('sígueme', .1), w('cabeza', .8); cs = [coraz(j, .12) for j in range(6)]
    def f(t):
        a = pulso(t, ts+.22, .28); u = golpe(t, ts+.36, 1, 7); g.scale = (max(1e-3, R(t, .02, .25, 1.8))*(1-.10*a),)*3; k = E(t, tc-.2, tc); n.posa(pos=(-.28, .05, 0), squash=resp(t), cab=(2, 7*np.sin(3*t), 8*k), **PIE, manoD=(-.38, -.12, .98+.05*np.sin(11*t)), dedD=(.15*np.sin(11*t), 0, 1), palD=(0, -1, 0), manoI=(.29, -.10, .42), cara=c_(FELIZ, t, 1, gx=.35*k)); c.posa(pos=(.36, -.28, .36+.14*pulso(t, ts+.02, .32)), giro=-8, squash=1-.08*u, manoI=(.33, -.10, .24), manoD=(-.20, -.30, .30-.16*a), cara=c_(dict(FELIZ, brol=-6), t, 3, gx=-.2, gz=.3*k))
        lluvia(cs, t, ts+.36, (.42, -.5, .95), .42, 1.0, 1.1, 1.4); C.pon((.10*np.sin(.8*t), -3.55+.2*E(t, 0, D), 1.32), (0, 0, 1.02), t, .012*u, foco=3.2)
    caja((.36, -.28, .18), (.40, .34, .36), mat('ped', '#7A3FD0', .6), None, .04); return f
