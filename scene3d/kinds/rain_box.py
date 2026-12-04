"""Tur: kaba yagan oyuncaklar. Gozlu kap; ustten parlak oyuncaklar gercek fizikle duser, kaba dolar.
Parametreler variants.rain_box(seed)'den gelir (renkler, sekiller, sayi, kamera, yercekimi).
K1 olcumu (run 47289655813): doluluk %100 / %82, sizan 0."""
import random

from scene3d import core
from scene3d.palette import COLORS

IW, ID, IH, TH = 2.6, 1.7, 1.05, 0.22          # kap ic olculeri + duvar kalinligi (m)


def inside(p):
    """Nesne merkezi kabin icinde mi (doluluk olcusu; run.py meta'ya yazar).
    Alt sinir taban ustu + 5 cm: yerdeki oyuncak (merkez <= 0,23 m) sayilmaz."""
    return abs(p[0]) < IW / 2 and abs(p[1]) < ID / 2 and TH + 0.05 < p[2] < IH + TH + 0.15


def leaked(p):
    """Kap izdusumunde ama taban ustunde degil -> tabandan sizmis (teshis)."""
    return abs(p[0]) < IW / 2 and abs(p[1]) < ID / 2 and p[2] <= TH + 0.05


def build(sc, params):
    rnd = random.Random(f"rain_box_layout:{params['seed']}")
    core.open_box(sc, "kap", COLORS[params["box_color"]], (0, 0), IW, ID, IH, TH)
    mats = {c: core.toy_material(f"oyuncak_{c}", COLORS[c]) for c in params["toy_colors"]}
    objs, counts = [], {}
    for i in range(params["count"]):
        shape = params["shapes"][i % len(params["shapes"])]
        color = params["toy_colors"][(i // len(params["shapes"])) % len(params["toy_colors"])]
        loc = (rnd.uniform(-0.85, 0.85), rnd.uniform(-0.42, 0.42), 2.6 + i * 0.45)  # inis ~0,9-2,3 sn'ye yayilir
        rot = (rnd.uniform(0, 6.28), rnd.uniform(0, 6.28), rnd.uniform(0, 6.28))
        objs.append(core.toy(shape, loc, f"{color}_{shape}_{i:02d}", mats[color], rot))
        counts[f"{color}_{shape}"] = counts.get(f"{color}_{shape}", 0) + 1
    return objs, {"toy_counts": counts}
