"""Tur: kaba yagan oyuncaklar. Gozlu kap; ustten parlak oyuncaklar gercek fizikle duser, kaba dolar/tasar.
Parametreler variants.rain_box(seed)'den gelir (renkler, sekiller, sayi, kamera, yercekimi)."""
import random

import bmesh
import bpy
from mathutils import Matrix

from scene3d import core
from scene3d.palette import COLORS

IW, ID, IH, TH = 2.6, 1.7, 1.05, 0.22          # kap ic olculeri + duvar kalinligi (m); K1: 0.14 -> 0.22
TOY_BOUNCE, TOY_FRICTION, TOY_DAMP = 0.2, 0.7, (0.15, 0.3)   # K1 testinde 0.45/0.5 -> oyuncaklar kaptan tasiyordu


def inside(p):
    """Nesne merkezi kabin icinde mi (doluluk olcusu; run.py meta'ya yazar).
    Alt sinir taban ustu + 5 cm: yerdeki oyuncak (merkez <= 0,23 m) sayilmaz (duzeltme 1'de sayiliyordu)."""
    return abs(p[0]) < IW / 2 and abs(p[1]) < ID / 2 and TH + 0.05 < p[2] < IH + TH + 0.15


def leaked(p):
    """Kap izdusumunde ama taban ustunde degil -> tabandan sizmis (teshis)."""
    return abs(p[0]) < IW / 2 and abs(p[1]) < ID / 2 and p[2] <= TH + 0.05


def _box(sc, hexcol):
    """Kap: 5 levha TEK ag nesnesinde, carpisma MESH (fon zemini gibi; calistigi dogrulandi).
    Eski hali (5 ayri kup + BOX sekli) hic carpismiyordu: oyuncaklar duvar ve tabandan geciyordu (K1 teshisi)."""
    mat = core.toy_material("kap", hexcol, rough=0.22, coat=0.6)
    walls = [((0, 0, TH / 2), (IW + 2 * TH, ID + 2 * TH, TH)),
             ((0, -(ID + TH) / 2, IH / 2 + TH / 2), (IW + 2 * TH, TH, IH)),
             ((0, (ID + TH) / 2, IH / 2 + TH / 2), (IW + 2 * TH, TH, IH)),
             ((-(IW + TH) / 2, 0, IH / 2 + TH / 2), (TH, ID, IH)),
             (((IW + TH) / 2, 0, IH / 2 + TH / 2), (TH, ID, IH))]
    bm = bmesh.new()
    for loc, dim in walls:
        bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation(loc) @ Matrix.Diagonal((*dim, 1.0)))
    me = bpy.data.meshes.new("kap")
    bm.to_mesh(me)
    bm.free()
    w = bpy.data.objects.new("kap", me)
    sc.collection.objects.link(w)
    bev = w.modifiers.new("bevel", "BEVEL")
    bev.width, bev.segments = 0.05, 3
    w.data.materials.append(mat)
    core.rigid(w, "PASSIVE", "MESH", bounce=0.3)
    white = core.toy_material("goz_beyaz", "#FFFFFF", rough=0.3, coat=0.3)
    black = core.toy_material("goz_bebek", "#1E1430", rough=0.15, coat=0.8)
    fy = -(ID / 2 + TH) - 0.02
    for sx in (-0.5, 0.5):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(sx, fy, 0.62), segments=32, ring_count=16)
        e = bpy.context.active_object
        e.scale = (1.0, 0.35, 1.25)
        e.data.materials.append(white)
        core.smooth(e)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(sx + 0.03, fy - 0.06, 0.58), segments=24,
                                             ring_count=12)
        p = bpy.context.active_object
        p.scale = (1.0, 0.4, 1.3)
        p.data.materials.append(black)
        core.smooth(p)


def _toy(shape, loc):
    if shape == "ball":
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.23, location=loc, segments=32, ring_count=16)
        return "SPHERE", True
    if shape == "ring":
        bpy.ops.mesh.primitive_torus_add(major_radius=0.27, minor_radius=0.11, location=loc, major_segments=40,
                                         minor_segments=16)
        return "CONVEX_HULL", True
    if shape == "disc":
        bpy.ops.mesh.primitive_cylinder_add(radius=0.24, depth=0.13, location=loc, vertices=40)
        return "CYLINDER", True
    bpy.ops.mesh.primitive_cube_add(size=0.34, location=loc)
    bev = bpy.context.active_object.modifiers.new("bevel", "BEVEL")
    bev.width, bev.segments = 0.05, 3
    return "BOX", False


def build(sc, params):
    rnd = random.Random(f"rain_box_layout:{params['seed']}")
    _box(sc, COLORS[params["box_color"]])
    mats = {c: core.toy_material(f"oyuncak_{c}", COLORS[c]) for c in params["toy_colors"]}
    objs, counts = [], {}
    for i in range(params["count"]):
        shape = params["shapes"][i % len(params["shapes"])]
        color = params["toy_colors"][(i // len(params["shapes"])) % len(params["toy_colors"])]
        loc = (rnd.uniform(-0.85, 0.85), rnd.uniform(-0.42, 0.42), 2.6 + i * 0.45)  # inis ~0,9-2,3 sn'ye yayilir
        col_shape, smooth = _toy(shape, loc)
        o = bpy.context.active_object
        o.name = f"{color}_{shape}_{i:02d}"
        o.rotation_euler = (rnd.uniform(0, 6.28), rnd.uniform(0, 6.28), rnd.uniform(0, 6.28))
        o.data.materials.append(mats[color])
        if smooth:
            core.smooth(o)
        core.rigid(o, "ACTIVE", col_shape, bounce=TOY_BOUNCE, friction=TOY_FRICTION, damp=TOY_DAMP)
        objs.append(o)
        counts[f"{color}_{shape}"] = counts.get(f"{color}_{shape}", 0) + 1
    return objs, {"toy_counts": counts}
