"""Planos de "La canción pegada" (voz7)."""
from planos_puerta import *
from planos_puerta import _sof, _salon, W, AS, _lente2
# ---------- personajes y atrezo ----------
class Patata:
    """la estrella: una patata enamorada. Mide 1 de alto; mira a -Y"""
    def __init__(s, lazo=True):
        s.g = vacio(); m = mat('patata', '#D9A05B', .85, ruido=.10, escala=9); bola((0, 0, .02), (.37, .30, .46), m, s.g, n=48); bola((.06, .01, -.20), (.36, .29, .30), m, s.g, n=40); [bola((x, y, z), (r, r*.5, r), mat('patom', '#B87C3E', .9), s.g, n=10) for x, y, z, r in ((-.24, -.21, -.22, .026), (.27, -.20, .22, .022), (.14, -.27, -.30, .020), (-.20, -.20, .32, .018))]
        s.oj = ojitos(s.g, (0, -.275, .13), .088, .115); s.bo = vacio((0, -.295, -.05), s.g); bola((0, 0, 0), (.095, .03, .075), mat('boca_dentro', '#5A1A22', .6), s.bo, n=20); bola((0, -.012, -.04), (.055, .025, .030), mat('lengua', '#E8707A', .5), s.bo, n=14); [bola((q*.235, -.215, -.01), (.05, .02, .035), mat('colpa', '#FF8F7A', .9), s.g, n=14) for q in (-1, 1)]
        ce = mat('cejap', '#7A4A22', .8); s.ce = [caja((q*.115, -.30, .27), (.11, .03, .026), ce, s.g, .012) for q in (-1, 1)]; n_ = mat('neg', '#2B2340', .6); s.ar = [vacio((q*.36, -.02, .0), s.g) for q in (-1, 1)]; [caja((q*.12, 0, 0), (.26, .035, .035), n_, a, .016) for q, a in zip((-1, 1), s.ar)]; [bola((q*.27, 0, 0), .055, mat('blanco_s', '#FFFBF2', .7), a, n=14) for q, a in zip((-1, 1), s.ar)]
        s.pi = [vacio((q*.12, 0, -.44), s.g) for q in (-1, 1)]; [caja((0, 0, -.10), (.035, .035, .22), n_, a, .016) for a in s.pi]; [bola((0, -.04, -.21), (.065, .095, .045), mat('zapa', '#F0383A', .4), a, n=16) for a in s.pi]
        if lazo: la = mat('lazo', '#FF4D8D', .7); [bola((q*.10, -.10, .49), (.095, .05, .070), la, s.g, (0, q*18, 0), n=18) for q in (-1, 1)]; bola((0, -.13, .485), .04, la, s.g, n=14)
    def posa(s, p, t=0, e=.5, giro=0, rol=0, canta=0., gx=0, gz=0, sube=.5, baile=1., an=0.):
        suelta(s.g, p, (0, rol+7*np.sin(8*t)*baile, giro), e); mira(s.oj, (0, -.275, .13), .088, .115, gx, gz); s.bo.scale = (1.1-.35*canta, 1, .22+.95*canta)
        for q, a, c, l in zip((-1, 1), s.ar, s.ce, s.pi): a.rotation_euler = (0, np.radians(-q*(-40+95*sube+16*np.sin(8*t+q)*baile)), 0); c.rotation_euler = (0, np.radians(q*24*an), 0); l.rotation_euler = (np.radians(18*np.sin(8*t+q*1.6)*baile), 0, 0)
def canta_(t, v=11.): return .25+.75*abs(np.sin(v*t))
def micro(c='#FFD84A'):
    g = vacio(); bola((0, 0, .10), .062, mat('micb', '#D5DCE8', .25, metal=.8), g, n=20); cil((0, 0, .045), .046, .022, mat('mica'+c, c, .4, emis=.2), g); cil((0, 0, -.06), .034, .20, mat('neg', '#2B2340', .6), g, rt=.040); s = bola((0, -.040, -.03), .012, mat('luzmic', '#5BFF8A', .4, emis=4), g, n=10); return g, s
def en_micro(m, h, r=(14, 0, 0), e=1.): suelta(m, tuple(AS(h)+(0, -.01, .07)), r, e)
def disco():
    g = vacio(); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=.19); o = bpy.context.object; o.parent = g; o.data.materials.append(mat('discob', '#C9D6F0', .12, metal=.9, emis=.10)); cil((0, 0, .75), .008, 1.2, mat('neg', '#2B2340', .6), g, n=8); return g
def nota(c, doble=False):
    g = vacio(); m = mat('not'+c, c, .5, emis=.55); bola((0, 0, 0), (.055, .025, .042), m, g, (0, -18, 0), n=16); caja((.047, 0, .10), (.016, .018, .20), m, g, .005)
    if doble: bola((.15, 0, .015), (.055, .025, .042), m, g, (0, -18, 0), n=16); caja((.197, 0, .115), (.016, .018, .20), m, g, .005); caja((.122, 0, .205), (.166, .020, .035), m, g, .006, (0, -5, 0))
    else: caja((.075, 0, .175), (.065, .018, .028), m, g, .006, (0, 35, 0))
    return g
NC = ['#FF6FA8', '#FFD84A', '#6FE0D0', '#B79CFF']
class Notas:
    def __init__(s, n=6): s.L = [nota(NC[i % 4], i % 2 == 0) for i in range(n)]
    def act(s, t, p, k=1., dx=.55, h=.9, v=.55, e=1.3):
        for i, o in enumerate(s.L): u = (t*v+i/len(s.L)) % 1; q = 1 if i % 2 else -1; suelta(o, (p[0]+q*(.12+dx*u)+.05*np.sin(7*u+i), p[1]-.05*i % .2, p[2]+h*u), (0, 14*np.sin(6*u+i), 0), max(1e-3, e*k*np.sin(np.pi*min(u*1.1, 1))))
class Foco:
    """luces de concierto sobre un punto"""
    def __init__(s, p=(0, .3, .8), dx=1.5, y=-1.6, z=2.4, ang=48): s.L = [luz((x, y, z), p, 0, .04, c, 'SPOT', ang, sombra=False) for i, (x, c) in enumerate(((-dx, '#FF4DA6'), (0, '#FFE27A'), (dx, '#4DD6FF')))]
    def act(s, t, k=1., e=260): [setattr(l.data, 'energy', max(0, e*k*(.55+.45*np.sin(9*t+i*2.1)))) for i, l in enumerate(s.L)]
def cascos():
    """auriculares, en coordenadas de la cabeza"""
    g = vacio(); m = mat('casc', '#F0383A', .4); a = np.linspace(-.06*np.pi, 1.06*np.pi, 26); r = [bola((.375*np.cos(q), .02, 1.16+.43*np.sin(q)), (.026, .040, .026), m, g, n=10) for q in a]; [cil((q*.385, .0, 1.12), .105, .09, m, g, rot=(0, 90, 0)) for q in (-1, 1)]; [cil((q*.345, .0, 1.12), .095, .05, mat('neg', '#2B2340', .6), g, rot=(0, 90, 0)) for q in (-1, 1)]; return g
def globo_(): return bola((0, 0, 0), 1, mat('chicle', '#FF8FC0', .18, alfa=.80, emis=.08), n=32)
def pon_globo(o, M, r): c = M@Vector((0, -.262-r*.92, 1.005)); o.location = c; o.scale = (max(r, 1e-3),)*3
def mastica(t, v=9.): return dict(open=0, w=.055+.022*np.sin(v*t), smile=.25+.5*np.sin(v*t+1), low=.1)
MB = dict(manoD=(-.22, -.44, .60), dedD=(.1, -1, -.1), palD=(0, 0, -1), manoI=(.22, -.44, .60), dedI=(-.1, -1, -.1), palI=(0, 0, -1))
OREJ = dict(manoD=(-.37, -.10, 1.10), dedD=(.2, .1, 1), palD=(1, 0, 0), manoI=(.37, -.10, 1.10), dedI=(-.2, .1, 1), palI=(-1, 0, 0))
def _dorm(hora='2:00', manta=(.22, -.27, 1.)): G = dormitorio(hora=hora); G['manta'].pon(*manta); return G
def apaga(G, k): G['cara'].data.energy = 36*(1-.75*k); G['luna'].data.energy = 62*(1-.45*k); G['rel'].data.energy = 16*(1-.6*k); G['luzlamp'].data.energy = 26*(1-.7*k)
KA = ((0, -3.35, 1.50), (.02, .4, 1.16)); KB = ((0, -3.05, 1.47), (.02, .4, 1.18)); PC = (.36, .16, .50)
DOR = dict(open=0, w=.06, smile=.4, lid=1., low=.3, brol=0)
def _reposo(n, c, m, t, G, **k):
    """pose compartida por el primer y el ultimo fotograma"""
    encama(n, 0, -.27, giro=6, **MB, cab=(8, 6, 6), cara=c_(DOR, 0, 0, lid=1.)); c.posa(pos=PC, giro=-10, manoD=(-.19, -.31, .28), manoI=(.33, -.06, .24), cara=c_(PICARO, 0, 0, gx=0, lid=.12)); en_micro(m, c.mano('D'))
# ---------- el concierto ----------
def pa1(D, w):
    global C; C = Cam(40, 5.6); G = _dorm(); n = nico(); c = Cerebrito(1.12); m, _ = micro(); pa = Patata(); F_ = Foco((0, .3, .9)); di = disco(); N = Notas(8); fl = luz((0, -2.4, 2.0), (0, .4, 1.0), 0, 1.6, '#FFE8F4', sombra=False); t2, t3, ta = w('mi', .33), w('la', .6), w('amor', .75); O = [Onom(C, '¡TU PATATA!', 540, 345, 100, .06, t2-.10, '#FFF7E8', '#FF3D7F', -4, tiem=1.), Onom(C, '¡MI PATATA!', 540, 345, 100, t2-.03, t3-t2-.02, '#2B2340', '#FFD84A', 4), Onom(C, '¡DEL AMOR!', 540, 345, 108, t3+.02, D-t3-.10, '#FFF7E8', '#8B5BE8', -3)]; co = [corazon(mat('corp%d' % i, h, .45, emis=.4), .13) for i, h in enumerate(('#FF4D67', '#FF8FB0', '#FF4D67', '#FFC24B', '#FF8FB0'))]
    def f(t):
        k = E(t, .04, .12); v = canta_(t)*k; j = abs(np.sin(8*t))*k; apaga(G, k); F_.act(t, k); fl.data.energy = 190*np.exp(-max(0, t-.05)*12)*(t > .04)
        if t < .035: _reposo(n, c, m, t, G)
        else:
            s = R(t, .05, .22, 1.9); encama(n, t, -.27, pos=(-.27, .50, .13+.10*pulso(t, .05, .26)), giro=6, **{**MB, 'manoI': tuple(AS(MB['manoI'])+(.10*k, .06*k, .20*k)), 'manoD': tuple(AS(MB['manoD'])+(-.10*k, .06*k, .20*k))}, cab=(8-14*k, 6-6*k, 6-20*E(t, .5, .8)), cara=c_(dic(DOR, dict(SUSTO, open=.07, w=.06), k), 0, 0, lid=(1-k)+.45*E(t, 1.0, 1.4), gx=.75*E(t, .45, .6), open=.07*(1-E(t, .9, 1.2))*k))
            c.posa(pos=(PC[0], PC[1], PC[2]+.10*j), giro=-10+14*np.sin(4*t)*k, cuerpo=(-6*k, 8*np.sin(8*t)*k, 0), squash=1+.05*np.sin(16*t)*k, manoD=(-.19, -.31, .28+.10*k), manoI=(.33+.03*k, -.06, .24+.26*k*(.6+.4*np.sin(8*t))), cara=c_(dic(PICARO, dict(FELIZ, brol=-10), k), 0, 0, lid=.12*(1-k)+.35*pulso(t, 2.0, .6), open=.10*v)); en_micro(m, c.mano('D'), (14-30*k, 0, 0))
        z = R(t, .10, .35, 1.3); suelta(di, (.05, .35, 3.1-.88*min(z, 1.1)), (0, 0, 200*t), 1. if t > .05 else 1e-3); q = R(t, t2-.12, .3, 1.5); pa.posa((.03, -.12, .98+.05*j-1.3*(1-min(q, 1))), t, .46 if t > t2-.14 else 1e-3, 0, 0, canta_(t, 11)*E(t, t2, t2+.1), .4*np.sin(3*t)); N.act(t, (.05, .85, 1.15), k*E(t, .2, .5), .75, .50)
        for i, o in enumerate(co): u = max(0, t-ta-.05*i); suelta(o, (.10+(i-2)*.10*(1+u*1.3), -.35, 1.30+.40*u), (90, 0, 14*np.sin(5*u+i)), max(1e-3, min(1, u*7))*1.05)
        h = E(t, .03, .16); C.pon(tuple(AS(KA[0])*(1-h)+AS(KB[0])*h+(.10*np.sin(1.6*t)*k, .16*E(t, .4, D), 0)), tuple(AS(KA[1])*(1-h)+AS(KB[1])*h), t, golpe(t, .05, .045, 7)+.006*j, foco=3.6-.5*h)
    return f
def pa2(D, w):
    global C; C = Cam(45, 4.5); G = _dorm(hora='1:59'); G['reloj'].location.z -= 9; a = reloj((0, 0, 0), .34, '1:59', 0); b = reloj((0, 0, 0), .34, '2:00', 0); n = nico(); td = w('dos', .25); O = Onom(C, '¡TOC!', 270, 420, 96, td, .5, '#2B2340', '#FFD84A', -8)
    def f(t): k = t > td; j = golpe(t, td, 1, 9); [suelta(o, (.19, -.62, .66+.03*j), (0, 6*np.sin(50*t)*j, -12), .34*(1+.12*j) if s else 1e-3) for o, s in ((a, not k), (b, k))]; encama(n, t, -.27, giro=10, **OREJ, cab=(6, 0, 8), cara=c_(dict(open=0, w=.09, smile=-.55, brol=10, bz=.4, lid=.25), t, 1, gx=.75, gz=-.35)); C.pon((-.02, -3.0+.25*E(t, 0, D), 1.40), (-.01, .3, 1.08), t, golpe(t, td, .02), foco=2.9)
    return f
def pa3(D, w):
    global C; C = Cam(40, 5.6); limbo('#2A2260'); mundo('#3A2C86', .35); n = nico(); c = Cerebrito(.60); m, _ = micro(); pa = Patata(); N = Notas(8); F_ = Foco((0, -.2, 1.6), 1.6, -2.2, 2.9, 40); di = disco(); tc = w('concierto', .55); O = Onom(C, '¡CONCIERTO!', 540, 1100, 84, tc-.03, D, '#FFF7E8', '#FF3D7F', -3); ma = [vacio() for _ in range(6)]; [(bola((0, 0, 0), (.055, .045, .065), mat('mano%d' % (i % 3), ['#6A4BD0', '#8B5BE8', '#5A3FB8'][i % 3], .8), g, n=14), cil((0, 0, -.22), .032, .40, mat('mano%d' % (i % 3), '#6A4BD0', .8), g, n=12)) for i, g in enumerate(ma)]; es = cil((0, 0, 0), .34, .05, mat('esce', '#F0383A', .5)); lu = [bola((0, 0, 0), .022, mat('bomb', '#FFE27A', .4, emis=5), n=10) for _ in range(9)]
    def f(t):
        k = R(t, .10, .3, 1.4); K = min(k, 1); j = abs(np.sin(8*t)); F_.act(t, K, 330); n.posa(pos=(0, 0, -.12), cab=(0, 3*np.sin(8*t), 0), cara=c_(dict(PENA, open=0, w=.07, lid=.25, bz=.5), t, 1, gz=.95, gx=.4*np.sin(4*t)), **OREJ, **PIE); z = 1.485; es.location = (0, 0, z-.03); [setattr(o, 'location', (.33*np.sin(q), -.33*np.cos(q), z-.03)) for o, q in zip(lu, np.linspace(-1.4, 1.4, 9))]
        c.posa(pos=(-.12, -.05, z+.05*j*K-.5*(1-K)), giro=10*np.sin(4*t), cuerpo=(-5, 8*np.sin(8*t), 0), manoD=(-.17, -.31, .38), manoI=(.36, -.06, .44+.06*np.sin(8*t)), cara=c_(dict(FELIZ, brol=-10), 0, 0, open=.10*canta_(t))); en_micro(m, c.mano('D'), (-16, 0, 0), .62); pa.posa((.20, .02, z+.20+.05*abs(np.sin(8*t+1))-.6*(1-K)), t, .30, 0, 0, canta_(t)); N.act(t, (0, 0, 1.55), K, .55, .55, .7, 1.0); suelta(di, (0, .45, 2.42+.6*(1-K)), (0, 0, 160*t), .9)
        for i, g in enumerate(ma): suelta(g, (-.75+.30*i, -.95-.05*(i % 2), .62+.06*np.sin(9*t+i*1.3)+.10*(i in (0, 5))), (0, 10*np.sin(5*t+i), 0), .0001 if .3 < abs(-.75+.30*i) < .3 else 1.)
        C.pon((0, -4.0+.45*E(t, 0, D), 1.66), (0, 0, 1.60), t, .006*j+golpe(t, tc, .015), foco=3.7)
    return f
# ---------- presentaciones ----------
def pv1(D, w):
    global C; C = Cam(40, 5.6); G = _dorm(); n = nico(); tm = w('mañana', .4); tg = w('madruga', .6); b = reloj((0, 0, 0), .30, '6:00', 0); O = Onom(C, 'NICO', 540, 350, 150, .06, tm-.12, '#FFC24B', '#2B3A5E', -3); O2 = Onom(C, '¡A LAS 6!', 540, 350, 100, tg, D, '#FFF7E8', '#F0383A', 4)
    def f(t): k = E(t, tm-.05, tm+.12); s = R(t, tm-.05, .25, 1.6); encama(n, t, -.20, giro=5, **{**MB, 'manoD': (-.40, -.26, .72+.44*(1-k)), 'dedD': (0, -.3, 1-.9*k), 'palD': (0, -1, 0) if k < .5 else (0, 0, -1)}, cab=(4, 5*np.sin(7*t)*(1-k), 0), cara=c_(dic(dict(SONRIE, open=.03), dict(open=.05, w=.09, smile=-.7, brol=16, bz=.5), k), t, 1, gx=.75*k, gz=-.2*k)); h = golpe(t, tg, 1, 5); suelta(b, (.46, .02, .60), (0, 9*np.sin(60*t)*h, -14), max(s, 1e-3)*.30*(1+.1*h)); C.pon((.04, -2.95+.2*E(t, 0, D), 1.46), (.05, .4, 1.14), t, golpe(t, tg, .014))
    return f
def pv2(D, w):
    global C; C = Cam(38, 5.6); limbo('#8B3FD6'); c = Cerebrito(1.75); m, lu = micro(); F_ = Foco((0, 0, .8), 1.7, -2.4, 2.8, 42); tm = w('micrófono', .5); th = w('tiene', .45); N = Notas(6); O = Onom(C, 'CEREBRITO', 540, 345, 104, .06, th-.12, '#FFC24B', '#2B2340', -3); O2 = Onom(C, '¡ÑIIIII!', 540, 345, 112, tm+.12, D, '#2B2340', '#FFD84A', 4, tiem=2.)
    def f(t): k = R(t, th-.05, .25, 1.5); K = min(k, 1); q = E(t, tm+.10, tm+.22); F_.act(t, .4+.6*K, 240); c.posa(pos=(0, -.2, .05+.06*abs(np.sin(8*t))*(1-q)), cuerpo=(-5*K, 6*np.sin(8*t)*(1-q), 0), manoD=tuple(AS((-.35, -.06, .40))*(1-K)+AS((-.19, -.34, .38))*K), manoI=(.37, -.06, .30+.18*np.sin(8*t)*(1-q)+.1*q), cara=c_(dic(FELIZ, dict(open=.14, w=.09, smile=.2, brol=-14, bz=.5), q), t if not q else 0, 1, lid=.55*q)); en_micro(m, c.mano('D'), (-14, 0, 0), max(K, 1e-3)*1.7); N.act(t, (0, .3, .9), K, 1.0, .9, .6, 1.6); C.pon((.04, -4.5+.35*E(t, 0, D), 1.15), (0, -.1, .86), t, golpe(t, tm+.12, .03, 4), foco=4.1)
    return f
# ---------- solo se sabe un trozo ----------
def pr1(D, w):
    global C; C = Cam(38, 5.6); limbo('#2F8C8A'); c = Cerebrito(1.45); m, _ = micro(); g = vacio(); caja((0, 0, 0), (.94, .03, 1.18), mat('papelb', '#FFFDF6', .85, emis=.12), g, .02); [texto(s, (0, -.020, z), tm, mat('tin'+q, q, .8), g, .002, 0) for s, z, tm, q in (('LETRA', .43, .16, '#F0383A'), ('TU PATATA...', .20, .125, '#2B2340'))]; x = [texto('¿? ¿? ¿?', (0, -.020, z), .135, mat('tin#A79FC0', '#A79FC0', .8), g, .002, 0) for z in (-.02, -.20, -.38)]; tn = w('no', .35); tc = w('canción', .7); O = Onom(C, '¿¿QUÉ MÁS??', 540, 1100, 78, tc, D, '#2B2340', '#FFD84A', -3)
    def f(t): k = E(t, tn-.1, tn+.1); s = R(t, .02, .25, 1.4); suelta(g, (.36, .05, 1.30), (0, 4+2*np.sin(3*t), -8), max(s, 1e-3)); [setattr(o, 'scale', (max(1e-3, R(t, tn+.10*i, .2, 2.)),)*3) for i, o in enumerate(x)]; c.posa(pos=(-.46, -.45, .30), giro=26*(1-.4*k), cuerpo=(0, 5*np.sin(4*t), 0), manoD=(-.30, -.24, .32-.12*k), manoI=(.36, -.10, .30+.12*k), cara=c_(dic(dict(FELIZ), dict(PENA, open=.03, w=.05, bz=.9), k), t, 1, gx=.75, gz=.5)); en_micro(m, c.mano('D'), (-10, 0, 0), 1.35); C.pon((0, -4.45+.3*E(t, 0, D), 1.38), (0, 0, 1.20), t, golpe(t, tn, .01))
    caja((-.46, -.45, .15), (.56, .46, .30), mat('ped', '#FFF6E6', .7), None, .04); return f
def pr2(D, w):
    global C; C = Cam(38, 5.6); limbo('#FF8F6B'); g = vacio((0, -.1, .52)); ti = vacio((0, 0, 0), g); ne = mat('vin', '#241C38', .25); cil((0, 0, 0), .86, .05, ne, ti, n=72); [torno((0, 0, .026), [(r, 0), (r+.012, .004)], mat('vin2', '#4A3F6B', .3), ti, 64) for r in (.40, .50, .60, .70, .79)]; cil((0, 0, .03), .30, .02, mat('etiv', '#FF4D8D', .6), ti, n=48); [caja((.15*np.cos(a), .15*np.sin(a), .042), (.10, .03, .006), mat('blanco_s', '#FFFBF2', .7), ti, .002, (0, 0, np.degrees(a))) for a in (0, 2.1, 4.2)]; caja((0, 0, -.22), (2.1, 1.9, .34), mat('tocad', '#2F8C8A', .6), g, .06); br = vacio((.98, .55, .10), g); cil((0, 0, 0), .07, .16, mat('laton', '#E2B04A', .3, metal=.7), br); caja((-.34, -.22, .06), (.74, .04, .04), mat('blanco_s', '#FFFBF2', .7), br, .012, (0, 0, 34)); c = Cerebrito(1.55); m, _ = micro(); T = [w('trozo', .3), W('r2', 'repite', 0, .6), W('r2', 'repite', 0, .6)+.32]; O = [Onom(C, s, x, 380, 104, q, .55 if i < 2 else D, a, b, r) for i, (s, x, q, a, b, r) in enumerate((('x1', 300, T[0], '#2B2340', '#FFD84A', -8), ('x2', 760, T[1], '#FFF7E8', '#8B5BE8', 7), ('x3', 300, T[2], '#FFF7E8', '#F0383A', -6)))]
    def f(t): s = sum(E(t, q-.02, q+.18) for q in T[1:]); a = 150*t-55*s; ti.rotation_euler = (0, 0, np.radians(a)); br.rotation_euler = (0, 0, np.radians(3*np.sin(30*t)*max(golpe(t, T[1], 1, 6), golpe(t, T[2], 1, 6)))); j = abs(np.sin(8*t)); c.posa(pos=(0, -.1, .56+.05*j), giro=((a+180) % 360-180)*.0+34*np.sin(3.2*t), cuerpo=(-4, 8*np.sin(8*t), 0), manoD=(-.19, -.31, .38), manoI=(.36, -.06, .42), cara=c_(FELIZ, 0, 0, open=.10*canta_(t))); en_micro(m, c.mano('D'), (-16, 0, 0), 1.45); C.pon((.05, -4.1+.3*E(t, 0, D), 1.95), (0, -.1, 1.04), t, golpe(t, T[1], .015)+golpe(t, T[2], .015))
    return f
def pr3(D, w):
    global C; C = Cam(40, 5.6); G = _dorm(); n = nico(); g = vacio((.0, .10, 1.72)); caja((0, .02, 0), (1.06, .06, .44), mat('neg', '#2B2340', .6), g, .04); NU = [1, 7, 23, 58, 96, 141, 203, 262, 318, 367, 392, 400]; tx = [texto('%03d' % v, (0, -.02, -.005), .33, mat('digr', '#FF5D4A', .5, emis=2.4), g, .003, 0) for v in NU]; tv = w('veces', .6); T = np.linspace(.05, tv, len(NU)); ro = [vacio() for _ in range(2)]; [bola((0, 0, 0), (.075, .02, .022), mat('ojera', '#A67FA0', .9), g_, n=14) for g_ in ro]; O = Onom(C, '¡¡400!!', 540, 1100, 100, tv, D, '#FFF7E8', '#F0383A', -4)
    def f(t): i = max(0, sum(t >= q for q in T)-1); ver_n(tx, i+1); h = golpe(t, tv, 1, 6); g.scale = (1+.08*h,)*3; g.rotation_euler = (0, np.radians(3*np.sin(50*t)*h), 0); encama(n, t, -.0, giro=0, **MB, cab=(6, 3*np.sin(20*t)*(t < tv), 0), cara=c_(dict(open=.02, w=.10, smile=-.6, brol=12, bz=.7, pup=.62, lid=.18), 0, 0, gx=.10*np.sin(37*t), gz=.1)); M = n.M['cab']; [pone(o, M, (q*.135, -.305, 1.055), (0, 0, 0)) for q, o in zip((-1, 1), ro)]; C.pon((0, -2.9+.3*E(t, 0, D), 1.52), (0, .3, 1.32), t, .006+golpe(t, tv, .025))
    G['manta'].pon(.22, 0., 1.); return f
# ---------- por que ----------
def pp1(D, w):
    global C; C = Cam(42, 5.6); limbo('#FFC94D'); n = nico(); pa = Patata(); tp = w('pega', .55); O = Onom(C, '¡CHOF!', 270, 400, 100, tp, D, '#FFF7E8', '#F0383A', -7); hi = [caja((0, 0, 0), (1, .03, .03), mat('moco', '#FFE9A8', .3, emis=.2), None, .010) for _ in range(3)]
    def f(t):
        k = E(t, tp-.10, tp); e = .5*(1-k)+.5; s = max(0, np.sin(9*(t-tp)))*k; n.posa(pos=(-.12, 0, 0), cab=(0, -12*pulso(t, tp-.02, .25)-5*s, 10*(1-k)), cara=c_(dic(dict(CORTE, bz=.6), dict(open=.05, w=.10, smile=-.5, brol=14, bz=.6), k), 0, 1, gx=.85, gz=.05), manoI=tuple(AS((.34, -.14, .60))*(1-k)+AS((.60+.05*s, -.34, .92))*k), dedI=(.4, -.5, .8), palI=(1, 0, 0), manoD=(-.38, -.18, .66), **PIE); M = n.M['cab']; p1 = AS(M@Vector((.46+.07*s, -.16, 1.12))); p0 = p1+(1.1, -.2, .15); pa.posa(tuple(p0*(1-k)+p1*k), t, .52*(1-.12*pulso(t, tp, .15)), -16, -18*(1-k), .6*(1-k)+.15, -.8, 0, .9, .3)
        for i, o in enumerate(hi): a = AS(M@Vector((.32, -.16, 1.02+.10*i))); b = AS(pa.g.location)+(-.13, 0, -.10+.10*i); v = b-a; o.location = tuple((a+b)/2); o.scale = (np.linalg.norm(v) if k > .9 else 1e-3, 1, 1); o.rotation_euler = (0, -np.arctan2(v[2], v[0]), np.arctan2(v[1], v[0]))
        C.pon((.06, -3.75+.3*E(t, 0, D), 1.30), (.08, 0, 1.14), t, golpe(t, tp, .025))
    return f
def pp2(D, w):
    global C; C = Cam(38, 5.6); limbo('#4E8FE0'); pa = Patata(); T = (w('fácil', .15), w('repite', .4), w('oído', .75)); K = [carta(s, a, b, .98, .29, .125) for s, a, b in (('FÁCIL', '#4FC77A', '#FFFFFF'), ('SE REPITE', '#FFD84A', '#2B2340'), ('MUY OÍDA', '#FF5D7F', '#FFFFFF'))]; po = caja((-.52, -.1, .20), (.56, .50, .40), mat('ped', '#FFF6E6', .7), None, .04)
    def f(t):
        for i, (g, q) in enumerate(zip(K, T)): k = R(t, q-.10, .22, 1.8); suelta(g, (.27, -.05, 1.72-.40*i), (0, (3, -3, 2)[i]+5*np.sin(26*(t-q))*golpe(t, q, 1, 6), -6), max(k, 1e-3))
        j = sum(pulso(t, q-.05, .25) for q in T); pa.posa((-.50, -.1, .76+.10*j+.02*np.sin(8*t)), t, .92, 14, 0, .4+.5*min(j, 1), .6, .1, .4+.5*min(j, 1)); C.pon((0, -4.35+.3*E(t, 0, D), 1.36), (0, 0, 1.12), t, sum(golpe(t, q, .012) for q in T))
    return f
def pp3(D, w):
    global C; C = Cam(38, 5.6); _sof(); c = Cerebrito(1.30); g = vacio((.42, -.35, .0)); cil((0, 0, .27), .30, .54, mat('ped2', '#6C5BB0', .7), g, n=40); cil((0, 0, .56), .27, .05, mat('blanco_s', '#FFFBF2', .7), g, n=40); b = vacio((0, 0, .60), g); cil((0, 0, .04), .215, .12, mat('botr', '#F0383A', .35, emis=.15), b, n=40); ro = plano((0, 0, 0), .1, .1, mat('blanco_s', '#FFFBF2', .7)); ro.location = (0, 0, -9); ca = tarjeta('PLAY', '#2B2340', '#FFE27A', .50, .20, .12); ca.parent = g; ca.location = (0, -.32, .30); tb = w('aburre', .38); tp = w('play', .75); O = Onom(C, 'BUUUF...', 290, 420, 84, .20, tb+.10, '#FFF7E8', '#6C93B8', -6); O2 = Onom(C, '¡PLAY!', 540, 345, 120, tp-.02, D, '#2B2340', '#FFD84A', 3); N = Notas(6)
    def f(t):
        k = E(t, tp-.42, tp-.18); q = E(t, tp-.09, tp); b.location.z = .60-.05*q*(1-E(t, tp+.12, tp+.25)); c.posa(pos=(-.38+.10*k, -.35, .02+.14*pulso(t, tp-.22, .26)), giro=14+18*k, cuerpo=(4*(1-k)+12*q, -14*(1-k), 0), squash=1-.06*(1-k), manoI=tuple(AS((.24, -.20, .30))*(1-k)+AS((.42, -.10, .62-.12*q))*k), manoD=(-.33, -.08, .20+.24*q), cara=c_(dic(dict(open=0, w=.05, smile=-.25, lid=.55, brol=4), PICARO if q < .5 else FELIZ, k), t, 1, gx=.75*k-.5*np.sin(1.6*t)*(1-k), gz=-.1*k+.4*(1-k)))
        N.act(t, (.42, -.2, .8), q, .6, .9, .7, 1.3); C.pon((.03, -4.1+.35*E(t, 0, D), 1.22), (.02, -.2, .92), t, golpe(t, tp, .025))
    return f
def pp4(D, w):
    global C; C = Cam(42, 5.0); G = _dorm(); G['manta'].pon(.22, 0., 1.); n = nico(); pa = Patata(); te = w('ella', .75); O = Onom(C, 'NO, NO, NO...', 540, 1100, 74, .15, te-.1, '#FFF7E8', '#6C5BB0', -3, tiem=1.); L = luz((0, .2, 2.4), (0, .9, 1.7), 0, .4, '#FF8FC0', sombra=False)
    def f(t): k = E(t, .45, te+.15); q = E(t, te+.05, te+.2); encama(n, t, 0., giro=0, **OREJ, cab=(6, 6*np.sin(12*t)*(1-q), 0), cara=c_(dict(open=0, w=.10, smile=-.6, brol=-14, bz=-.2), 0, 0, lid=1.-.95*q, gz=.9*q)); pa.posa((.0, .82, 1.10+.76*k), t, .58, 0, 0, .15, -.0, -.9, .2+.6*q, .25, -.4*q); L.data.energy = 5*k; C.pon((0, -3.1+.25*E(t, 0, D), 1.55), (0, .4, 1.34), t, foco=3.2)
    return f
def pp5(D, w):
    global C; C = Cam(38, 5.6); G = _dorm(); G['manta'].pon(.22, 0., 1.); n = nico(); pa = Patata(); F_ = Foco((0, .4, 1.2)); N = Notas(8); tv = w('volumen', .3); g = vacio((0, -.45, .74)); B_ = [caja((-.42+.12*i, 0, .05+.02*i), (.085, .05, .08+.04*i), mat('vol%d' % (i//3), ['#4FC77A', '#FFD84A', '#F0383A'][min(i//3, 2)], .5, emis=.7), g, .012) for i in range(8)]; O = Onom(C, '¡PATATAAA!', 540, 1085, 104, tv-.03, D, '#FFF7E8', '#FF3D7F', -3, tiem=2.5)
    def f(t):
        k = E(t, .05, tv+.1); [setattr(o, 'hide_render', bool(i > 1+7*k or t > tv)) for i, o in enumerate(B_)]; h = E(t, tv-.05, tv+.08); apaga(G, h); F_.act(t, .3+.7*h, 300); encama(n, t, 0., pos=(0, .50, .13+.03*abs(np.sin(20*t))*h), giro=0, **OREJ, cab=(4, 5*np.sin(24*t)*h, 0), cara=c_(dict(open=.02+.09*h, w=.10, smile=-.3, brol=14, bz=.6, pup=.7), 0, 0, gz=.8*(1-h))); pa.posa((0, .70, 1.90+.10*h+.04*np.sin(16*t)*h), 2*t, .58+.22*h, 0, 0, .2+.8*h*canta_(t, 16), 0, -.5, .9, .5+.5*h); N.act(t, (0, .8, 1.5), h, 1.0, .7, 1.1, 1.5); C.pon((0, -3.6+.2*E(t, 0, D), 1.60), (0, .3, 1.52), t, .010*h+golpe(t, tv, .03))
    return f
# ---------- como se quita ----------
def paquete():
    g = vacio(); caja((0, 0, 0), (.44, .10, .26), mat('paq', '#FF5FA2', .5), g, .02); caja((0, -.052, 0), (.45, .01, .12), mat('paq2', '#FFFBF2', .6), g, .004); texto('CHICLE', (0, -.062, 0), .095, mat('tin#F0383A', '#F0383A', .8), g, .002, 0); [caja((-.13+.13*i, 0, .16), (.10, .05, .12), mat('lam', '#DCE6F0', .3, metal=.5), g, .008) for i in range(3)]; return g
def pq1(D, w):
    global C; C = Cam(40, 5.6); _sof(); n = nico(); p = paquete(); ch = caja((0, 0, 0), (.14, .035, .07), mat('chicle2', '#FF8FC0', .5), None, .015); tm = w('mastica', .5); tc = w('chicle', .65); O = Onom(C, '¿CÓMO SE QUITA?', 540, 345, 84, .06, tm-.14, '#FFF7E8', '#2F8C6A', -3); O2 = Onom(C, '¡CHICLE!', 540, 345, 110, tc-.03, D, '#FFF7E8', '#FF5FA2', 4)
    def f(t):
        k = R(t, tm-.10, .24, 1.7); K = min(max(k, 0), 1); u = lin(t, tc+.02, tc+.42); h = t > tc+.42; bo = pulso(t, tc+.15, .35); n.posa(pos=(-.10, -.25, 0), cab=(-8*bo, 0, 0), cara=c_(dic(dict(CORTE, bz=.6), dict(mastica(t), bz=.6) if h else dict(SONRIE, open=.11*bo, w=.08), K), t, 1, gx=.6*K*(1-bo), gz=-.1+.8*bo), manoI=tuple(AS((.32, -.12, .58))*(1-K)+AS((.42, -.36, .92))*K), dedI=(.1, -.4, 1), palI=(-.4, -.7, 0), manoD=(-.33, -.12, .56), **PIE); q = AS(n.mano('I', .08, .05)); suelta(p, tuple(q+(.03, -.04, .14)), (0, 8+4*np.sin(5*t), -10), max(k, 1e-3)*1.05); a = q+(-.02, -.04, .32); b = AS(n.M['cab']@Vector((0, -.29, 1.02))); suelta(ch, tuple(a*(1-u)+b*u+(0, -.05, 1.4*u*(1-u))) if 0 < u < 1 else (0, 0, -5), (0, 500*u, 0), 1.); C.pon((.04, -3.8+.3*E(t, 0, D), 1.38), (.05, -.1, 1.20), t, golpe(t, tc, .012))
    return f
def pq2(D, w):
    global C; C = Cam(42, 5.6); limbo('#8B7BD8'); n = nico(); gl = globo_(); te = w('estudiado', .35); tb = w('boca', .6); g = carta('ESTUDIADO', '#2F8C6A', '#FFF7E8', 1.02, .30, .15); tp = D-.24; O = Onom(C, '¡PLOP!', 540, 1090, 100, tp, D, '#2B2340', '#FFD84A', -5); tr = [vacio() for _ in range(9)]; [bola((0, 0, 0), (.05, .02, .04), mat('chicle2', '#FF8FC0', .5), g_, n=12) for g_ in tr]
    def f(t):
        k = E(t, tb-.25, tp-.02); q = t > tp; r = (.02+.21*k)*(not q); n.posa(pos=(0, 0, 0), cab=(-3*k, 4*np.sin(5*t)*(1-k), 0), cara=c_(dic(dict(mastica(t), bz=.4), dict(open=.02, w=.035, smile=0, bz=.8), E(t, tb-.3, tb-.15)) if not q else dict(SUSTO, open=.02, w=.05), t if t < tp-.1 else 0, 1, gz=-.55*k), manoI=(.34, -.10, .56), manoD=(-.34, -.10, .56), **PIE); pon_globo(gl, n.M['cab'], r*(1+.03*np.sin(20*t)) if t > tb-.25 else 1e-3); z = R(t, te-.10, .22, 1.6); suelta(g, (0, .15, 1.80), (0, -4+4*np.sin(24*(t-te))*golpe(t, te, 1, 5), 0), max(z, 1e-3)); c0 = AS(n.M['cab']@Vector((0, -.45, 1.0)))
        for i, o in enumerate(tr): u = max(0, t-tp); a = i*.7; suelta(o, tuple(c0+(np.cos(a)*1.6*u, -.1, np.sin(a)*1.4*u-2*u*u)), (0, 300*u, 0), 1. if q else 1e-3)
        C.pon((.03, -3.95+.3*E(t, 0, D), 1.42), (0, 0, 1.36), t, golpe(t, te, .01)+golpe(t, tp, .02))
    return f
def pq3(D, w):
    global C; C = Cam(38, 5.6); limbo('#E8508A'); c = Cerebrito(1.70); m, _ = micro(); tc = w('cuesta', .3); tn = w('cantar', .55); ma = bola((0, 0, 0), 1, mat('chicle2', '#FF8FC0', .5), n=28); hi = [caja((0, 0, 0), (.02, .02, 1), mat('chicle2', '#FF8FC0', .5), None, .006) for _ in range(3)]; O = Onom(C, 'TU PAT...', 290, 400, 80, .10, tc-.05, '#FFF7E8', '#8B5BE8', -6); O2 = Onom(C, '¡MMMFFF!', 540, 345, 108, tn-.10, D, '#2B2340', '#FFD84A', 4, tiem=2.)
    def f(t):
        k = E(t, tc-.12, tc+.06); s = np.sin(15*t)*k; c.posa(pos=(0, -.2, .05), cuerpo=(-4+3*s, 6*np.sin(7*t), 0), squash=1+.03*s, manoD=(-.19-.05*k, -.34, .36-.06*k), manoI=(.36, -.10, .30+.10*k+.05*s), cara=c_(dic(dict(FELIZ), dict(open=0, w=.11, smile=-.2, brol=14, bz=.7), k), t if not k else 0, 1, gz=-.7*k, open=.10*canta_(t)*(1-k))); en_micro(m, c.mano('D'), (-14, 0, 0), 1.6); M = c.M['cab']; p = M@Vector((0, -.262, .245)); ma.location = p; ma.scale = tuple(np.array((.135+.012*s, .085, .078-.010*s))*max(R(t, tc-.12, .2, 1.8), 1e-3)); mi = AS(m.location)+(0, 0, .15)
        for i, o in enumerate(hi): a = AS(p)+(-.03+.03*i, -.07, -.02); v = mi-a; L = np.linalg.norm(v); o.location = tuple((mi+a)/2+(0, 0, -.02*i)); o.scale = (1, 1, L) if k > .8 else (1e-3,)*3; o.rotation_euler = Vector(tuple(v)).to_track_quat('Z', 'Y').to_euler()
        C.pon((.03, -4.25+.3*E(t, 0, D), 1.12), (0, -.1, .84), t, golpe(t, tc, .015))
    return f
def _paseo(n, t, x=0, y=0, v=8., **k): q = CORRE(t, v); q = {a: tuple(AS(b)*.62) for a, b in q.items()}; q['pieI'] = (.10,)+q['pieI'][1:]; q['pieD'] = (-.10,)+q['pieD'][1:]; return n.posa(**{**dict(pos=(x, y, 0), cab=(0, 6*np.sin(v*t), 0), manoI=(.33, -.10-.16*np.sin(v*t), .62), manoD=(-.33, -.10+.16*np.sin(v*t), .62)), **q, **k})
def pq4(D, w):
    global C; C = Cam(38, 5.6); calle(); n = nico(); h = cascos(); N = Notas(6); g = vacio(padre=C.o); te, tf = w('entera', .3), w('final', .75); ne = mat('neg', '#2B2340', .6); b = vacio(); caja((0, 0, 0), (1.12, .05, .15), ne, b, .05); r = caja((0, -.03, 0), (1, .03, .085), mat('barv', '#5BE08A', .5, emis=.5), b, .01); bo = bola((0, -.05, 0), .062, mat('blanco_s', '#FFFBF2', .7), b, n=20); O = Onom(C, '¡HASTA EL FINAL!', 540, 1100, 74, tf-.45, D, '#FFF7E8', '#2F8C6A', -3)
    def f(t): k = lin(t, .10, tf); _paseo(n, t, 0, -.2, 8., cara=c_(dic(SILBA, FELIZ, E(t, tf-.1, tf+.05)), t, 1, lid=.0, open=.02+.08*E(t, tf-.1, tf+.05))); h.matrix_world = n.M['cab']; N.act(t, (0, .1, 1.2), 1-.0*k, .75, .55, .7, 1.2); L = 1.02*max(k, .01); r.scale = (L, 1, 1); r.location.x = -.51+L/2; bo.location.x = -.51+1.02*k; suelta(b, (0, -.1, 1.80), (0, 0, 0), 1+.08*pulso(t, tf, .25)); C.pon((.05, -4.2+.3*E(t, 0, D), 1.42), (0, 0, 1.22), t, golpe(t, tf, .014))
    return f
def pq5(D, w):
    global C; C = Cam(36, 5.6); calle(); X = [nico(), extra(0), extra(1), extra(3), extra(5)]; H = [cascos() for _ in X]; tf = w('funciona', .6); O = Onom(C, '¡FUNCIONA!', 540, 345, 104, tf-.05, D, '#2B2340', '#FFD84A', -3); Q = ((0, -.45, 0), (-.70, -.05, 0), (.70, -.05, 0), (-.40, .80, .55), (.40, .80, .55)); [caja((x, .80, .27), (.62, .50, .54), mat('ped%d' % i, ['#FF7F66', '#5DD0B8'][i], .7), None, .04) for i, x in enumerate((-.40, .40))]
    def f(t):
        for i, (n, h, (x, y, z)) in enumerate(zip(X, H, Q)): j = abs(np.sin(8*t+(i % 2)*1.57)); s = np.sin(8*t+i); n.posa(pos=(x, y, z+.05*j), giro=-14*np.sign(x), cab=(0, 8*s, 0), pecho=(0, -5*s, 0), cara=c_(dict(FELIZ), t, i), manoI=(.40, -.18, 1.05+.12*s), dedI=(0, -.2, 1), palI=(0, -1, 0), manoD=(-.40, -.18, 1.05-.12*s), dedD=(0, -.2, 1), palD=(0, -1, 0), **PIE); h.matrix_world = n.M['cab']
        C.pon((0, -4.7+.3*E(t, 0, D), 1.65), (0, 0, 1.28), t, golpe(t, tf, .012))
    return f
# ---------- la paz ----------
def zeta(): g = vacio(); texto('Z', (0, 0, 0), .20, mat('zeta', '#CFE0FF', .6, emis=.8), g, .02, .006); return g
def ps1(D, w):
    global C; C = Cam(42, 5.6); G = _dorm(); n = nico(); c = Cerebrito(1.05); m, _ = micro(); ts = w('silencio', .45); O = Onom(C, 'ÑAM, ÑAM', 540, 345, 88, .12, ts-.35, '#FFF7E8', '#FF5FA2', -4)
    def f(t): k = E(t, ts-.08, ts+.12); apaga(G, .35*k); q = E(t, ts+.35, ts+.6); encama(n, t, -.27, giro=6, **MB, cab=(6, 0, -16*q), cara=c_(dic(dict(mastica(t), bz=.4), dict(open=0, w=.05, smile=0, bz=.8), k), t if t < ts else 0, 1, gx=.85*q+.6*np.sin(5*(t-ts))*k*(1-q))); c.posa(pos=PC, giro=-10+22*q*0, cuerpo=(6*k, 0, 0), manoD=(-.20, -.30, .32-.12*k), manoI=(.33, -.06, .22), cara=c_(dic(dict(open=.05*abs(np.sin(9*t)), w=.08, brol=10), dict(open=0, w=.04, smile=-.1, bz=.8, lid=.1), k), t, 3, gx=-.8*q, gz=-.4*(1-q))); en_micro(m, c.mano('D'), (-10+30*k, 0, 0), 1.); C.pon((0, -3.2+.30*E(t, 0, D), 1.46), (.02, .4, 1.12), t)
    return f
def ps2(D, w):
    global C; C = Cam(36, 5.6); G = _dorm(); n = nico(); c = Cerebrito(1.05); Z = [zeta() for _ in range(3)]
    def f(t):
        apaga(G, .5); encama(n, t, -.27, giro=6, **MB, cab=(9, 8, 6), cara=c_(DOR, 0, 0, lid=1., smile=.9)); c.posa(pos=(.36, .30, .50), giro=-8, cuerpo=(4, -10+2*np.sin(2*t), 0), cara=c_(DUERME, 0, 0))
        for i, o in enumerate(Z): u = (t*.55+i/3) % 1; suelta(o, (.0+.30*u+.05*np.sin(5*u), .05, 1.36+.42*u), (0, 12*np.sin(4*u), 0), max(1e-3, np.sin(np.pi*u))*(.9+.9*u))
        C.pon((.02, -3.3-.45*E(t, 0, D), 1.55), (.04, .4, 1.12), t)
    return f
# ---------- cierre ----------
def pz1(D, w):
    global C; C = Cam(38, 5.6); limbo('#4FB5A2'); n = nico(); c = Cerebrito(1.20); m, _ = micro(); tt_ = w('tú', .4); N = Notas(6); O = Onom(C, '¿CUÁL?', 540, 345, 120, .06, tt_-.12, '#FFF7E8', '#8B5BE8', -4); O2 = Onom(C, '¿Y TÚ?', 540, 345, 120, tt_-.03, D, '#FFF7E8', '#F0383A', 4)
    def f(t): k = R(t, tt_-.15, .25, 1.4); Z = min(max(k, 0), 1); n.posa(pos=(-.38, -.1, 0), giro=8, pecho=(5*Z, 0, 0), cab=(0, 5*np.sin(5*t), 0), cara=c_(dict(SONRIE, open=.05*abs(np.sin(11*t)), w=.10, bz=.6), t, 1), manoD=(-.26, -.10-.46*Z, .60+.32*Z), dedD=(.12, -1, .08), palD=(0, 0, -1), manoI=(.32, -.06, .56), **PIE); c.posa(pos=(.42, -.45, .42), giro=-6, cuerpo=(10*Z, 5*np.sin(6*t), 0), manoD=(-.17, -.28-.16*Z, .32), manoI=(.36, -.08, .30+.12*Z), cara=c_(FELIZ, t, 3)); en_micro(m, c.mano('D'), (14+46*Z, 0, 0), 1.25+.35*Z); N.act(t, (0, .3, 1.3), 1., .9, .5, .5, 1.3); C.pon((0, -4.35+.35*E(t, 0, D), 1.36), (0, -.1, 1.16), t, golpe(t, tt_, .012))
    caja((.42, -.45, .21), (.50, .42, .42), mat('ped', '#FFF6E6', .7), None, .04); return f
def pz2(D, w):
    global C; C = Cam(38, 5.6); limbo('#FFB45E'); T_ = Tel('TÚ', '#E6DBFA'); T_.g.location = (-.24, .05, 1.36); T_.g.rotation_euler = (0, np.radians(-3), np.radians(6)); te, tp, tt_ = w('escríbela', .1), w('pegamos', .5), w('todos', .75); Q = ((te+.10, 'LA, LA, LA', -.10, .30, '#FFFFFF'), (te+.42, 'CHU, CHU...', .10, .03, '#FFE27A'), (tp-.05, 'NA NA NA', -.10, -.24, '#BFF0DE'), (tt_-.10, '¡PATATA!', -.10, -.51, '#FFB8D2')); B_ = [(q, T_.bur(s, x, z, .105, c, '#2B2340', -1 if i % 2 == 0 else 1)) for i, (q, s, x, z, c) in enumerate(Q)]; c = Cerebrito(1.25); pa = Patata(); O = Onom(C, '¡A TODOS!', 540, 1100, 90, tt_-.05, D, '#FFF7E8', '#F0383A', -4); N = Notas(6)
    def f(t): [setattr(b, 'scale', (max(1e-3, R(t, q, .22, 2.)),)*3) for q, b in B_]; k = E(t, tp-.1, tp+.1); j = abs(np.sin(8*t)); c.posa(pos=(.52, -.45, .30+.07*j*k), giro=-22, cuerpo=(0, 6*np.sin(8*t)*k, 0), manoD=(-.36, -.10, .34+.14*k), manoI=(.36, -.08, .24+.24*k), cara=c_(dic(PICARO, FELIZ, k), t, 3, gx=-.6*(1-k))); pa.posa((.56, -.15, 1.55-.0*j+1.2*(1-min(R(t, tp-.05, .3, 1.3), 1))), t, .50 if t > tp-.1 else 1e-3, -10, 0, canta_(t), -.3); N.act(t, (.1, .3, 1.2), k, .9, .6, .7, 1.3); C.pon((.03, -4.35+.3*E(t, 0, D), 1.42), (.02, 0, 1.22), t, golpe(t, tt_, .014))
    caja((.52, -.45, .15), (.50, .42, .30), mat('ped', '#FFF6E6', .7), None, .04); return f
def pz3(D, w):
    global C; C = Cam(42, 5.6); G = _dorm(); n = nico(); c = Cerebrito(1.12); m, lu = micro(); ta = w('apaga', .3); O = Onom(C, 'CLIC', 760, 560, 84, ta+.10, .55, '#FFF7E8', '#6C5BB0', 6); F_ = Foco((0, .3, .9))
    def f(t): k = E(t, ta+.08, ta+.14); q = E(t, D-.75, D-.35); F_.act(t, 1-k, 200); apaga(G, .3*(1-k)); encama(n, t, -.27, giro=6, **MB, cab=(8, 6*k, 6), cara=c_(dic(dict(PENA, lid=.45, open=0), DOR, E(t, ta+.25, ta+.6)), 0, 0, lid=.45+.55*E(t, ta+.25, ta+.6), gx=.6*(1-k))); c.posa(pos=PC, giro=-10-8*q, cuerpo=(3*k, 0, 0), manoD=(-.19, -.31, .30), manoI=(-.02, -.36, .30) if .0 < E(t, ta-.3, ta)*(1-E(t, ta+.3, ta+.5)) > .5 else (.33, -.06, .24), cara=c_(dic(dic(dict(FELIZ, open=.05*canta_(t)), dict(open=0, w=.06, smile=.3), k), PICARO, q), t, 3, gx=-.7*q, gz=-.5*(1-q)*E(t, .1, .3))); en_micro(m, c.mano('D')); fr(lu, bool(k < .5)); C.pon((.04, -2.95+.20*E(t, 0, D), 1.40), (.07, .3, 1.08), t)
    return f
def pz4(D, w):
    global C; C = Cam(40, 5.6); G = _dorm(); n = nico(); c = Cerebrito(1.12); m, lu = micro(); te = w('encender', .35); O = Onom(C, '¡CLIC!', 760, 520, 100, te+.05, .45, '#2B2340', '#FFD84A', 7)
    def f(t):
        g = E(t, te-.05, D-1/30); _reposo(n, c, m, t, G); a = 1-g; k = pulso(t, te-.15, .4)
        c.posa(pos=PC, giro=-10-10*a, cuerpo=(0, 3*np.sin(3*t)*a, 0), manoD=(-.19, -.31, .28), manoI=tuple(AS((.33, -.06, .24))*(1-k)+AS((-.02, -.36, .30))*k), cara=c_(PICARO, 0, 0, gx=-.6*a, lid=.12)); en_micro(m, c.mano('D')); fr(lu, bool(t > te+.05)); C.pon(tuple(AS((.16, -2.7, 1.36))*a+AS(KA[0])*g), tuple(AS((.20, .3, 1.04))*a+AS(KA[1])*g), t, 0, foco=2.95*a+3.6*g)
    return f
def pportada(D, w):
    global C; C = Cam(40, 5.6); G = _dorm(); n = nico(); c = Cerebrito(1.12); m, _ = micro(); pa = Patata(); F_ = Foco((0, .3, .9)); N = Notas(6); O = Onom(C, '¡SÁCAMELA DE\nLA CABEZA!', 540, 400, 108, -1, 9, '#FFF7E8', '#FF3D7F', -4, d=.60)
    def f(t): apaga(G, .5); F_.act(.4, .6, 200); encama(n, 0, -.27, giro=6, **OREJ, cab=(2, 0, 0), cara=c_(dict(open=.06, w=.10, smile=-.5, brol=14, bz=.7, pup=.7), 0, 0, gx=.5)); c.posa(pos=PC, giro=-12, cuerpo=(-5, 5, 0), manoD=(-.19, -.31, .38), manoI=(.36, -.06, .46), cara=c_(FELIZ, 0, 0, open=.09)); en_micro(m, c.mano('D'), (-16, 0, 0)); pa.posa((.30, .55, 1.32), .2, .34, 0, 0, .8); N.act(.5, (.1, .1, .9), 1., .7, .5); C.pon((.04, -2.75, 1.50), (.06, .4, 1.22), 0.)
    return f
