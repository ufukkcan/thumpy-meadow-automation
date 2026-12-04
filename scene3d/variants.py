"""Tohumdan (seed) belirlenimli cesitleme secimi (Blender'siz; yerelde test edilir).
Ayni (tur, tohum) her zaman ayni parametreleri verir -> klip yeniden uretilebilir, katalogda tohum yeter."""
import random

from scene3d import palette

CAMERA_PATHS = ("dolly_in", "orbit_left", "orbit_right", "crane_down")
TOY_SHAPES = ("ball", "ring", "disc", "cube")


def rain_box(seed):
    """'Kaba yagan oyuncaklar': fon, kap rengi, 2-3 nesne rengi x 2-4 sekil, nesne sayisi, kamera yolu."""
    rnd = random.Random(f"rain_box:{seed}")
    backdrop = rnd.choice(sorted(palette.BACKDROPS))
    usable = sorted(set(palette.COLORS) - palette.BACKDROP_CLASH[backdrop])
    box = rnd.choice(usable)
    toy_colors = rnd.sample([c for c in usable if c != box], rnd.choice((2, 3)))
    shapes = rnd.sample(TOY_SHAPES, rnd.choice((2, 3, 4)))
    return {
        "kind": "rain_box",
        "seed": seed,
        "backdrop": backdrop,
        "box_color": box,
        "toy_colors": toy_colors,
        "shapes": shapes,
        "count": rnd.randint(22, 36),
        "camera": rnd.choice(CAMERA_PATHS),
        "gravity": round(rnd.uniform(6.0, 8.0), 2),
        "concepts": ["colors", "shapes"],
    }


KINDS = {"rain_box": rain_box}


def pick(kind, seed):
    if kind not in KINDS:
        raise ValueError(f"Bilinmeyen sahne turu: {kind} (gecerli: {sorted(KINDS)})")
    return KINDS[kind](int(seed))
