"""Reloj PRO en Blender (Cycles). Env: SEQ (carpeta PNG gameplay), OUT, FR (n cuadros), BAND r,g,b, CASE r,g,b, RIM1 r,g,b, RIM2 r,g,b,
STILLS=1,20,40 (solo esos cuadros), PCT resolucion %, SPP muestras. Uso: Blender -b -P watch_pro.py"""
import bpy, math, os
E = os.environ.get
rgb = lambda k, d: tuple(float(x) for x in E(k, d).split(','))
SEQ, OUT, FR = os.path.abspath(E('SEQ', 'seq')), os.path.abspath(E('OUT', 'r3d')), int(E('FR', '68'))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'
try:
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
    for d in p.devices: d.use = d.type == 'METAL'
    sc.cycles.device = 'GPU'
except Exception as ex: print('CPU', ex)
sc.cycles.samples = int(E('SPP', '48')); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.use_persistent_data = True; sc.cycles.adaptive_threshold = .04; sc.cycles.denoising_quality = E('DQ', 'HIGH')
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = int(E('PCT', '100'))
sc.render.fps = 30; sc.frame_start, sc.frame_end = int(E('F0', '1')), int(E('F1', str(FR))); sc.render.film_transparent = True
sc.view_settings.view_transform = 'Standard'; sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .35

def mat(name, col, metal=0., rough=.4, **k):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    for a, v in k.items():
        a = a.replace('_', ' ')
        if a in b.inputs: b.inputs[a].default_value = v
    return m
def noise_bump(m, scale, strength):
    nt = m.node_tree; n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = strength; bp.inputs['Distance'].default_value = .001
    c = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(c.outputs['Object'], n.inputs['Vector'])
    nt.links.new(n.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], nt.nodes['Principled BSDF'].inputs['Normal'])
root = bpy.data.objects.new('watch', None); sc.collection.objects.link(root)
def mesh(name, v, f, m, smooth=True, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    if uv:
        l = me.uv_layers.new()
        for lp in me.loops: l.data[lp.index].uv = uv[lp.vertex_index]
    for p in me.polygons: p.use_smooth = smooth
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m); o.parent = root; return o
def squircle(w, h, r, n=36):
    """rectangulo con esquinas de curvatura continua"""
    pts = []; ex = 2.35
    for cx, cy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n):
            a = math.radians(a0 + 90 * i / (n - 1)); c, s = math.cos(a), math.sin(a)
            x = math.copysign(abs(c) ** (2 / ex), c); y = math.copysign(abs(s) ** (2 / ex), s)
            pts.append((cx * (w / 2 - r) + r * x, cy * (h / 2 - r) + r * y))
    return pts
W, H, R = .44, .525, .150
def loft(name, prof, m, cap0=True, cap1=True):
    v, f = [], []; k = 0
    for z, ins in prof:
        q = squircle(W - 2 * ins, H - 2 * ins, max(.02, R - ins)); k = len(q); v += [(x, y, z) for x, y in q]
    for i in range(len(prof) - 1):
        for j in range(k): a, b = i * k + j, i * k + (j + 1) % k; f.append((a, b, b + k, a + k))
    if cap0: f.append(tuple(range(k - 1, -1, -1)))
    if cap1: f.append(tuple(range((len(prof) - 1) * k, len(prof) * k)))
    return mesh(name, v, f, m)
arc = lambda z0, z1, i0, i1, n, conv: [(z0 + (z1 - z0) * (math.sin(math.pi / 2 * t / n) if conv else t / n), i0 + (i1 - i0) * ((1 - math.cos(math.pi / 2 * t / n)) if conv else t / n)) for t in range(n + 1)]
case_m = mat('case', rgb('CASE', '0.42,0.41,0.40'), 1., .24); noise_bump(case_m, 900, .06)
glass_m = mat('glass', (.004, .004, .006), 0., .035, Coat_Weight=1., Coat_Roughness=.02, IOR=1.5)
band_m = mat('band', rgb('BAND', '0.006,0.035,0.20'), 0., .48, Sheen_Weight=.06); noise_bump(band_m, 420, .10)
dark_m = mat('dark', (.02, .02, .022), .6, .35); acc_m = mat('acc', rgb('ACC', '1.0,0.30,0.02'), 0., .4)
# caja: fondo redondeado, costado de barril y canto pulido
loft('case', [(-.074, .060), (-.070, .042), (-.060, .024), (-.044, .010), (-.022, .002), (0, 0), (.022, .002), (.036, .006), (.045, .011), (.0495, .0165), (.0505, .019)], case_m)
# cristal abovedado
loft('glass', [(.0485, .0200)] + [(.0505 + .0215 * math.sin(math.pi / 2 * t / 12), .0200 + .030 * (1 - math.cos(math.pi / 2 * t / 12))) for t in range(13)], glass_m, cap0=False)
# pantalla (esquinas redondeadas, borde fino)
sw, sh = .372, .372 * 496 / 416; q = squircle(sw, sh, .098); zs = .0723
sm = mat('screen', (0, 0, 0), 0., .06, Coat_Weight=.6, Coat_Roughness=.02); nt = sm.node_tree; tex = nt.nodes.new('ShaderNodeTexImage')
files = sorted(x for x in os.listdir(SEQ) if x.endswith('.png')); img = bpy.data.images.load(os.path.join(SEQ, files[0])); img.source = 'SEQUENCE'
tex.image = img; tex.image_user.frame_duration = len(files); tex.image_user.frame_start = 1; tex.image_user.use_auto_refresh = True
b = nt.nodes['Principled BSDF']; nt.links.new(tex.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.0
mesh('screen', [(x, y, zs) for x, y in q], [tuple(range(len(q)))], sm, False, [(x / sw + .5, y / sh + .5) for x, y in q])
# corona estriada + anillo de acento + boton lateral
def crown(x0, y, z, r, L, teeth=44):
    n = teeth * 4; prof = [(0, .80), (.10, .93), (.18, 1), (.80, 1), (.90, .95), (1., .84)]; v, f = [], []
    for t, s in prof:
        for i in range(n):
            a = 2 * math.pi * i / n; g = 1 - (.055 if (i % 4) in (0, 1) and .15 < t < .85 else 0); v.append((x0 + L * t, y + r * s * g * math.cos(a), z + r * s * g * math.sin(a)))
    for k in range(len(prof) - 1):
        for i in range(n): f.append((k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i))
    f.append(tuple(range((len(prof) - 1) * n, len(prof) * n))); return mesh('crown', v, f, case_m, False)
crown(W / 2 - .006, .098, .004, .0385, .034)
bpy.ops.mesh.primitive_torus_add(location=(W / 2 + .0283, .098, .004), rotation=(0, math.pi / 2, 0), major_radius=.0245, minor_radius=.0022, major_segments=64)
o = bpy.context.object; o.data.materials.append(acc_m); o.parent = root; bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_cube_add(location=(W / 2 - .001, -.085, .002)); o = bpy.context.object; o.scale = (.0055, .062, .0135); bpy.ops.object.transform_apply(scale=True, location=False)
md = o.modifiers.new('b', 'BEVEL'); md.width = .0052; md.segments = 6; o.data.materials.append(case_m); o.parent = root; bpy.ops.object.shade_smooth()
# correa: seccion redondeada que sigue la curva de la muneca
def band(sgn):
    n, k, v, f = 60, 28, [], []; Rb = .30
    for i in range(n + 1):
        t = i / n; th = math.radians(118) * t; y = H / 2 - .085 + .108 * min(1, t * 9) + Rb * math.sin(th); z = -.012 - Rb * 1.05 * (1 - math.cos(th)) - .012 * min(1, t * 8)
        w = (.352 - .034 * min(1, t * 2.2) ** .8) / 2; hh = .0155; ny, nz = math.sin(th), math.cos(th)
        for j in range(k):
            a = 2 * math.pi * j / k; c, s = math.cos(a), math.sin(a); x = w * math.copysign(abs(c) ** .28, c); u = hh * math.copysign(abs(s) ** .62, s)
            v.append((x, sgn * (y + u * ny), z + u * nz))
    for i in range(n):
        for j in range(k): a, b_ = i * k + j, i * k + (j + 1) % k; f.append((a, b_, b_ + k, a + k) if sgn > 0 else (a, a + k, b_ + k, b_))
    f.append(tuple(range(k))); o = mesh('band', v, f, band_m)
    if sgn < 0:  # orificios
        for h in range(5):
            th = math.radians(34 + 13 * h); y = H / 2 + .023 + Rb * math.sin(th); z = -.024 - Rb * 1.05 * (1 - math.cos(th)) + .0135 * math.cos(th)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, -(y + .0135 * math.sin(th)), z)); d = bpy.context.object; d.scale = (.0125, .0185, .004); d.rotation_euler = (th, 0, 0)
            d.data.materials.append(dark_m); d.parent = root; bpy.ops.object.shade_smooth()
band(1); band(-1)
# estudio: HDRI suave + softboxes largos (reflejos limpios) + contraluces de color
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; hdr = os.path.expanduser('~/Documents/Claude/Projects/ariagames/content/assets/hdri/studio_small_09_2k.hdr')
if os.path.exists(hdr):
    e = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(hdr); w.node_tree.links.new(e.outputs['Color'], w.node_tree.nodes['Background'].inputs['Color'])
w.node_tree.nodes['Background'].inputs['Strength'].default_value = .28
def area(loc, sx, sy, en, col=(1, 1, 1)):
    bpy.ops.object.light_add(type='AREA', location=loc); L = bpy.context.object; L.data.shape = 'RECTANGLE'; L.data.size = sx; L.data.size_y = sy; L.data.energy = en; L.data.color = col
    c = L.constraints.new('TRACK_TO'); c.target = root; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
area((-1.7, 1.5, 1.5), .35, 2.2, 20); area((1.9, .5, .9), .22, 2.0, 16)
area((-1.3, -1.1, -.7), .8, 1.6, 42, rgb('RIM1', '0.25,0.65,1.0')); area((1.3, 1.2, -.8), .8, 1.6, 48, rgb('RIM2', '0.72,0.35,1.0'))
bpy.ops.object.camera_add(location=(0, 0, 3.05)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 85; cam.data.sensor_width = 36
cam.data.dof.use_dof = True; cam.data.dof.focus_object = root; cam.data.dof.aperture_fstop = 1.6
# coreografia: perfil con corona -> frente -> entra en la pantalla
r = math.radians; k = FR / 68
for f, rot, loc in [(1, (-20, -58, 14), (-.02, -.02, .75)), (13, (-17, -36, 9), (0, -.01, .42)), (30, (-13, 14, -4), (0, 0, .30)), (50, (-7, 7, -2), (0, 0, .46)), (FR / k, (0, 0, 0), (0, 0, 1.98))]:
    root.rotation_euler = tuple(r(x) for x in rot); root.location = loc
    root.keyframe_insert('rotation_euler', frame=round(f * k)); root.keyframe_insert('location', frame=round(f * k))
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; os.makedirs(OUT, exist_ok=True)
st = E('STILLS')
if st:
    for n in st.split(','):
        sc.frame_set(int(n)); sc.render.filepath = os.path.join(OUT, f'still{int(n):03d}.png'); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, 'f'); bpy.ops.render.render(animation=True)
print('RENDER_OK')
