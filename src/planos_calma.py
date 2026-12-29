"""Video de la ducha con la luz nueva: fondo oscuro, luz fuerte detras y codigo de color (rojo = enfado, azul = calma)."""
from planos_ducha import *
import planos_cinco as P5
from planos_ducha import _estante, _salon
def cine(look='AgX - High Contrast', exp=0.):
    v = bpy.context.scene.view_settings
    if os.environ.get('AGX'): v.view_transform = 'AgX'; v.look = 'AgX - Medium High Contrast'; v.exposure = exp
    else: v.view_transform = 'Khronos PBR Neutral'; v.exposure = exp
def apaga_todo():
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
def piel_viva(o, k=.12):
    """subsuperficie: la luz entra un poco en la piel"""
    b = next(n for n in o.active_material.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Subsurface Weight'].default_value = k; b.inputs['Subsurface Scale'].default_value = .05; b.inputs['Subsurface Radius'].default_value = (1., .25, .12); b.inputs['Roughness'].default_value = .48; b.inputs['Coat Weight'].default_value = .12; b.inputs['Coat Roughness'].default_value = .25
def halo(p, r, c1, c2, e=3., nom='halo'):
    """disco luminoso con caida suave: la luz grande de detras"""
    m, N, L, b = nuevo(nom); g = N.new('ShaderNodeTexCoord'); l = N.new('ShaderNodeVectorMath'); l.operation = 'LENGTH'; L.new(g.outputs['Object'], l.inputs[0]); q = N.new('ShaderNodeMath'); q.operation = 'DIVIDE'; q.inputs[1].default_value = r; L.new(l.outputs['Value'], q.inputs[0])
    c = N.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].color = hexc(c1); c.color_ramp.elements[1].color = hexc(c2); L.new(q.outputs[0], c.inputs[0]); a = N.new('ShaderNodeValToRGB'); a.color_ramp.interpolation = 'EASE'; a.color_ramp.elements[0].color = (1, 1, 1, 1); a.color_ramp.elements[1].color = (0, 0, 0, 1); a.color_ramp.elements[0].position = .25; L.new(q.outputs[0], a.inputs[0])
    b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Specular IOR Level'].default_value = 0; L.new(c.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = e; L.new(a.outputs[0], b.inputs['Alpha']); m.surface_render_method = 'BLENDED'; return plano(p, 2*r, 2*r, m)
ROJA = '#D8604C'
def _ducha2(piel=ROJA):
    P5.PIELN = dict(piel=piel, camisa=piel, pant=piel, ribete=piel); n, pon = P5._ducha(); apaga_todo(); cine(); piel_viva(n.obj)
    for o in list(bpy.data.objects):       # azulejo mojado azul noche y cortina oscura
        if o.type != 'MESH' or not o.data.materials: continue
        q = o.data.materials[0].name
        if q.startswith('azul_b'): liso(o, mat_losas('azul_n', '#1A6A8C', '#155877', '#0A2A48', 2.6, .16))
        elif q.startswith('su#'): liso(o, mat_losas('suelo_n', '#1B3A5C', '#17324F', '#0B1D33', 2.4, .18))
        elif q.startswith('corti'): liso(o, mat('corti_n', '#73508F', .8))
        elif q.startswith('porce'): liso(o, mat('porce_n', '#5B7FA8', .18))
        elif q.startswith('blanco_e'): liso(o, mat('repisa_n', '#4A6C96', .5))
        elif q.startswith('espuma'): liso(o, mat('espuma_n', '#DDEBFF', .75, ruido=.05, escala=14))
    pon(0, **grito(0)); bpy.context.view_layer.update(); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'MESH' and o.data.materials and o.data.materials[0].name.startswith('espuma_n') and o.matrix_world.translation.z > 1.84]
    mundo('#5874BE', .95); H = halo((.02, 1.10, 1.42), .98, '#FFC24A', '#E8307A', .85)
    L = dict(clave=luz((-1.7, -1.9, 2.5), (.1, .25, 1.35), 92, .55, '#FFE6D2'), relleno=luz((1.9, -2.4, 1.1), (.1, .2, 1.2), 20, 1.6, '#6C92FF', sombra=False), contra=luz((1.35, 1.0, 2.15), (.1, .3, 1.3), 70, .5, '#FF5CA8'), contra2=luz((-1.5, .35, 2.3), (.1, .3, 1.3), 30, .5, '#FFB45E', sombra=False))
    L['clave'].data.specular_factor = .08
    su = [o for o in bpy.data.objects if o.type == 'MESH' and o.data.materials and not o.data.materials[0].name.startswith(('azul_n', 'corti_n', 'halo'))]; [solo(L[k], su) for k in ('contra', 'contra2')]; return n, pon, H, L
def pt1(D, w):
    """escena 1: Nico rojo, el corazon a mil, la barra subiendo"""
    global C; C = Cam(38, 3.2, yc=800); n, pon, H, L = _ducha2(); _estante(); ch = Champu(); mc = mat('corR', '#FF1E34', .35, emis=.50); bsd = next(q for q in mc.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); bsd.inputs['Base Color'].default_value = (.75, .01, .02, 1); co = corazon(mc, .23); lc = luz((.12, -.35, .95), (.12, .3, 1.), 0, .2, '#FF3048', sombra=False); solo(lc, [n.obj]); V = vapor(8, '#FFD9E6')
    def f(t):
        q = grito(t, 1.); pon(t, **q); en_mano(n, ch, t, r=(0, 5*np.sin(30*t), 24), gx=.7, gz=.4, ab=.10, an=.7, ceja=-6, sube=.9); ch.g.matrix_world = Matrix.Translation((0, 0, -.06))@ch.g.matrix_world; b = max(pulso(t % .42, 0, .16), .7*pulso(t % .42, .17, .14)); suelta(co, (.13, -.24, .985), (90, 0, 0), 1.+.32*b); co.rotation_euler = (np.pi/2, 0, 0); lc.data.energy = 2+6*b
        for s in (0, 1): echa(V[s::2], t, (.12+(-.40, .40)[s], .28, 1.34), 1.1, .5, 1.3)
        C.pon((-.09, -2.62+.10*E(t, 0, D), 1.34), (-.05, .3, 1.20), t, .004*b, foco=2.55)
    return f
def pt4(D, w):
    """escena 4: salon al atardecer, escribe la frase y se calma"""
    global C; C = Cam(40, 3.2, yc=800); _salon(); apaga_todo(); cine(); T = dict(psala='#6B469A', ssala='#8A4C66', azs='#4B348A', blanco_s='#C98BA6', cielos='#F0605A', copav='#3A2350', alfs='#43306E')
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or not o.data.materials: continue
        q = o.data.materials[0].name.split('|')[0]; q = 'copav' if q == 'copav2' else 'alfs' if q == 'alfs2' else next((k for k in ('psala', 'ssala') if q.startswith(k)), q)
        if q == 'copav': o.hide_render = True
        if q in T: liso(o, mat(q+'_t', T[q], .8, ruido=.05, escala=6, emis=.55 if q == 'cielos' else .0))
    mundo('#776BB8', .95); halo((-1.15, 3.05, 1.95), .95, '#FFC24A', '#F0407A', .9); sofa((0, .35, 0), '#2E6C8E', '#3C86A6'); n = nico(); piel_viva(n.obj, .10)
    me_ = mat('mesa_t', '#7A4630', .45, ruido=.12); caja((0, -.62, .50), (1.45, .52, .06), me_, None, .02); [caja((x, -.62+y, .24), (.06, .06, .48), me_, None, .01) for x in (-.62, .62) for y in (-.18, .18)]
    pa = vacio((-.06, -.66, .56)); pa.rotation_euler = (np.radians(38), 0, 0); caja((0, 0, .15), (.62, .02, .40), mat('papel_t', '#FFF1D8', .9, emis=.12), pa, .01); [caja((-.05+.03*i, -.013, .27-.085*i), (.42-.10*i, .004, .018), mat('tinta_t', '#2F5BD0', .8), pa, .002) for i in range(3)]; caja((0, .10, .06), (.5, .04, .12), me_, pa, .01); caja((0, -.80, .25), (1.36, .06, .40), mat('frente_t', '#2F7C93', .7), None, .03); bola((-.0, -.85, .27), .028, mat('laton', '#E2B04A', .3, metal=.7))
    la = vacio(); cil((0, 0, .15), .017, .26, mat('lapiz', '#FFC94D', .6), la); torno((0, 0, 0), [(.003, 0), (.017, .03)], mat('madera_e', '#C98F5A', .65, ruido=.12), la)
    ch = Champu()
    luz((-2.2, 1.6, 2.7), (0, 0, .95), 95, .6, '#FFA64A'); luz((-1.9, -2.4, 2.2), (0, -.1, 1.), 140, .7, '#FFE6CC'); luz((2.0, -2.4, 1.2), (0, 0, .9), 22, 1.6, '#5C86FF', sombra=False); luz((1.6, 1.5, 2.2), (0, 0, 1.), 70, .5, '#FF5CA8', sombra=False)
    def f(t):
        n.posa(pos=(0, .20, 0), **{**SOFA, 'pecho': (10, 0, 0)}, squash=resp(t), cab=(9, 2*np.sin(2*t), 4), manoD=(-.13+.03*np.sin(9*t), -.60, .74), dedD=(.35, -.8, -.3), palD=(.4, 0, -1), manoI=(.34, -.55, .64), dedI=(-.5, -.8, -.1), palI=(0, 0, -1), cara=c_(dict(smile=.35, w=.055, bz=.2, brol=4), 0, 0, gz=-.75, gx=-.1)); m = AS(n.mano('D', .10, .04)); suelta(la, tuple(m+(.03, -.04, -.05)), (-24, -14, 0)); ch.posa((.44, -.66, .53), (0, 0, -18), .95, gx=-.8, gz=.2, ab=.05, an=.7, ceja=8, sube=.4, lid=.25); C.pon((.10, -3.0+.10*E(t, 0, D), 1.30), (.02, .1, .96), t, foco=3.0)
    return f
