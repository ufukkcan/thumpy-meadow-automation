"""Tek sahne klibi uretir (Blender icinde):
blender -b --python-exit-code 1 -P scene3d/run.py -- --kind rain_box --seed 1 [--seconds 3] --out out/x [--budget 2700]
    [--retries 8] [--strict]
Tur acceptable() tanimliyorsa once render'siz simulasyonla aday tohumlar elenir (seed_used meta'da); --strict ile
hicbiri kabul edilmezse render yapilmaz (meta.accepted false). --seconds yoksa turun dogal suresi (variants.SECONDS).
Cikti: out/x/f_####.png + meta.json (parametreler, kullanilan tohum, eleme, carpisma anlari, render suresi)."""
import importlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import bpy  # noqa: E402

from scene3d import core, events, variants  # noqa: E402
from scene3d.palette import BACKDROPS  # noqa: E402

ARGV = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default):
    return ARGV[ARGV.index(name) + 1] if name in ARGV else default


KIND = arg("--kind", "rain_box")
SEED = int(arg("--seed", "1"))
SECONDS_ARG = arg("--seconds", None)               # verilmezse turun dogal suresi (variants.SECONDS, tohumdan)
OUT = os.path.abspath(arg("--out", f"out/{KIND}_{SEED}"))
BUDGET = float(arg("--budget", "2700"))
RES = int(arg("--res", "720"))
SAMPLES = int(arg("--samples", "16"))
FPS = 24

RETRIES = int(arg("--retries", "8"))             # on simulasyon elemesi: kabul edilmezse sonraki aday tohum
STRIDE = 100000                                  # aday tohum adimi; kutuphane tohumlari 1,2,3... ile cakismasin
STRICT = "--strict" in ARGV                      # kutuphane: hicbir aday kabul edilmezse render YOK (saat bosa gitmez)
kind_mod = importlib.import_module(f"scene3d.kinds.{KIND}")


def prepare(seed):
    """Sahneyi kurar ve fizigi render'siz simule eder (saniyeler surer). Doner: sc, params, objs, extra, tracks.
    Kare sayisi adaya gore degisebilir (sure tohumdan) -> global FRAMES burada kurulur."""
    global FRAMES
    params = variants.pick(KIND, seed)
    if SECONDS_ARG is not None:
        params["seconds"] = float(SECONDS_ARG)   # elle verilen sure (test) dogal sureyi ezer
    FRAMES = int(round(params["seconds"] * FPS))
    print("PARAM", json.dumps(params), flush=True)
    sc = core.reset(FRAMES, FPS, RES)
    bd = BACKDROPS[params["backdrop"]]
    core.backdrop(sc, bd)
    tgt = core.target(sc, getattr(kind_mod, "TARGET", (0, 0, 0.9)))
    core.lights(sc, tgt, bd[1])
    core.camera(sc, tgt, params["camera"], FRAMES, scale=getattr(kind_mod, "CAM_SCALE", 1.0),
                lift=getattr(kind_mod, "CAM_LIFT", 0.0))
    objs, extra = kind_mod.build(sc, params)
    core.physics(sc, FRAMES, params.get("gravity", 7.0))
    core.cycles(sc, SAMPLES)
    rbw_objs = sc.rigidbody_world.collection.objects
    print("FIZIK dunya", len(rbw_objs), "pasif",
          [(o.name, o.rigid_body.collision_shape) for o in rbw_objs if o.rigid_body.type == "PASSIVE"], flush=True)
    return sc, params, objs, extra, core.simulate(sc, objs, FRAMES)


# aday tohumlar: istenen, sonra +STRIDE, +2*STRIDE ... Fizik belirlenimli -> ayni istek hep ayni kullanilan tohumu
# verir. (12-17'ye kadar adim 1000'di: sort_boxes 4 -> 1004; 1000. kutuphane tohumunda cakisirdi.)
screen = []
for k in range(RETRIES + 1):
    cand = SEED + STRIDE * k
    sc, params, objs, extra, tracks = prepare(cand)
    if not hasattr(kind_mod, "acceptable"):
        break
    m = kind_mod.metrics(tracks, params)
    ok = kind_mod.acceptable(m)
    screen.append({"seed": cand, "ok": ok, "metrics": m})
    print(f"ELEME tohum {cand} {'KABUL' if ok else 'RED'} {json.dumps(m)}", flush=True)
    if ok:
        break
else:
    print(f"UYARI: {RETRIES + 1} aday tohumun hicbiri kabul edilmedi;",
          "render YOK (--strict)" if STRICT else "sonuncusu render ediliyor", flush=True)
accepted = (not screen) or screen[-1]["ok"]
hits = events.impacts(tracks, FPS)
print(f"CARPISMA {len(hits)} ilk {hits[0]['t'] if hits else '-'} sn", flush=True)

# teshis: 6 karede bir konum + (tur destekliyorsa) kap doluluk orani
STEP = 6
samples = list(range(0, FRAMES, STEP)) + ([FRAMES - 1] if (FRAMES - 1) % STEP else [])
track_sample = {k: [[round(c, 3) for c in v[i]] for i in samples] for k, v in tracks.items()}
fill = None
if hasattr(kind_mod, "inside"):
    curve = [(round(i / FPS, 2), round(sum(kind_mod.inside(v[i]) for v in tracks.values()) / len(tracks), 3))
             for i in samples]
    fill = {"final_inside_ratio": curve[-1][1], "curve": curve}
    if hasattr(kind_mod, "leaked"):
        fill["final_leaked"] = sum(kind_mod.leaked(v[-1]) for v in tracks.values())
    print(f"DOLULUK son {curve[-1][1]:.0%} sizan {fill.get('final_leaked')} egri {curve}", flush=True)
kind_metrics = kind_mod.metrics(tracks, params) if hasattr(kind_mod, "metrics") else None
if kind_metrics:
    print("OLCU", json.dumps(kind_metrics), flush=True)

os.makedirs(OUT, exist_ok=True)
times = core.render(sc, OUT, FRAMES, BUDGET) if (accepted or not STRICT) else []
n = len(times)
meta = {
    "params": params,
    "seed_requested": SEED,
    "seed_used": params["seed"],
    "accepted": accepted,
    "screen": screen,
    "extra": extra,
    "fps": FPS,
    "frames": FRAMES,
    "seconds": params["seconds"],
    "resolution": f"{sc.render.resolution_x}x{sc.render.resolution_y}",
    "samples": SAMPLES,
    "events": hits,
    "fill": fill,
    "metrics": kind_metrics,
    "track_sample": {"frames": [i + 1 for i in samples], "pos": track_sample},
    "render": {
        "blender": bpy.app.version_string,
        "cpu": os.cpu_count(),
        "frames_done": n,
        "first_s": round(times[0], 2) if n else None,
        "mean_s": round(sum(times[1:]) / max(1, n - 1), 2) if n > 1 else (round(times[0], 2) if n else None),
        "total_min": round(sum(times) / 60, 1),
    },
}
with open(os.path.join(OUT, "meta.json"), "w") as fh:
    json.dump(meta, fh, indent=1)
print("OZET", json.dumps(meta["render"]), flush=True)
