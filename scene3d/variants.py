"""Tohumdan (seed) belirlenimli cesitleme secimi (Blender'siz; yerelde test edilir).
Ayni (tur, tohum) her zaman ayni parametreleri verir -> klip yeniden uretilebilir, katalogda tohum yeter."""
import random

from scene3d import palette

CAMERA_PATHS = ("dolly_in", "orbit_left", "orbit_right", "crane_down")
TOY_SHAPES = ("ball", "ring", "disc", "cube")
# Tur basi dogal klip suresi (sn, en az-en cok; 0,5 adim). Olay bitince >= 1 sn durgun sonuc gorunsun (K5b, 12-17).
# rain_box: oyuncaklar ~2,5 sn'de iner (sureye yayilmaz). sort_boxes: son inis klibin %75'i. ramp_pool: son birakma
# %40 + dusus/yuvarlanma ~2,6 sn. tower_topple: bloklar sondan geriye planlanir (tower_topple.TAIL).
SECONDS = {"rain_box": (4.0, 5.0), "sort_boxes": (6.0, 8.0), "ramp_pool": (6.0, 8.0), "tower_topple": (8.0, 9.0)}


def _secs(rnd, kind):
    """Tohumdan klip suresi; dict'in en sonunda cagrilir -> onceki parametreler (renk, sayi...) degismez."""
    lo, hi = SECONDS[kind]
    return round(rnd.uniform(lo, hi) * 2) / 2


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
        "seconds": _secs(rnd, "rain_box"),
    }


def sort_boxes(seed):
    """'Renk siralama': 3 kap rengi (fonla catismayan), 1-2 sekil, kap basi 3-5 oyuncak, dusus sirasi, kamera."""
    rnd = random.Random(f"sort_boxes:{seed}")
    backdrop = rnd.choice(sorted(palette.BACKDROPS))
    usable = sorted(set(palette.COLORS) - palette.BACKDROP_CLASH[backdrop])
    box_colors = rnd.sample(usable, 3)
    while not palette.distinct(box_colors):          # kirmizi + pembe gibi yakin renkler ayni sahnede olmaz
        box_colors = rnd.sample(usable, 3)
    return {
        "kind": "sort_boxes",
        "seed": seed,
        "backdrop": backdrop,
        "box_colors": box_colors,
        "shapes": rnd.sample(TOY_SHAPES, rnd.choice((1, 2))),
        "per_box": rnd.randint(3, 4),                # bekleme noktasi 2 sutun x 2 kat (sort_boxes.SPOTS)
        "order": rnd.choice(("round_robin", "runs", "shuffled")),
        "camera": rnd.choice(("dolly_in", "orbit_left", "orbit_right")),   # crane_down: bekleyenler gorunur
        "gravity": round(rnd.uniform(6.0, 8.0), 2),
        "concepts": ["colors", "sorting", "counting"],
        "seconds": _secs(rnd, "sort_boxes"),
    }


def ramp_pool(seed):
    """'Rampadan havuza': 3 serit rengi (fonla catismayan, birbirine yakin olmayan), serit basi 2-3 top, sira, kamera."""
    rnd = random.Random(f"ramp_pool:{seed}")
    backdrop = rnd.choice(sorted(palette.BACKDROPS))
    usable = sorted(set(palette.COLORS) - palette.BACKDROP_CLASH[backdrop])
    lanes = rnd.sample(usable, 3)
    while not palette.distinct(lanes):
        lanes = rnd.sample(usable, 3)
    return {
        "kind": "ramp_pool",
        "seed": seed,
        "backdrop": backdrop,
        "lane_colors": lanes,
        "per_lane": rnd.randint(2, 3),               # tup katlari: ust kat dusus hizi havuz sinirinda (ramp_pool.flight)
        "order": rnd.choice(("round_robin", "runs", "shuffled")),
        "camera": rnd.choice(("dolly_in", "orbit_left", "orbit_right")),
        "gravity": round(rnd.uniform(6.0, 8.0), 2),
        "concepts": ["colors", "matching", "counting"],
        "seconds": _secs(rnd, "ramp_pool"),
    }

def tower_topple(seed):
    """'Kule dizme + yikma': 3-5 farkli renkte blok (sayma 1..n), bloklardan ayri top rengi, kamera, yercekimi."""
    rnd = random.Random(f"tower_topple:{seed}")
    backdrop = rnd.choice(sorted(palette.BACKDROPS))
    usable = sorted(set(palette.COLORS) - palette.BACKDROP_CLASH[backdrop])
    if not palette.distinct(usable):              # kirmizi + pembe ikisi de varsa birini cikar (tohumlu)
        usable.remove(rnd.choice(("red", "pink")))
    n = min(rnd.randint(4, 5), len(usable) - 1)  # top rengi bloklardan ayri kalsin (12-16: top = bir blok rengi)
    blocks = rnd.sample(usable, n)
    rest = [c for c in usable if c not in blocks]
    return {
        "kind": "tower_topple",
        "seed": seed,
        "backdrop": backdrop,
        "count": n,
        "block_colors": blocks,                  # alttan uste
        "ball_color": rnd.choice(rest),
        "camera": rnd.choice(("dolly_in", "orbit_left", "orbit_right")),
        "gravity": round(rnd.uniform(6.0, 8.0), 2),
        "concepts": ["counting", "colors", "cause_effect"],
        "seconds": _secs(rnd, "tower_topple"),
    }


KINDS = {"rain_box": rain_box, "sort_boxes": sort_boxes, "ramp_pool": ramp_pool, "tower_topple": tower_topple}


def pick(kind, seed):
    if kind not in KINDS:
        raise ValueError(f"Bilinmeyen sahne turu: {kind} (gecerli: {sorted(KINDS)})")
    return KINDS[kind](int(seed))
