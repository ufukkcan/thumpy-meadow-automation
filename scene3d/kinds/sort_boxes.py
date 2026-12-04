"""Tur: renk siralama. Yan yana 3 gozlu renkli kap; oyuncaklar sirayla duser, her biri KENDI rengindeki kaba girer.
Kavram: renk eslestirme + sayma. Inis anlari onceden hesaplanir (muzik vurusuna hizalanabilir).
Birakma: oyuncak kadraj ustunde sabit yukseklikte HAREKETSIZ bekler (kinematik), T_i - dusus_suresi aninda
serbest kalir -> her inis ayni hizda (~7,5 m/sn). (T'ye gore yukseklik secmek uzun klipte 170 m'den dusus demekti.)"""
import random

from scene3d import core
from scene3d.palette import COLORS

IW, ID, IH, TH = 1.8, 1.4, 0.85, 0.2           # kap ic olculeri (m)
SPACING = 2.7                                   # kap merkezleri arasi (dis genislik 2,2 + 0,5 bosluk)
CAM_SCALE = 1.35                                # 3 kap kadraja sigsin
LAND_H = TH + 0.35                              # inis yuksekligi (oyuncak merkezi, yaklasik)
FIRST_LAND = 0.6                                # ilk inis (sn)
DROP_H = 3.8                                    # birakma yuksekligi - inis (m): kadraj ustu
PARK = (0.0, 40.0, 30.0)                        # bekleme yeri: kadraj disi, uzak (kinematik, kimseye carpmaz)
# kamera secimi variants.sort_boxes'ta: crane_down yok (yukaridan bakar -> birakma noktasi gorunur)


def release_plan(order, times, g, fps=24):
    """Her oyuncak icin birakma z'si ve karesi (bpy'siz; yerelde test edilir).
    Erken inenler (T < DROP_H dusus suresi): t=0'da havada, z = LAND_H + g*T^2/2, birakma yok.
    Digerleri: PARK'ta bekler, birakma karesinden bir once DROP_H'ye isinlanir -> hepsi ayni hizla iner.
    (Ust uste beklemek ust siradakileri daha yuksekten dusuruyordu: 9,9 m/sn, yerel testte yakalandi.)"""
    out = []
    for T in times:
        h_free = 0.5 * g * T * T                # t=0'dan serbest dusse T aninda inecegi yukseklik
        rel_frame = int(round((T - (2 * DROP_H / g) ** 0.5) * fps)) + 1 if h_free > DROP_H else 1
        if rel_frame <= 1:
            out.append({"z": LAND_H + min(h_free, DROP_H), "release_frame": None})
        else:
            out.append({"z": LAND_H + DROP_H, "release_frame": rel_frame})
    return out


def box_x(colors):
    return {c: (i - (len(colors) - 1) / 2) * SPACING for i, c in enumerate(colors)}


def land_times(n, seconds):
    """n inis ani, FIRST_LAND .. klibin %75'i arasinda esit aralikli."""
    end = max(FIRST_LAND + 0.4, seconds * 0.75)
    if n == 1:
        return [FIRST_LAND]
    return [round(FIRST_LAND + (end - FIRST_LAND) * i / (n - 1), 4) for i in range(n)]


def drop_order(params):
    """Hangi oyuncak hangi siraya: round_robin (R,G,B,R,...) | runs (R,R,R,G,...) | shuffled (tohumlu)."""
    cols, k = params["box_colors"], params["per_box"]
    if params["order"] == "runs":
        return [c for c in cols for _ in range(k)]
    seq = [c for _ in range(k) for c in cols]
    if params["order"] == "shuffled":
        random.Random(f"sort_order:{params['seed']}").shuffle(seq)
    return seq


def _color_of(name):
    return name.split("_")[0]


def metrics(tracks, params):
    """Son karede: kendi kabinda / baska kapta / disarida sayilari."""
    xs = box_x(params["box_colors"])

    def which_box(p):
        for c, x in xs.items():
            if abs(p[0] - x) < IW / 2 and abs(p[1]) < ID / 2 and TH + 0.05 < p[2] < IH + TH + 0.15:
                return c
        return None

    own = wrong = out = 0
    for name, pts in tracks.items():
        b = which_box(pts[-1])
        if b is None:
            out += 1
        elif b == _color_of(name):
            own += 1
        else:
            wrong += 1
    n = max(1, own + wrong + out)
    return {"sorted_ratio": round(own / n, 3), "own": own, "wrong_box": wrong, "outside": out}


def build(sc, params):
    rnd = random.Random(f"sort_boxes_layout:{params['seed']}")
    xs = box_x(params["box_colors"])
    for c in params["box_colors"]:
        core.open_box(sc, f"kap_{c}", COLORS[c], (xs[c], 0), IW, ID, IH, TH, eye_scale=0.75)
    mats = {c: core.toy_material(f"oyuncak_{c}", COLORS[c]) for c in params["box_colors"]}
    order = drop_order(params)
    times = land_times(len(order), params["seconds"])
    rel = release_plan(order, times, params["gravity"])
    objs, plan = [], []
    for i, (c, T, r) in enumerate(zip(order, times, rel)):
        shape = params["shapes"][i % len(params["shapes"])]
        loc = (xs[c] + rnd.uniform(-0.35, 0.35), rnd.uniform(-0.25, 0.25), r["z"])
        rot = (rnd.uniform(0, 6.28), rnd.uniform(0, 6.28), rnd.uniform(0, 6.28))
        o = core.toy(shape, loc, f"{c}_{shape}_{i:02d}", mats[c], rot)
        rf = r["release_frame"]
        if rf:                                  # PARK'ta bekle -> rf-1'de birakma noktasi -> rf'de dinamik
            o.rigid_body.kinematic = True
            o.keyframe_insert("rigid_body.kinematic", frame=1)
            o.keyframe_insert("rigid_body.kinematic", frame=rf - 1)
            o.rigid_body.kinematic = False
            o.keyframe_insert("rigid_body.kinematic", frame=rf)
            if rf >= 3:
                o.location = (PARK[0] + i * 1.5, PARK[1], PARK[2])
                o.keyframe_insert("location", frame=1)
                o.keyframe_insert("location", frame=rf - 2)
            o.location = loc
            o.keyframe_insert("location", frame=rf - 1)
            for fc in o.animation_data.action.fcurves:   # isinlanma: ara degerleme yok (kayma = hiz aktarimi)
                for kp in fc.keyframe_points:
                    kp.interpolation = "CONSTANT"
        objs.append(o)
        plan.append({"obj": o.name, "box": c, "land_t": T, "release_frame": r["release_frame"]})
    return objs, {"drop_plan": plan, "box_x": xs}
