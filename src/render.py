"""render.py <plano> <carpeta> <ancho> <alto> <muestras> <paso> [t1,t2,... | parte/partes]   (se puede cortar y reanudar)"""
import sys, os, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from video import CFG, PLANOS; PL = __import__(CFG.get('modulo', 'planos')); from util import *
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
pid, out, W, H, spp, paso = a[0], a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]); sel = a[6] if len(a) > 6 else '0/1'; os.makedirs(out, exist_ok=True); FPS = CFG.get('fps', 30)
J = json.load(open(PLANOS)) if os.path.exists(PLANOS) else {'planos': [], 'palabras': []}
p = next((q for q in J['planos'] if q['id'] == pid), dict(inicio=0, fin=dict(peli=1.9, fotos=4).get(pid, 2.4), f0=0, f1=dict(peli=57, fotos=4).get(pid, 72))); D = p['fin']-p['inicio']
def w(s, d=.5):
    for q in J['palabras']:
        if p['inicio']-.05 <= q['ini'] < p['fin'] and s in q['txt'].lower(): return q['ini']-p['inicio']
    return D*d
bpy_ = bpy; limpio(); S = bpy.context.scene; S.render.engine = 'BLENDER_EEVEE'; S.eevee.taa_render_samples = spp; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = .15
S.render.resolution_x = W; S.render.resolution_y = H; S.render.use_persistent_data = True; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGB'; S.render.image_settings.compression = 25
fn = getattr(PL, pid if pid in ('peli', 'fotos') else 'p'+pid)(D, w)
n = p['f1']-p['f0']
if CFG.get('rayos'): PL.rayos(spp)
if '/' in sel: i, k = map(int, sel.split('/')); lista = [(f, f/FPS) for f in range(0, n, paso)]; lista = lista[i::k]
elif sel[0] == 'x': lista = [(int(float(x)*1000), float(x)*D) for x in sel[1:].split(',')]
else: lista = [(int(float(x)*FPS), float(x)) for x in sel.split(',')]
if pid == 'fotos': lista = [(i, i) for i in range(4)]
for f, t in lista:
    r = os.path.join(out, f'{pid}_{f:04d}.png' if pid != 'fotos' else f'f{f}.png')
    if os.path.exists(r): continue
    T = time.time(); fn(t); S.render.filepath = r+'.tmp.png'; B_ = getattr(PL, 'ZONA', {}).get(pid) if 'x' not in sel else None
    if B_:      # camara fija: solo se calcula la zona que se mueve y se pega sobre el fondo del primer fotograma
        from PIL import Image; fo = os.path.join(out, f'{pid}_fondo.png'); x0, y0, x1, y1 = [int(round(q*k)) for q, k in zip(B_, (W/1080, H/1920)*2)]
        if not os.path.exists(fo): S.render.use_border = False; S.render.filepath = fo+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(fo+'.tmp.png', fo); S.render.filepath = r+'.tmp.png'
        S.render.use_border = S.render.use_crop_to_border = True; S.render.border_min_x, S.render.border_max_x, S.render.border_min_y, S.render.border_max_y = x0/W, x1/W, 1-y1/H, 1-y0/H
        bpy.ops.render.render(write_still=True); a = Image.open(fo).convert('RGB'); z = Image.open(r+'.tmp.png').convert('RGB'); assert abs(z.width-(x1-x0)) < 3, z.size; g = max(4, W//60); m = Image.new('L', z.size, 0); m.paste(255, (g, g, z.width-g, z.height-g)); from PIL import ImageFilter; a.paste(z, (x0, y0), m.filter(ImageFilter.GaussianBlur(g/3))); a.save(r+'.tmp.png', compress_level=3)
    else: bpy.ops.render.render(write_still=True)
    os.replace(r+'.tmp.png', r); print('FOTOGRAMA', pid, f, round(time.time()-T, 1), flush=True)
os._exit(0)   # evita el cierre lento de bpy
