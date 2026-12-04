"""Tek sahne klibi uretir (Blender icinde):
blender -b --python-exit-code 1 -P scene3d/run.py -- --kind rain_box --seed 1 --seconds 3 --out out/x [--budget 2700]
Cikti: out/x/f_####.png + meta.json (parametreler, carpisma anlari, render suresi)."""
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
SECONDS = float(arg("--seconds", "3"))
OUT = os.path.abspath(arg("--out", f"out/{KIND}_{SEED}"))
BUDGET = float(arg("--budget", "2700"))
RES = int(arg("--res", "720"))
SAMPLES = int(arg("--samples", "16"))
FPS = 24
FRAMES = int(round(SECONDS * FPS))

params = variants.pick(KIND, SEED)
print("PARAM", json.dumps(params), flush=True)
sc = core.reset(FRAMES, FPS, RES)
bd = BACKDROPS[params["backdrop"]]
core.backdrop(sc, bd)
tgt = core.target(sc)
core.lights(sc, tgt, bd[1])
core.camera(sc, tgt, params["camera"], FRAMES)
kind_mod = importlib.import_module(f"scene3d.kinds.{KIND}")
objs, extra = kind_mod.build(sc, params)
core.physics(sc, FRAMES, params.get("gravity", 7.0))
core.cycles(sc, SAMPLES)

tracks = core.simulate(sc, objs, FRAMES)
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
    print(f"DOLULUK son {curve[-1][1]:.0%} egri {curve}", flush=True)

times = core.render(sc, OUT, FRAMES, BUDGET)
n = len(times)
meta = {
    "params": params,
    "extra": extra,
    "fps": FPS,
    "frames": FRAMES,
    "seconds": SECONDS,
    "resolution": f"{sc.render.resolution_x}x{sc.render.resolution_y}",
    "samples": SAMPLES,
    "events": hits,
    "fill": fill,
    "track_sample": {"frames": [i + 1 for i in samples], "pos": track_sample},
    "render": {
        "blender": bpy.app.version_string,
        "cpu": os.cpu_count(),
        "frames_done": n,
        "first_s": round(times[0], 2),
        "mean_s": round(sum(times[1:]) / max(1, n - 1), 2) if n > 1 else round(times[0], 2),
        "total_min": round(sum(times) / 60, 1),
    },
}
with open(os.path.join(OUT, "meta.json"), "w") as fh:
    json.dump(meta, fh, indent=1)
print("OZET", json.dumps(meta["render"]), flush=True)
