"""Gece katalog isi (tek yazar -> cakisma yok): render islerinin out/gece/*.json kayitlarini kataloga ekler.
- library/katalog.json: kisa dizin (tur, tohum, durum, sure, renkler, kavramlar, Release dosyasi, kullanim gecmisi).
- library/meta/<ad>.json: klibin tam meta'si (carpisma anlari K6 sesi icin, olcu, render suresi).
- library/son_gece.jpg: bu gecenin 'ok' kliplerinin seritleri alt alta (gozle kontrol; her gece uzerine yazilir).
python scene3d/night_catalog.py --in out/gece --lib library --run-id 123 [--date 2026-12-17]"""
import argparse
import datetime
import glob
import json
import os
import subprocess


def colors(params):
    """Parametrelerdeki tum renk alanlari (box_color, toy_colors, lane_colors, block_colors, ball_color ...)."""
    out = []
    for k, v in params.items():
        if k.endswith("_color"):
            out.append(v)
        elif k.endswith("_colors"):
            out += list(v)
    return sorted(set(out))


def entry(rec, date, run_id):
    meta = rec.get("meta") or {}
    p = meta.get("params") or {}
    ev = meta.get("events") or []
    return {
        "name": rec.get("name"), "kind": rec["kind"], "seed_requested": rec["seed_requested"],
        "seed_used": rec.get("seed_used"), "status": rec["status"], "asset": rec.get("asset"),
        "release": rec.get("release"), "seconds": meta.get("seconds"), "frames": meta.get("frames"),
        "backdrop": p.get("backdrop"), "colors": colors(p), "concepts": p.get("concepts", []),
        "camera": p.get("camera"), "events": len(ev), "first_event_t": ev[0]["t"] if ev else None,
        "metrics": meta.get("metrics"), "spf": (meta.get("render") or {}).get("mean_s"),
        "error": rec.get("error"), "date": date, "run_id": run_id, "job": rec.get("job"), "uses": [],
    }


def merge(cat, recs, date, run_id):
    """Ayni (tur, istenen tohum) zaten varsa (yeniden calistirma) satir guncellenir, kullanim gecmisi korunur.
    'atlandi' kaydedilmez: plan bilerek fazla klip sirasi verir; atlanan tohum ertesi gece yeniden istenir."""
    idx = {(c["kind"], c["seed_requested"]): i for i, c in enumerate(cat["clips"])}
    added = []
    for rec in recs:
        if rec["status"] == "atlandi":
            continue
        e = entry(rec, date, run_id)
        key = (e["kind"], e["seed_requested"])
        if key in idx:
            e["uses"] = cat["clips"][idx[key]].get("uses", [])
            cat["clips"][idx[key]] = e
        else:
            idx[key] = len(cat["clips"])
            cat["clips"].append(e)
        added.append(e)
    cat["updated"] = date
    return added


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", default="out/gece")
    ap.add_argument("--lib", default="library")
    ap.add_argument("--run-id", default="")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()
    recs = []
    for f in sorted(glob.glob(os.path.join(a.src, "*.json"))):
        with open(f, encoding="utf-8") as fh:
            recs.append(json.load(fh))
    recs.sort(key=lambda r: (r.get("job", 0), r["kind"], r["seed_requested"]))
    os.makedirs(os.path.join(a.lib, "meta"), exist_ok=True)
    cpath = os.path.join(a.lib, "katalog.json")
    cat = {"clips": []}
    if os.path.exists(cpath):
        with open(cpath, encoding="utf-8") as fh:
            cat = json.load(fh)
    added = merge(cat, recs, a.date, a.run_id)
    for rec in recs:
        if rec.get("meta"):
            with open(os.path.join(a.lib, "meta", f"{rec['name']}.json"), "w", encoding="utf-8") as fh:
                json.dump(rec["meta"], fh, indent=1)
    with open(cpath, "w", encoding="utf-8") as fh:
        json.dump(cat, fh, indent=1, ensure_ascii=False)
    strips = [os.path.join(a.src, f"{e['name']}.jpg") for e in added if e["status"] == "ok"]
    strips = [s for s in strips if os.path.exists(s)]
    if strips:
        out = os.path.join(a.lib, "son_gece.jpg")
        ins = sum((["-i", s] for s in strips), [])
        flt = ["-filter_complex", f"vstack=inputs={len(strips)}"] if len(strips) > 1 else []
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, *flt, "-q:v", "5", out], check=False)
    by = {}
    for e in added:
        by[e["status"]] = by.get(e["status"], 0) + 1
    ok_total = sum(1 for c in cat["clips"] if c["status"] == "ok")
    skipped = sum(1 for r in recs if r["status"] == "atlandi")
    print(f"KATALOG bu gece {len(added)} kayit {by}, atlanan {skipped} (kaydedilmedi); "
          f"kutuphanede toplam ok {ok_total}; seritler {len(strips)}")


if __name__ == "__main__":
    main()
