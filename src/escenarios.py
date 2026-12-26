"""Lugares reutilizables."""
from util import *
from personaje import Humano, Cerebrito, esculpe, elip, caps, smin, smax, objeto, V, eul, rot
CIELO, AMAR, CORAL = '#8FD3F0', '#FFC94D', '#FF7F66'
# ---------- suelo adoquinado ----------
def mat_losas(n, c1, c2, junta, esc=2.2, rug=.85):
    m, N, L, b = nuevo(n); t = N.new('ShaderNodeTexBrick'); g = N.new('ShaderNodeTexCoord'); L.new(g.outputs['Object'], t.inputs['Vector']); t.inputs['Color1'].default_value = hexc(c1); t.inputs['Color2'].default_value = hexc(c2); t.inputs['Mortar'].default_value = hexc(junta); t.inputs['Scale'].default_value = esc; t.inputs['Mortar Size'].default_value = .012; t.inputs['Mortar Smooth'].default_value = .4; t.inputs['Brick Width'].default_value = .9; t.inputs['Row Height'].default_value = .45
    no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.7; L.new(g.outputs['Object'], no.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .82; r.inputs['To Max'].default_value = 1.15; L.new(no.outputs['Fac'], r.inputs[0]); h = N.new('ShaderNodeHueSaturation'); L.new(t.outputs['Color'], h.inputs['Color']); L.new(r.outputs[0], h.inputs['Value']); L.new(h.outputs[0], b.inputs['Base Color'])
    bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; bu.inputs['Distance'].default_value = .01; bu.invert = True; L.new(t.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = rug; return m
def ventana(p, w, h, g, marco, cristal, postigo=None, maceta=False):
    caja((p[0], p[1]-.01, p[2]), (w+.12, .07, h+.12), marco, g, .015); caja((p[0], p[1]-.035, p[2]), (w, .05, h), cristal, g, .008)
    caja((p[0], p[1]-.065, p[2]), (.03, .02, h), marco, g, .004); caja((p[0], p[1]-.065, p[2]), (w, .02, .03), marco, g, .004); caja((p[0], p[1]-.07, p[2]-h/2-.08), (w+.22, .16, .05), marco, g, .012)
    if postigo:
        for s in (-1, 1):
            caja((p[0]+s*(w/2+.17), p[1]-.03, p[2]), (.2, .04, h+.06), postigo, g, .01)
            for k in np.linspace(-.38, .38, 6): caja((p[0]+s*(w/2+.17), p[1]-.055, p[2]+k*h), (.15, .015, .03), postigo, g, .005)
    if maceta:
        caja((p[0], p[1]-.17, p[2]-h/2-.02), (w*.95, .13, .11), mat('barro', '#C4694A', .8), g, .02)
        for i, k in enumerate(np.linspace(-.42, .42, 7)): bola((p[0]+k*w, p[1]-.17, p[2]-h/2+.07+.02*(i % 2)), .065, mat('hoja', '#5FA05A', .8, ruido=.2), g, n=12); bola((p[0]+k*w, p[1]-.215, p[2]-h/2+.10+.025*(i % 3)), .033, mat('flor%d' % (i % 2), ['#FF7F9C', '#FFF1C9'][i % 2], .7), g, n=10)
def casa(g, w, h, color, zoc, toldo=None, rotulo=None, puerta='#3F7F86', pisos=2, postigo='#4E8C86', loc=1.35):
    """fachada en el plano y=0 mirando a -Y, centrada en x=0"""
    M = mat('muro'+color, color, .9, ruido=.05, escala=2); marco = mat('marco', '#FFF4E0', .7); cr = mat('cristal', '#7FB4C9', .15); po = mat('post'+postigo, postigo, .7)
    caja((0, .5, h/2), (w, 1, h), M, g, .03); caja((0, -.02, .14), (w+.02, .08, .28), mat('zoc'+zoc, zoc, .85), g, .02); caja((0, -.05, h), (w+.14, 1.2, .14), marco, g, .03); caja((0, -.03, loc+.32), (w, .09, .08), marco, g, .02)
    caja((-w*.24, -.03, .62), (w*.40, .1, .92), marco, g, .02); caja((-w*.24, -.06, .62), (w*.36, .08, .82), mat('escap', '#FFE3A6', .4, emis=.25), g, .01)
    for i in range(4): bola((-w*.36+i*w*.08, -.13, .33), (.055, .05, .06+.02*(i % 2)), mat('gen%d' % (i % 3), ['#D98A4B', '#E9B872', '#C75B4A'][i % 3], .7), g, n=14)
    caja((w*.26, -.03, .56), (w*.27, .1, 1.12), marco, g, .02); caja((w*.26, -.06, .55), (w*.22, .08, 1.04), mat('pu'+puerta, puerta, .6), g, .015); caja((w*.26, -.10, .74), (w*.14, .03, .42), cr, g, .008); bola((w*.18, -.13, .5), .025, mat('laton', '#E2B04A', .3, metal=.7), g, n=12)
    if toldo:
        n = 9
        for i in range(n):
            x = -w*.46+w*.44*(i+.5)/n; c = [toldo, '#FFF4E0'][i % 2]; caja((x, -.24, 1.23), (w*.44/n, .52, .03), mat('tol'+c, c, .85), g, .005, (22, 0, 0)); cil((x, -.485, 1.105), w*.22/n, .03, mat('tol'+c, c, .85), g, rot=(90, 0, 0), n=18)
    if rotulo: caja((0, -.07, loc+.17), (w*.86, .07, .24), mat('rot'+zoc, zoc, .7), g, .02); texto(rotulo, (0, -.115, loc+.165), .16, marco, g, .008, .002)
    for k in range(pisos):
        for s in (-1, 1): ventana((s*w*.24, 0, loc+.85+k*1.05), .42, .62, g, marco, cr, po, k == 0)
def arbol(p, s=1., c='#6DB062'):
    g = vacio(p); t = mat('tronco', '#8A5A3C', .9, ruido=.15); torno((0, 0, 0), [(.09, 0), (.06, .25), (.05, .9), (.03, 1.25)], t, g); caja((0, 0, .02), (.62, .62, .05), mat('piedra', '#D9CBB4', .9), g)
    f = lambda q: smin(smin(smin(elip(q, (0, 0, 1.45), (.46, .44, .40)), elip(q, (.27, -.08, 1.30), (.27, .27, .24)), .12), elip(q, (-.28, .04, 1.36), (.28, .27, .26)), .12), elip(q, (.05, -.03, 1.80), (.29, .28, .26)), .12)+.012*np.sin(q[..., 0]*31)*np.sin(q[..., 1]*29)*np.sin(q[..., 2]*30)
    o = esculpe('copa3', f, (-.7, -.6, .95), (.7, .6, 2.2), .03, mat('copa'+c, c, .9, ruido=.16, escala=4), 1); o.parent = g; g.scale = (s,)*3; return g
def farola(p):
    g = vacio(p); m = mat('hierro', '#2F5560', .5); torno((0, 0, 0), [(.10, 0), (.09, .08), (.05, .14), (.032, .3), (.028, 1.9), (.06, 1.95), (.09, 2.0)], m, g); torno((0, 0, 2.0), [(.07, 0), (.12, .26)], mat('farolluz', '#FFF1C4', .4, emis=.5), g); torno((0, 0, 2.26), [(.16, 0), (.05, .12), (.02, .17)], m, g); return g
def banco(p, r=0):
    g = vacio(p); g.rotation_euler[2] = np.radians(r); m = mat('madera', '#C98B54', .75, ruido=.12); h = mat('hierro', '#2F5560', .5)
    for i in range(4): caja((0, -.18+i*.105, .36), (1.25, .085, .035), m, g, .012)
    for i in range(3): caja((0, .19+i*.028, .50+i*.115), (1.25, .03, .09), m, g, .012, (-12, 0, 0))
    for s in (-1, 1): caja((s*.5, -.15, .17), (.05, .05, .34), h, g); caja((s*.5, .17, .38), (.05, .05, .76), h, g, r=(-8, 0, 0)); caja((s*.5, 0, .33), (.05, .4, .03), h, g)
    return g
def nube(p, s):
    f = lambda q: smin(smin(elip(q, (0, 0, 0), (.6, .3, .26)), elip(q, (.45, 0, -.06), (.38, .25, .18)), .1), smin(elip(q, (-.45, 0, -.05), (.4, .25, .2)), elip(q, (.12, 0, .2), (.32, .25, .24)), .1), .1)
    o = esculpe('nube', f, (-1, -.4, -.4), (1, .4, .55), .04, mat('nube', '#FFFFFF', 1, emis=.35)); o.location = p; o.scale = (s,)*3; return o
def calle(luces=True, plaza=False):
    """calle peatonal que se aleja hacia +Y. Devuelve los grupos plegables."""
    mundo('#6FC3EC', .75, '#E9F6FB'); S = bpy.context.scene
    su = plano((0, 6, 0), 5.3 if not plaza else 14, 26, mat_losas('losas', '#F2D9B0', '#E9C998', '#CDA878')); su.rotation_euler = (0, 0, 0)
    G = {'suelo': su}
    if not plaza:
        d = [('L', -2.65, -1.4, '#FFD98A', '#C9584A', CORAL, 'PANADERÍA', '#3F7F86'), ('L', -2.65, 1.35, '#FF9F86', '#3F7F86', None, None, '#FFC94D'), ('L', -2.65, 4.1, '#BFE3DA', '#D98A4B', '#4E9FB0', 'LIBROS', '#C9584A'), ('L', -2.65, 6.85, '#FFE7B8', '#C9584A', None, None, '#4E8C86'),
             ('R', 2.65, -1.4, '#A9DCE3', '#E08A3C', '#FFC94D', 'FLORES', '#C9584A'), ('R', 2.65, 1.35, '#FFF0CF', '#4E8C86', None, None, '#C9584A'), ('R', 2.65, 4.1, '#FFB37A', '#3F7F86', '#FF7F66', 'CAFÉ', '#3F7F86'), ('R', 2.65, 6.85, '#F7C7B8', '#D98A4B', None, None, '#4E8C86')]
        for i, (l, x, y, c, z, t, r, p) in enumerate(d):
            piv = vacio((x, y+1.35, 0)); piv.rotation_euler = (0, 0, np.radians(90 if l == 'L' else -90)); casa(piv, 2.68, 4.1+(i*37 % 5)*.16, c, z, t, r, p, postigo=['#4E8C86', '#C9584A', '#E08A3C'][i % 3]); G.setdefault(l, []).append(piv)
        e = vacio((0, 12, 0)); casa(e, 4.2, 3.6, '#FFD0A0', '#C9584A', None, None, pisos=2); G['F'] = [e]
        G['at'] = [arbol((-1.75, 2.9, 0), 1.05), arbol((1.8, 5.8, 0), 1.2, '#8CBF5A'), farola((1.72, 1.9, 0)), farola((-1.75, 6.4, 0))]
        for i, y in enumerate((3.2, 6.2)):        # banderines de fiesta
            for k in range(15):
                x = -2.5+k*5/14; z = 3.15+.35*(x/2.5)**2; o = plano((x, y, z), .26, .3, mat('bd%d' % (k % 4), [CORAL, AMAR, '#5DB6B0', '#FFF4E0'][k % 4], .9)); me = o.data; me.vertices[0].co.x = -.0; me.vertices[1].co.x = .0; me.vertices[0].co.y = -.17; me.vertices[1].co.y = -.17; G['at'].append(o)
        for x, y, c in ((-2.0, .75, '#FF7F9C'), (2.05, .6, '#FFC94D'), (2.1, 3.6, '#FF7F66')):
            g = vacio((x, y, 0)); G['at'].append(g); torno((0, 0, 0), [(.13, 0), (.19, .28), (.21, .3), (.21, .34)], mat('barro', '#C4694A', .8), g)
            for k in range(11): a = k*2.4; q = .15*np.sqrt(k/11); bola((q*np.cos(a), q*np.sin(a), .42+.05*(k % 3)), .085, mat('hoja', '#5FA05A', .8, ruido=.2), g, n=12); bola((q*1.15*np.cos(a+.5), q*1.15*np.sin(a+.5)-.03, .50+.05*(k % 3)), .042, mat('fl'+c, c, .7), g, n=10)
        nube((-1.2, 22, 8.2), 1.5); nube((2.0, 24, 10.2), 1.9); nube((.4, 23, 6.3), 1.)
    if luces:
        luz((-4, -6, 9), (0, 0, 0), 4.2, np.radians(4), '#FFEBC8', 'SUN'); luz((2.4, -3.2, 2.4), (0, 0, 1), 45, 2.2, '#CDE8FF', sombra=False); luz((1.6, 2.6, 3.2), (0, 0, 1.2), 90, 1., '#FFF0D0', sombra=False)
    return G
# ---------- dormitorio ----------
COLCH, BY0, BY1 = .46, -1.15, .98      # altura del colchon, pie y cabecero
def dormitorio(lampara=1., luna=1., calido=0., peli=None, hora='3:07', color='#D9634F'):
    G = {}; pa = mat('pared_d', '#3B568F', .95, ruido=.05, escala=2); ma = mat('madera_d', '#B87B4C', .7, ruido=.14); bl = mat('blanco_d', '#EFE7DA', .8)
    su = plano((0, -1, 0), 7, 8, mat_losas('tarima', '#A8714A', '#94603D', '#6B4229', 1.4, .6)); su.rotation_euler = (0, 0, np.radians(90)); mundo('#22386E', .32+.25*calido)
    caja((0, 1.25, .95), (4.6, .1, 1.9), pa, None, 0); caja((-2.05, -1.2, 1.7), (.1, 5, 3.6), pa, None, 0); caja((2.05, -1.2, 1.7), (.1, 5, 3.6), pa, None, 0); caja((0, 1.18, .06), (4.1, .05, .12), bl, None, .01)
    te = caja((0, .02, 2.66), (4.2, 2.95, .1), mat('techo_d', '#4A67A3', .95, ruido=.04, escala=2), None, 0, (-37, 0, 0)); G['techo'] = te   # techo abuhardillado
    for x in (-1.72, 1.72): caja((x, -.05, 2.58), (.14, 2.95, .12), ma, None, .02, (-37, 0, 0))
    # cama
    caja((0, 1.08, .55), (1.62, .10, 1.10), ma, None, .05); caja((0, 1.02, .68), (1.36, .03, .62), mat('madera2', '#9C6238', .7, ruido=.12), None, .04); caja((0, -.08, .20), (1.52, 2.24, .20), ma, None, .04); caja((0, -1.19, .32), (1.56, .08, .46), ma, None, .04)
    for x in (-.7, .7): bola((x, 1.08, 1.13), .06, ma, n=20)
    caja((0, -.08, .37), (1.44, 2.14, .18), mat('sabana', '#F4EBDD', .9), None, .07)
    f = lambda q: smax(elip(q, (0, 0, 0), (.50, .27, .13)), np.abs(q[..., 0])-.44, .10)+.004*np.sin(q[..., 0]*18+q[..., 1]*9)
    al = esculpe('almohada3', f, (-.6, -.35, -.2), (.6, .35, .2), .016, mat('almohada', '#FFF6E8', .9)); al.location = (0, .74, .56); al.rotation_euler = (np.radians(18), 0, 0); G['alm'] = al
    # mesilla, lampara, reloj
    caja((1.16, .82, .27), (.50, .46, .54), ma, None, .03); caja((1.16, .575, .36), (.40, .03, .17), mat('madera2', '#9C6238', .7, ruido=.12), None, .02); bola((1.16, .55, .36), .024, mat('laton', '#E2B04A', .3, metal=.7), n=12)
    torno((1.28, .93, .54), [(.085, 0), (.09, .02), (.03, .05), (.045, .13), (.02, .22), (.02, .27)], mat('ceram', '#E58A6A', .5)); G['pant'] = torno((1.28, .93, .77), [(.155, 0), (.10, .2)], mat('pantalla', '#FFD9A0', .8, emis=2.2*lampara if lampara else 0))
    G['luzlamp'] = luz((1.28, .72, .98), (0, 0, .5), 26*lampara, .12, '#FFB45E', 'POINT'); G['reloj'] = reloj((1.06, .70, .54), .20, hora)
    # ventana con luna (pared izquierda del fondo)
    caja((-1.32, 1.19, 1.12), (.74, .05, .82), bl, None, .02); caja((-1.32, 1.165, 1.12), (.62, .03, .70), mat('cielo_n', '#2D4C94', .6, emis=.5), None, .005); bola((-1.42, 1.15, 1.25), (.10, .012, .10), mat('lunam', '#F5F0D0', .6, emis=1.6), n=24)
    for x, z in ((-1.13, 1.36), (-1.16, 1.02), (-1.52, .98), (-1.22, 1.2)): bola((x, 1.148, z), .009, mat('estre', '#FFFFFF', .5, emis=3), n=8)
    caja((-1.32, 1.14, 1.12), (.03, .02, .72), bl, None, .004); caja((-1.32, 1.14, 1.12), (.64, .02, .03), bl, None, .004); caja((-1.32, 1.12, .70), (.86, .14, .04), bl, None, .01)
    for s in (-1, 1):
        cu = rejilla(16, 6, mat('cortina', '#E58A6A', .9)); u = np.linspace(0, 1, 16); X = np.stack([np.stack([-1.32+s*(.33+.20*u), 1.11+.022*np.sin(u*24), np.full(16, z)], 1) for z in np.linspace(.62, 1.62, 6)], 1); sube(cu, X); so = cu.modifiers.new('s', 'SOLIDIFY'); so.thickness = .012
    cil((-1.32, 1.10, 1.63), .014, 1.2, mat('laton', '#E2B04A', .3, metal=.7), rot=(0, 90, 0))
    # detalles: alfombra, estante, planta, cuadro, zapatillas
    torno((0, -1.9, .0), [(.95, 0), (.95, .025)], mat('alfombra', '#E9A25B', 1, ruido=.08, escala=20)); torno((0, -1.9, .012), [(.66, 0), (.66, .025)], mat('alfombra2', '#F6DDB0', 1, ruido=.08, escala=20))
    caja((-1.88, -.1, 1.25), (.22, .9, .04), ma, None, .01)
    for i in range(7): caja((-1.88, -.45+i*.075, 1.39+.02*(i % 3)), (.16, .055, .24+.04*(i % 3)), mat('lib%d' % (i % 4), ['#E58A6A', '#FFC94D', '#5DB6B0', '#EFE7DA'][i % 4], .8), None, .008)
    torno((-1.15, .85, 0), [(.11, 0), (.15, .24), (.15, .27)], mat('ceram', '#E58A6A', .5))
    for i in range(7): a = i*.9; bola((-1.15+.10*np.cos(a), .85+.10*np.sin(a), .43+.05*(i % 3)), (.045, .03, .19), mat('hoja_d', '#5E9C6B', .7), rot=(18*np.sin(a), 24*np.cos(a), 0), n=14)
    G['cara'] = luz((.5, -2.6, 1.5), (0, .4, .85), 36, 1.0, '#FFE3C4', sombra=False); G['luna'] = luz((-1.6, -2.4, 2.7), (0, .4, .6), 62*luna, 1.0, '#A9C0EC'); G['rel'] = luz((1.6, -2.6, 1.4), (0, .5, .8), 16+50*calido, 1.6, '#FFC58A' if calido else '#B7A6D8', sombra=False); G['contra'] = luz((.9, .9, 1.75), (0, .3, .7), 14, .5, '#BFD2FF', sombra=False)
    G['manta'] = Manta(color)
    if peli: G['peli'] = plano((0, .09, 2.21), 1.62, 1.22, peli); G['peli'].rotation_euler = (np.radians(53), 0, 0); m = caja((0, .11, 2.222), (1.74, .015, 1.34), mat('mpel', '#FFF1D6', .8, emis=.12), None, .01); m.rotation_euler = (np.radians(143), 0, 0)
    return G
def reloj(p, s, hora='3:07', r=-22):
    g = vacio(p); g.scale = (s,)*3; g.rotation_euler = (0, 0, np.radians(r)); caja((0, 0, .42), (1.7, .7, .84), mat('relc', '#E5533D', .5), g, .22); caja((0, -.30, .45), (1.45, .14, .62), mat('relp', '#1B1420', .4), g, .06); texto(hora, (0, -.385, .44), .62, mat('reld', '#FFD27A', .5, emis=3.), g, .004, 0)
    for x in (-.5, .5): bola((x, 0, .02), .10, mat('relc', '#E5533D', .5), g, n=12)
    torno((0, .05, .82), [(.3, 0), (.26, .10)], mat('relb', '#FFF1D6', .5), g); return g
class Manta:
    """manta sobre el cuerpo; borde = y hasta donde llega, con pliegues y embozo"""
    def __init__(s, c='#D9634F'):
        s.nx, s.ny = 150, 130; s.o = rejilla(s.nx, s.ny, mat('manta', c, .95, ruido=.06, escala=14)); s.e = rejilla(s.nx, 14, mat('embozo', '#FFE9C9', .95)); [q.modifiers.new('s', 'SOLIDIFY') for q in (s.o, s.e)]
        for q in (s.o, s.e): q.modifiers['s'].thickness = .03; q.modifiers['s'].offset = 1
        s.pon()
    def alt(s, X, Y, k, t):
        cu = lambda cx, cy, rx, ry, h: h*(1-np.clip(((X-cx)/rx)**2+((Y-cy)/ry)**2, 0, 1)**2.2)
        b = cu(k['x'], -.06, .31, .52, .325*k['cuerpo'])
        L = cu(k['x'], -.50, .31, .50, .30*k['cuerpo']); b = (b**5+L**5+1e-12)**.2   # tronco y piernas: un solo volumen suave
        for bx, by, bh, br in k['bul']: b = np.maximum(b, cu(bx, by, br, br, bh))
        from scipy.ndimage import gaussian_filter; b = gaussian_filter(b, (.035/max(abs(X[1, 0]-X[0, 0]), abs(X[s.nx//2, 0]-X[s.nx//2-1, 0])), .035/abs(Y[0, 1]-Y[0, 0])), mode='nearest')+.008*np.clip(b*20, 0, 1)
        w = .010*np.sin(X*13+Y*7+1.3*np.sin(Y*5))+.007*np.sin(Y*19-X*6)
        z = COLCH+.035+b+w; ax = np.abs(X); cae = np.clip((ax-.70)/.10, 0, 1); return z, cae
    def pon(s, borde=.35, x=0., cuerpo=1., rod=.0, bul=(), t=0):
        k = dict(x=x, cuerpo=cuerpo, rod=rod, bul=bul); u = np.linspace(-1, 1, s.nx)
        def sup(ys, fuera=0):
            X, Y = np.meshgrid(u*1.03, ys, indexing='ij'); z, _ = s.alt(np.clip(X, -.74, .74), Y, k, t); sz = np.abs(X)-.74; d = np.clip(sz, 0, 1); XX = np.sign(X)*np.minimum(np.abs(X), .74+.05*np.tanh(d*20))+np.sign(X)*.012*np.sin(Y*16)*np.clip(d*8, 0, 1); return np.stack([XX, Y, np.where(d > 0, np.minimum(z, COLCH+.05)-d*1.1, z)+fuera], -1)
        sube(s.o, sup(np.linspace(-1.12, borde, s.ny))); sube(s.e, sup(np.linspace(borde-.20, borde+.012, 14), .022))
def tumbado(ang=-86): return rot('X', ang)
# ---------- sala ----------
def silla(p, r=0, c='#6C93B8'):
    g = vacio(p); g.rotation_euler[2] = np.radians(r); m = mat('sil'+c, c, .6); h = mat('patas', '#F7F1E6', .5); caja((0, .02, .33), (.40, .38, .05), m, g, .02); caja((0, .22, .62), (.40, .045, .34), m, g, .022, (-6, 0, 0))
    for a in (-.16, .16):
        for b in (-.13, .18): cil((a, b, .155), .016, .31, h, g, n=12)
        cil((a, .215, .42), .014, .24, h, g, n=12)
    return g
def sala(osc=False):
    G = {}; k = '#2A2440' if osc else '#EFE6D6'; pa = mat('psala'+k, k, .95, ruido=.03, escala=2); su = plano((0, 0, 0), 9, 10, mat_losas('ssala'+k, '#3A3358' if osc else '#D9B98C', '#352E50' if osc else '#CFAC7D', '#2A2440' if osc else '#B08D60', 1.1, .55)); su.rotation_euler = (0, 0, 0)
    caja((0, 3.3, 1.7), (8, .1, 3.4), pa, None, 0); caja((-2.75, 0, 1.7), (.1, 7, 3.4), pa, None, 0); caja((2.75, 0, 1.7), (.1, 7, 3.4), pa, None, 0)
    if not osc:
        az = mat('azs', '#6C93B8', .8); bl = mat('blanco_s', '#FFFBF2', .7); caja((0, 3.23, .45), (8, .05, .9), az, None, .01); caja((0, 3.2, .92), (8, .07, .06), bl, None, .01)
        for x in (-1.45, 1.45):
            caja((x, 3.22, 2.0), (1.5, .08, 1.45), bl, None, .02); caja((x, 3.19, 2.0), (1.36, .05, 1.31), mat('cielos', '#A9DDF2', .4, emis=.75), None, .005); caja((x, 3.15, 2.0), (.04, .03, 1.34), bl, None, .005); caja((x, 3.15, 2.0), (1.4, .03, .04), bl, None, .005); bola((x+.3, 3.17, 1.62), (.35, .01, .22), mat('copav', '#8CBF5A', .9, emis=.3), n=18); bola((x-.35, 3.17, 1.55), (.28, .01, .18), mat('copav2', '#6DB062', .9, emis=.3), n=18)
        cil((0, 3.2, 2.35), .24, .06, bl, rot=(90, 0, 0)); cil((0, 3.165, 2.35), .20, .02, mat('esf', '#FFF4E0', .6), rot=(90, 0, 0)); caja((0, 3.14, 2.41), (.02, .01, .13), mat('neg', '#2B2340', .6), None, .003); caja((.05, 3.14, 2.35), (.10, .01, .02), mat('neg', '#2B2340', .6), None, .003)
        torno((2.25, 2.7, 0), [(.16, 0), (.21, .34), (.21, .38)], mat('mac_s', '#FF7F66', .7))
        for i in range(10): a = i*.7; bola((2.25+.17*np.cos(a), 2.7+.17*np.sin(a), .72+.09*(i % 4)), (.07, .045, .30), mat('hoja_s', '#5FA05A', .8, ruido=.15), rot=(25*np.sin(a), 28*np.cos(a), 0), n=14)
    caja((0, 2.25, .15), (4.6, 1.1, .30), mat('tarimas'+k, '#443B66' if osc else '#C99B66', .8, ruido=.08), None, .03)
    G['sitios'] = [((-1.5+i*1.0, .95, 0)) for i in range(4)]+[((-1.62+i*1.08, 2.2, .30)) for i in range(4)]
    if not osc: luz((-3, -4, 6), (0, 0, 0), 2.6, np.radians(6), '#FFF0D6', 'SUN'); luz((0, -3.5, 2.6), (0, 0, 1), 55, 2.5, '#FFF6E6', sombra=False); luz((0, 2.9, 2.9), (0, 0, 1), 60, 2, '#D6ECFF', sombra=False); mundo('#F3EADB', .75)
    return G
# ---------- edificio de noche ----------
def edificio():
    mundo('#4A3A8A', .75, '#8A64B8'); g = vacio((0, 0, 0)); W = {}; mu = mat('muro_n', '#5B4691', .9, ruido=.06, escala=2); mr = mat('marco_n', '#8A74C4', .8); LX, LZ = 1.30, 1.42
    caja((0, 1.6, -1.2), (4.5, .1, 9.5), mat('fondo_n', '#4A3878', .9), g, 0)
    for r in range(-3, 4):
        z = r*LZ; caja((0, .1, z-.56), (4.4, .5, .34), mu, g, .02); caja((0, -.18, z-.40), (4.5, .16, .06), mr, g, .015)
        for c in range(4): caja((-1.95+c*LX, .1, z+.18), (.36, .5, 1.2), mu, g, .02)
        for c in range(3):
            x = (c-1)*LX; m, N, L, b = nuevo(f'hab{r}{c}'); b.inputs['Base Color'].default_value = hexc('#241A45'); b.inputs['Emission Color'].default_value = hexc('#FFC766'); b.inputs['Emission Strength'].default_value = 0; b.inputs['Roughness'].default_value = .9
            caja((x, .75, z+.15), (1.2, .05, 1.3), m, g, 0); li = luz((x, -.12, z+.62), (x, .3, z), 0, .25, '#FFD27A', 'POINT', sombra=False); W[(r, c)] = (x, z, b, li)
            for s in (-1, 1): caja((x+s*.45, .02, z+.18), (.05, .08, 1.14), mr, g, .01)
            if (r+c) % 2 and (r, c) != (0, 1): caja((x, -.30, z-.32), (.7, .16, .13), mat('mac_n', '#C4694A', .8), g, .02); [bola((x+k, -.31, z-.21), .07, mat('hoj_n', '#6DB062', .8), g, n=12) for k in (-.26, -.13, 0, .13, .26)]
    for x, y, h, w in ((-3.6, 3.5, 5, 1.6), (3.5, 4, 6.5, 1.7), (-2.6, 6, 9, 1.6), (2.4, 7, 10, 1.8)):
        caja((x, y, h/2-5), (w, 1, h+3), mat('lej', '#3B2D6B', 1), None, .02)
        for i in range(24):
            if i*7 % 5 < 3: caja((x-w*.3+(i % 4)*w*.2, y-.52, -4+(i//4)*1.1), (.16, .04, .28), mat('vlej', '#FFD27A', .7, emis=1.1), None, .01)
    luz((-3, -5, 5), (0, 0, 0), 330, 2.5, '#C9B4FF'); luz((3, -5, 0), (0, 0, 0), 190, 3, '#FFD9C0', sombra=False); return W
# ---------- atrezo ----------
def paloma():
    f = lambda q: smin(smin(smin(elip(q, (0, .03, .20), (.115, .17, .115)), caps(q, (0, -.08, .26), (0, -.12, .39), .068, .05), .06), elip(q, (0, -.13, .425), (.066, .075, .066)), .03), caps(q, (0, .14, .20), (0, .32, .15), .055, .03), .05)
    m, N, L, b = nuevo('paloma'); g = N.new('ShaderNodeTexCoord'); s = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB'); L.new(g.outputs['Object'], s.inputs[0]); L.new(s.outputs['Z'], r.inputs[0]); e = r.color_ramp.elements; e[0].position = .27; e[0].color = hexc('#B9C2D0'); e[1].position = .37; e[1].color = hexc('#7C8AA6'); q = e.new(.31); q.color = hexc('#5FA59A'); q = e.new(.345); q.color = hexc('#9A78B4'); L.new(r.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55
    G = vacio((0, 0, 0)); o = esculpe('paloma3', f, (-.2, -.27, .03), (.2, .42, .55), .009, m); 
    # cuerpo y cabeza comparten malla; la cabeza gira deformando el cuello
    co = np.empty(len(o.data.vertices)*3, np.float32); o.data.vertices.foreach_get('co', co); G['x'] = 1; o.parent = G; H = vacio((0, 0, 0), G)
    for s in (-1, 1):
        bola((s*.058, -.150, .437), (.021, .027, .027), mat('ojop', '#FF9A3C', .3), H, n=18); bola((s*.071, -.157, .437), (.011, .015, .015), mat('pupp', '#1A1420', .2), H, n=14); al = bola((s*.098, .06, .215), (.032, .15, .078), mat('ala', '#93A0B8', .7), G, (12, 0, s*7), 24)
        for k in (0, 1): bola((s*.118, .10+k*.05, .20-k*.01), (.018, .02, .06), mat('franja', '#4C5872', .7), G, (18, 0, 0), 14)
        cil((s*.045, .01, .055), .010, .11, mat('pata', '#E9816B', .6), G, n=10)
        for a in (-25, 0, 25): bola((s*.045+.025*np.sin(np.radians(a)), -.025, .008), (.009, .032, .008), mat('pata', '#E9816B', .6), G, (0, 0, a), 10)
    torno((0, -.195, .415), [(.024, 0), (.018, .03), (.003, .062)], mat('pico', '#4A4552', .5), H, 16, (100, 0, 0)); bola((0, -.198, .43), (.017, .013, .011), mat('cera', '#FFF4E8', .7), H, n=12)
    pa = [bola((s*.0585, -.150, .437), (.0225, .0285, .0285), mat('parpp', '#7C8AA6', .6), H, n=16) for s in (-1, 1)]
    def gira(z=0, x=0, parp=0):
        X = co.reshape(-1, 3).copy(); w = np.clip((X[:, 2]-.27)/.10, 0, 1); w = w*w*(3-2*w); c = np.array([0, -.11, .36]); Q = rot('Z', z)@rot('X', x); X += w[:, None]*((X-c)@Q.T+c-X); sube(o, X); T = Matrix(Q.tolist()).to_4x4(); H.matrix_local = Matrix.Translation(c)@T@Matrix.Translation(-Vector(c))
        for q in pa: q.scale = (.0225, .0285, .0285) if parp > .5 else (.001,)*3
    G_ = type('Paloma', (), {})(); G_.g = G; G_.gira = gira; gira(); return G_
def mando():
    g = vacio(); caja((0, 0, 0), (.06, .15, .03), mat('mando', '#2B2340', .5), g, .012)
    for i in range(6): cil((-.014+.028*(i % 2), .0-.028*(i//2), .017), .008, .008, mat('bot%d' % (i == 0), ['#FFF1D6', '#FF5D4A'][i == 0], .5, emis=.3), g, n=12)
    cil((0, .045, .017), .017, .01, mat('bplay', '#5DE0A0', .5, emis=.6), g, n=18); return g
def palomitas():
    g = vacio()
    for i in range(8): a = i*np.pi/4; caja((.062*np.cos(a), .062*np.sin(a), .075), (.012, .052, .15), mat('pp%d' % (i % 2), ['#E5443D', '#FFF4E0'][i % 2], .8), g, .003, (0, 0, i*45))
    cil((0, 0, .075), .058, .148, mat('pp1', '#FFF4E0', .8), g)
    for i in range(22): a = i*2.4; r = .06*np.sqrt((i % 14)/14); bola((r*np.cos(a), r*np.sin(a), .155+.018*(i % 3)+(.02 if i > 13 else 0)), (.021, .018, .017), mat('maiz%d' % (i % 2), ['#FFE9A8', '#FFF7E0'][i % 2], .9), g, n=10)
    return g
def gafas(k=1.):
    g = vacio(); m = mat('gafas', '#17121F', .12)
    for s in (-1, 1): caja((s*.082, 0, 0), (.145, .03, .105), m, g, .035); caja((s*.10, -.0165, .02), (.03, .003, .045), mat('refl', '#8FA7D8', .2, emis=.5), g, .001, (0, 25, 0))
    caja((0, 0, .025), (.05, .022, .02), m, g, .006); g.scale = (k,)*3; return g
def avion():
    v = [(0, -.22, 0), (0, .16, 0), (-.13, .16, .02), (.13, .16, .02), (0, .16, -.055)]; me = bpy.data.meshes.new('avion'); me.from_pydata(v, [], [(0, 1, 2), (0, 3, 1), (0, 4, 1)]); o = enl(bpy.data.objects.new('avion', me)); me.materials.append(mat('papel', '#FFFDF4', .8, emis=.5)); return o
def corazon(m, esc=1.):
    a = np.linspace(0, 2*np.pi, 60, endpoint=False); x = 16*np.sin(a)**3; y = 13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a); c = bpy.data.curves.new('cor', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; s = c.splines.new('POLY'); s.points.add(59); s.use_cyclic_u = True
    for i in range(60): s.points[i].co = (x[i]/32*esc, (y[i]+2.5)/32*esc, 0, 1)
    c.extrude = .035*esc; c.bevel_depth = .035*esc; c.bevel_resolution = 4; o = enl(bpy.data.objects.new('cor', c)); c.materials.append(m); o.rotation_euler = (np.pi/2, 0, 0); return o
# ---------- reparto ----------
def nico(**k): return Humano('Nico', ribete='#DDE6EF', **k)
EXTRAS = [
    dict(nombre='Ana', piel='#C98A62', pelo_c='#2B1D1A', estilo='coleta', camisa='#FF7F66', pant='#3E5A86', zap='#FFF1D6', manga=.17, bajo=.10, esc=.97, iris='#2B1D1A'),
    dict(nombre='Leo', piel='#8A573B', pelo_c='#1E1614', estilo='rizos', camisa='#FFC94D', pant='#4E8C86', zap='#C9584A', manga=.17, esc=1.07, iris='#1E1614'),
    dict(nombre='Marta', piel='#F1C7A5', pelo_c='#C4622D', estilo='melena', camisa='#5DB6B0', pant='#7A5A8C', zap='#FFC94D', manga=.50, esc=.94, iris='#3F6B4A'),
    dict(nombre='Paco', piel='#E8B48E', pelo_c='#D8D3CC', estilo='calvo', camisa='#8C6BB0', pant='#5A4A42', zap='#3A2E2A', manga=.50, esc=1.0, iris='#3A5A7A'),
    dict(nombre='Yuki', piel='#EFC9A0', pelo_c='#23202B', estilo='mono', camisa='#F29CB0', pant='#3E5A86', zap='#FFF1D6', manga=.30, esc=.92, iris='#23202B'),
    dict(nombre='Tom', piel='#F3CDB0', pelo_c='#E2B04A', estilo='raya', camisa='#4E9F6B', pant='#C99B66', zap='#3E5A86', manga=.17, esc=1.05, iris='#3A6A8A'),
    dict(nombre='Sara', piel='#A56B47', pelo_c='#5A2E1E', estilo='rizos', camisa='#E9E1F2', pant='#C9584A', zap='#2B2340', manga=.30, esc=.95, iris='#2B1D1A'),
    dict(nombre='Iker', piel='#DDA77E', pelo_c='#2F8C8A', estilo='punta', camisa='#E9E1F2', pant='#3A3A4A', zap='#FF7F66', manga=.17, esc=1.0, iris='#3A2418')]
def extra(i, **k): return Humano(**{**EXTRAS[i], **k})
