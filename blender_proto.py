"""
H17 Blender fizibilite testi (yalnizca GitHub Actions'ta calisir; yerelde Blender yok).
Kullanim: blender -b -P blender_proto.py -- --engine cycles|eevee --out out/cycles --frames 72 --budget 2700

Sahne (tamamen kodla, telifsiz): pembe-mor kavisli fon, gozlu sari oyuncak sandik, ustten yagan
parlak oyuncak nesneler (top, simit, disk, kup) gercek kati cisim fizigiyle sandiga dolar; kamera yavasca yaklasir.
Olcum: kare basi render suresi -> timing.json (15 sn acilis tahmini dahil).
"""
import json
import math
import os
import random
import sys
import time

import bmesh
import bpy

ARGV = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default):
    return ARGV[ARGV.index(name) + 1] if name in ARGV else default


ENGINE = arg("--engine", "cycles")
OUT = os.path.abspath(arg("--out", "out/" + ENGINE))
FRAMES = int(arg("--frames", "72"))
BUDGET = float(arg("--budget", "2700"))          # sn: asilirsa durur, o ana kadarki kareler kalir
RES = int(arg("--res", "1080"))                  # dikey cozunurluk (720 = hizli; sonra 1080'e buyutulur)
SAMPLES = int(arg("--samples", "48"))
os.makedirs(OUT, exist_ok=True)
rnd = random.Random(7)


def lin(hexstr):
    """sRGB hex -> dogrusal renk (Blender dugumleri dogrusal ister)."""
    h = hexstr.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (out[0], out[1], out[2], 1.0)


# ---------------- sahne ----------------
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.resolution_x, scene.render.resolution_y = RES * 16 // 9, RES
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, FRAMES
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "Standard"     # oyuncak renkleri doygun kalsin (AgX/Filmic soldurur)


def principled(name, color, rough=0.25, coat=0.5):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    b.inputs["Roughness"].default_value = rough
    for key in ("Coat Weight", "Clearcoat"):          # 4.x / 3.x adlari
        if key in b.inputs:
            b.inputs[key].default_value = coat
            break
    return m


def smooth(obj):
    for p in obj.data.polygons:
        p.use_smooth = True


def rigid(obj, kind, shape, bounce=0.35, friction=0.6):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    with bpy.context.temp_override(object=obj, active_object=obj, selected_objects=[obj]):
        bpy.ops.rigidbody.object_add(type=kind)
    obj.rigid_body.collision_shape = shape
    obj.rigid_body.restitution = bounce
    obj.rigid_body.friction = friction
    obj.select_set(False)


# fon: zeminden duvara kavisli (cyclorama), yukseklige gore pembe -> mor
def cyclorama():
    prof = [(-14.0, 0.0), (-4.0, 0.0), (2.0, 0.0)]
    for i in range(1, 12):
        a = -math.pi / 2 + (math.pi / 2) * i / 11
        prof.append((2.0 + 3.0 * math.cos(a), 3.0 + 3.0 * math.sin(a)))
    prof.append((5.0, 16.0))
    me = bpy.data.meshes.new("fon")
    bm = bmesh.new()
    rows = []
    for y, z in prof:
        rows.append((bm.verts.new((-18, y, z)), bm.verts.new((18, y, z))))
    for (a0, a1), (b0, b1) in zip(rows, rows[1:]):
        bm.faces.new((a0, a1, b1, b0))
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("fon", me)
    scene.collection.objects.link(ob)
    smooth(ob)
    m = bpy.data.materials.new("fon")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.65
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.0, lin("#FF9FE0")      # test 1'de acik ton + guclu isik beyaza patladi
    els[1].position, els[1].color = 0.42, lin("#7A3CFF")
    mid = els.new(0.12)
    mid.color = lin("#E85BD0")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    ob.data.materials.append(m)
    rigid(ob, "PASSIVE", "MESH", bounce=0.3, friction=0.8)


cyclorama()

# sandik: 5 duvar (yuvarlatilmis kenar), on yuzde gozler
YELLOW = principled("sari", lin("#FFC83A"), rough=0.22, coat=0.6)
IW, ID, IH, TH = 2.6, 1.7, 1.05, 0.14
walls = [((0, 0, TH / 2), (IW + 2 * TH, ID + 2 * TH, TH)),
         ((0, -(ID + TH) / 2, IH / 2 + TH / 2), (IW + 2 * TH, TH, IH)),
         ((0, (ID + TH) / 2, IH / 2 + TH / 2), (IW + 2 * TH, TH, IH)),
         ((-(IW + TH) / 2, 0, IH / 2 + TH / 2), (TH, ID, IH)),
         (((IW + TH) / 2, 0, IH / 2 + TH / 2), (TH, ID, IH))]
for i, (loc, dim) in enumerate(walls):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    w = bpy.context.active_object
    w.name = f"sandik_{i}"
    w.scale = dim
    bpy.ops.object.transform_apply(scale=True)
    bev = w.modifiers.new("bevel", "BEVEL")
    bev.width, bev.segments = 0.05, 3
    w.data.materials.append(YELLOW)
    rigid(w, "PASSIVE", "BOX", bounce=0.3)

WHITE = principled("beyaz", lin("#FFFFFF"), rough=0.3, coat=0.3)
BLACK = principled("siyah", lin("#1E1430"), rough=0.15, coat=0.8)
front_y = -(ID / 2 + TH) - 0.02
for sx in (-0.5, 0.5):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(sx, front_y, 0.62), segments=32, ring_count=16)
    e = bpy.context.active_object
    e.scale = (1.0, 0.35, 1.25)
    e.data.materials.append(WHITE)
    smooth(e)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(sx + 0.03, front_y - 0.06, 0.58), segments=24,
                                         ring_count=12)
    p = bpy.context.active_object
    p.scale = (1.0, 0.4, 1.3)
    p.data.materials.append(BLACK)
    smooth(p)

# yagan oyuncaklar
KINDS = [("top", "#FF3B4E"), ("simit", "#2F7BFF"), ("disk", "#22D06A"), ("kup", "#FF8A1F")]
MATS = {k: principled(k, lin(c), rough=0.2, coat=0.7) for k, c in KINDS}
for i in range(34):
    kind = KINDS[i % 4][0]
    loc = (rnd.uniform(-1.0, 1.0), rnd.uniform(-0.55, 0.55), 2.6 + i * 0.45)   # inis ~0,9-2,3 sn'ye yayilir
    if kind == "top":
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.23, location=loc, segments=32, ring_count=16)
        shape = "SPHERE"
    elif kind == "simit":
        bpy.ops.mesh.primitive_torus_add(major_radius=0.27, minor_radius=0.11, location=loc,
                                         major_segments=40, minor_segments=16)
        shape = "CONVEX_HULL"
    elif kind == "disk":
        bpy.ops.mesh.primitive_cylinder_add(radius=0.24, depth=0.13, location=loc, vertices=40)
        shape = "CYLINDER"
    else:
        bpy.ops.mesh.primitive_cube_add(size=0.34, location=loc)
        bev = bpy.context.active_object.modifiers.new("bevel", "BEVEL")
        bev.width, bev.segments = 0.05, 3
        shape = "BOX"
    o = bpy.context.active_object
    o.rotation_euler = (rnd.uniform(0, 6.28), rnd.uniform(0, 6.28), rnd.uniform(0, 6.28))
    o.data.materials.append(MATS[kind])
    if kind != "kup":
        smooth(o)
    rigid(o, "ACTIVE", shape, bounce=0.45, friction=0.5)

rbw = scene.rigidbody_world
rbw.point_cache.frame_start, rbw.point_cache.frame_end = 1, FRAMES
if hasattr(rbw, "substeps_per_frame"):
    rbw.substeps_per_frame = 10
rbw.solver_iterations = 20
scene.gravity = (0.0, 0.0, -7.0)                        # oyuncak hissi: biraz yavas dusus

# kamera: yavas yaklasma + hafif yanal kayma
target = bpy.data.objects.new("hedef", None)
target.location = (0, 0, 0.9)
scene.collection.objects.link(target)
cam = bpy.data.objects.new("kamera", bpy.data.cameras.new("kamera"))
cam.data.lens = 38
scene.collection.objects.link(cam)
scene.camera = cam
tr = cam.constraints.new("TRACK_TO")
tr.target = target
tr.track_axis, tr.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
cam.location = (0.8, -7.2, 3.6)                          # yakin plan: sandik kadrajin ~yarisi
cam.keyframe_insert("location", frame=1)
cam.location = (-0.3, -5.6, 2.8)
cam.keyframe_insert("location", frame=FRAMES)

# isiklar: yumusak ana + dolgu + arka kenar
def area(name, loc, energy, size):
    lt = bpy.data.lights.new(name, "AREA")
    lt.energy, lt.size = energy, size
    ob = bpy.data.objects.new(name, lt)
    ob.location = loc
    scene.collection.objects.link(ob)
    c = ob.constraints.new("TRACK_TO")
    c.target = target
    c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"


area("ana", (4.0, -4.5, 6.5), 950, 5.0)
area("dolgu", (-5.5, -3.5, 3.5), 380, 6.0)
area("kenar", (0.0, 4.0, 6.0), 380, 4.0)
world = bpy.data.worlds.new("dunya")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = lin("#B98CF0")
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.25
scene.world = world

# ---------------- motor ----------------
if ENGINE == "cycles":
    scene.render.engine = "CYCLES"
    cy = scene.cycles
    cy.device = "CPU"
    cy.samples = SAMPLES
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.05
    cy.use_denoising = True
    # denoiser listesi dinamik; test 2'de bos dondu (TypeError) -> secilemezse varsayilan kalir (CPU'da zaten OIDN)
    for attr, val in (("denoiser", "OPENIMAGEDENOISE"), ("denoising_prefilter", "FAST")):
        try:
            setattr(cy, attr, val)
        except (TypeError, AttributeError) as e:
            print(f"UYARI {attr}={val} secilemedi: {e}", flush=True)
    print(f"DENOISER {getattr(cy, 'denoiser', '?')} prefilter {getattr(cy, 'denoising_prefilter', '?')}", flush=True)
    cy.max_bounces, cy.diffuse_bounces, cy.glossy_bounces = 3, 1, 2
    cy.transmission_bounces = cy.volume_bounces = cy.transparent_max_bounces = 2
    cy.caustics_reflective = cy.caustics_refractive = False
    scene.render.use_persistent_data = True             # kareler arasi BVH/sahne yeniden yuklenmesin
else:
    engines = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = 32
    for attr, val in (("use_raytracing", True), ("use_gtao", True), ("use_soft_shadows", True)):
        if hasattr(scene.eevee, attr):
            setattr(scene.eevee, attr, val)

# ---------------- render + olcum ----------------
times = []
t_start = time.time()
for f in range(1, FRAMES + 1):
    scene.frame_set(f)                                   # sirali: fizik onbellegi kare kare ilerler
    scene.render.filepath = os.path.join(OUT, f"f_{f:04d}.png")
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    times.append(time.time() - t0)
    print(f"KARE {f}/{FRAMES} {times[-1]:.2f} sn", flush=True)
    if time.time() - t_start > BUDGET:
        print("BUTCE DOLDU, duruldu", flush=True)
        break

mean = sum(times) / len(times)
info = {
    "engine": scene.render.engine,
    "cozunurluk": f"{scene.render.resolution_x}x{scene.render.resolution_y}",
    "ornek": SAMPLES,
    "blender": bpy.app.version_string,
    "cpu": os.cpu_count(),
    "kare": len(times),
    "ilk_kare_sn": round(times[0], 2),
    "ort_kare_sn": round(sum(times[1:]) / max(1, len(times) - 1), 2) if len(times) > 1 else round(mean, 2),
    "en_uzun_sn": round(max(times), 2),
    "toplam_dk": round(sum(times) / 60, 1),
    "acilis_15sn_tahmin_dk": round(mean * 360 / 60, 1),
    "bolum_10dk_tahmin_sa": round(mean * 14400 / 3600, 1),
}
with open(os.path.join(OUT, "timing.json"), "w") as fh:
    json.dump(info, fh, indent=1)
print("OZET", json.dumps(info), flush=True)
