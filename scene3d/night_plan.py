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

# Render sn/kare: hiz ture degil makineye bagli (K5d: 17 klip 9,4-23,6, ortanca 14,5). Iki deger:
# - SPF (en kotu): is, kendi makinesinin hizini olcmeden once bununla bekcilik yapar (yarim klip yok).
# - PLAN_SPF (en hizli olculen): plan her ise bu hizla dolacak kadar klip sirasi verir; yavas makinede sigmayan
#   klipler is icinde atlanir, katalogda kaydi tutulmaz -> tohum ertesi gece yeniden istenir.
SPF = {"rain_box": 22.0, "sort_boxes": 22.0, "ramp_pool": 24.0, "tower_topple": 22.0}
PLAN_SPF = 9.5
CLIP_OVERHEAD = 180.0      # sn: Blender acilisi + on simulasyon elemesi (<= 9 aday) + ffmpeg + yukleme
SETUP = 300.0              # sn: is basi Blender kurulumu


def load_catalog(path):
    if not os.path.exists(path):
        return {"clips": []}
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def clip_estimate(kind, spf=None):
    """En uzun dogal sureyle (on elemede baska aday secilebilir) tahmini is suresi (sn).
    spf verilmezse turun en kotu hizi (SPF) kullanilir."""
    frames = math.ceil(variants.SECONDS[kind][1] * 24)
    return frames * (spf or SPF[kind]) + CLIP_OVERHEAD


def plan_estimate(kind):
    """Plan sirasi icin iyimser tahmin: ortalama dogal sure x en hizli olculen hiz."""
    lo, hi = variants.SECONDS[kind]
    return math.ceil((lo + hi) / 2 * 24) * PLAN_SPF + CLIP_OVERHEAD


def next_seeds(cat, kinds):
    """Tur basi siradaki istenen tohum: katalogda o turun en buyuk istenen tohumu + 1 (atlanan/red dahil -> tekrar yok)."""
    nxt = {k: 1 for k in kinds}
    for c in cat["clips"]:
        if c["kind"] in nxt:
            nxt[c["kind"]] = max(nxt[c["kind"]], int(c["seed_requested"]) + 1)
    return nxt


def plan(cat, jobs, hours, clips=0, kinds=None):
    """Turleri kutuphanedeki 'ok' klip sayisina gore (az olan once) sirayla dondurur; her klibi en az yuklu ise koyar.
    clips=0: en hizli makinede bile dolacak kadar (plan_estimate). est_min = o iyimser tahmin; gercek sure is
    icinde olculen hizla belirlenir. Doner: [{"job", "clips", "est_min"}] (bos gruplar yok)."""
    kinds = sorted(kinds or variants.KINDS)
    have = {k: sum(1 for c in cat["clips"] if c["kind"] == k and c.get("status") == "ok") for k in kinds}
    order = sorted(kinds, key=lambda k: (have[k], k))
    nxt = next_seeds(cat, kinds)
    cap = hours * 3600 - SETUP
    groups, load = [[] for _ in range(jobs)], [0.0] * jobs
    i = 0
    while clips <= 0 or i < clips:
        kind = order[i % len(order)]
        est = plan_estimate(kind)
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
