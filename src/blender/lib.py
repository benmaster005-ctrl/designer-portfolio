"""Boîte à outils Blender (bpy + Cycles) : volumes, matières, lumière, rendu."""
import bpy, math, os, sys
from mathutils import Vector
SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
Q = float(os.environ.get('Q', '1'))          # Q=0.4 pour un essai rapide

def neuf():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
    c.device = 'CPU'; c.samples = 64 if Q >= 1 else 32; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 8; c.transmission_bounces = 8; c.transparent_max_bounces = 12; c.caustics_refractive = False; c.caustics_reflective = False
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True
    return s

def lin(h, f=1):
    h = h.lstrip('#'); v = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) * f for x in v) + (1,)

def mat(nom, coul='#ffffff', rough=.5, metal=0, img=None, trans=0, ior=1.45, emis=0, coat=0, bump=0):
    m = bpy.data.materials.new(nom); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(coul); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Transmission Weight'].default_value = trans; b.inputs['IOR'].default_value = ior; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .12
    if img:
        t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img if os.path.isabs(img) else os.path.join(SRC, img), check_existing=True); t.interpolation = 'Cubic'; t.extension = 'EXTEND'
        if emis:
            b.inputs['Base Color'].default_value = (0, 0, 0, 1); l.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emis
        else: l.new(t.outputs[0], b.inputs['Base Color'])
    elif emis: b.inputs['Emission Color'].default_value = lin(coul); b.inputs['Emission Strength'].default_value = emis
    if bump:
        no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 220; bu = n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump; bu.inputs['Distance'].default_value = .002
        l.new(no.outputs[0], bu.inputs['Height']); l.new(bu.outputs[0], b.inputs['Normal'])
    return m

def objet(nom, verts, faces, m, uvs=None, lisse=True):
    me = bpy.data.meshes.new(nom); me.from_pydata(verts, [], faces); me.update()
    if uvs:
        u = me.uv_layers.new()
        for p in me.polygons:
            for li, vi in zip(p.loop_indices, p.vertices): u.data[li].uv = uvs[vi]
    o = bpy.data.objects.new(nom, me); bpy.context.collection.objects.link(o); me.materials.append(m)
    if lisse: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o

def tour(nom, profil, m, n=128):
    """Révolution d'un profil [(r, z), ...] autour de z."""
    v = [(r * math.sin(2*math.pi*i/n), -r * math.cos(2*math.pi*i/n), z) for r, z in profil for i in range(n)]
    f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(profil)-1) for i in range(n)]
    o = objet(nom, v, f, m)
    e = o.modifiers.new('e', 'EDGE_SPLIT'); e.split_angle = math.radians(42)
    return o

def arrondi(pts, r=.03, n=6):
    """Arrondit les angles d'un profil."""
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        a, b, c = map(Vector, (a, b, c)); u, w = a - b, c - b; d = min(r, u.length * .48, w.length * .48)
        if d < 1e-5: out.append(tuple(b)); continue
        p, q = b + u.normalized() * d, b + w.normalized() * d
        for i in range(n + 1): t = i / n; out.append(tuple((1-t)**2 * p + 2*t*(1-t) * b + t*t * q))
    return out + [pts[-1]]

def bandeau(nom, r, z0, z1, m, angle=360, n=160):
    """Étiquette enroulée, centrée face à la caméra (-y)."""
    a = math.radians(angle); v = []; uv = []
    for j, z in enumerate((z0, z1)):
        for i in range(n + 1):
            t = -a/2 + a*i/n; v.append((r*math.sin(t), -r*math.cos(t), z)); uv.append((i/n, j))
    return objet(nom, v, [(i, i+1, n+2+i, n+1+i) for i in range(n)], m, uv)

def boite(nom, dim, m, pos=(0, 0, 0), biseau=.02, rot=(0, 0, 0), seg=5):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos, rotation=rot); o = bpy.context.object; o.name = nom; o.scale = dim
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if biseau:
        b = o.modifiers.new('b', 'BEVEL'); b.width = biseau; b.segments = seg; b.limit_method = 'ANGLE'
        o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = True
    return o

def plan(nom, w, h, m, pos=(0, 0, 0), rot=(0, 0, 0), coin=0):
    """Plan texturé (w × h, dans xz, face à -y) ; coin = rayon des angles."""
    if coin:
        pts = []
        for cx, cz, a0 in ((w/2-coin, h/2-coin, 0), (-w/2+coin, h/2-coin, 90), (-w/2+coin, -h/2+coin, 180), (w/2-coin, -h/2+coin, 270)):
            pts += [(cx + coin*math.cos(math.radians(a0+k*9)), 0, cz + coin*math.sin(math.radians(a0+k*9))) for k in range(11)]
    else: pts = [(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)]
    o = objet(nom, pts, [tuple(range(len(pts)))], m, [(x/w+.5, z/h+.5) for x, _, z in pts], False)
    o.location = pos; o.rotation_euler = rot; return o

def groupe(objs, pos=(0, 0, 0), rot=(0, 0, 0), ech=1):
    e = bpy.data.objects.new('g', None); bpy.context.collection.objects.link(e)
    for o in objs:
        if o.parent is None: o.parent = e
    e.location = pos; e.rotation_euler = rot; e.scale = (ech,)*3; return e

def lampe(pos, cible, taille, watts, coul='#ffffff', taille_y=None):
    d = bpy.data.lights.new('l', 'AREA'); d.energy = watts; d.shape = 'RECTANGLE'; d.size = taille; d.size_y = taille_y or taille; d.color = lin(coul)[:3]
    o = bpy.data.objects.new('l', d); bpy.context.collection.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); return o

def ambiance(force=.6, coul='#ffffff'):
    b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = lin(coul); b.inputs[1].default_value = force

def studio(h=1, force=1):
    ambiance(.42); c = (0, 0, h*.5)
    lampe((-2.6*h, -2.2*h, 2.8*h), c, 2.2*h, 96*h*h*force); lampe((2.8*h, -1.2*h, 1.6*h), c, 1.6*h, 34*h*h*force); lampe((0, 2.4*h, 2.6*h), c, 2*h, 52*h*h*force)

def camera(pos, cible, focale=70, decal=(0, 0)):
    d = bpy.data.cameras.new('c'); d.lens = focale; d.shift_x, d.shift_y = decal; o = bpy.data.objects.new('c', d); bpy.context.collection.objects.link(o)
    o.location = pos; o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o; return o

def sol(coul=None, z=0, rough=.7):
    """coul=None : fond transparent, seule l'ombre portée est gardée."""
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, z)); o = bpy.context.object
    if coul: o.data.materials.append(mat('sol', coul, rough))
    else: o.is_shadow_catcher = True; bpy.context.scene.render.film_transparent = True
    return o

def rendre(nom, w, h, png=None):
    s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = int(w*Q), int(h*Q)
    png = s.render.film_transparent if png is None else png
    im = s.render.image_settings; im.file_format = 'PNG' if png else 'JPEG'; im.color_mode = 'RGBA' if png else 'RGB'; im.quality = 92
    s.render.filepath = os.path.join(SRC, 'rendus', nom + ('.png' if png else '.jpg')); bpy.ops.render.render(write_still=True)
    if png: adoucir(s.render.filepath)
    print('RENDU', nom, flush=True)

def adoucir(p):
    """Estompe l'ombre vers les bords de l'image pour qu'elle ne soit jamais coupée net."""
    import numpy as np; from PIL import Image
    a = np.asarray(Image.open(p).convert('RGBA')).astype(float); h, w = a.shape[:2]; al = a[..., 3] / 255
    y, x = np.mgrid[0:h, 0:w]; d = np.minimum(np.minimum(x, w-1-x) / (w*.3), (h-1-y) / (h*.14)); f = np.clip(d, 0, 1); f = f*f*(3-2*f)
    ombre = a[..., :3].max(2) < 14; m = np.where(ombre, f, 1); al = np.where(ombre, np.clip(al*1.06-.06, 0, 1)*m, al)
    a[..., 3] = al*255; Image.fromarray(a.astype('uint8')).save(p, optimize=True)

def lancer(scenes):
    voulu = sys.argv[1:]
    for n, f in scenes.items():
        if not voulu or n in voulu: neuf(); f()
