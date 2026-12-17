"""Gece render isi (Blender DISINDA calisir; Blender'i alt surec olarak cagirir). Verilen klipleri sirayla uretir:
run.py --strict -> 1080p mp4 -> GitHub Release'e yukler (yalniz eksiksiz + kabul edilmis klip). Her klip icin
out/gece/<ad>.json (meta, track_sample yok) + <ad>.jpg (bas / ilk carpisma / son kare seridi) -> katalog isi okur.
python scene3d/night_job.py --clips "sort_boxes:5 tower_topple:3" --tag kutuphane-2026-12 --hours 3.3 --job 1"""
import argparse
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from scene3d import night_plan  # noqa: E402

SETUP_USED = 300.0          # Blender kurulumu bu betikten once is suresinden yemis sayilir (night_plan.SETUP)
MARGIN = 1.15               # olculen makine hizina pay (K5d: ayni makinede klipler arasi fark <= %10)
UP = "scale=1920:1080:flags=lanczos"


def decide(meta):
    """Klip durumu: ok (yuklenir) | red (hicbir aday kabul edilmedi, render yok) | yarim (butce doldu)."""
    if not meta.get("accepted", True):
        return "red"
    if meta["render"]["frames_done"] < meta["frames"]:
        return "yarim"
    return "ok"


def sh(cmd, log=None):
    """Komutu calistirir; cikti log dosyasina (varsa). Doner: cikis kodu."""
    if log:
        with open(log, "a", encoding="utf-8") as fh:
            return subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT).returncode
    return subprocess.run(cmd).returncode


def strip(work, meta, jpg):
    """Bas / ilk carpisma (yoksa orta) / son kare -> 3 x 480x270 yan yana serit (gozle kontrol icin)."""
    n = meta["frames"]
    ev = meta["events"][0]["frame"] if meta["events"] else n // 2
    fr = [1, min(max(ev, 2), n - 1), n]
    ins = []
    for f in fr:
        ins += ["-i", os.path.join(work, f"f_{f:04d}.png")]
    flt = ";".join(f"[{i}]scale=480:270[v{i}]" for i in range(3)) + ";[v0][v1][v2]hstack=inputs=3"
    return sh(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", flt, "-q:v", "4", jpg])


def run_clip(kind, seed, budget, tag, outdir, blender, upload):
    work = os.path.abspath(f"work/{kind}_{seed}")
    os.makedirs(work, exist_ok=True)
    log = os.path.join(work, "log.txt")
    t0 = time.time()
    rc = sh([blender, "-b", "--python-exit-code", "1", "-P", os.path.join(ROOT, "scene3d", "run.py"), "--",
             "--kind", kind, "--seed", str(seed), "--out", work, "--budget", str(int(budget)), "--strict"], log)
    mpath = os.path.join(work, "meta.json")
    if rc != 0 or not os.path.exists(mpath):
        with open(log, encoding="utf-8", errors="replace") as fh:
            tail = fh.read()[-1500:]
        return {"kind": kind, "seed_requested": seed, "status": "hata", "rc": rc, "log_tail": tail}
    with open(mpath, encoding="utf-8") as fh:
        meta = json.load(fh)
    meta.pop("track_sample", None)
    status = decide(meta)
    name = f"{kind}_{meta['seed_used']}"
    rec = {"kind": kind, "seed_requested": seed, "seed_used": meta["seed_used"], "status": status, "name": name,
           "wall_min": round((time.time() - t0) / 60, 1), "meta": meta}
    if status == "ok":
        mp4 = os.path.join(work, f"{name}.mp4")
        if sh(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", os.path.join(work, "f_%04d.png"),
               "-vf", UP, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", mp4]) != 0:
            rec["status"] = "hata"
            rec["error"] = "ffmpeg"
            return rec
        strip(work, meta, os.path.join(outdir, f"{name}.jpg"))
        if upload and sh(["gh", "release", "upload", tag, mp4, "--clobber"]) != 0:
            rec["status"] = "hata"
            rec["error"] = "release upload"
            return rec
        rec["asset"] = f"{name}.mp4"
        rec["release"] = tag
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--hours", type=float, default=3.3)
    ap.add_argument("--job", type=int, default=1)
    ap.add_argument("--blender", default="blender")
    ap.add_argument("--no-upload", action="store_true")
    a = ap.parse_args()
    outdir = os.path.abspath("out/gece")
    os.makedirs(outdir, exist_ok=True)
    deadline = time.time() + a.hours * 3600 - SETUP_USED
    summary = []
    seen = 0.0                                        # bu makinede olculen en yavas sn/kare (0: henuz olcum yok)
    for item in a.clips.split():
        kind, seed = item.split(":")
        left = deadline - time.time()
        need = night_plan.clip_estimate(kind, seen * MARGIN if seen else None)
        if left < need:                               # yarim klip uretmektense hic baslama
            rec = {"kind": kind, "seed_requested": int(seed), "status": "atlandi",
                   "error": f"sure yetmedi: kalan {left / 60:.0f} dk < tahmin {need / 60:.0f} dk"}
        else:
            rec = run_clip(kind, int(seed), left - night_plan.CLIP_OVERHEAD, a.tag, outdir, a.blender,
                           not a.no_upload)
            spf = ((rec.get("meta") or {}).get("render") or {}).get("mean_s") or 0.0
            seen = max(seen, spf)
        rec["job"] = a.job
        fname = rec.get("name") or f"{kind}_{seed}_{rec['status']}"
        with open(os.path.join(outdir, f"{fname}.json"), "w", encoding="utf-8") as fh:
            json.dump(rec, fh, indent=1)
        r = (rec.get("meta") or {}).get("render", {})
        line = (f"KLIP {item} -> {rec['status']} {rec.get('name', '')} {rec.get('wall_min', '')} dk "
                f"{r.get('mean_s', '')} sn/kare {rec.get('error', '')}")
        print(line, flush=True)
        summary.append(line)
    with open(os.environ.get("GITHUB_STEP_SUMMARY", os.devnull), "a", encoding="utf-8") as fh:
        fh.write("\n".join(f"- {s}" for s in summary) + "\n")
    # is yesil kalir: hata/atlama katalogda kayitli; tumu hata ise kirmizi olsun (kurulum vb. bozuk demektir)
    if summary and all(" -> hata" in s for s in summary):
        sys.exit("HATA: isteki tum klipler basarisiz")


if __name__ == "__main__":
    main()
