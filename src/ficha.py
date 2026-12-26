"""Hoja de modelo: frente, tres cuartos, perfil y expresiones."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import bpy, time, numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
from personaje import *; from mathutils import Vector
s = bpy.context.scene; s.render.engine = 'BLENDER_EEVEE'; s.eevee.taa_render_samples = 8; s.view_settings.view_transform = 'Khronos PBR Neutral'
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = hexc('#C9DCE8'); w.node_tree.nodes['Background'].inputs[1].default_value = .7
def luz(p, e, t, c):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = t; l.color = hexc(c)[:3]; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector((0, 0, .9))-Vector(p)).to_track_quat('-Z', 'Y').to_euler()
luz((-2, -3, 3), 170, 1.5, '#FFE9CF'); luz((3, -2, 1.5), 50, 3, '#CFE0FF'); luz((1.5, 3, 3), 150, 1, '#FFFFFF')
bpy.ops.mesh.primitive_plane_add(size=30); bpy.context.object.data.materials.append(mat('s', '#E9C98F', .9))
quien, salida = sys.argv[-2:]
c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); s.collection.objects.link(co); s.camera = co; c.lens = 55
EX = [dict(), dict(open=.13, w=.12, smile=1.1, bz=.5, low=.22), dict(open=.075, w=.05, smile=-.1, bz=1., pup=.75), dict(brol=-20, bz=.2, smile=-.9, w=.06, gx=.4), dict(lid=.45, smile=.25, bx=.04, w=.05, gx=-.8, bz=-.1), dict(lid=1, smile=1, open=.02, w=.1, bz=.3)]
if quien == 'nico':
    n = Humano(ribete='#DDE6EF'); vs = [dict(giro=0, cara=EX[0]), dict(giro=40, cara=EX[1], manoI=(.42, -.12, 1.22), dedI=(.2, 0, 1), palI=(0, -1, 0)), dict(giro=88, cara=EX[0]), dict(giro=15, cara=EX[2], manoI=(.30, -.08, 1.42), dedI=(-.8, 0, .5), palI=(-.4, .2, -1)), dict(giro=-20, cara=EX[3]), dict(giro=8, cara=EX[4])]; h = .85; dist = 4.6
else:
    n = Cerebrito(); vs = [dict(giro=0), dict(giro=40, cara=EX[1], manoI=(.38, -.05, .48)), dict(giro=88), dict(giro=15, cara=EX[2], manoD=(-.36, 0, .42), manoI=(.36, 0, .42)), dict(giro=-20, cara=EX[3]), dict(giro=8, cara=EX[4])]; h = .3; dist = 1.75
co.location = (0, -dist, h+.1); co.rotation_euler = (Vector((0, 0, h))-co.location).to_track_quat('-Z', 'Y').to_euler()
s.render.resolution_x = 480; s.render.resolution_y = 720
for i, p in enumerate(vs):
    t = time.time(); n.posa(**p); s.render.filepath = f'{salida}/{quien}{i}.png'; bpy.ops.render.render(write_still=True); print('T', time.time()-t)
