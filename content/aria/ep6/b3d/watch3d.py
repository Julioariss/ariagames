import bpy, math, os
D = os.path.dirname(os.path.abspath(__file__))
SEQ = os.path.join(D, 'seq')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
    try:
        sc.render.engine = eng; break
    except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = 30; sc.frame_start, sc.frame_end = 1, 135
sc.view_settings.view_transform = 'Standard'

def mat(name, col, metal=0.0, rough=0.4):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    return m

def box(name, size, loc, m, bev=0.05, seg=10):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(scale=True)
    md = o.modifiers.new('bev', 'BEVEL'); md.width = bev; md.segments = seg; md.limit_method = 'NONE'
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

root = bpy.data.objects.new('watch', None); sc.collection.objects.link(root)
body_m = mat('body', (0.96, 0.78, 0.80), 1.0, 0.22)
band_m = mat('band', (0.62, 0.42, 0.85), 0.0, 0.55)
glass_m = mat('glass', (0.01, 0.01, 0.015), 0.0, 0.05)
parts = [box('body', (0.44, 0.53, 0.12), (0, 0, 0), body_m, 0.09, 14),
         box('glass', (0.40, 0.49, 0.01), (0, 0, 0.061), glass_m, 0.07, 14),
         box('band_t', (0.34, 0.42, 0.06), (0, 0.44, -0.025), band_m, 0.03, 8),
         box('band_b', (0.34, 0.42, 0.06), (0, -0.44, -0.025), band_m, 0.03, 8)]
bpy.ops.mesh.primitive_cylinder_add(radius=0.035, depth=0.05, location=(0.235, 0.08, 0), rotation=(0, math.pi / 2, 0))
cr = bpy.context.object; cr.data.materials.append(body_m); parts.append(cr)
# pantalla con el gameplay real (secuencia de imágenes)
bpy.ops.mesh.primitive_plane_add(location=(0, 0, 0.0668)); scr = bpy.context.object
scr.scale = (0.355 / 2, 0.425 / 2, 1); bpy.ops.object.transform_apply(scale=True)
sm = bpy.data.materials.new('screen'); sm.use_nodes = True; nt = sm.node_tree
for n in list(nt.nodes): nt.nodes.remove(n)
out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission'); tex = nt.nodes.new('ShaderNodeTexImage')
files = sorted(f for f in os.listdir(SEQ) if f.endswith('.png'))
img = bpy.data.images.load(os.path.join(SEQ, files[0])); img.source = 'SEQUENCE'
tex.image = img; tex.image_user.frame_duration = len(files); tex.image_user.frame_start = 1
tex.image_user.use_auto_refresh = True; tex.image_user.use_cyclic = True
nt.links.new(tex.outputs['Color'], em.inputs['Color']); em.inputs['Strength'].default_value = 1.15
nt.links.new(em.outputs['Emission'], out.inputs['Surface']); scr.data.materials.append(sm); parts.append(scr)
for p in parts: p.parent = root
# fondo pastel y luces suaves
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.10, 0.18, 0.45, 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.55
for loc, e, s in [((1.5, 1.2, 2.2), 70, 2.5), ((-1.8, -0.6, 1.5), 35, 3.0), ((0, -2, -0.5), 20, 2.0)]:
    bpy.ops.object.light_add(type='AREA', location=loc); L = bpy.context.object
    L.data.energy = e; L.data.size = s
    c = L.constraints.new('TRACK_TO'); c.target = root
bpy.ops.object.camera_add(location=(0, 0, 3.7)); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 70
# animación: entra girando y queda de frente, flotando suave
root.rotation_euler = (math.radians(-25), math.radians(-55), math.radians(12)); root.location = (0, -0.15, -0.3)
root.keyframe_insert('rotation_euler', frame=1); root.keyframe_insert('location', frame=1)
root.rotation_euler = (math.radians(-8), 0, math.radians(-4)); root.location = (0, 0.05, 0)
root.keyframe_insert('rotation_euler', frame=70); root.keyframe_insert('location', frame=70)
root.rotation_euler = (math.radians(-4), math.radians(6), math.radians(-2)); root.location = (0, 0.08, 0.05)
root.keyframe_insert('rotation_euler', frame=135); root.keyframe_insert('location', frame=135)
sc.render.image_settings.file_format = 'PNG'
sc.render.filepath = os.path.join(D, 'r3d', 'f')
bpy.ops.render.render(animation=True)
print('RENDER_OK')
