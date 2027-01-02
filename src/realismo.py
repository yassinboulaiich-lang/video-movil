"""Decorados con objetos y texturas reales (Poly Haven, CC0) y luz de cine."""
from planos_gratis import *
from escenarios import Manta
from planos import cama
PH = os.environ.get('PH', '/tmp/claude-0/s/820756098957/scratchpad/ph')
CUADRO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../videos/gratis/final/portada.png')
def tex(i, esc=1., tinte=None, rel=1., rug=None):
    """material con color, relieve y brillo de una superficie real; proyeccion de caja, sin UV"""
    m, N, L, b = nuevo('tx_%s_%s_%s' % (i, esc, tinte)); c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (esc,)*3; L.new(c.outputs['Object'], mp.inputs[0])
    def im(k, col):
        r = f'{PH}/tx/{i}_{k}.jpg'
        if not os.path.exists(r): return None
        n = N.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(r, check_existing=True); n.projection = 'BOX'; n.projection_blend = .25; L.new(mp.outputs[0], n.inputs[0])
        if not col: n.image.colorspace_settings.name = 'Non-Color'
        return n
    d, n, r = im('d', 1), im('n', 0), im('r', 0)
    if tinte:
        h = N.new('ShaderNodeRGBToBW'); L.new(d.outputs[0], h.inputs[0]); q = N.new('ShaderNodeValToRGB'); e = hexc(tinte); q.color_ramp.elements[0].color = tuple(x*.25 for x in e[:3])+(1,); q.color_ramp.elements[1].color = tuple(min(1, x*1.5) for x in e[:3])+(1,); q.color_ramp.elements[1].position = .8; L.new(h.outputs[0], q.inputs[0]); L.new(q.outputs[0], b.inputs['Base Color'])
    else: L.new(d.outputs[0], b.inputs['Base Color'])
    if n: u = N.new('ShaderNodeNormalMap'); u.inputs['Strength'].default_value = rel; L.new(n.outputs[0], u.inputs['Color']); L.new(u.outputs[0], b.inputs['Normal'])
    if r and rug is None: L.new(r.outputs[0], b.inputs['Roughness'])
    elif rug is not None: b.inputs['Roughness'].default_value = rug
    return m
def sin_cristal():
    """el cristal importado llega opaco: lo vuelve casi transparente"""
    for m in bpy.data.materials:
        if 'Glass' in m.name:
            for n in m.node_tree.nodes:
                if n.type == 'BSDF_PRINCIPLED':
                    a = n.inputs['Alpha']; [m.node_tree.links.remove(l) for l in list(a.links)]; a.default_value = .08
def objeto(i, p, r=0., s=1.):
    a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{PH}/{i}/{i}.gltf'); g = vacio(p); g.rotation_euler = (0, 0, np.radians(r)); g.scale = (s,)*3
    for o in set(bpy.data.objects)-a-{g}:
        if o.parent is None: o.parent = g
    return g
def piel_mate(n):
    """quita el brillo de cera: piel y ropa mates, con luz que entra"""
    m = n.obj.active_material; b = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED')
    for k, v in (('Coat Weight', 0.), ('Roughness', .68), ('Specular IOR Level', .28)):
        [m.node_tree.links.remove(l) for l in list(b.inputs[k].links)]; b.inputs[k].default_value = v
def melena(n, largo=.035, k=16000, c=None):
    """pelo de verdad: miles de hebras peinadas sobre la forma del pelo"""
    o = n.pelo; c = c or '#3A2218'; m, N, L, b = nuevo('hebra'+c); q = hexc(c); hb = N.new('ShaderNodeBsdfHairPrincipled'); hb.parametrization = 'COLOR'; hb.inputs['Color'].default_value = tuple(min(1, x*1.5) for x in q[:3])+(1,); hb.inputs['Roughness'].default_value = .35; hb.inputs['Random Color' if 'Random Color' in hb.inputs else 'Random Roughness'].default_value = .2
    sal = next(x for x in N if x.type == 'OUTPUT_MATERIAL'); L.new(hb.outputs[0], sal.inputs[0]); o.data.materials.append(m); md = o.modifiers.new('heb', 'PARTICLE_SYSTEM'); p = md.particle_system.settings
    p.type = 'HAIR'; p.count = k; p.hair_length = largo; p.hair_step = 3; p.emit_from = 'FACE'; p.use_advanced_hair = True; p.normal_factor = .010; p.tangent_factor = .022; p.tangent_phase = .0; p.distribution = 'RAND'; p.use_even_distribution = True; p.factor_random = .004; p.child_type = 'INTERPOLATED'; p.rendered_child_count = 8; p.child_length = 1; p.clump_factor = .55; p.roughness_2 = .004; p.material = len(o.data.materials); p.root_radius = .9; p.tip_radius = .1; p.radius_scale = .0022
    return o
def alcoba(hora_luz=1.):
    """dormitorio real de noche: luna a rayas por la persiana y lampara calida"""
    apaga_todo(); G = {}; pa = tex('beige_wall_001', .8, '#3F5F8C', 1.); su = tex('wood_floor', .7)
    caja((0, 1.30, 1.6), (6, .1, 3.2), pa, None, 0); caja((-2.3, -1, 1.6), (.1, 5, 3.2), pa, None, 0); plano((0, -1, 0), 7, 8, su).rotation_euler = (0, 0, 0); caja((0, 1.235, .07), (6, .03, .14), mat('rod', '#D9CDB8', .45), None, .008)
    ma = tex('wood_table_001', 1.2); cb = tex('ribbed_corduroy', 2.2, '#2F6F73', 1.)
    for i in range(5): caja((-.64+.32*i, 1.15, .78), (.325, .15, .86), cb, None, .06)
    caja((0, -.05, .20), (1.56, 2.3, .24), ma, None, .03); caja((0, -.08, .37), (1.46, 2.16, .18), tex('rough_linen', 2., '#E9DCC8'), None, .07)
    f = lambda q: smax(elip(q, (0, 0, 0), (.50, .27, .13)), np.abs(q[..., 0])-.44, .10)+.006*np.sin(q[..., 0]*18+q[..., 1]*9)
    al = esculpe('almR', f, (-.6, -.35, -.2), (.6, .35, .2), .016, tex('rough_linen', 2.5, '#F2E6D2')); al.location = (0, .76, .60); al.rotation_euler = (np.radians(38), 0, 0); G['alm'] = al
    G['manta'] = m = Manta('#C9553F'); m.o.data.materials[0] = tex('wool_boucle', 2.6, '#C4563C', 1.3); m.e.data.materials[0] = tex('rough_linen', 2.5, '#F0E2CC')
    objeto('ClassicNightstand_01', (1.16, .90, 0), 0, .88); G['reloj'] = objeto('alarm_clock_01', (.90, .66, .615), -24, 2.0); sin_cristal(); objeto('desk_lamp_arm_01', (1.30, .98, .62), 200, .72); objeto('hanging_picture_frame_01', (.72, 1.24, 1.95), 0, .8); plano((.72, 1.215, 1.95), .40, .58, mat_img('cuadro', CUADRO)); objeto('potted_plant_02', (-1.35, .75, 0), 30, 1.25); objeto('book_encyclopedia_set_01', (-2.1, .9, 1.35), 0, .8)
    G['lamp'] = luz((1.20, .74, 1.12), (.3, .1, .7), 34, .07, '#FFA24A', 'POINT')
    # luna por la persiana: un foco lejano con lamas delante
    G['luna'] = luz((-3.4, -4.6, 4.2), (.1, .6, .95), 2300*hora_luz, .05, '#8FB4FF', 'SPOT', 26)
    for i in range(12): caja((-2.02, -2.45, 1.9+.105*i), (1.9, .012, .062), mat('lama', '#101522', .9), None, 0, (0, 0, -37))
    G['rell'] = luz((.9, -2.7, 1.5), (0, .3, 1.0), 26, .9, '#FFD9B8'); G['contra'] = luz((-1.1, 1.0, 2.2), (0, .3, 1.0), 26, .5, '#6FA8FF'); mundo('#16264A', .35)
    return G
def pprueba(D, w):
    global C; C = Cam(40, 2.2, yc=900); G = alcoba(); cine(); n = Nico(); melena(n); piel_mate(n)
    b = bpy.context.scene.view_settings; b.view_transform = 'AgX'; b.look = 'AgX - Medium High Contrast'; b.exposure = .35
    def f(t):
        cama(n, t, 42, (24, 0, 16), z=.66, manoI=(.23, -.20, .27), manoD=(-.23, -.20, .27), cara=c_(dict(SUSTO, open=0, w=.055, smile=-.25, pup=.8, bz=.9), t, 1, gx=.9, gz=-.15)); G['manta'].pon(.16); C.pon((.66, -2.75, 1.30), (.36, .5, .96), t, 0, foco=2.75)
    return f
