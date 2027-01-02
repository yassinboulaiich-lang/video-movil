"""Un minuto antes de la alarma. Dormitorio, laboratorio de sueño de los noventa y la sala de guardia de Cerebrito."""
from planos_agujero import *
from planos_agujero import _obrero
ZONA = {}
def manecillas(g, h, m, s=0, pre=('houd_hand', 'minute_hand', 'second_hand')):
    pre = MUR if any(o.name.startswith('wall_clock') for o in g.children_recursive) else pre
    for o in g.children_recursive:
        for k, a in zip(pre, ((h % 12+m/60)*30, m*6+s*.1, s*6)):
            if o.name.startswith(k): o.rotation_mode = 'XYZ'; o.rotation_euler = (0, np.radians(a), 0)
class Digital:
    """radio despertador de madera con cifras encendidas; pon('6:59')"""
    def __init__(s, p, r=0., e=1., hs=('6:59',), c='#FF8A3A', pared=False):
        s.g = g = vacio(p); g.rotation_euler = (0, 0, np.radians(r)); g.scale = (e,)*3; caja((0, 0, .10), (.34, .15, .20), tex('wood_table_001', 2.4, '#9A5A34') if not pared else metal('cajaD', '#3A4450', .4), g, .022); caja((0, -.074, .105), (.295, .008, .145), mat('panD', '#08080C', .16), g, .004); s.T = {}
        for h in hs: s.T[h] = texto(h, (-.005, -.080, .105), .125, mat('cifD'+c, c, .5, emis=1.7), g, .001, 0)
        if not pared: [cil((x, 0, .207), .016, .014, metal('botD', '#C9B48A', .3), g) for x in (-.09, 0, .09)]; caja((.0, .01, .205), (.10, .05, .014), mat('snz', '#C0392B', .4), g, .005)
        s.pon(hs[0])
    def pon(s, h):
        for k, o in s.T.items(): o.hide_render = k != h
MUR = ('wall_clock_hours_hand', 'wall_clock_minute_hand', 'wall_clock_second_hand')
def acostado(n, t, lado=0., x=0., y=-.60, z=.66, sube_=6, cab=(14, 0, 0), **k):
    """tumbado boca arriba; lado = grados que rueda sobre si mismo"""
    n.posa(pos=(x, y, z), incl=tumbado(-86)@rot('Z', lado), pecho=(sube_*(1-min(1, abs(lado)/50)), 0, 0), cab=cab, squash=1+.014*np.sin(1.7*t), **k)
BRC = dict(manoI=(.22, -.20, .40), manoD=(-.22, -.20, .40)); DU = dict(open=0, w=.05, smile=.15, lid=1.)
def extra_(i, k=12000): e = mate(Extra(i)); hasattr(e, 'pelo') and e.pelo is not None and melena(e, .03, k, e.pelo_c if hasattr(e, 'pelo_c') else EXTRAS[i]['pelo_c']); return e
def cuarto(reloj=(1.13, .74, .617), r=-20, s=1.55, mesilla=None):
    G = alcoba(.85)
    if mesilla:
        for o in bpy.context.scene.objects:
            if o.type == 'EMPTY' and abs(o.location.x-1.16) < .005 and abs(o.location.y-.90) < .005: o.location.y = mesilla
            elif o.type == 'EMPTY' and abs(o.location.x-1.30) < .005 and abs(o.location.y-.98) < .005: o.location.y = 1.02; o.location.z = .30
    [setattr(o, 'hide_render', True) for o in G['reloj'].children_recursive]; G['dig'] = Digital(reloj, r, s, ('6:59', '7:00')); G['lamp'].data.energy = 13; return G
# ---------- el laboratorio ----------
def lab():
    apaga_todo(); G = {'camas': []}; az = tex('long_white_tiles', .9, '#DCE9E0'); pin = tex('painted_concrete', .7, '#7FA596'); fr = mat('filo', '#2E4A44', .5)
    caja((0, 1.62, .70), (8, .1, 1.40), az, None, 0); caja((0, 1.63, 2.4), (8, .1, 2.0), pin, None, 0); caja((0, 1.56, 1.42), (8, .03, .05), fr, None, .005); plano((0, -1.5, 0), 9, 8, tex('square_tiles_02', .7, '#B9C7BE')).rotation_euler = (0, 0, 0)
    for i, c in enumerate(('#4F7FA8', '#C4563C', '#D9A441')):
        x = -1.45+1.45*i; b = objeto('old_bed_frame', (x, .30, 0), 0, 1.16); e = vacio((x, 0, 0)); e.scale = (.66, 1, 1); M = Manta(c); M.o.data.materials[0] = tex('wool_boucle', 2.6, c, 1.2); M.e.data.materials[0] = tex('rough_linen', 2.5, '#F0E9DC'); M.o.parent = M.e.parent = e; caja((x, .28, .42), (.92, 2.1, .16), tex('rough_linen', 2., '#E4E0D2'), None, .06)
        f = lambda q: smax(elip(q, (0, 0, 0), (.38, .23, .11)), np.abs(q[..., 0])-.34, .08); al = esculpe('almL', f, (-.45, -.3, -.16), (.45, .3, .16), .016, tex('rough_linen', 2.5, '#F6F0E4')); al.location = (x, .78, .60); al.rotation_euler = (np.radians(28), 0, 0); G['camas'].append((x, M))
    G['reloj'] = objeto('wall_clock', (-.72, 1.56, 2.02), 0, 1.5); G['arch'] = objeto('drawer_cabinet', (2.75, 1.30, 0), 0, 1.); objeto('side_table_01', (.72, 1.20, 0), 0, 1.25); objeto('vintage_radio_transceiver', (.72, 1.22, .69), 0, .95)
    for i, x in enumerate((-1.45, 0, 1.45)):
        for j in range(3): a = np.array((x+.06*(j-1), .95, 1.02)); b = np.array((.62+.05*j, 1.25, 1.02)); u = np.linspace(0, 1, 16); tubo3([a*(1-q)+b*q+(0, .18*np.sin(np.pi*q), .42*np.sin(np.pi*q)*(1-.2*j)-.1*q) for q in u], .008, mat('cabl%d' % j, ('#C0392B', '#2E6FA8', '#E0B23A')[j], .5))
    for x in (-1.45, 1.45): caja((x, .2, 2.95), (1.5, .22, .06), mat('fluo', '#E6FFF2', .5, emis=7.), None, .02)
    G['key'] = luz((-1.6, -1.3, 2.9), (0, .7, .7), 62, 1.1, '#DFFFF0'); G['cal'] = luz((1.8, .6, 1.5), (.3, .8, .8), 10, .3, '#FFB469'); G['contra'] = luz((2.4, 1.3, 2.6), (0, .5, .8), 30, .6, '#8FC8FF'); mundo('#2A4A48', .28); return G
def doctor():
    d = extra_(3); return d
def cartel_hora(s, c='#FFF7E8'):
    g = vacio((0, 0, 0)); caja((0, 0, 0), (.46, .02, .30), mat('carH', c, .8), g, .012); texto(s, (0, -.013, 0), .17, mat('carT', '#1E2A3A', .7), g, .003, 0); return g
# ---------- la sala de guardia ----------
def guardia(rayas=False):
    """oficina vieja dentro de la cabeza: tuberias, un flexo y demasiado cafe"""
    apaga_todo(); G = {}; pa = tex('rayas', .30, None, .2, .95) if rayas else tex('painted_concrete', .8, '#3E6460'); caja((0, 1.45, 3.5), (12, .1, 7.), pa, None, 0)
    if not rayas: caja((0, 1.385, .42), (9, .03, .84), tex('dark_paneled_wood', .9, '#6B4028'), None, .004); caja((0, 1.37, .86), (9, .06, .045), tex('wood_table_001', 1.2), None, .01)
    plano((0, -1.5, 0), 9, 8, tex('old_wood_floor', .7)).rotation_euler = (0, 0, 0); G['key'] = luz((-1.9, -1.8, 2.9), (0, .4, .7), 105, .45, '#FFC68A'); G['rell'] = luz((2.4, -2.2, 1.3), (0, .4, .6), 16, 1.4, '#6FA0E8', sombra=False); G['contra'] = luz((1.7, 1.1 if not rayas else .3, 2.2), (0, .1, .6), 42 if not rayas else 14, .4, '#5FB8C8'); mundo('#1C2C3C', .35); return G
def mesa_():
    objeto('metal_office_desk', (.95, .75, 0), 0, .62); objeto('tea_set_01', (.75, .62, .49), 10, .55); objeto('desk_lamp_arm_01', (1.42, .85, .55), 150, .55); objeto('vintage_telephone_wall_clock', (1.18, 1.39, 1.0), 0, 1.1); return Digital((.42, 1.36, 1.28), 0, 1.35, ('4:30', '6:00', '6:59'), '#FF5A3A', True)
def valvula(p, r=.24):
    g = vacio(p); m = mat('valv', '#C0392B', .38); bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=.032, major_segments=48, minor_segments=14, rotation=(np.pi/2, 0, 0)); t = bpy.context.object; t.data.materials.append(m); t.parent = g; [setattr(q, 'use_smooth', True) for q in t.data.polygons]
    for a in range(5): c = cil((r/2*np.sin(a*1.2566), 0, r/2*np.cos(a*1.2566)), .017, r, m, g); c.rotation_euler = (0, a*1.2566, 0)
    c = cil((0, .06, 0), .035, .22, metal('ejeV', '#9A8C6A', .35), g, rot=(90, 0, 0)); return g
class Tubo:
    """tubo de cristal por el que corre una luz ambar: k = cuanto ha avanzado (0..1)"""
    def __init__(s, P, r=.055):
        m, N, L, b = nuevo('vidrioT'); b.inputs['Base Color'].default_value = hexc('#BFE0E0'); b.inputs['Roughness'].default_value = .08; b.inputs['Alpha'].default_value = .16; s.v = tubo3(P, r, m); s.o = tubo3([(0, .03, 0), (0, .03, .1)], r*.9, mat('sombraT', '#241A18', .9)); s.o.hide_render = True
        s.l = tubo3(P, r*.62, mat('ambar', '#FFA53A', .5, emis=6.)); s.l.data.bevel_factor_mapping_end = 'SPLINE'; s.P = np.array(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(s.P, axis=0), axis=1))]; s.d = d/d[-1]
    def en(s, k): return np.array([np.interp(k, s.d, s.P[:, i]) for i in range(3)])
    def pon(s, k): s.l.data.bevel_factor_end = float(min(max(k, .0005), 1)); s.l.hide_render = bool(k < .002)
def redondea(Q, r=.16, n=7):
    """esquinas redondeadas de una tuberia"""
    Q = [np.array(q, float) for q in Q]; P = [Q[0]]
    for a, b, c in zip(Q, Q[1:], Q[2:]):
        u, v = (a-b)/np.linalg.norm(a-b), (c-b)/np.linalg.norm(c-b); p0, p1 = b+u*r, b+v*r; P += [(1-q)**2*p0+2*q*(1-q)*b+q*q*p1 for q in np.linspace(0, 1, n)]
    return [tuple(p) for p in P+[Q[-1]]]
def taza(c='#E9DCC4'):
    g = vacio((0, 0, 0)); m = mat('taza'+c, c, .3); torno((0, 0, 0), [(.0, 0), (.062, 0), (.07, .02), (.07, .15), (.062, .15), (.058, .03), (0, .03)], m, g); bpy.ops.mesh.primitive_torus_add(major_radius=.042, minor_radius=.011, rotation=(np.pi/2, 0, 0), location=(.095, 0, .08)); t = bpy.context.object; t.data.materials.append(m); t.parent = g; cil((0, 0, .125), .058, .006, mat('cafe', '#3A1E10', .15), g); return g
# ---------- planos ----------
def _reloj_a_ojo(D, t, n, G, k, ojo, cara, foco):
    """encuadre que abre y cierra el video: reloj enorme delante, Nico detras"""
    acostado(n, t, sube_=12, cab=(10, 0, 38), **BRC, cara=cara); G['manta'].pon(.16); C.pon((1.95-.05*k, .24, .93), (.0, .56, .93), t, 0, foco=foco)
def pa1(D, w):
    global C; C = Cam(44, 1.8, yc=900); G = cuarto((1.17, .41, .617), 73, .82, .52); n = nic(); tn = w('siete', .7)
    def f(t):
        G['dig'].pon('6:59'); k = E(t, .25*D, .62*D); o = R(t, .30*D, .3, 1.1); _reloj_a_ojo(D, t, n, G, E(t, 0, D), 0, c_(dict(open=0, w=.05, smile=-.05, bz=.1+.3*o), t if t > .3*D+.6 else .3, 1, lid=1-.80*o, gx=.35, gz=.0), .72*(1-k)+1.45*k)
    return f
def pa2(D, w):
    """un minuto robado: mira al techo, mira el reloj"""
    global C; C = Cam(50, 1.9, yc=995); G = cuarto((1.18, .66, .617), 60, .8); n = nic(); te = w('enfadado', .4); tr = w('robado', .7)
    def f(t):
        G['dig'].pon('6:59'); e = E(t, te-.1, te+.2); q = E(t, tr-.15, tr+.1); acostado(n, t, sube_=30, cab=(20, 0, 30*q), manoI=(.20, -.24, .36+.05*e), manoD=(-.20, -.24, .36+.05*e), cara=c_(dic(dict(open=0, w=.05, smile=-.05, lid=.25), dict(open=0, w=.055, smile=-.7, brol=-22, lid=.22, low=.2), e), t, 1, gx=.9*q, gz=-.1*q+.35*(1-q)*(1-e))); G['manta'].pon(.14); z = E(t, 0, D); C.pon((.50-.1*z, -1.55+.15*z, 1.42), (.08, .38, 1.02), t, 0, foco=2.0-.12*z)
    return f
def pa3(D, w):
    """en el hueco de la oreja se enciende una luz"""
    global C; C = Cam(62, 1.6, yc=1075); G = cuarto(); n = nic(); tq = w('quién', .6); lz = luz((0, 0, 0), (0, 1, 0), 0, .03, '#FFB04A', 'POINT'); b = bola((0, 0, 0), .030, mat('lucO', '#FFB04A', .5, emis=14.)); b0 = b.scale[0]
    def f(t):
        k = R(t, tq-.05, .12, 1.)*(.8+.2*np.sin(40*t)*(t < tq+.3)); m = E(t, tq+.15, tq+.35); acostado(n, t, sube_=30, cab=(18, 0, -14), **BRC, cara=c_(dic(dict(open=0, w=.05, smile=-.3, brol=-10, lid=.2), dict(open=0, w=.045, smile=-.1, bz=.8, pup=.75), m), t, 1, gx=.95*m-.3*(1-m), gz=.2*(1-m))); G['manta'].pon(.14); p = n.M['cab']@Vector((.315, -.02, 1.14)); b.location = p; b.scale = (b0*max(1e-3, k),)*3; lz.location = p+Vector((.07, -.08, .03)); lz.data.energy = .9*k; z = E(t, 0, D); C.pon((.98-.05*z, -1.45+.2*z, 1.40), (.12, .42, 1.06), t, 0, foco=2.1-.2*z)
    return f
def _tres(G): return [(nic(), 0.), (extra_(0), -1.45), (extra_(5), 1.45)]
def pb1(D, w):
    """tres camas, tres cables, media vuelta todos a la vez"""
    global C; C = Cam(30, 4.5, yc=940); G = lab(); P_ = _tres(G); tl = w('dormir', .6); tt_ = w('laboratorio', .8)
    def f(t):
        manecillas(G['reloj'], 11, 20+t, 0, MUR); a = R(t, tl-.05, .45, .8)*52-R(t, tt_, .45, .8)*104
        for i, (h, x) in enumerate(P_): acostado(h, t+i, lado=a, x=x, y=-.55, z=.60, cab=(12, 0, 0), **BRC, cara=dict(DU)); G['camas'][[1, 0, 2][i]][1].pon(.10, x=0)
        z = E(t, 0, D); C.pon((-.9+.9*z, -3.55+.35*z, 2.35-.15*z), (0, .55, .95), t, 0, foco=4.1-.35*z)
    return f
def pb2(D, w):
    """les dicen la hora y les apagan la luz"""
    global C; C = Cam(42, 2.6, yc=900); G = lab(); n = nic(); d = doctor(); A, B = cartel_hora('6:00', '#FFD98A'), cartel_hora('9:00', '#BFE0FF'); t6 = w('seis', .4); t9 = w('nueve', .9); to = w('otras', .6)
    def f(t):
        manecillas(G['reloj'], 11, 40, 0, MUR); k = E(t, to-.12, to+.12); b = pulso(t, t6, .3)+pulso(t, t9, .3); acostado(n, t, x=0, y=-.55, z=.60, sube_=34, cab=(16, 0, 24), **BRC, cara=c_(dic(dict(open=0, w=.05, smile=-.4, lid=.3, brol=10), dict(SONRIE), E(t, t9-.05, t9+.2)), t, 1, gx=.9, gz=.4)); G['camas'][1][1].pon(.10)
        h = np.array((.47, .42, 1.12+.03*b)); d.posa(pos=(.86, .58, 0), giro=-30, squash=resp(t, 2), **PIE, pecho=(6, 0, 0), manoI=(.24, -.14, .48), manoD=(-.13, -.40, .90+.03*b), dedD=(.1, -.3, 1), cara=c_(dict(open=parla(t, .1, D-.2), w=.06, smile=.5, bz=.3), t, 4, gx=-.3, gz=-.3)); q = tuple(d.M['manD']@Vector((-.33, -.02, .33))); q = (q[0]-.10, q[1]-.12, q[2]+.04)
        suelta(A, q, (0, -6, -16+80*k), max(1e-3, 1-k)); suelta(B, q, (0, -6, -16-80*(1-k)), max(1e-3, k)); z = E(t, 0, D); C.pon((.20, -2.40+.2*z, 1.55), (.36, .55, 1.12), t, 0, foco=2.95-.2*z)
    return f
def pc1(D, w):
    """las cuatro y media: turno de noche"""
    global C; C = Cam(40, 2.6, yc=920); G = guardia(); rl = mesa_(); objeto('modular_industrial_pipes_01', (-.95, 1.32, 1.3), 0, 1.0); V_ = valvula((-.30, .98, .78)); c = cer(1.15); tc = w('cuatro', .45); ts = w('soltar', .75); T_ = Tubo(redondea([(-.30, 1.22, .78), (-.30, 1.28, 1.75), (1.9, 1.28, 1.75)]), .05); ca = [taza(x) for x in ('#E9DCC4', '#7FA8B8', '#C9584A')]; [suelta(a, p, (0, 0, 40*i), 1.) for i, (a, p) in enumerate(zip(ca, ((.62, .55, .49), (1.22, .50, .49), (-.72, .25, 0))))]
    def f(t):
        rl.pon('4:30'); k = E(t, tc+.35, ts-.1); g = E(t, ts-.1, ts+.45); V_.rotation_euler = (0, 5*g, 0); a = 5*g+.9; T_.pon(E(t, ts+.05, D+.5)*1.); s = np.sin(20*t)*(ts-.1 < t < ts+.45); r = .23; hI = (-.30+r*np.cos(a), .93, .78-r*np.sin(a)) if g > 0 else (-.30+r*.62, .93, .78-r*.78)
        x = .10-.28*k; e = 1.15; L_ = lambda p: tuple((rot('Z', -180*k*.86).T@(AS(p)-AS((x, .52, .03))))/e); c.posa(pos=(x, .52, .03+.02*abs(s)), giro=180*k*.86*-1, squash=1-.05*abs(s), cuerpo=(-5*g, 0, 0), manoI=(.20, -.28, .46) if k < .9 else tuple(AS((.16, -.34, .60))+AS((.05*s, 0, .05*s))), manoD=(-.31, -.05, .22) if k < .9 else tuple(AS((-.16, -.34, .60))-AS((.05*s, 0, .05*s))), cara=c_(dict(open=0, w=.05, smile=-.15, lid=.38, low=.25), t, 3, gx=.2, gz=.7*(1-k))); z = E(t, 0, D); C.pon((.75-.35*z, -2.35+.45*z, 1.22), (.0, .6, .84), t, .003*abs(s), foco=3.0-.45*z)
    return f
def pc2(D, w):
    """la luz ambar recorre las tuberias y despierta el corazon"""
    global C; C = Cam(38, 2.2, yc=930); G = guardia(); [objeto('modular_industrial_pipes_01', (x, 1.33, 1.3), 0, 1.) for x in (-2.6, 2.2)]; Q = [Tubo(redondea([(-3.2, 1.18-.03*i, 1.62-.22*i), (-1.5-.12*i, 1.18-.03*i, 1.62-.22*i), (-1.5-.12*i, 1.18, .95-.20*i), (.35-.12*i, 1.18, .95-.20*i), (.35-.12*i, 1.18, 1.50-.12*i), (1.9, 1.12, 1.50-.12*i)]), .055) for i in range(3)]; co = corazon(mat('corA', '#C4262E', .28, emis=.15), .95); bs(co).inputs['Emission Color'].default_value = hexc('#FF7A2A'); tp = w('preparando', .8); G['key'].location = (-.6, -2.2, 3.0); lc = luz((2.0, .55, 1.45), (1.9, 1.1, 1.4), 0, .3, '#FF9A4A', sombra=False)
    def f(t):
        k = min(1.05, .22+.83*(t/max(.6, tp-.05))); [q.pon(k-.05*i) for i, q in enumerate(Q)]; p = Q[1].en(min(1, k-.04)); u = max(0, t-tp+.05); b = (abs(np.sin(7.5*u))**6)*(u > 0); co.location = (1.98, 1.02, 1.38); co.scale = (1+.13*b,)*3; co.data.materials[0].node_tree.nodes; bs(co).inputs['Emission Strength'].default_value = .03+.42*E(t, tp-.1, tp+.2)*(.5+.5*b); lc.data.energy = 7*E(t, tp-.1, tp+.2)*(.6+.4*b); x = p[0]*.94; C.pon((x+.28, -1.75, 1.32), (x+.12, 1.1, 1.18), t, .006*b, foco=2.9)
    return f
def pd1(D, w):
    """de puntillas, con una campana"""
    global C; C = Cam(36, 3., yc=920); G = lab(); G['key'].data.energy = 26; n = nic(); d = doctor(); ca = campana_(); tr = w('trampa', .3)
    def f(t):
        manecillas(G['reloj'], 5, 59, 0, MUR); acostado(n, t, x=0, y=-.55, z=.60, cab=(12, 0, 0), **BRC, cara=dict(DU, open=.02+.02*np.sin(1.7*t))); G['camas'][1][1].pon(.10); k = E(t, 0, D*.92); s = np.sin(7.5*t)*(k < .97); x = 1.9-1.12*k
        d.posa(pos=(x, .38, .02+.03*abs(s)), giro=-72, squash=1+.02*abs(s), pecho=(16, 0, 0), cab=(-10, 0, 60*pulso(t, tr, .5)), pieI=(.09, -.14*s, .05*max(0, s)), pieD=(-.09, .14*s, .05*max(0, -s)), manoI=(.20, -.32, 1.02), manoD=(-.12, -.40, 1.06), dedI=(-.2, -.3, 1), cara=c_(dict(open=0, w=.05, smile=.9, brol=-18, lid=.2), t, 4, gx=.2)); suelta(ca, tuple(d.M['manI']@Vector((.34, -.03, .30))), (0, 6*s, 0), .85); z = E(t, 0, D); C.pon((-.7+.35*z, -2.75+.25*z, 1.45), (.42-.12*z, .5, .98), t, 0, foco=3.3-.25*z)
    return f
def campana_():
    g = vacio((0, 0, 0)); m = metal('laton', '#D9A94A', .25); torno((0, 0, -.20), [(.13, 0), (.118, .02), (.085, .08), (.07, .15), (.03, .175), (0, .178)], m, g); cil((0, 0, .04), .018, .14, tex('wood_table_001', 3.), g); bola((0, 0, -.19), .028, m, g); return g
def pd2(D, w):
    """la alarma interior estaba dormida en la silla"""
    global C; C = Cam(34, 2.8, yc=930); G = guardia(); rl = mesa_(); G['key'].data.energy = 60; objeto('modular_industrial_pipes_01', (-.95, 1.32, 1.3), 0, 1.); si = objeto('painted_wooden_chair_01', (0, 0, 0), 0, .72); c = cer(1.15); ts = w('seis', .25); tv = w('avisar', .45); th = w('hormona', .7); al = luz((-1., -.9, 2.4), (-.3, .4, .5), 0, .3, '#FF4A3A'); tz = taza()
    def f(t):
        rl.pon('6:00'); u = t-tv-.12; k = min(1, max(0, u/.34))**2; b = bota(u, .0, .0, .1) if u < 0 else 0; r = -96*k; h = golpe(t, tv+.46, 1, 8) if t > tv+.46 else 0; p0 = AS((-.28, .45, 0)); R_ = rot('X', -r*-1); si.location = tuple(p0+(-.16*k, 0, .15*k)); si.rotation_euler = (0, np.radians(r), 0); j = pulso(t, tv-.02, .2); q = p0+(-.10*k, -.10*k, .24*k)+rot('Y', r)@AS((0, -.02, .35+.10*j)); e = E(t, tv-.03, tv+.06); d = E(t, tv+.55, tv+.75)
        c.posa(pos=tuple(q), incl=rot('Y', r*.98+10*(1-e)), squash=(1+.03*np.sin(2*t))*(1-e)+e*(1-.14*h), manoI=(.28, -.16, .14+.34*e), manoD=(-.28, -.16, .14+.34*e), pieI=(.10, -.20, .06), pieD=(-.10, -.20, .06), cara=c_(dic(dict(DU, open=.03+.03*np.sin(2.4*t), w=.04), dict(SUSTO), e), .3 if e > .1 else 0., 3, **({} if e > .1 else dict(lid=1.)))); al.data.energy = 45*e*(.5+.5*np.sign(np.sin(16*t))); suelta(tz, (.30, .25, 0), (0, 0, 0), 1.); q_ = E(t, tv, tv+.5); C.pon((.25-.95*q_, -1.95+.10*q_, 1.05+.15*q_), (-.10-.80*q_, .5, .66-.20*q_), t, golpe(t, tv+.45, .03), foco=2.45-.08*q_)
    return f
def pe1(D, w):
    """ni sol ni ruido: alguien se queda con la hora"""
    global C; C = Cam(46, 2.4, yc=900); G = cuarto(); n = nic(); G['lamp'].data.energy = 0; tg = w('alguien', .75); ty = w('duermes', .6); sol = luz((-2.4, -1.2, 2.6), (.1, .5, .9), 0, .5, '#FFD28A'); lz = luz((0, 0, 0), (0, 1, 0), 0, .03, '#FFB04A', 'POINT'); b = bola((0, 0, 0), .030, mat('lucO', '#FFB04A', .5, emis=14.)); b0 = b.scale[0]; ts = w('sol', .15); tr = w('ruido', .3)
    def f(t):
        s = pulso(t, ts-.1, .8); r = pulso(t, tr-.05, .9); sol.data.energy = 220*s; k = E(t, tg-.1, tg+.1); acostado(n, t, sube_=16, cab=(12+5*s, 7*r, -12+26*s-10*r), **BRC, cara=dict(DU, smile=.3-.8*r, brol=-16*r)); G['manta'].pon(.16+.16*r); p = n.M['cab']@Vector((.315, -.02, 1.14)); b.location = p; b.scale = (b0*max(1e-3, k),)*3; lz.location = p+Vector((.08, -.08, .03)); lz.data.energy = .8*k; z = E(t, 0, D)**2; C.pon((.95-.25*z, -1.75+1.15*z, 1.35-.12*z), (.10+.10*z, .42, .98+.02*z), t, .010*r, foco=2.35-1.2*z)
    return f
def _pizarra(c, tz, t, D, k): return None
def pe2(D, w):
    """cuenta atras, a tiza"""
    global C; C = Cam(48, 2., yc=920); G = guardia(True); G['key'].location = (-1.6, -1.6, 2.4); c = cer(1.15); tz = cil((0, 0, 0), .014, .10, mat('tizaB', '#FFFDF4', .9)); ta = taza('#C9584A'); t3 = w('treinta', .6); m = mat('marca', '#F4EEDC', .9, emis=.35); M_ = [caja((-.34+.07*i, 1.395, .76), (.014, .008, .19), m, None, 0) for i in range(3)]+[caja((-.34+.21, 1.395, .76), (.014, .008, .19), m, None, 0)]; luz((-.6, .2, 1.5), (-.2, 1.4, .9), 7, .3, '#FFDDB0')
    def f(t):
        k = E(t, t3-.28, t3+.02); M_[3].scale = (1, 1, max(1e-3, k)); M_[3].location.z = .76+.095*(1-k); g = E(t, t3-.6, t3-.35)*(1-E(t, t3+.15, t3+.4)); h = .30*g; c.posa(pos=(.16, .98, .03), giro=-26+120*-g*1.0, squash=resp(t, 2), manoD=(-.31, -.05, .20), manoI=tuple(AS((.24, -.24, .34))*(1-g)+AS((.12, -.33, .70-.12*k))*g), dedI=(0, -1, .2) if g > .5 else None, cara=c_(dict(open=parla(t, 0, .9)+parla(t, t3, D-.1), w=.06, smile=-.1, lid=.36, low=.35, brol=6), t, 3, gx=-.2)); tz.location = tuple(c.mano('I', -.07)); tz.rotation_euler = (1.2, 0, 0); suelta(ta, tuple(c.mano('D')), (0, 8, 0), 1.); z = E(t, 0, D); C.pon((.30-.1*z, -.95+.05*z, .95), (.02, 1.1, .78), t, 0, foco=2.0)
    return f
def pe3(D, w):
    """retrocede y son miles"""
    global C; C = Cam(30, 3., yc=980); G = guardia(True); G['key'].data.energy = 320; G['key'].location = (-2.8, -2.9, 4.4); c = cer(1.15); T_ = [taza(x) for x in ('#E9DCC4', '#7FA8B8', '#C9584A', '#D9A441', '#5D7A5A', '#E9DCC4', '#7FA8B8')]; r = np.random.default_rng(5); [suelta(a, (-1.0+.34*i+(.35 if i > 2 else 0), .62+.35*r.uniform(-1, 1), 0), (0, 90*(i % 3 == 1), 70*i), 1.) for i, a in enumerate(T_)]; es = objeto('ladder_sectioned_01', (1.05, 1.18, 0), 0, 1.35); tp = w('ti', .8); b = taza('#FFF1D6')
    def f(t):
        k = E(t, .0, D*.85); s = E(t, tp-.15, tp+.1); c.posa(pos=(.02, .90, .03), giro=-4, squash=resp(t, 2)+.02*pulso(t, tp, .2), manoI=(.33, -.10, .30+.16*s), dedI=(0, -.1, 1), manoD=(-.20, -.26, .30), cara=c_(dic(dict(open=0, w=.05, smile=.05, lid=.48, low=.4, brol=8), dict(open=0, w=.08, smile=.8, lid=.35, low=.35), s), t, 3)); suelta(b, tuple(c.mano('D')), (0, 0, 0), 1.); C.pon((0, -.9-2.5*k, 1.0+1.15*k), (0, 1.2, .80+.95*k), t, 0, foco=1.9+2.55*k)
    return f
def pf1(D, w):
    """por una vez, no se enfada"""
    global C; C = Cam(46, 2., yc=995); G = cuarto((1.18, .66, .617), 60, .8); n = nic(); tn = w('enfades', .6); tg = w('gracias', .85); G['key2'] = luz((-1.7, -1.5, 2.3), (.1, .4, 1.), 14, .6, '#FFCFA0')
    def f(t):
        G['dig'].pon('6:59'); a = R(t, .25, .25, 1.); k = E(t, tn-.1, tn+.25); g = E(t, tg-.2, tg+.05); acostado(n, t, sube_=30, cab=(18+6*pulso(t, tg, .35), 0, 26*a*(1-g)-10*g), manoI=(.20, -.24, .38), manoD=tuple(AS((-.20, -.24, .38))*(1-g)+AS((-.15, -.25, .42))*g), cara=c_(dic(dict(open=0, w=.05, smile=-.35, brol=-14, lid=1-.8*a), dict(SONRIE, lid=.1), k), t if t > .8 else .3, 1, gx=.85*a*(1-g), gz=.6*g)); G['manta'].pon(.14); z = E(t, 0, D); q = t > tn-.45; C.pon((.52-.12*z, -1.60+.2*z, 1.42), (.08, .38, 1.02), t, 0, foco=2.05-.16*z) if not q else C.pon((-.42+.06*z, -1.95+.12*z, 1.30), (.02, .38, 1.00), t, 0, foco=2.35-.12*z)
    return f
def calendario():
    g = vacio((0, 0, 0)); caja((0, 0, 0), (.62, .02, .74), mat('calP', '#FFF7E8', .85), g, .01); caja((0, -.006, .29), (.62, .022, .17), mat('calR', '#C0392B', .6), g, .01); texto('DOMINGO', (0, -.02, .285), .105, mat('calB', '#FFF7E8', .7, emis=.2), g, .002, 0); texto('3', (0, -.014, -.08), .46, mat('calN', '#2A2A35', .7), g, .002, 0); return g
def pf2(D, w):
    """de nada... y mira el calendario"""
    global C; C = Cam(44, 2., yc=920); G = guardia(); rl = mesa_(); ca = calendario(); suelta(ca, (-.42, 1.38, 1.18), (0, 2, 0), .95); c = cer(1.15); ta = taza('#C9584A'); tc = w('cierto', .7); luz((-1., -.2, 2.0), (-.42, 1.38, 1.15), 9, .3, '#FFE0B0')
    def f(t):
        rl.pon('6:59'); k = E(t, tc-.25, tc+.05); c.posa(pos=(.25, .55, .03), giro=-4-34*k, squash=resp(t, 2), manoI=(.34, -.14, .20), manoD=tuple(AS((-.31, -.05, .20))*(1-k)+AS((-.34, .0, .44))*k), cara=c_(dic(dict(open=parla(t, 0, .6), w=.08, smile=.8, lid=.42, low=.35), dict(open=parla(t, tc-.2, D), w=.05, smile=-.1, bz=.7, lid=.1), k), t, 3, gx=-.5*k, gz=.5*k)); suelta(ta, tuple(c.mano('I')), (0, 0, 0), 1.); z = E(t, 0, D); C.pon((.25-.18*z, -1.70+.15*z, 1.10), (.02, .8, .86), t, 0, foco=2.3-.15*z)
    return f
def pf3(D, w):
    """la sonrisa se le cae; mismo encuadre que el primero"""
    global C; C = Cam(44, 1.8, yc=900); G = cuarto((1.17, .41, .617), 73, .82, .52); n = nic(); td = w('domingo', .25)
    def f(t):
        G['dig'].pon('6:59' if t < D-.30 else '7:00'); k = E(t, td+.35, td+.75); q = E(t, D-.45, D-.05); _reloj_a_ojo(D, t, n, G, 1-E(t, 0, D), 0, c_(dic(dict(SONRIE), dict(open=0, w=.05, smile=-.25, bz=.15), k), .3, 1, lid=.10+.10*k+.75*q, gx=.35, gz=0.), 1.45*(1-q)+.72*q)
    return f
