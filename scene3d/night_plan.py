"""Gece kutuphane plani (Blender'siz, saniyeler): katalogdan tur basi siradaki tohumu bulur, turleri dengeli secer
(kutuphanede en az klibi olan tur once), klipleri <= JOBS is grubuna boler (grup tahmini <= HOURS).
python scene3d/night_plan.py --catalog library/katalog.json --jobs 5 --hours 3.3 [--clips 0] [--kinds a,b]
Cikti (stdout + GITHUB_OUTPUT varsa): matrix={"include":[{"job":1,"clips":"sort_boxes:5 tower_topple:3","est_min":..}]}"""
import argparse
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from scene3d import variants  # noqa: E402

# Render sn/kare tahmini: olculen en kotu deger. Hiz ture degil makineye bagli: K5d (run 49985225948) ayni gece
# is 1'de yagmur 21,75 / kule 20,43, is 2-3'te tum turler ~12,4 sn/kare. K3: havuz 24'e kadar.
SPF = {"rain_box": 22.0, "sort_boxes": 22.0, "ramp_pool": 24.0, "tower_topple": 22.0}
CLIP_OVERHEAD = 180.0      # sn: Blender acilisi + on simulasyon elemesi (<= 9 aday) + ffmpeg + yukleme
SETUP = 300.0              # sn: is basi Blender kurulumu


def load_catalog(path):
    if not os.path.exists(path):
        return {"clips": []}
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def clip_estimate(kind):
    """En uzun dogal sureyle (on elemede baska aday secilebilir) tahmini is suresi (sn)."""
    frames = math.ceil(variants.SECONDS[kind][1] * 24)
    return frames * SPF[kind] + CLIP_OVERHEAD


def next_seeds(cat, kinds):
    """Tur basi siradaki istenen tohum: katalogda o turun en buyuk istenen tohumu + 1 (atlanan/red dahil -> tekrar yok)."""
    nxt = {k: 1 for k in kinds}
    for c in cat["clips"]:
        if c["kind"] in nxt:
            nxt[c["kind"]] = max(nxt[c["kind"]], int(c["seed_requested"]) + 1)
    return nxt


def plan(cat, jobs, hours, clips=0, kinds=None):
    """Turleri kutuphanedeki 'ok' klip sayisina gore (az olan once) sirayla dondurur; her klibi en az yuklu ise koyar.
    clips=0: kapasite dolana kadar. Doner: [{"job", "clips", "est_min"}] (bos gruplar yok)."""
    kinds = sorted(kinds or variants.KINDS)
    have = {k: sum(1 for c in cat["clips"] if c["kind"] == k and c.get("status") == "ok") for k in kinds}
    order = sorted(kinds, key=lambda k: (have[k], k))
    nxt = next_seeds(cat, kinds)
    cap = hours * 3600 - SETUP
    groups, load = [[] for _ in range(jobs)], [0.0] * jobs
    i = 0
    while clips <= 0 or i < clips:
        kind = order[i % len(order)]
        est = clip_estimate(kind)
        j = min(range(jobs), key=lambda x: load[x])
        if load[j] + est > cap:
            break
        groups[j].append(f"{kind}:{nxt[kind]}")
        nxt[kind] += 1
        load[j] += est
        i += 1
    return [{"job": j + 1, "clips": " ".join(g), "est_min": round((load[j] + SETUP) / 60)}
            for j, g in enumerate(groups) if g]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", default="library/katalog.json")
    ap.add_argument("--jobs", type=int, default=5)
    ap.add_argument("--hours", type=float, default=3.3)
    ap.add_argument("--clips", type=int, default=0)
    ap.add_argument("--kinds", default="")
    a = ap.parse_args()
    if not 1 <= a.jobs <= 5 or not 0.5 <= a.hours <= 5.0:
        sys.exit(f"HATA: jobs 1-5, hours 0,5-5,0 olmali (gelen {a.jobs}, {a.hours})")
    kinds = [k for k in a.kinds.split(",") if k] or None
    for k in kinds or []:
        variants.pick(k, 1)                          # bilinmeyen tur -> ValueError
    groups = plan(load_catalog(a.catalog), a.jobs, a.hours, a.clips, kinds)
    matrix = json.dumps({"include": groups})
    n = sum(len(g["clips"].split()) for g in groups)
    print(f"PLAN {n} klip, {len(groups)} is: " + "; ".join(f"is {g['job']} ~{g['est_min']} dk: {g['clips']}"
                                                         for g in groups))
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
            fh.write(f"matrix={matrix}\ncount={n}\n")
    else:
        print(matrix)


if __name__ == "__main__":
    main()
