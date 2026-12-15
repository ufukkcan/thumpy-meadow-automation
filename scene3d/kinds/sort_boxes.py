"""Tur: renk siralama. Yan yana 3 gozlu renkli kap; oyuncaklar sirayla duser, her biri KENDI rengindeki kaba girer.
Kavram: renk eslestirme + sayma. Inis anlari onceden hesaplanir (muzik vurusuna hizalanabilir).
Birakma: her oyuncak kendi kabinin ustunde, kadraj disinda SABIT bir noktada HIC KIPIRDAMADAN bekler (kinematik),
T_i - dusus_suresi aninda serbest kalir. Bekleme noktalari: kap basi 2 sutun x 2 kat, oyuncak capindan genis aralik.
Gecmis: (1) T'ye gore yukseklik -> uzun klipte 170 m. (2) ust uste bekleme -> 9,9 m/sn. (3) uzak park + isinlanma ->
isinlanma hizi miras kaldi, oyuncaklar yuzlerce m/sn ile firladi (run 47298739383, lessons A17)."""
import random

from scene3d import core
from scene3d.palette import COLORS

IW, ID, IH, TH = 1.8, 1.4, 0.45, 0.2           # kap ic olculeri (m). IH 0,85 -> 0,45: oyuncaklar kenardan gorunsun
SPACING = 2.7                                   # kap merkezleri arasi (dis genislik 2,2 + 0,5 bosluk)
CAM_SCALE = 1.35                                # 3 kap kadraja sigsin
CAM_LIFT = 2.0                                  # dik bakis (30-34 derece): run 47321176579'da ~18 derece, ici gorunmuyordu
TARGET = (0.0, 0.0, 0.5)                        # kamera hedefi alcak: kaplar ortada, bekleyenler kadraj ustunde kalir
ABOVE_RIM = 0.5                                 # olcu: kap izdusumunde, kenarin bu kadar ustune kadar yigilan = icinde
LAND_H = TH + 0.35                              # inis yuksekligi (oyuncak merkezi, yaklasik)
FIRST_LAND = 1.2                                # ilk inis (sn): en dusuk bekleme katindan dusus suresinden buyuk
DROP_H = 3.8                                    # alt bekleme kati - inis (m): kadraj ustu
LEVEL = 0.8                                     # ust kat farki (m)
SPOTS = ((-0.45, 0.0), (0.45, 0.0))             # kap merkezine gore bekleme sutunlari (0,9 m > halka capi 0,76)
# kamera secimi variants.sort_boxes'ta: crane_down yok (yukaridan bakar -> bekleme noktalari gorunur)


def release_plan(order, times, g, fps=24):
    """Her oyuncak icin bekleme noktasi (dx, dy, z) ve birakma karesi (bpy'siz; yerelde test edilir).
    Kabin k. oyuncagi: sutun k%2, kat k//2. Ayni sutunda alt kattaki her zaman once birakilir (T sirali)."""
    seen = {}
    out = []
    for c, T in zip(order, times):
        k = seen.get(c, 0)
        seen[c] = k + 1
        dx, dy = SPOTS[k % len(SPOTS)]
        h = DROP_H + LEVEL * (k // len(SPOTS))
        rel = int(round((T - (2 * h / g) ** 0.5) * fps)) + 1
        out.append({"dx": dx, "dy": dy, "z": LAND_H + h, "release_frame": max(2, rel), "late": rel < 2})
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
            if abs(p[0] - x) < IW / 2 and abs(p[1]) < ID / 2 and TH + 0.05 < p[2] < IH + TH + ABOVE_RIM:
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


def acceptable(m):
    """On simulasyon elemesi (run.py): kaptan sekip disari ya da yanlis kaba dusen oyuncak varsa tohum reddedilir.
    12-15: alcak duvarla (IH 0,45) tohum 2'de 1 halka sekip disari cikti; fizik yerine tohum secimiyle cozulur."""
    return m["outside"] == 0 and m["wrong_box"] == 0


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
        loc = (xs[c] + r["dx"] + rnd.uniform(-0.05, 0.05), r["dy"] + rnd.uniform(-0.05, 0.05), r["z"])
        rot = (rnd.uniform(0, 6.28), rnd.uniform(0, 6.28), rnd.uniform(0, 6.28))
        o = core.toy(shape, loc, f"{c}_{shape}_{i:02d}", mats[c], rot)
        rf = r["release_frame"]                 # rf-1'e kadar kinematik (konum sabit, hiz 0), rf'de dinamik
        o.rigid_body.kinematic = True
        o.keyframe_insert("rigid_body.kinematic", frame=1)
        o.keyframe_insert("rigid_body.kinematic", frame=rf - 1)
        o.rigid_body.kinematic = False
        o.keyframe_insert("rigid_body.kinematic", frame=rf)
        objs.append(o)
        plan.append({"obj": o.name, "box": c, "land_t": T, "release_frame": rf, "late": r["late"]})
    return objs, {"drop_plan": plan, "box_x": xs}
