"""Tur: kule dizme + yikma. Renkli bloklar tek tek yukaridan suzulup ust uste dizilir (1, 2, 3 ... sayma), sonra
soldaki oluktan ucan agir top kulenin ortasina carpar, kule yikilir. Kavram: sayma + renkler + sebep-sonuc.
Yerlestirme: blok kinematik olarak kadraj ustunden hedefinin HOVER ustune yumusak iner (Bezier, sonda hiz 0),
2 kare bekler, sonra dinamik olur ve HOVER kadar duser (isinlanma yok, lessons A17; yuksekten dusurme kuleyi bozar)."""
import math
import random

from scene3d.palette import COLORS

BLOCK_SCALE = 1.25
BLOCK = 0.34 * BLOCK_SCALE          # blok kenari (core.toy "cube" 0,34 m)
TOWER_X = 1.0
HIGH = 4.5                          # bekleme: hedefin bu kadar ustu (kadraj disi, frame_check)
HOVER = 0.18                        # serbest birakma: hedefin bu kadar ustu
DESC = 14                           # inis suresi (kare; 9 karede blok kadraja 2-3 karede "isinlaniyordu")
BALL_SCALE = 1.3
BALL_R = 0.23 * BALL_SCALE
BALL_MASS = 3.0
CH_W, CH_H, CH_T = 0.8, 0.3, 0.06
# Oluk havada biter: top uctan ucup kuleye 2.-3. blok hizasinda (agirlik merkezi civari) carpar. Ilk tasarimda oluk
# zeminde bitiyordu; top yavaslayip en alt bloga carpti, kule tek parca kaydi, yikilmadi (run 49745071545).
GAP = 0.35                                  # oluk ucu ile top-kule temas noktasi arasi (x)
CH_END = (TOWER_X - BLOCK / 2 - BALL_R - GAP, 0.87)
CH_START = (CH_END[0] - 2.6, CH_END[1] + 1.1)   # oluk tabani (x, z): solda yuksek
BALL_WAIT_DX = 0.35                 # top, oluk basindan bu kadar ileride bekler
FIRST = 0.3                         # ilk blok inisinin basladigi an (sn)
# Son blok inisinin baslangicindan klip sonuna: inis 0,58 + bekleme 0,08 + hover dususu ve pay 0,5 + top yolu ~1,75
# (run 2ffdc51: birakma 3,67 -> carpma 5,29-5,42) + yikilma <= 2,0 (tohum 2 carpmadan 1,6 sn sonra hala dusuyordu)
# + 1,0 sn durgun sonuc ~= 6,0. Eski kural (klibin %35'i) 7 sn'de yikilmaya ~1,6 sn birakiyordu.
TAIL = 6.0
SETTLE = 0.01                       # m/kare (0,24 m/sn): bunun altinda blok "durdu" sayilir
TARGET = (-0.6, 0.0, 1.0)
CAM_SCALE = 1.35
CAM_LIFT = 0.6


def target_z(k):
    return BLOCK / 2 + k * BLOCK


def chute_floor_z(x):
    (x0, z0), (x1, z1) = CH_START, CH_END
    return z0 + (z1 - z0) * (x - x0) / (x1 - x0)


def ball_wait():
    x = CH_START[0] + BALL_WAIT_DX
    return (x, 0.0, chute_floor_z(x) + CH_T / 2 + BALL_R + 0.01)


def plan(n, seconds, fps=24):
    """Bloklar: inis baslangic karesi a, hover karesi b, dinamik kare b+2. Top: birakma karesi (son blok oturunca)."""
    end = max(FIRST + 0.3 * n, seconds - TAIL)
    starts = [FIRST + (end - FIRST) * i / max(1, n - 1) for i in range(n)]
    blocks = []
    for k, t in enumerate(starts):
        a = max(2, int(round(t * fps)) + 1)
        blocks.append({"k": k, "a": a, "b": a + DESC, "dyn": a + DESC + 2, "z": round(target_z(k), 4)})
    fall = math.sqrt(2 * HOVER / 6.0)                   # en yavas yercekimiyle hover dususu (sn)
    ball = blocks[-1]["dyn"] + int(math.ceil((fall + 0.25) * fps))
    return blocks, ball


def contact_x():
    """Top merkezinin kuleye degdigi x."""
    return TOWER_X - BLOCK / 2 - BALL_R


def metrics(tracks, params):
    """stacked: carpmadan hemen once tum bloklar hedefinde mi; fallen: son karede hedefinden yarim blok asagida
    olan blok sayisi; hit_t: carpma ani (sn)."""
    n = params["count"]
    names = sorted((k for k in tracks if "_cube_" in k), key=lambda s: int(s.rsplit("_", 1)[1]))   # kat sirasi
    ball = next(k for k in tracks if k.startswith("vurucu"))
    bx = [p[0] for p in tracks[ball]]
    hit = next((i for i, x in enumerate(bx) if x >= contact_x() - 0.03), None)
    chk = (hit - 1) if hit else len(bx) - 1
    stacked = sum(1 for k, nm in enumerate(names)
                  if abs(tracks[nm][chk][0] - TOWER_X) < 0.12 and abs(tracks[nm][chk][1]) < 0.12
                  and abs(tracks[nm][chk][2] - target_z(k)) < 0.08)
    fallen = sum(1 for k, nm in enumerate(names) if tracks[nm][-1][2] < target_z(k) - BLOCK / 2)
    moving = max(math.dist(tracks[nm][-1], tracks[nm][-2]) for nm in names)
    return {"count": n, "stacked": stacked, "fallen": fallen, "hit_t": round(hit / 24, 2) if hit else None,
            "end_move": round(moving, 4)}


def acceptable(m):
    """Kule carpmadan once eksiksiz dizili, top carpti, en az yarisi (>= 2) yikildi ve son karede bloklar durmus
    (son iki kare arasi en buyuk yer degistirme < SETTLE; 12-16 tohum 2: klip kule havadayken bitiyordu)."""
    return (m["stacked"] == m["count"] and m["hit_t"] is not None and m["fallen"] >= max(2, m["count"] // 2)
            and m.get("end_move", 0.0) < SETTLE)


def build(sc, params):
    from scene3d import core                      # bpy yalnizca Blender icinde
    rnd = random.Random(f"tower_topple_layout:{params['seed']}")
    core.chute(sc, "oluk", COLORS[params["ball_color"]], 0.0, CH_START, CH_END, CH_W, CH_H, CH_T, along="x")
    blocks, ball_rel = plan(params["count"], params["seconds"])
    objs = []
    for blk, c in zip(blocks, params["block_colors"]):
        k = blk["k"]
        rest = (TOWER_X + rnd.uniform(-0.01, 0.01), rnd.uniform(-0.01, 0.01), blk["z"])
        rot = (0.0, 0.0, rnd.uniform(-0.12, 0.12))
        o = core.toy("cube", (rest[0], rest[1], rest[2] + HIGH), f"{c}_cube_{k:02d}",
                     core.toy_material(f"blok_{c}", COLORS[c]), rot, scale=BLOCK_SCALE)
        o.rigid_body.kinematic = True
        o.keyframe_insert("rigid_body.kinematic", frame=1)
        o.keyframe_insert("rigid_body.kinematic", frame=blk["dyn"] - 1)
        o.rigid_body.kinematic = False
        o.keyframe_insert("rigid_body.kinematic", frame=blk["dyn"])
        for f, dz in ((1, HIGH), (blk["a"], HIGH), (blk["b"], HOVER), (blk["dyn"] - 1, HOVER)):
            o.location = (rest[0], rest[1], rest[2] + dz)
            o.keyframe_insert("location", frame=f)
        objs.append(o)
    bw = ball_wait()
    b = core.toy("ball", bw, "vurucu_top", core.toy_material("vurucu", COLORS[params["ball_color"]]), (0, 0, 0),
                 scale=BALL_SCALE, mass=BALL_MASS)
    b.rigid_body.kinematic = True
    b.keyframe_insert("rigid_body.kinematic", frame=1)
    b.keyframe_insert("rigid_body.kinematic", frame=ball_rel - 1)
    b.rigid_body.kinematic = False
    b.keyframe_insert("rigid_body.kinematic", frame=ball_rel)
    objs.append(b)
    return objs, {"blocks": blocks, "ball_release_frame": ball_rel, "tower_x": TOWER_X, "block": round(BLOCK, 3)}
