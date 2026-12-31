"""Decorados de «El movil que no vibro»: autobus en marcha, oficina al atardecer, aula y torre de vigilancia dentro del bolsillo."""
from calidad import *
from calidad import _enchufa
class Bus:
    """autobus urbano: ventanas con ciudad que pasa, asientos, barras y asideros que se balancean"""
    def __init__(s, y=1.05, z=2.75):
        ch = metal('busch', '#3E6FA8', .42); in_ = mat('busin', '#2E4A86', .55, ruido=.05); am = mat('barra', '#FFC21A', .22); go = mat('goma', '#171430', .6); tap = mat('tapb', '#D8455E', .9, ruido=.14, escala=30); r = np.random.default_rng(3); su = plano((0, -1.2, 0), 7, 6, mat_losas('subus', '#2A3160', '#2F3870', '#151A3A', 3.0, .30), r=(0, 0, 0))
        caja((0, y+.05, .55), (4.4, .10, 1.10), in_, None, .02); caja((0, y+.05, 2.52), (4.4, .10, .50), in_, None, .02); [caja((x, y+.03, 1.70), (.16, .12, 1.25), ch, None, .03) for x in (-1.62, -.54, .54, 1.62)]; [caja((0, y-.01, q), (4.4, .05, .05), go, None, .01) for q in (1.10, 2.28)]
        caja((0, -.2, z), (4.4, 2.8, .06), in_, None, 0); s.tira = [caja((q, -.2, z-.05), (.10, 2.4, .03), mat('tirab', '#CFE4FF', .5, emis=2.2), None, .01) for q in (-1.0, 1.0)]
        for x in (-1.10, 0, 1.10): caja((x, y-.30, .44), (.86, .50, .12), tap, None, .05); caja((x, y-.08, .82), (.86, .12, .74), tap, None, .05, (-6, 0, 0)); caja((x, y-.28, .20), (.60, .34, .38), go, None, .02)
        [cil((x, .05, 1.38), .026, 2.74, am, n=18) for x in (-1.25, 1.25)]; cil((0, -.02, 2.36), .024, 4.2, am, rot=(0, 90, 0), n=16); s.asa = []
        for x in (-.75, .10, .75): g = vacio((x, -.02, 2.34)); caja((0, 0, -.11), (.035, .012, .20), go, g, .004); bpy.ops.mesh.primitive_torus_add(major_radius=.062, minor_radius=.013, major_segments=26, minor_segments=8, location=(0, 0, -.27), rotation=(np.pi/2, 0, 0)); o = bpy.context.object; o.parent = g; o.data.materials.append(mat('asac', '#FFF3DC', .35)); s.asa.append(g)
        plano((0, 5.2, 2.2), 14, 5.4, mat('cielob', '#FF7A62', .9, emis=.55)); s.ed = []
        for i in range(18):
            h = r.uniform(.7, 2.3); g = vacio((i*.85-7.6, 3.6+.5*(i % 2), 0)); caja((0, 0, h/2+.6), (.74, .3, h+.6), mat('edb%d' % (i % 3), ['#5A3A86', '#7A3F78', '#432E70'][i % 3], .9, emis=.10), g, 0); [caja((((j % 3)-1)*.2, -.16, 1.15+.22*(j//3)), (.09, .02, .11), mat('venl', '#FFD890', .5, emis=2.), g, 0) for j in range(int(h*9)) if r.uniform() > .42]; s.ed.append(g)
    def act(s, t, v=1.5):
        for i, g in enumerate(s.ed): g.location.x = ((i*.85+(v*t if i % 2 else v*.8*t)) % 15.3)-7.65
        for i, g in enumerate(s.asa): g.rotation_euler = (0, np.radians(7*np.sin(2.6*t+i*.35)), 0)
        for o in s.tira: em(o, 2.2)
class Oficina:
    """despacho al atardecer: ventanal con persianas, corcho con notas, estante, planta, flexo y mesa de madera"""
    def __init__(s):
        pa = mat('parof', '#2C4F7E', .85, ruido=.06); plano((0, 0, 0), 9, 9, mat_losas('suof', '#5A3548', '#64394C', '#24152E', 1.2, .35), r=(0, 0, 0)); no = madera('nogal2', '#6B3A2A', .5, 0); me = madera('mesaof', '#B36C3E', .34, 0); y = 2.0
        caja((-1.93, y, 2.4), (1.9, .12, 4.8), pa, None, 0); caja((1.62, y, 2.4), (2.4, .12, 4.8), pa, None, 0); caja((-.28, y, .45), (1.4, .12, .9), pa, None, 0); caja((-.28, y, 3.72), (1.42, .12, 2.12), pa, None, 0); plano((-.28, 4.0, 1.9), 5, 3.4, mat('cielo_o', '#FF8A4A', .9, emis=.9)); r = np.random.default_rng(8)
        for q in range(8): h = r.uniform(.4, 1.3); caja((-1.7+.42*q, 3.6, .9+h/2), (.36, .1, h), mat('edi%d' % (q % 3), ['#6A3A7A', '#8A4478', '#54306E'][q % 3], .9, emis=.12), None, 0)
        [caja((-.28, y-.04, 1.02+.115*i), (1.22, .07, .012), mat('pers', '#FFE2B8', .5, emis=.10), None, 0, (24, 0, 0)) for i in range(15)]; [caja((-.28+q*.64, y-.04, 1.78), (.07, .12, 1.78), no, None, .01) for q in (-1, 1)]; caja((-.28, y-.10, .90), (1.44, .26, .06), no, None, .015)
        g = vacio((1.02, y-.08, 1.86)); caja((0, 0, 0), (1.0, .04, .72), mat('corcho', '#C98A50', .95, ruido=.25, escala=40), g, .01); [caja(p, d, no, g, .008) for p, d in (((0, -.01, .37), (1.06, .07, .05)), ((0, -.01, -.37), (1.06, .07, .05)), ((-.51, -.01, 0), (.05, .07, .78)), ((.51, -.01, 0), (.05, .07, .78)))]; [(caja((x, -.028, z), (.20, .006, .17), mat('nt'+c, c, .9), g, 0, (0, a, 0)), bola((x, -.038, z+.06), .013, mat('chin', '#FF3A55', .3), g, n=10)) for x, z, c, a in ((-.32, .14, '#FFE27A', 5), (-.05, .18, '#8FE3C8', -4), (.27, .12, '#FF9FB8', 6), (-.28, -.15, '#9FC4FF', -6), (.08, -.12, '#FFE27A', 3), (.34, -.18, '#8FE3C8', -5))]
        for z in (1.45, 1.92): caja((-1.62, y-.18, z), (.98, .28, .045), no, None, .01)
        [caja((-2.0+.085*i, y-.20, 1.47+.145), (.070, .20, .24+.05*(i % 3)), mat('lib%d' % (i % 5), ['#FF6F59', '#FFC24B', '#46B5A5', '#7A6BD8', '#F08AB0'][i % 5], .7), None, .006, (0, 7*(i == 7), 0)) for i in range(8)]; torno((-1.32, y-.18, 1.945), [(.06, 0), (.09, .13), (.09, .15)], mat('mac_c', '#3F8F88', .6), n=20); [bola((-1.32+.06*np.cos(i), y-.18+.06*np.sin(i), 2.20+.05*(i % 3)), (.035, .02, .13), mat('hoja_c', '#3E9A62', .55, ruido=.2), rot=(26*np.sin(i), 30*np.cos(i), 0), n=12) for i in range(8)]
        s.m = vacio((0, -.45, 0)); caja((0, 0, .70), (1.95, .62, .06), me, s.m, .025); [caja((q*.86, 0, .34), (.07, .50, .66), no, s.m, .015) for q in (-1, 1)]; caja((0, .20, .46), (1.7, .04, .40), no, s.m, .01)
        s.f = f = vacio((.80, .10, .73), s.m); la = metal('laton2', '#E08A3A', .3); cil((0, 0, .015), .10, .03, la, f); cil((.0, 0, .20), .012, .38, la, f, rot=(0, -12, 0), n=12); cil((-.10, 0, .45), .012, .26, la, f, rot=(0, -58, 0), n=12); torno((-.22, 0, .44), [(.11, -.03), (.10, .02), (.04, .10)], la, f, 26, (0, 28, 0)); bola((-.23, 0, .43), .045, mat('bombc', '#FFE0A0', .4, emis=6.), f, n=14); s.lf = luz((.56, -.42, 1.14), (.40, -.45, .73), 5, .12, '#FFC98A', sombra=False)
        s.t = taza((-.80, -.55, .73), '#F2557A')
class Aula:
    """aula: pizarra, pupitres y globo terraqueo"""
    def __init__(s, pizarra=None):
        no = madera('nogal2', '#6B3A2A', .5, 0); plano((0, 0, 0), 9, 9, madera('suaul', '#7A4632', .4, 1), r=(0, 0, 0)); caja((0, 2.0, 2.4), (7, .12, 4.8), mat('parau', '#35408E', .85, ruido=.05), None, 0); caja((0, 1.93, .42), (7, .08, .84), no, None, .01)
        caja((0, 1.90, 1.98), (2.3, .06, 1.10), mat('pizarra', '#12594E', .7, ruido=.12, escala=9), None, .01); [caja(p, d, no, None, .015) for p, d in (((0, 1.88, 2.56), (2.44, .10, .08)), ((0, 1.86, 1.40), (2.44, .16, .08)), ((-1.18, 1.88, 1.98), (.08, .10, 1.2)), ((1.18, 1.88, 1.98), (.08, .10, 1.2)))]
        if pizarra: texto(pizarra, (0, 1.865, 2.20), .27, mat('tiza', '#F4FBF6', .95, emis=.35), None, .001, 0)
    @staticmethod
    def pupitre(x, y): g = vacio((x, y, 0)); caja((0, 0, .60), (.62, .36, .05), madera('mesac', '#A5623A', .32, 0), g, .02); [caja((q*.27, 0, .29), (.04, .30, .58), metal('pata', '#3A3350', .35), g, .01) for q in (-1, 1)]; return g
class Bolsillo:
    """dentro del bolsillo: tela vaquera con costuras, pelusas, moneda y llaves gigantes, y una torre de vigilancia de madera"""
    def __init__(s, luzc='#FFB46A'):
        m = mat('denim', '#2C4C94', .95, ruido=.10, escala=16); N, L, b = _enchufa(m)
        if 'sarga' not in m:
            m['sarga'] = 1; g = N.new('ShaderNodeTexCoord'); w = N.new('ShaderNodeTexWave'); w.bands_direction = 'DIAGONAL'; w.inputs['Scale'].default_value = 16; w.inputs['Distortion'].default_value = .6; L.new(g.outputs['Object'], w.inputs['Vector']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .55; bu.inputs['Distance'].default_value = .02; L.new(w.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal'])
        hi = mat('hilo', '#FFA23A', .7, emis=.12); a = np.linspace(-.15*np.pi, 1.15*np.pi, 40); R0, R1 = 2.3, 1.75; v = [(R0*np.cos(q)*(1+.03*np.sin(5*q+z)), R1*np.sin(q)*(1+.03*np.sin(5*q+z)), z*.60) for z in range(10) for q in a]; n = len(a); f = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(9) for j in range(n-1)]; me = bpy.data.meshes.new('tela'); me.from_pydata(v, [], f); o = enl(bpy.data.objects.new('tela', me)); me.materials.append(m); [setattr(p, 'use_smooth', True) for p in me.polygons]; s.tela = o
        plano((0, 0, 0), 9, 9, m, r=(0, 0, 0)); [caja((R0*.965*np.cos(q), R1*.965*np.sin(q), z), (.13, .02, .030), hi, None, .008, (0, 0, np.degrees(q)+90)) for z in (.42, .54, 2.95, 3.07) for q in np.linspace(.03*np.pi, .97*np.pi, 21)]
        r = np.random.default_rng(6); pel = mat('pelusa', '#9FB6E8', 1., ruido=.3, escala=22); [bola((x, y, q*.7), (q, q*.9, q*.75), pel, rot=(0, 30*r.uniform(), 0), n=16) for x, y, q in ((-1.05, .35, .17), (-.86, .55, .11), (1.25, .75, .14), (.95, -.25, .09), (-1.3, -.1, .10))]
        mo = vacio((1.05, .75, .52)); mo.rotation_euler = np.radians((78, 0, -24)); or_ = metal('oro', '#FFC23D', .28); cil((0, 0, 0), .50, .08, or_, mo, n=48); cil((0, 0, .03), .42, .06, or_, mo, n=48); texto('1', (0, 0, .062), .52, mat('orot', '#C98A1E', .4, metal=.6), mo, .012, .003, (0, 0, 0))
        ll = vacio((-1.15, .85, .55)); ac = metal('acero', '#8FA6CF', .3); bpy.ops.mesh.primitive_torus_add(major_radius=.24, minor_radius=.05, major_segments=36, location=(0, 0, .40), rotation=(np.pi/2, 0, 0)); q = bpy.context.object; q.parent = ll; q.data.materials.append(ac); cil((0, 0, -.15), .05, .80, ac, ll, n=16); [caja((.09, 0, z), (.15, .06, .07), ac, ll, .01) for z in (-.48, -.34, -.22)]; ll.rotation_euler = (0, np.radians(16), 0)
        mz, mx = madera('torrez', '#A9683C', .55, 2), madera('torrex', '#A9683C', .55, 0); s.zt = .86; [caja((x*.40, y*.27+.15, .42), (.075, .075, .92), mz, None, .012) for x in (-1, 1) for y in (-1, 1)]; [caja((0, -.125, .42), (.92, .035, .06), mx, None, .008, (0, k*42, 0)) for k in (-1, 1)]; caja((0, .15, s.zt-.03), (1.08, .80, .06), mx, None, .012)
        [caja((x*.48, y*.35+.15, s.zt+.52), (.05, .05, 1.04), mz, None, .01) for x in (-1, 1) for y in (-1, 1)]; [caja((0, -.215, s.zt+z), (1.02, .035, .055), mx, None, .008) for z in (.12, .25)]; [caja((k*.30, .15, s.zt+1.16), (.74, 1.0, .05), mat('tejado', '#D8455E', .7, ruido=.12), None, .01, (0, k*30, 0)) for k in (-1, 1)]
        s.far = vacio((0, -.06, s.zt+.99)); bola((0, 0, 0), .05, mat('farol', '#FFD27A', .4, emis=6.), s.far, n=14); s.ali = luz((0, -.10, s.zt+.95), (0, 0, s.zt), 9, .12, '#FFC070', sombra=False); s.boca = luz((0, .3, 4.6), (0, .1, .6), 90, .9, luzc); s.sir = vacio((0, .15, s.zt+1.42)); torno((0, 0, 0), [(.09, 0), (.09, .11), (.05, .18), (0, .19)], mat('sirena', '#FF2F45', .2, emis=1.5), s.sir); s.ls = luz((0, -.8, 2.7), (0, 0, 1.0), 0, .3, '#FF2F45', sombra=False)
    def sirena(s, t, k): bs(s.sir.children[0]).inputs['Emission Strength'].default_value = .4+7*k*(.5+.5*np.sin(11*t)); s.ls.data.energy = 80*k*(.5+.5*np.sin(11*t))
    def roce(s, t, k): s.tela.scale = (1-.05*k*np.sin(17*t)**2, 1-.05*k*np.sin(13*t)**2, 1); s.tela.location.x = .05*k*np.sin(23*t)
def catalejo():
    g = vacio(); la = metal('laton2', '#E08A3A', .3); ne = mat('cuero', '#3A1E2A', .6)
    for x in (-.062, .062): cil((x, 0, 0), .046, .12, la, g, rot=(90, 0, 0), n=22); cil((x, -.10, 0), .058, .13, ne, g, rot=(90, 0, 0), n=22); cil((x, -.17, 0), .062, .02, la, g, rot=(90, 0, 0), n=22); cil((x, -.178, 0), .050, .012, mat('lenteb', '#7FE3FF', .1, emis=.8), g, rot=(90, 0, 0), n=22)
    caja((0, -.05, .01), (.07, .06, .03), ne, g, .01); return g
class Fono:
    """movil grande con bordes, muesca y pantalla que cambia; mira hacia la camara (-Y)"""
    def __init__(s, txt=None, c='#3D7BFF', ct='#FFFFFF', marco='#1B1734', tam=.30):
        s.g = vacio(); s.m = mat('fpan'+c, c, .25, emis=.9, nuevo_=True); caja((0, 0, 0), (.62, .08, 1.18), metal('fmar'+marco, marco, .3), s.g, .07); s.p = caja((0, -.032, 0), (.55, .03, 1.10), s.m, s.g, .05); cil((0, -.05, .49), .02, .012, mat('neg', '#2B2340', .6), s.g, rot=(90, 0, 0), n=14); s.t = [texto(q, (0, -.052, z), k, mat('ftx'+ct, ct, .5, emis=.8), s.g, .003, 0, inter=.85) for q, z, k in (txt or [])]
    def luz(s, e): s.m.node_tree.nodes[[n.name for n in s.m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]].inputs['Emission Strength'].default_value = e
def ondas(n=3, c='#FFD84A'):
    """rayitas de vibracion a los dos lados"""
    g = vacio(); m = mat('onda'+c, c, .5, emis=1.1); L_ = []
    for s in (-1, 1):
        for i in range(n):
            bpy.ops.mesh.primitive_torus_add(major_radius=.10+.055*i, minor_radius=.013, major_segments=30, minor_segments=8, rotation=(np.pi/2, 0, 0)); o = bpy.context.object; me = o.data; import bmesh; b = bmesh.new(); b.from_mesh(me); q = [v for v in b.verts if s*v.co.x < abs(v.co.y)*.85]; bmesh.ops.delete(b, geom=q, context='VERTS'); b.to_mesh(me); b.free(); me.materials.append(m); o.parent = g; L_.append((o, s, i))
    return g, L_
def zum(o, t, p, k, e=1., r=0, sep=.06):
    g, L_ = o; suelta(g, p, (0, r, 0), max(1e-3, e*k)); [setattr(q, 'location', (s*(sep+.012*np.sin(40*t+i)), 0, 0)) or setattr(q, 'scale', (1. if (t*9+i) % 3 < 2 else .001,)*3) for q, s, i in L_]
