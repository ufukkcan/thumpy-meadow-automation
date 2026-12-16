"""Ortak 3B sahne cercevesi (Blender icinde calisir). Tum turler bunu kullanir:
reset -> fon/isik/kamera -> tur nesneleri -> simulate (konum kaydi) -> render (sure olcumu).
Render ayari H17 test 2'den: 720p, 16 ornek + OIDN, kalici veri (~22,7 sn/kare, 4 CPU)."""
import math
import os
import time

import bmesh
import bpy

from scene3d.palette import lin


# ---------------- sahne ----------------
def reset(frames, fps=24, res=720):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = res * 16 // 9, res
    sc.render.resolution_percentage = 100
    sc.render.fps = fps
    sc.frame_start, sc.frame_end = 1, frames
    sc.render.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "Standard"       # oyuncak renkleri doygun (AgX/Filmic soldurur)
    return sc


def cycles(sc, samples=16):
    sc.render.engine = "CYCLES"
    cy = sc.cycles
    cy.device = "CPU"
    cy.samples = samples
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.05
    cy.use_denoising = True
    for attr, val in (("denoiser", "OPENIMAGEDENOISE"), ("denoising_prefilter", "FAST")):
        try:                                            # dinamik enum; bazen bos doner (lessons A15)
            setattr(cy, attr, val)
        except (TypeError, AttributeError) as e:
            print(f"UYARI {attr}={val} secilemedi: {e}", flush=True)
    cy.max_bounces, cy.diffuse_bounces, cy.glossy_bounces = 3, 1, 2
    cy.transmission_bounces = cy.volume_bounces = cy.transparent_max_bounces = 2
    cy.caustics_reflective = cy.caustics_refractive = False
    sc.render.use_persistent_data = True
    print(f"DENOISER {getattr(cy, 'denoiser', '?')}", flush=True)


def toy_material(name, hexcol, rough=0.2, coat=0.7):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(hexcol)
    b.inputs["Roughness"].default_value = rough
    for key in ("Coat Weight", "Clearcoat"):
        if key in b.inputs:
            b.inputs[key].default_value = coat
            break
    return m


def smooth(obj):
    for p in obj.data.polygons:
        p.use_smooth = True


def rigid(obj, kind, shape, bounce=0.35, friction=0.6, damp=None):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    with bpy.context.temp_override(object=obj, active_object=obj, selected_objects=[obj]):
        bpy.ops.rigidbody.object_add(type=kind)
    rb = obj.rigid_body
    rb.collision_shape = shape
    rb.restitution = bounce
    rb.friction = friction
    if damp:                                            # (dogrusal, acisal) sonumleme: yigin icinde firlamayi azaltir
        rb.linear_damping, rb.angular_damping = damp
    obj.select_set(False)


def physics(sc, frames, gravity=7.0):
    rbw = sc.rigidbody_world
    rbw.point_cache.frame_start, rbw.point_cache.frame_end = 1, frames
    if hasattr(rbw, "substeps_per_frame"):
        rbw.substeps_per_frame = 20                     # K1: 10 -> 20 (ince duvardan gecmeye karsi)
    rbw.solver_iterations = 30
    sc.gravity = (0.0, 0.0, -gravity)


def backdrop(sc, colors):
    """Kavisli fon (zemin -> duvar), yukseklige gore 3 renkli gecis; pasif carpisma yuzeyi."""
    prof = [(-14.0, 0.0), (-4.0, 0.0), (2.0, 0.0)]
    for i in range(1, 12):
        a = -math.pi / 2 + (math.pi / 2) * i / 11
        prof.append((2.0 + 3.0 * math.cos(a), 3.0 + 3.0 * math.sin(a)))
    prof.append((5.0, 16.0))
    me = bpy.data.meshes.new("fon")
    bm = bmesh.new()
    rows = [(bm.verts.new((-18, y, z)), bm.verts.new((18, y, z))) for y, z in prof]
    for (a0, a1), (b0, b1) in zip(rows, rows[1:]):
        bm.faces.new((a0, a1, b1, b0))
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("fon", me)
    sc.collection.objects.link(ob)
    smooth(ob)
    m = bpy.data.materials.new("fon")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.65
    tc, sep, ramp = (nt.nodes.new(t) for t in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB"))
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.0, lin(colors[0])
    els[1].position, els[1].color = 0.42, lin(colors[2])
    els.new(0.12).color = lin(colors[1])
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    ob.data.materials.append(m)
    rigid(ob, "PASSIVE", "MESH", bounce=0.3, friction=0.8)
    return ob


def open_box(sc, name, hexcol, center, iw, idp, ih, th, eye_scale=1.0):
    """Gozlu acik kap: TEK PARCA kabuk (dis kutunun ust yuzu acik 5 yuzu + Solidify iceri + Bevel) -> kosede
    birlesim cizgisi yok (K3: 5 ayri levha kosede ust uste binip cizgi veriyordu). Carpisma MESH + mesh_source FINAL
    (kalinlik dahil; K1: ayri kup + BOX hic carpismadi, lessons A16).
    center: (x, y) taban merkezi; iw/idp/ih ic olculer, th duvar kalinligi (m). Dis: iw+2th x idp+2th x ih+th."""
    cx, cy = center
    hx, hy, hz = iw / 2 + th, idp / 2 + th, ih + th
    bm = bmesh.new()
    v = {(sx, sy, sz): bm.verts.new((cx + sx * hx, cy + sy * hy, sz * hz))
         for sx in (-1, 1) for sy in (-1, 1) for sz in (0, 1)}
    # yuz normalleri DISA bakar (sira saat yonunun tersi, disaridan bakinca); Solidify offset -1 -> kalinlik iceri
    for quad in (((-1, -1, 0), (-1, 1, 0), (1, 1, 0), (1, -1, 0)),       # taban (-z)
                 ((-1, -1, 0), (1, -1, 0), (1, -1, 1), (-1, -1, 1)),     # on (-y)
                 ((1, 1, 0), (-1, 1, 0), (-1, 1, 1), (1, 1, 1)),         # arka (+y)
                 ((-1, 1, 0), (-1, -1, 0), (-1, -1, 1), (-1, 1, 1)),     # sol (-x)
                 ((1, -1, 0), (1, 1, 0), (1, 1, 1), (1, -1, 1))):        # sag (+x)
        bm.faces.new([v[k] for k in quad])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    w = bpy.data.objects.new(name, me)
    sc.collection.objects.link(w)
    sol = w.modifiers.new("kalinlik", "SOLIDIFY")
    sol.thickness, sol.offset, sol.use_even_offset, sol.use_rim = th, -1.0, True, True
    bev = w.modifiers.new("bevel", "BEVEL")
    bev.width, bev.segments = 0.05, 3
    bev.limit_method = "ANGLE"
    w.data.materials.append(toy_material(name, hexcol, rough=0.22, coat=0.6))
    rigid(w, "PASSIVE", "MESH", bounce=0.3)
    w.rigid_body.mesh_source = "FINAL"                  # carpisma kalin kabuga gore (Solidify dahil)
    # gozler (K1 kabinda: yaricap 0,2, x +-0,5, z = yuksekligin ~%49'u)
    eyes(cx, cy - (idp / 2 + th) - 0.02, 0.49 * (ih + th), eye_scale)
    return w


def _shell(sc, name, bm, hexcol, th, offset, bevel=0.05, collide=True, round_shade=True):
    """bmesh yuzeyinden kalin kabuk nesnesi (Solidify + Bevel); collide: pasif MESH carpisma (FINAL, kalinlik dahil)."""
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    w = bpy.data.objects.new(name, me)
    sc.collection.objects.link(w)
    sol = w.modifiers.new("kalinlik", "SOLIDIFY")
    sol.thickness, sol.offset, sol.use_even_offset, sol.use_rim = th, offset, True, True
    if bevel:
        bev = w.modifiers.new("bevel", "BEVEL")
        bev.width, bev.segments = bevel, 3
        bev.limit_method = "ANGLE"
    if round_shade:                                     # yuvarlak yuzey (havuz, tup); duz oluk duz golgelenir
        smooth(w)
    w.data.materials.append(toy_material(name, hexcol, rough=0.22, coat=0.6))
    if collide:
        rigid(w, "PASSIVE", "MESH", bounce=0.3)
        w.rigid_body.mesh_source = "FINAL"
    return w


def open_tub(sc, name, hexcol, center, r, ih, th, eye_scale=1.0, segments=48):
    """Gozlu acik yuvarlak havuz: ustu acik silindir (yan + taban) tek parca kabuk, kalinlik iceri.
    center (x, y) taban merkezi; r ic yaricap, ih ic yukseklik, th duvar/taban kalinligi."""
    cx, cy = center
    ro, h = r + th, ih + th
    bm = bmesh.new()
    bot = [bm.verts.new((cx + ro * math.cos(2 * math.pi * i / segments), cy + ro * math.sin(2 * math.pi * i / segments),
                         0.0)) for i in range(segments)]
    top = [bm.verts.new((v.co.x, v.co.y, h)) for v in bot]
    for i in range(segments):
        j = (i + 1) % segments
        bm.faces.new((bot[i], bot[j], top[j], top[i]))   # disa bakan (saat yonu tersi, disaridan)
    bm.faces.new(list(reversed(bot)))                     # taban, normal -z
    w = _shell(sc, name, bm, hexcol, th, -1.0, bevel=0.04)
    eyes(cx, lambda dx: cy - math.sqrt(ro * ro - dx * dx) - 0.02, 0.49 * h, eye_scale)   # egri yuzeye otursun
    return w


def chute(sc, name, hexcol, x, start, end, w, h, th, along="y"):
    """Oluk (rampa): U kesitli egik kanal, basinda arka duvar. start/end: taban (uzunluk ekseni, z); w ic genislik,
    h kenar. along: uzunluk ekseni "y" (ramp_pool: arkadan one) ya da "x" (tower_topple: soldan saga); x: yanal konum.
    Kenarlar dusey; kalinlik ortalanmis (offset 0) -> yuz yonu onemsiz. Pasif MESH carpisma."""
    (y0, z0), (y1, z1) = start, end
    hw = w / 2
    bm = bmesh.new()

    def v(lat, lng, z):
        return bm.verts.new((lat, lng, z) if along == "y" else (lng, lat, z))

    def row(y, z):
        return [v(x - hw, y, z + h), v(x - hw, y, z), v(x + hw, y, z), v(x + hw, y, z + h)]

    a, b = row(y0, z0), row(y1, z1)
    for k in range(3):                                    # sol kenar, taban, sag kenar
        bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    bm.faces.new((a[0], a[1], a[2], a[3]))                # arka duvar (top geriye kacmasin)
    return _shell(sc, name, bm, hexcol, th, 0.0, bevel=0.02, round_shade=False)


def tube(sc, name, hexcol, center, r, z0, z1, segments=40):
    """Gorsel top tupu (carpismasiz, ustu ve alti acik): bekleyen toplari saklar, birakilan top icinden duser."""
    cx, cy = center
    bm = bmesh.new()
    lo = [bm.verts.new((cx + r * math.cos(2 * math.pi * i / segments), cy + r * math.sin(2 * math.pi * i / segments),
                        z0)) for i in range(segments)]
    hi = [bm.verts.new((v.co.x, v.co.y, z1)) for v in lo]
    for i in range(segments):
        j = (i + 1) % segments
        bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    return _shell(sc, name, bm, hexcol, 0.06, 1.0, bevel=0.0, collide=False)


def eyes(cx, fy, ez, k=1.0):
    """Kap/havuz on yuzune iki goz (beyaz + bebek). fy: on yuzun y'si ya da f(dx) -> y (yuvarlak havuz), ez: goz z."""
    white = bpy.data.materials.get("goz_beyaz") or toy_material("goz_beyaz", "#FFFFFF", rough=0.3, coat=0.3)
    black = bpy.data.materials.get("goz_bebek") or toy_material("goz_bebek", "#1E1430", rough=0.15, coat=0.8)
    for sx in (-0.5 * k, 0.5 * k):
        if callable(fy):                                # egri yuzey: konum + yuzeye teget donus (z ekseni)
            y, ang = fy(sx), math.atan((fy(sx + 1e-3) - fy(sx - 1e-3)) / 2e-3)
        else:
            y, ang = fy, 0.0
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2 * k, location=(cx + sx, y, ez), segments=32, ring_count=16)
        e = bpy.context.active_object
        e.scale = (1.0, 0.35, 1.25)
        e.rotation_euler = (0.0, 0.0, ang)
        e.data.materials.append(white)
        smooth(e)
        px, py = 0.03 * k, -0.06 * k                   # bebek: goz merkezine gore (donuse uyar)
        bpy.ops.mesh.primitive_uv_sphere_add(
            radius=0.1 * k, segments=24, ring_count=12,
            location=(cx + sx + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang),
                      ez - 0.04 * k))
        p = bpy.context.active_object
        p.scale = (1.0, 0.4, 1.3)
        p.rotation_euler = (0.0, 0.0, ang)
        p.data.materials.append(black)
        smooth(p)


TOY_BOUNCE, TOY_FRICTION, TOY_DAMP = 0.2, 0.7, (0.15, 0.3)   # K1: 0.45/0.5 ile kaptan tasiyordu


def toy(shape, loc, name, mat, rot, scale=1.0, mass=1.0):
    """Parlak oyuncak (top / halka / disk / kup) + aktif kati cisim. scale: boyut carpani (tower_topple bloklari,
    vurucu top); mass: kg (vurucu top agir)."""
    if shape == "ball":
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.23, location=loc, segments=32, ring_count=16)
        col, sm = "SPHERE", True
    elif shape == "ring":
        bpy.ops.mesh.primitive_torus_add(major_radius=0.27, minor_radius=0.11, location=loc, major_segments=40,
                                         minor_segments=16)
        col, sm = "CONVEX_HULL", True
    elif shape == "disc":
        bpy.ops.mesh.primitive_cylinder_add(radius=0.24, depth=0.13, location=loc, vertices=40)
        col, sm = "CYLINDER", True
    else:
        bpy.ops.mesh.primitive_cube_add(size=0.34, location=loc)
        bev = bpy.context.active_object.modifiers.new("bevel", "BEVEL")
        bev.width, bev.segments = 0.05, 3
        col, sm = "BOX", False
    o = bpy.context.active_object
    o.name = name
    o.rotation_euler = rot
    o.data.materials.append(mat)
    if sm:
        smooth(o)
    if scale != 1.0:
        o.scale = (scale, scale, scale)
    rigid(o, "ACTIVE", col, bounce=TOY_BOUNCE, friction=TOY_FRICTION, damp=TOY_DAMP)
    o.rigid_body.mass = mass
    return o


def target(sc, loc=(0, 0, 0.9)):
    t = bpy.data.objects.new("hedef", None)
    t.location = loc
    sc.collection.objects.link(t)
    return t


def _track(ob, tgt):
    c = ob.constraints.new("TRACK_TO")
    c.target = tgt
    c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"


def lights(sc, tgt, world_hex):
    for name, loc, energy, size in (("ana", (4.0, -4.5, 6.5), 950, 5.0), ("dolgu", (-5.5, -3.5, 3.5), 380, 6.0),
                                    ("kenar", (0.0, 4.0, 6.0), 380, 4.0)):
        lt = bpy.data.lights.new(name, "AREA")
        lt.energy, lt.size = energy, size
        ob = bpy.data.objects.new(name, lt)
        ob.location = loc
        sc.collection.objects.link(ob)
        _track(ob, tgt)
    w = bpy.data.worlds.new("dunya")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs["Color"].default_value = lin(world_hex)
    w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.25
    sc.world = w


# kamera yollari: (baslangic, bitis) hedefe gore konum; hepsi yakin plan (kap kadrajin ~yarisi)
CAMS = {
    "dolly_in": ((0.8, -7.2, 3.6), (-0.3, -5.6, 2.8)),
    "orbit_left": ((3.2, -6.4, 3.2), (-1.6, -6.2, 3.0)),
    "orbit_right": ((-3.2, -6.4, 3.2), (1.6, -6.2, 3.0)),
    "crane_down": ((0.0, -6.0, 5.6), (0.4, -6.4, 2.6)),
}


def cam_points(t, path, scale=1.0, lift=0.0):
    """(baslangic, bitis) kamera konumu (bpy'siz; yerelde test edilir). t: hedef (x, y, z).
    scale: hedefe uzaklik carpani (genis sahne > 1). lift: ek yukseklik (m) -> daha dik bakis (kabin ici gorunur)."""
    return tuple(tuple(t[k] + (p[k] - t[k]) * scale + (lift if k == 2 else 0.0) for k in range(3)) for p in CAMS[path])


def camera(sc, tgt, path, frames, lens=38, scale=1.0, lift=0.0):
    cam = bpy.data.objects.new("kamera", bpy.data.cameras.new("kamera"))
    cam.data.lens = lens
    sc.collection.objects.link(cam)
    sc.camera = cam
    _track(cam, tgt)
    a, b = cam_points(tuple(tgt.location), path, scale, lift)
    cam.location = a
    cam.keyframe_insert("location", frame=1)
    cam.location = b
    cam.keyframe_insert("location", frame=frames)
    return cam


# ---------------- simulasyon + render ----------------
def simulate(sc, objs, frames):
    """Fizigi bastan sona ilerletir (onbellek dolar) ve her nesnenin konumunu kaydeder -> events.impacts."""
    tracks = {o.name: [] for o in objs}
    for f in range(1, frames + 1):
        sc.frame_set(f)
        for o in objs:
            p = o.matrix_world.translation
            tracks[o.name].append((p.x, p.y, p.z))
    return tracks


def render(sc, out_dir, frames, budget):
    os.makedirs(out_dir, exist_ok=True)
    times, t_start = [], time.time()
    for f in range(1, frames + 1):
        sc.frame_set(f)
        sc.render.filepath = os.path.join(out_dir, f"f_{f:04d}.png")
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        times.append(time.time() - t0)
        print(f"KARE {f}/{frames} {times[-1]:.2f} sn", flush=True)
        if time.time() - t_start > budget:
            print("BUTCE DOLDU, duruldu", flush=True)
            break
    return times
