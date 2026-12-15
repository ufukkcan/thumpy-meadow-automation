"""Tur: rampadan havuza. Her renk icin bir oluk (rampa) + tepesinde ayni renkte top tupu + altinda gozlu yuvarlak havuz.
Toplar sirayla tupten oluga duser, yuvarlanir, kendi rengindeki havuza "plop" diye girer. Kavram: renk eslestirme + sayma.
Birakma sort_boxes gibi: her top tupun icinde SABIT bir katta kinematik bekler, zamani gelince serbest kalir
(isinlanma yok, lessons A17). Tup gorseldir (carpismasiz): bekleyenleri saklar, dusen top icinden gecer.
Hiz siniri: oluk sonu hizi ~4 m/sn ustunde top havuzun on duvarini asabilir -> on simulasyon elemesi (acceptable)."""
import math
import random

from scene3d.palette import COLORS

SPACING = 2.7                       # serit (oluk + havuz) merkezleri arasi, x (m)
POOL_Y, POOL_R, POOL_H, POOL_T = -0.6, 0.9, 0.45, 0.15     # havuz merkezi y, ic yaricap, ic yukseklik, duvar/taban
CH_W, CH_H, CH_T = 0.62, 0.26, 0.06                         # oluk ic genislik, kenar yuksekligi, kalinlik
CH_START = (3.2, 1.9)               # oluk tabani baslangic (y, z): arkada yuksek
CH_END = (0.1, 0.85)                # oluk tabani bitis (y, z): havuzun arka ic kenarinin ustu -> top ortaya duser
BALL_R = 0.23                       # core.toy("ball") yaricapi
TUBE_R = 0.32                       # tup ic yaricapi (gorsel)
WAIT_DY = 0.3                       # bekleme noktasi, oluk basindan bu kadar asagida (arka duvardan uzak)
WAIT_Z0, WAIT_STEP = 0.5, 0.55      # en alt bekleme: oluk tabaninin bu kadar ustu (top merkezi); katlar arasi
FIRST_RELEASE = 0.3                 # ilk birakma (sn)
CAM_SCALE = 1.45
CAM_LIFT = 1.6
TARGET = (0.0, 0.7, 0.6)
ABOVE_RIM = 0.5                     # olcu: havuz izdusumunde, kenarin bu kadar ustune kadar yigilan = icinde


def lane_x(colors):
    return {c: (i - (len(colors) - 1) / 2) * SPACING for i, c in enumerate(colors)}


def chute_floor_z(y):
    """Oluk tabaninin y'deki yuksekligi (dogrusal)."""
    (y0, z0), (y1, z1) = CH_START, CH_END
    return z0 + (z1 - z0) * (y - y0) / (y1 - y0)


def slope_deg():
    (y0, z0), (y1, z1) = CH_START, CH_END
    return math.degrees(math.atan2(z0 - z1, y0 - y1))


def drop_order(params):
    """round_robin (R,G,B,R,...) | runs (R,R,G,G,...) | shuffled (tohumlu)."""
    cols, k = params["lane_colors"], params["per_lane"]
    if params["order"] == "runs":
        return [c for c in cols for _ in range(k)]
    seq = [c for _ in range(k) for c in cols]
    if params["order"] == "shuffled":
        random.Random(f"ramp_order:{params['seed']}").shuffle(seq)
    return seq


def release_plan(order, seconds, fps=24):
    """Her top: serit rengi, bekleme kati (serit icindeki sira), birakma karesi. Ayni seritte alt kat once birakilir.
    Birakmalar FIRST_RELEASE .. klibin %40'i arasinda esit aralikli: dusus + yuvarlanma ~2,2 sn, son top klip bitmeden
    havuzda dursun (6 sn klipte son birakma 2,4 sn -> varis ~4,6 sn)."""
    n = len(order)
    end = max(FIRST_RELEASE + 0.5, seconds * 0.4)
    times = [FIRST_RELEASE] if n == 1 else [FIRST_RELEASE + (end - FIRST_RELEASE) * i / (n - 1) for i in range(n)]
    seen, out = {}, []
    for c, t in zip(order, times):
        k = seen.get(c, 0)
        seen[c] = k + 1
        out.append({"lane": c, "level": k, "release_frame": max(2, int(round(t * fps)) + 1), "t": round(t, 3)})
    return out


def wait_pos(x, level):
    y = CH_START[0] - WAIT_DY
    return (x, y, chute_floor_z(y) + BALL_R + WAIT_Z0 + WAIT_STEP * level)


def exit_speed(level, g):
    """Kaba tahmin (yerel kontrol icin): duse carpma hizinin egim boyunca kalan payi + yuvarlanan kure enerjisi.
    v_slope0 = v_dusus * sin(egim) (dik bilesen sekmeyle sonumlenir); sonra v^2 = v0^2 + 10/7 g dh."""
    a = math.radians(slope_deg())
    drop = WAIT_Z0 + WAIT_STEP * level
    v0 = math.sqrt(2 * g * drop) * math.sin(a)
    y = CH_START[0] - WAIT_DY
    dh = chute_floor_z(y) - CH_END[1]
    return math.sqrt(v0 * v0 + 10.0 / 7.0 * g * dh)


def flight(v, g):
    """Oluk sonundan cikan topun havuzdaki ilk temasi: ('taban'|'on_duvar'|'disari', y, z). Surtunmesiz atis."""
    a = math.radians(slope_deg())
    vy, vz = -v * math.cos(a), -v * math.sin(a)
    y, z = CH_END[0], CH_END[1] + BALL_R          # top merkezi
    front = POOL_Y - POOL_R + BALL_R               # merkezin on duvara degdigi y
    floor = POOL_T + BALL_R
    rim = POOL_T + POOL_H                          # duvar ustu (ic)
    dt = 0.002
    while True:
        y += vy * dt
        vz -= g * dt
        z += vz * dt
        if z <= floor:
            return ("taban", round(y, 2), round(z, 2))
        if y <= front:
            return ("on_duvar" if z - BALL_R * 0.5 < rim else "disari", round(y, 2), round(z, 2))


def inside_pool(p, x):
    return (math.hypot(p[0] - x, p[1] - POOL_Y) < POOL_R and POOL_T * 0.5 < p[2] < POOL_T + POOL_H + ABOVE_RIM)


def metrics(tracks, params):
    """Son karede: kendi havuzunda / baska havuzda / disarida."""
    xs = lane_x(params["lane_colors"])
    own = wrong = out = 0
    for name, pts in tracks.items():
        p = pts[-1]
        b = next((c for c, x in xs.items() if inside_pool(p, x)), None)
        if b is None:
            out += 1
        elif b == name.split("_")[0]:
            own += 1
        else:
            wrong += 1
    n = max(1, own + wrong + out)
    return {"sorted_ratio": round(own / n, 3), "own": own, "wrong_box": wrong, "outside": out}


def acceptable(m):
    return m["outside"] == 0 and m["wrong_box"] == 0


def build(sc, params):
    from scene3d import core                      # bpy yalnizca Blender icinde (yerel testler bpy'siz calisir)
    rnd = random.Random(f"ramp_pool_layout:{params['seed']}")
    xs = lane_x(params["lane_colors"])
    for c in params["lane_colors"]:
        x = xs[c]
        core.open_tub(sc, f"havuz_{c}", COLORS[c], (x, POOL_Y), POOL_R, POOL_H, POOL_T, eye_scale=0.75)
        core.chute(sc, f"oluk_{c}", COLORS[c], x, CH_START, CH_END, CH_W, CH_H, CH_T)
        y = CH_START[0] - WAIT_DY
        zb = chute_floor_z(y) + BALL_R + WAIT_Z0 - BALL_R - 0.08          # tupun alt agzi: en alt topun hemen alti
        core.tube(sc, f"tup_{c}", COLORS[c], (x, y), TUBE_R, zb, zb + 4.5)   # ust ucu her kamerada kadraj disi (frame_check)
    mats = {c: core.toy_material(f"top_{c}", COLORS[c]) for c in params["lane_colors"]}
    objs, plan = [], []
    for i, r in enumerate(release_plan(drop_order(params), params["seconds"])):
        c = r["lane"]
        x, y, z = wait_pos(xs[c], r["level"])
        o = core.toy("ball", (x + rnd.uniform(-0.02, 0.02), y, z), f"{c}_ball_{i:02d}", mats[c], (0, 0, 0))
        rf = r["release_frame"]                   # rf-1'e kadar kinematik (sabit), rf'de dinamik
        o.rigid_body.kinematic = True
        o.keyframe_insert("rigid_body.kinematic", frame=1)
        o.keyframe_insert("rigid_body.kinematic", frame=rf - 1)
        o.rigid_body.kinematic = False
        o.keyframe_insert("rigid_body.kinematic", frame=rf)
        objs.append(o)
        plan.append({"obj": o.name, "lane": c, "level": r["level"], "release_frame": rf})
    return objs, {"release_plan": plan, "lane_x": xs, "slope_deg": round(slope_deg(), 1)}
