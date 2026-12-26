import bpy
def hexc(h, a=1.):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c)+(a,)
def _bsdf(m):
    return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
def nuevo(n):
    m = bpy.data.materials.new(n); m.use_nodes = True; return m, m.node_tree.nodes, m.node_tree.links, _bsdf(m)
def _varia(N, L, col, fuerza, escala, coord):
    """variacion suave de tono: evita el aspecto de plastico liso"""
    t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = escala; t.inputs['Detail'].default_value = 3; L.new(coord, t.inputs['Vector'])
    r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .3; r.inputs['From Max'].default_value = .7; r.inputs['To Min'].default_value = 1-fuerza; r.inputs['To Max'].default_value = 1+fuerza; L.new(t.outputs['Fac'], r.inputs['Value'])
    h = N.new('ShaderNodeHueSaturation'); L.new(r.outputs['Result'], h.inputs['Value'])
    if hasattr(col, 'links') or hasattr(col, 'node'): L.new(col, h.inputs['Color'])
    else: h.inputs['Color'].default_value = col
    return h.outputs['Color']
def mat(nombre, color, rug=.7, emis=0., ruido=0., escala=5., metal=0., alfa=1., nuevo_=False):
    k = f'{nombre}|{color}|{rug}|{emis}|{ruido}|{alfa}'
    if k in bpy.data.materials and not nuevo_: return bpy.data.materials[k]
    m, N, L, b = nuevo(k); c = hexc(color); b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    if emis: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emis
    if alfa < 1: b.inputs['Alpha'].default_value = alfa; m.surface_render_method = 'BLENDED'
    if ruido: L.new(_varia(N, L, c, ruido, escala, N.new('ShaderNodeTexCoord').outputs['Object']), b.inputs['Base Color'])
    return m
def mat_img(nombre, ruta, rug=.8, emis=0., uv=True):
    m, N, L, b = nuevo(nombre); i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(ruta, check_existing=True); i.extension = 'EXTEND'
    L.new(i.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rug
    if emis: L.new(i.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emis; b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    if i.image.channels == 4: L.new(i.outputs['Alpha'], b.inputs['Alpha']); m.surface_render_method = 'BLENDED'
    return m
def mat_cuerpo(nombre, piel, camisa, pant, zap, ribete, dibujo=None, sss=.08):
    m, N, L, b = nuevo('cuerpo_'+nombre)
    at = lambda a, o='Fac': (lambda n: (setattr(n, 'attribute_name', a), n.outputs[o])[1])(N.new('ShaderNodeAttribute'))
    rest = at('rest', 'Vector')
    def mask(s, lo, hi):
        r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = lo; r.inputs['From Max'].default_value = hi; L.new(s, r.inputs['Value']); return r.outputs['Result']
    def mix(f, a, c):
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs['Factor'])
        for s, k in ((a, 'A'), (c, 'B')):
            i = next(q for q in x.inputs if q.name == k and q.type == 'RGBA')
            if isinstance(s, tuple): i.default_value = s
            else: L.new(s, i)
        return next(q for q in x.outputs if q.type == 'RGBA')
    # rubor en mejillas, nariz y orejas a partir de la posicion de reposo
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(rest, sep.inputs[0]); ab = N.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L.new(sep.outputs['X'], ab.inputs[0])
    cb = N.new('ShaderNodeCombineXYZ'); L.new(ab.outputs[0], cb.inputs['X']); L.new(sep.outputs['Y'], cb.inputs['Y']); L.new(sep.outputs['Z'], cb.inputs['Z'])
    def bola(c, r):
        d = N.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; L.new(cb.outputs[0], d.inputs[0]); d.inputs[1].default_value = c; return mask(d.outputs['Value'], r, r*.15)
    base = hexc(piel); rub = hexc('#E8765C'); col = base
    cer = nombre == 'Cerebrito'
    for c, r, f in ([((.165, -.19, .285), .07, .5)] if cer else [((.215, -.235, 1.085), .105, .42), ((0, -.36, 1.14), .06, .28), ((.37, 0, 1.17), .09, .3)]):
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(bola(c, r), mu.inputs[0]); mu.inputs[1].default_value = f; col = mix(mu.outputs[0], col, rub)
    cam, pan, za = at('cam'), at('pan'), at('zap'); tela = hexc(camisa)
    if dibujo:
        i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(dibujo, check_existing=True); i.extension = 'CLIP'
        mp = N.new('ShaderNodeMapping'); mp.vector_type = 'TEXTURE'; s = .245; mp.inputs['Location'].default_value = (-s/2, .505, 0); mp.inputs['Scale'].default_value = (s, s, 1)
        c2 = N.new('ShaderNodeCombineXYZ'); L.new(sep.outputs['X'], c2.inputs['X']); L.new(sep.outputs['Z'], c2.inputs['Y']); L.new(c2.outputs[0], mp.inputs['Vector']); L.new(mp.outputs[0], i.inputs['Vector'])
        fr = N.new('ShaderNodeMath'); fr.operation = 'MULTIPLY'; L.new(i.outputs['Alpha'], fr.inputs[0]); L.new(mask(sep.outputs['Y'], -.02, -.05), fr.inputs[1]); tela = mix(fr.outputs[0], tela, i.outputs['Color'])
    e = .0012
    col = mix(mask(cam, -e, e), col, hexc(ribete)); col = mix(mask(cam, .016-e, .016+e), col, tela)
    col = mix(mask(pan, -e, e), col, hexc(pant)); col = mix(mask(za, -e, e), col, hexc(zap)); col = mix(mask(sep.outputs['Z'], .020, .018) if not cer else mask(sep.outputs['Z'], .016, .014), col, hexc('#F2E8D8'))
    L.new(_varia(N, L, col, .035, 9, rest), b.inputs['Base Color']); b.inputs['Roughness'].default_value = .62
    # trama finisima de tela / poro
    t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 90; L.new(rest, t.inputs['Vector']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .06; bu.inputs['Distance'].default_value = .004; L.new(t.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal'])
    b.inputs['Sheen Weight'].default_value = .15
    return m
