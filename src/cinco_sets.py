"""Decorados, objetos y efectos del video "A las 5 empiezo"."""
from planos import *
import planos as PLV
def corazon(m, esc=1.):
    a = np.linspace(0, 2*np.pi, 60, endpoint=False)+np.pi/60; x = 16*np.sin(a)**3; y = 13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a); c = bpy.data.curves.new('cor', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; s = c.splines.new('POLY'); s.points.add(59); s.use_cyclic_u = True
    for i in range(60): s.points[i].co = (x[i]/32*esc, (y[i]+2.5)/32*esc, 0, 1)
    c.extrude = .05*esc; c.bevel_depth = .02*esc; c.bevel_resolution = 4; o = enl(bpy.data.objects.new('cor', c)); c.materials.append(m); o.rotation_euler = (np.pi/2, 0, 0); return o
TEAL, NARANJA, LILA, MENTA = '#3F9A94', '#FF9A4D', '#8B7BD8', '#A9E3CF'
# ---------- camara con temblor y textos pegados a la pantalla ----------
class Cam(Camara):
    def __init__(s, lente=36, f=6., yc=705): super().__init__(lente, f, yc); s.ons = []
    def pon(s, p, a, t=0, sac=0., foco=None, lente=None, rol=0):
        if sac: p = np.array(p, float)+sac*np.array([np.sin(61*t), 0, np.cos(73*t+1)]); a = np.array(a, float)+sac*np.array([np.sin(83*t+2), 0, np.sin(97*t)]); rol += sac*70*np.sin(57*t)
        super().pon(tuple(p), tuple(a), foco, lente, rol); s.F = s.c.dof.focus_distance
        for o in s.ons: o.act(t, s)
    def loc(s, px, py, d): k = 36/s.c.lens*d; return ((px-540)/1920*k, ((960-py)/1920+s.c.shift_y)*k, -d), k/1920
class Onom:
    """palabra de comic pegada a la pantalla, con estallido detras. px, py en pixeles; tam = alto de letra en px"""
    def __init__(s, C, txt, px, py, tam, t0, dur=.6, c='#FFF7E8', c2='#FF5D4A', rol=-7, star=True, d=.72, tiem=0.):
        s.__dict__.update(px=px, py=py, tam=tam, t0=t0, dur=dur, rol=rol, d=d, tiem=tiem); s.tam = tam*.80; s.hw = 0; s.g = vacio(padre=C.o); s.t = titulo(txt, (0, 0, 0), 1., c, s.g, .06, .7); s.t.rotation_euler = (0, 0, 0); s.t.data.bevel_depth = .02; s.e = None
        if star:
            bpy.context.view_layer.update(); w = s.t.dimensions.x/2+.55; h = s.t.dimensions.y/2+.42; n = 22; s.hw = w*1.32/.72; v = [(0, 0, 0)]+[(w*(1.18 if i % 2 else .86)*np.cos(i*2*np.pi/n)*1.12, h*(1.42 if i % 2 else .98)*np.sin(i*2*np.pi/n)*1.12, 0) for i in range(n)]
            me = bpy.data.meshes.new('star'); me.from_pydata(v, [], [(0, 1+i, 1+(i+1) % n) for i in range(n)]); s.e = enl(bpy.data.objects.new('star', me)); me.materials.append(mat('star'+c2, c2, .8, emis=.75)); s.e.parent = s.g; s.e.location = (0, 0, -.16)
        C.ons.append(s)
    def act(s, t, C):
        u = t-s.t0; k = R(u, 0, .16, 2.4)*(1-E(u, s.dur-.10, s.dur)); s.g.scale = (max(k, 1e-4),)*3
        for o in (s.t, s.e):
            if o: o.hide_render = bool(k < .01)
        if k < .01: return
        h = s.hw*s.tam; p, m = C.loc(min(max(s.px, 80+h), 1000-h) if h < 460 else 540, s.py, C.F*s.d); s.g.location = p; s.g.scale = (k*m*s.tam/.72,)*3; s.g.rotation_euler = (0, 0, np.radians(s.rol+5*np.sin(26*u)*np.exp(-5*u)+s.tiem*np.sin(70*u)))
def bota(t, t0, h=1., tf=.22, e=.42):
    """altura de algo que cae y rebota"""
    u = t-t0
    if u < 0: return h
    if u < tf: return h*(1-(u/tf)**2)
    u -= tf; H = h
    for _ in range(4):
        H *= e*e*1.4; T = 2*tf*np.sqrt(H/h)
        if u < T: return H*4*(u/T)*(1-u/T)
        u -= T
    return 0.
def golpe(t, t0, a=.03, k=9.): return a*np.exp(-k*(t-t0)) if t >= t0 else 0.
def sent(n, t=0, y=0., x=0., giro=0, **k): return n.posa(**{**dict(pos=(x, y, 0), giro=giro, squash=resp(t)), **SIT, **k})
TECL = lambda t, v=18.: dict(manoI=(.15, -.42, .69+.02*np.sin(v*t)), dedI=(-.2, -1, -.2), palI=(0, 0, -1), manoD=(-.15, -.42, .69+.02*np.sin(v*t+2)), dedD=(.2, -1, -.2), palD=(0, 0, -1))
NUCA = dict(manoI=(.36, .10, 1.22), dedI=(-.8, .3, .4), palI=(-.5, -.7, 0), codoI=(1, -.1, .2), manoD=(-.36, .10, 1.22), dedD=(.8, .3, .4), palD=(.5, -.7, 0), codoD=(-1, -.1, .2))
CARAS = lambda k: dict(manoI=(.33, -.20, .95+.10*k), dedI=(-.15, -.2, 1), palI=(-.8, .4, 0), manoD=(-.33, -.20, .95+.10*k), dedD=(.15, -.2, 1), palD=(.8, .4, 0))
# ---------- objetos ----------
class Reloj:
    def __init__(s, p, esc, horas, r=0, cuerpo='#E5533D'):
        s.g = vacio(p); s.e = esc; s.p = np.array(p, float); s.r = r; g = s.g; g.scale = (esc,)*3; g.rotation_euler = (0, 0, np.radians(r))
        caja((0, 0, .42), (1.7, .6, .84), mat('relc'+cuerpo, cuerpo, .5), g, .22); caja((0, -.26, .45), (1.45, .14, .62), mat('relp', '#1B1420', .4), g, .06)
        for x in (-.5, .5): bola((x, 0, .02), .10, mat('relc'+cuerpo, cuerpo, .5), g, n=12); bola((x, .02, .90), (.17, .17, .13), mat('laton', '#E2B04A', .3, metal=.7), g, n=16)
        s.t = {h: texto(h, (0, -.345, .44), .60, mat('reld', '#FFD27A', .5, emis=3.), g, .004, 0) for h in horas}; s.pon(horas[0])
    def pon(s, h, dz=0, sq=1., rol=0):
        for k, o in s.t.items(): o.hide_render = k != h
        s.g.location = tuple(s.p+(0, 0, dz)); s.g.hide_render = True; s.g.scale = (s.e/np.sqrt(sq), s.e/np.sqrt(sq), s.e*sq); s.g.rotation_euler = (0, np.radians(rol), np.radians(s.r))
class Portatil:
    """pantalla hacia +Y (hacia quien se sienta detras de la mesa) si rev=False"""
    def __init__(s, p, esc=1., rev=False):
        s.g = vacio(p); s.g.scale = (esc,)*3; s.g.rotation_euler = (0, 0, 0 if rev else np.pi); g = s.g; gr = mat('pc', '#C9CFDB', .35, metal=.2); caja((0, 0, .012), (.52, .36, .024), gr, g, .01); caja((0, .03, .026), (.45, .19, .006), mat('tecl', '#3A3550', .6), g, .003)
        s.h = vacio((0, .17, .02), g); caja((0, .012, .17), (.52, .02, .34), gr, s.h, .01); s.m, N, L, b = nuevo('panta'); s.b = b; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Color'].default_value = hexc('#F7F9FF'); b.inputs['Emission Strength'].default_value = 1.; caja((0, -.001, .175), (.485, .006, .295), s.m, s.h, .003)
        bola((0, .024, .18), (.035, .004, .035), mat('logo', '#FF9A4D', .5, emis=.5), s.h, n=16); s.abre(105)
    def abre(s, a): s.h.rotation_euler = (np.radians(90-a), 0, 0)
    def brillo(s, e): s.b.inputs['Emission Strength'].default_value = e
    def txt(s, t, x, z, tam, c='#2B2340', al='LEFT'): return texto(t, (x, -.006, z), tam, mat('txp'+c, c, .8), s.h, .0008, 0, alin=al)
def movil(luzc='#8FD3F0', e=1.2):
    g = vacio(); caja((0, 0, 0), (.095, .016, .185), mat('movil', '#2B2340', .3), g, .014); caja((0, -.009, 0), (.083, .004, .168), mat('pant_m2'+luzc, luzc, .3, emis=e), g, .004); o = torno((0, -.013, 0), [(.026, 0), (.026, .003)], mat('play', '#FFFFFF', .5, emis=1.), g, 3, (90, 0, 90)); return g
def limon(p=None):
    g = vacio(p or (0, 0, 0)); o = bola((0, 0, .05), (.066, .05, .05), mat('limon', '#FFD93D', .55, ruido=.06, escala=20), g); bola((.066, 0, .05), (.016, .012, .012), mat('limon2', '#E6B92E', .6), g, n=12); bola((-.066, 0, .05), (.014, .012, .012), mat('limon2', '#E6B92E', .6), g, n=12); return g
def pato(gafas_=False):
    g = vacio(); a = mat('pato', '#FFD23F', .35); bola((0, .02, .07), (.085, .105, .07), a, g); bola((0, -.05, .17), .062, a, g); bola((0, -.115, .16), (.034, .03, .012), mat('picop', '#FF8A3D', .4), g, n=16); bola((0, .125, .10), (.03, .035, .03), a, g, (30, 0, 0), 14)
    for s in (-1, 1): bola((s*.028, -.100, .19), .011, mat('pupp', '#1A1420', .2), g, n=12); bola((s*.075, .03, .085), (.018, .055, .035), a, g, (15, 0, 0), 14)
    return g
def hoja(m=None, w=.42, h=.56, lineas=0, bis=.02):
    g = vacio(); caja((0, 0, h/2), (w, .014, h), m or mat('papelb', '#FFFDF6', .85, emis=.12), g, bis*.3)
    for i in range(lineas): caja((-.02*(i % 2), -.009, h*.82-i*h*.11), (w*(.72-.12*(i % 3)), .004, .014*h/.56), mat('renglon', '#9FB2D6', .8), g, .001)
    return g
class Bicho:
    """el trabajo pendiente: una hoja arrugada con cara"""
    def __init__(s):
        s.g = vacio(); f = lambda q: elip(q, (0, 0, .5), (.42, .16, .5))+.028*np.abs(np.sin(9*q[..., 0]+5*q[..., 2]+1.5*np.sin(7*q[..., 2])))+.02*np.abs(np.sin(8*q[..., 2]-6*q[..., 0]))
        f2 = lambda q: smax(smax(np.abs(q[..., 0])-.38-.02*np.sin(9*q[..., 2]), np.abs(q[..., 1]-.05*np.sin(4.2*q[..., 2]+3*q[..., 0]))-.055, .05), np.abs(q[..., 2]-.52)-.5-.02*np.sin(11*q[..., 0]), .05)
        o = esculpe('bicho1', f2, (-.55, -.3, -.1), (.55, .3, 1.15), .018, mat('papelm', '#FFF9EA', .9, ruido=.05)); o.parent = s.g; s.br = []
        for i in range(3): caja((0, -.115, .27-.075*i), (.50-.1*i, .012, .02), mat('renglon', '#9FB2D6', .8), s.g, .004)
        for q in (-1, 1): bola((q*.14, -.10, .72), (.105, .06, .12), mat('ojo_blanco', '#FBF6EC', .25), s.g); c = caja((q*.15, -.17, .865), (.20, .04, .045), mat('cejab', '#2B2340', .8), s.g, .015, (0, q*22, 0)); h = vacio((q*.36, 0, .5), s.g); [bola((q*(.05+.055*k), -.02*k, .01*k), .045-.004*k, mat('papelm2', '#F1E6CC', .9), h, n=14) for k in range(5)]; bola((q*.33, -.10, .06), (.075, .07, .08), mat('papelm2', '#F1E6CC', .9), h, n=16); s.br.append((q, h))
        s.pu = [bola((q*.14, -.155, .72), (.035, .02, .042), mat('pupp', '#1A1420', .2), s.g, n=16) for q in (-1, 1)]
        s.bo = vacio((0, -.09, .46), s.g); bola((0, 0, 0), (.20, .05, .085), mat('boca_dentro', '#5A1A22', .6), s.bo); [torno((-.13+.065*i, -.045, .070), [(.024, 0), (.002, -.055)][::-1], mat('dientes', '#FFF9EE', .35), s.bo, 10) for i in range(5)]
        caja((0, -.13, 1.02), (.62, .03, .15), mat('etib', '#FF5D4A', .7), s.g, .02, (6, 0, 0)); texto('ENTREGA', (0, -.152, 1.02), .115, mat('etibt', '#FFF7E8', .8, emis=.3), s.g, .003, 0, r=(96, 0, 0))
    def posa(s, p, esc, t=0, giro=0, boca=1., bra=0., sq=1., gx=0, gz=0):
        s.g.location = p; s.g.scale = (esc/np.sqrt(sq), esc/np.sqrt(sq), esc*sq); s.g.rotation_euler = (0, np.radians(4*np.sin(3*t)), np.radians(giro)); s.bo.scale = (1, 1, max(.12, boca))
        for q, h in s.br: h.rotation_euler = (np.radians(-20*bra), np.radians(q*(25-95*bra+8*np.sin(9*t))), 0)
        for q, o in zip((-1, 1), s.pu): o.location = (q*.14+.045*gx, -.155, .72+.05*gz)
def temporizador():
    g = vacio(); r = mat('tomate', '#F0503C', .4); bola((0, 0, .17), (.24, .22, .18), r, g); cil((0, 0, .175), .243, .02, mat('blanco_s', '#FFFBF2', .7), g); [bola((.05*np.cos(a), .05*np.sin(a), .345), (.055, .02, .012), mat('hoja', '#5FA05A', .8), g, (0, 18, np.degrees(a)), 12) for a in np.arange(5)*1.257]; cil((0, 0, .37), .014, .05, mat('hoja', '#5FA05A', .8), g, n=10)
    caja((0, -.225, .175), (.33, .06, .18), mat('relp', '#1B1420', .4), g, .03); return g
def tarta(): pass
def galleta(p=(0, 0, 0)):
    g = vacio(p); torno((0, 0, 0), [(.075, 0), (.085, .012), (.075, .028)], mat('gall', '#D99A55', .85, ruido=.1, escala=25), g, 24); [bola((.05*np.cos(i*2.4)*np.sqrt((i+.5)/6), .05*np.sin(i*2.4)*np.sqrt((i+.5)/6)*1.2, .028), .012, mat('choc', '#4A2A1C', .5), g, n=8) for i in range(6)]; return g
def nubecilla(c='#7E8AA8'):
    g = vacio(); [bola(p, r, mat('nubeg'+c, c, .95, emis=.08), g, n=20) for p, r in (((0, 0, 0), .15), ((.16, .02, -.02), .12), ((-.16, .02, -.02), .12), ((.07, .02, .09), .12), ((-.08, .03, .08), .11), ((.27, .02, -.05), .08), ((-.27, .02, -.05), .08))]; return g
# ---------- decorados ----------
def _suelo(c1, c2, j, esc=1.4): return plano((0, -1, 0), 8, 9, mat_losas('su'+c1, c1, c2, j, esc, .6), r=(0, 0, 0))
class Estudio:
    CI = dict(tarde='#FFB867', noche='#1E3068')
    def __init__(s, h='tarde', rev=False, mueble='mesa', reloj_=True, horas=('4:59', '5:07'), pc=1.35):
        s.rev = rev; pa = mat('pared_e', '#4BA49C', .95, ruido=.04, escala=2); ma = mat('madera_e', '#C98F5A', .65, ruido=.12); bl = mat('blanco_e', '#FFF6E6', .75); su = _suelo('#B9794E', '#A66A42', '#7A4A2E'); su.rotation_euler = (0, 0, np.pi/2); mundo('#8FB7C9', .5); s.w = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND')
        caja((0, 1.75, 1.7), (5.4, .1, 3.6), pa, None, 0); caja((-2.4, -1, 1.7), (.1, 5.6, 3.6), pa, None, 0); caja((2.4, -1, 1.7), (.1, 5.6, 3.6), pa, None, 0); caja((0, 1.69, .07), (5, .04, .14), bl, None, .01)
        caja((-1.25, 1.68, 1.85), (1.06, .06, 1.26), bl, None, .02); s.mc, N, L, s.cb = nuevo('cielo_e'); s.cb.inputs['Base Color'].default_value = (0, 0, 0, 1); caja((-1.25, 1.65, 1.85), (.92, .04, 1.12), s.mc, None, .004); caja((-1.25, 1.62, 1.85), (.04, .03, 1.14), bl, None, .004); caja((-1.25, 1.62, 1.85), (.94, .03, .04), bl, None, .004); caja((-1.25, 1.58, 1.20), (1.2, .18, .05), bl, None, .012)
        s.sol = bola((-1.45, 1.625, 1.62), (.14, .008, .14), mat('solp', '#FFF0B0', .5, emis=2.2), n=28)
        for i, x in enumerate((-1.72, -.78)): caja((x+(-.10 if i == 0 else .10), 1.58, 1.85), (.20, .07, 1.42), mat('cort_e', '#FF8F6B', .9), None, .03)
        for j, z in enumerate((1.35, 1.80, 2.25)):   # estanteria
            caja((1.35, 1.58, z), (1.15, .26, .045), ma, None, .01)
            for i in range(9):
                if (i+j) % 5 != 4: caja((.86+i*.105, 1.58, z+.13+.015*((i*3+j) % 4)), (.075, .18, .22+.03*((i*3+j) % 4)), mat('libe%d' % ((i+j) % 5), ['#FF7F66', '#FFC94D', '#EFE6D6', '#6C5BB0', '#8FD3F0'][(i+j) % 5], .8), None, .008)
        torno((1.75, 1.1, 0), [(.15, 0), (.20, .32), (.20, .36)], mat('mac_s', '#FF7F66', .7)); [bola((1.75+.15*np.cos(i*.8), 1.1+.15*np.sin(i*.8), .62+.07*(i % 4)), (.06, .04, .27), mat('hoja_s', '#5FA05A', .8, ruido=.15), rot=(24*np.sin(i*.8), 26*np.cos(i*.8), 0), n=14) for i in range(9)]
        caja((.10, 1.68, 1.95), (.78, .04, .62), mat('corcho', '#D9A56A', .95, ruido=.1, escala=30), None, .01); [caja((-.13+.22*(i % 3), 1.65, 2.10-.28*(i//3)), (.15, .008, .15), mat('pit%d' % (i % 3), ['#FFE27A', '#FF9FB0', '#9FE0D0'][i % 3], .9), None, .002, (0, (i*37 % 17)-8, 0)) for i in range(6)]
        s.y = .95 if rev else -.62
        if mueble == 'mesa':
            y = s.y; caja((0, y, .60), (1.75, .66, .05), ma, None, .018); [caja((x, y+q, .29), (.06, .06, .58), ma, None, .012) for x in (-.80, .80) for q in (-.26, .26)]
            torno((.80, y+.24, .625), [(.09, 0), (.09, .02), (.016, .035), (.016, .34)], mat('lampe', '#FFC94D', .5)); torno((.80, y+.24, .93), [(.15, 0), (.06, .15)], mat('lampe', '#FFC94D', .5)); s.bo = bola((.80, y+.24, .945), .05, mat('bombi', '#FFF1C8', .5, emis=4), n=16)
            for i in range(3): torno((-.72+.0*i, y+.17, .625), [(.045, 0), (.05, .11)], mat('bote', '#8B7BD8', .6)) if i == 0 else cil((-.735+.02*i, y+.17, .77), .008, .16, mat('lapiz', '#FFC94D', .6), rot=(6*i-9, 8*i-12, 0), n=8)
            s.pc = Portatil((0, y-.02, .625) if rev else (.38, y+.02, .625), pc if rev else .92, rev)
            if not rev: s.pc.g.rotation_euler[2] = np.pi-.35
        else:
            c = mat('sofa', '#F07F5F', .95, ruido=.05, escala=12); c2 = mat('sofa2', '#FF9A78', .95, ruido=.05, escala=12); caja((0, .10, .20), (1.75, .80, .28), c, None, .08); caja((0, .50, .62), (1.75, .26, .72), c, None, .11); [caja((x, .06, .38), (.24, .84, .46), c, None, .10) for x in (-.88, .88)]; [caja((x, .0, .36), (.72, .66, .14), c2, None, .06) for x in (-.36, .36)]
            torno((0, -.9, 0), [(1.1, 0), (1.1, .02)], mat('alfe', '#FFE3AE', 1, ruido=.08, escala=20))
        s.rel = Reloj((-.40, s.y-.08, .625) if not rev else (.62, s.y-.12, .625), .27, horas, 10 if not rev else -8) if reloj_ and mueble == 'mesa' else None
        s.L = [luz((-1.6, -2.6, 2.6), (0, 0, 1), 70, .9, '#FFD9A0'), luz((1.8, -2.8, 1.8), (0, 0, 1), 34, 1.8, '#BFE6FF', sombra=False), luz((.4, 1.35, 2.3), (0, 0, 1.1), 55, .8, '#FFC070', sombra=False), luz((.60, -.75, 1.05), (0, 0, .9), 0, .15, '#FFC98A', 'POINT', sombra=False)]
        if rev: s.L[3].location = (.50, .75, 1.2)
        s.hora(0. if h == 'tarde' else 1.)
    def hora(s, k):
        """0 = tarde soleada, 1 = noche"""
        a, b = np.array(hexc('#FFB45E')), np.array(hexc('#1B2C66')); c = a*(1-k)+b*k; s.cb.inputs['Emission Color'].default_value = tuple(c); s.cb.inputs['Emission Strength'].default_value = 1.15*(1-k)+.7*k; s.sol.location.z = 1.62-.6*min(k*2, 1) if k < .5 else 2.05; s.sol.hide_render = bool(.2 < k < .6); s.w.inputs[1].default_value = .52*(1-k)+.24*k; s.w.inputs[0].default_value = tuple(np.array(hexc('#9FC4CC'))*(1-k)+np.array(hexc('#2C4080'))*k)
        for l, (e0, c0, e1, c1) in zip(s.L, ((78, '#FFD9A0', 26, '#9DB4FF'), (34, '#BFE6FF', 20, '#8FA6F0'), (55, '#FFC070', 40, '#8E9BFF'), (0, '#FFC98A', 13, '#FFC98A'))): l.data.energy = e0*(1-k)+e1*k; l.data.color = tuple((np.array(hexc(c0))*(1-k)+np.array(hexc(c1))*k)[:3])
def limbo(c='#FFC94D', piso=None):
    """fondo infinito de color, tipo plato de estudio"""
    n = 24; a = np.linspace(0, np.pi/2, n); pr = [(-6., 0.)]+[(1.6+1.4*np.sin(q), 1.4*(1-np.cos(q))) for q in a]+[(3., 6.)]; o = rejilla(2, len(pr), mat('limbo'+c, c, .95), 'limbo'); sube(o, [(x, y, z) for x in (-6, 6) for y, z in pr]); mundo('#FFF6EA', .42); luz((-2.6, -3.6, 4.0), (0, 0, .7), 150, 1.6, '#FFF3DC'); luz((2.8, -3.2, 2.2), (0, 0, .9), 45, 2.2, '#E8F0FF', sombra=False); luz((.6, 2.0, 3.2), (0, 0, 1.0), 60, 1.4, '#FFFFFF', sombra=False); return o
def cocina():
    """vista desde dentro de la nevera: la abertura mira a -Y"""
    mundo('#FFE6B0', .40); _suelo('#F6E3BE', '#E9CFA0', '#CDAE7E', 1.6); pa = mat('pared_c', '#FFC85A', .95, ruido=.03, escala=2); bl = mat('blanco_e', '#FFF6E6', .75); mu = mat('mueble_c', '#4FB5A2', .6)
    caja((0, -3.6, 1.6), (6, .1, 3.4), pa, None, 0); caja((-2.4, -1.8, 1.6), (.1, 4, 3.4), pa, None, 0); caja((2.4, -1.8, 1.6), (.1, 4, 3.4), pa, None, 0)
    caja((0, -3.3, .44), (4.6, .56, .88), mu, None, .02); caja((0, -3.28, .90), (4.7, .64, .05), bl, None, .015); [caja((-1.8+.9*i, -3.0, .46), (.78, .03, .70), mat('mueble_c2', '#68C7B5', .6), None, .03) for i in range(5)]; [caja((-1.75+1.75*i, -3.42, 2.25), (1.1 if i != 1 else .01, .34, .70), mu, None, .03) for i in range(3)]
    caja((0, -3.54, 1.95), (1.10, .05, 1.0), bl, None, .02); caja((0, -3.52, 1.95), (.96, .05, .86), mat('cielos_c', '#9FDDF5', .4, emis=.9), None, .005); caja((0, -3.48, 1.95), (.04, .03, .9), bl, None, .004); torno((1.1, -3.25, .93), [(.12, 0), (.15, .16)], mat('olla', '#FF6F59', .4)); torno((-1.0, -3.25, .93), [(.05, 0), (.07, .2), (.03, .26)], mat('jarr', '#8B7BD8', .5))
    g = vacio(); i_ = mat('nevi', '#EAF6FF', .4); caja((-.56, .42, 1.05), (.08, .95, 2.1), i_, g, .02); caja((.56, .42, 1.05), (.08, .95, 2.1), i_, g, .02); caja((0, .42, .30), (1.2, .95, .06), i_, g, .01); caja((0, .42, 2.02), (1.2, .95, .1), i_, g, .02); v = mat('balda', '#6FA9CC', .35); caja((0, .30, .80), (1.06, .62, .025), v, g, .006); caja((0, -.005, .80), (1.06, .025, .04), mat('laton2', '#DCE7EF', .3, metal=.5), g, .008)
    P_ = vacio((.60, -.04, 0), g); caja((-.60, -.05, 1.08), (1.2, .10, 2.1), mat('nevp', '#F7FBFF', .5), P_, .04); [caja((-.60, .02, z), (.90, .10, .05), v, P_, .01) for z in (.62, 1.05, 1.5)]
    s = [luz((0, .35, 1.92), (0, -.8, 1.1), 26, .5, '#D6EEFF'), luz((-1.6, -.6, 2.6), (0, -1., 1.1), 45, 1.2, '#FFE9C0', sombra=False), luz((0, -2.7, 2.6), (0, -1., 1.2), 55, 1, '#FFD890', sombra=False)]
    return g, P_, s
def bano():
    mundo('#BFEDEA', .55); _suelo('#E8FBF8', '#D4F1EC', '#A9D8D2', 2.4); az = mat_losas('azul_b', '#7FD0CF', '#6FC4C6', '#D9F5F2', 2.6, .3); w = plano((0, 1.2, 1.7), 6, 3.6, az); w.rotation_euler = (np.pi/2, 0, 0)
    # el ladrillo usa XY del objeto: el plano girado conserva sus coordenadas locales
    bl = mat('porce', '#FFFFFF', .2); f = lambda q: np.maximum(smax(elip(q, (0, 0, .45), (1.02, .48, .50)), q[..., 2]-.62, .04), -smax(elip(q, (0, 0, .52), (.90, .37, .44)), -q[..., 2]+.12, .03)); o = esculpe('banera2', f, (-1.2, -.6, -.1), (1.2, .6, .75), .024, bl); o.location = (0, .35, 0)
    cr = mat('cromo', '#DDE6EE', .15, metal=.9); cil((.92, .95, 1.55), .02, 1.9, cr); cil((.70, .95, 2.48), .02, .46, cr, rot=(0, 90, 0)); torno((.48, .93, 2.36), [(.17, 0), (.15, .03), (.03, .09)], cr)
    caja((-1.02, 1.05, 1.52), (.92, .24, .04), mat('blanco_e', '#FFF6E6', .75), None, .012); luz((-2., -3, 3), (0, .3, 1), 90, 1.2, '#FFF6E0'); luz((2., -2.6, 1.8), (0, .3, 1), 34, 1.8, '#D0F4FF', sombra=False); luz((0, 1.0, 2.8), (0, .3, 1.2), 32, .8, '#FFFFFF', sombra=False)
def bote_champu(c, tapa, alto=.26):
    g = vacio(); torno((0, 0, 0), [(.06, 0), (.068, .02), (.068, alto*.7), (.035, alto*.82), (.035, alto)], mat('ch'+c, c, .35), g, 28); cil((0, 0, alto+.02), .04, .04, mat('ch'+tapa, tapa, .4), g)
    for s in (-1, 1): bola((s*.026, -.064, alto*.52), (.016, .008, .02), mat('ojo_blanco', '#FBF6EC', .25), g, n=14); bola((s*.024, -.071, alto*.51), (.008, .005, .010), mat('pupp', '#1A1420', .2), g, n=10)
    caja((0, -.068, alto*.30), (.035, .006, .008), mat('neg', '#2B2340', .6), g, .003); return g
class Lluvia:
    def __init__(s, n, c='#BDF0FF', esc=(.007, .007, .045)): r = np.random.default_rng(3); s.q = [(bola((0, 0, 0), esc, mat('agua'+c, c, .1, emis=.5), n=8), *r.uniform(-1, 1, 2), r.uniform()) for _ in range(n)]
    def pon(s, t, c, ancho, z1, v=2.6):
        for o, a, b, f in s.q: u = (f+t*v/(c[2]-z1)) % 1; o.location = (c[0]+a*ancho*(1+.5*u), c[1]+b*ancho*(1+.5*u), c[2]-u*(c[2]-z1))
def romper(txt, tam, c, seed=1):
    """letras partidas en dos trozos: [(objeto, centro x, centro z, sem)] en el plano XZ local"""
    import bmesh; r = np.random.default_rng(seed); o = titulo(txt, (0, 0, 0), tam, c, None, .035, .6); bpy.context.view_layer.update(); m = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); bm = bmesh.new(); bm.from_mesh(m); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.verts.ensure_lookup_table(); vis = set(); isl = []
    for v in bm.verts:
        if v.index in vis: continue
        pila = [v]; g = []; vis.add(v.index)
        while pila:
            q = pila.pop(); g.append(q.index)
            for e in q.link_edges:
                w = e.other_vert(q)
                if w.index not in vis: vis.add(w.index); pila.append(w)
        isl.append(g)
    co = np.array([v.co[:] for v in bm.verts]); T = []
    for g in isl:
        s = set(g); c0 = (co[g].min(0)+co[g].max(0))/2; a = r.uniform(-.9, .9)
        for lado in (1, -1):
            b2 = bm.copy(); b2.verts.ensure_lookup_table(); bmesh.ops.delete(b2, geom=[v for v in b2.verts if v.index not in s], context='VERTS'); n = Vector((np.sin(a), np.cos(a), 0))*lado
            q = bmesh.ops.bisect_plane(b2, geom=b2.verts[:]+b2.edges[:]+b2.faces[:], plane_co=c0, plane_no=n, clear_inner=True); ed_ = [e for e in q['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
            if ed_: bmesh.ops.holes_fill(b2, edges=ed_, sides=0)
            if not b2.verts: continue
            bmesh.ops.translate(b2, verts=b2.verts, vec=-c0); me = bpy.data.meshes.new('trozo'); b2.to_mesh(me); [me.materials.append(x) for x in m.materials]; oo = enl(bpy.data.objects.new('trozo', me)); T.append((oo, np.array(c0), r.normal(size=6), lado))
    return T
