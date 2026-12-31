"""Who Took My Lollipop (H24): sarkilarin yalniz vokali, kita kita (muzik yerelde eklenir). Yukleme yok, secret yok.
Cikti: sonuc/lolipop/<sarki>_<kita>.flac + olcum_<sarki>.json. python lollipop_songs.py <sarki> | --kontrol | --indir"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

import sing
import songs

OUT = Path("sonuc/lolipop")
sing.cmu().update({"thumpy": ["th", "ah", "m", "p", "iy"], "momo": ["m", "ow", "m", "ow"]})   # sozlukte yok
S = json.loads(Path("lollipop_songs.json").read_text(encoding="utf-8"))


def kontrol():
    n = 0
    for s in S:
        pat = songs.syllable_pattern(s["key"])
        for v in s["kitalar"]:
            for i, l in enumerate(v):
                got = [sing.syllable_count(w) for w in l.split() if re.search("[A-Za-z]", w)]
                if None in got or sum(got) != pat[i]:
                    raise SystemExit(f"soz/nota uyusmuyor: {s['ad']} | {l} | {got} | {pat[i]}")
                n += 1
    print("soz denetimi tamam:", n, "satir")


def main():
    kontrol()
    if "--kontrol" in sys.argv:
        return
    if "--indir" in sys.argv:                                               # paralel islerden once onbellek
        sing.ensure_voicebank(), sing.Vocoder()
        return
    sec = [s for s in S if s["ad"] == sys.argv[1]]
    assert sec, sys.argv[1]
    OUT.mkdir(parents=True, exist_ok=True)
    singer, voc = sing.Singer(), sing.Vocoder()
    print("sesler:", sorted(singer.embs), sorted(singer.pitch_embs))
    rep = []
    for s in sec:
        beat, lines = 60 / s["bpm"], songs.MELODIES[s["key"]]["lines"]
        spk = s["ses"] if s["ses"] in singer.embs and s["ses"] in singer.pitch_embs else "Root"
        for k, v in enumerate(s["kitalar"], 1):
            starts = [4 * beat + i * 8 * beat for i in range(len(v))]          # 1 olcu sessiz bas
            mel, f0, ph, slots = singer.render_mel(v, lines[:len(v)], starts, beat, speaker=spk)
            y = voc(voc.ds_to_bigvgan(mel, singer.fmin, singer.fmax))
            pk = float(np.abs(y).max())
            err = []
            for sl in slots:                                                  # perde sapmasi: notanin orta yarisi
                for a, b, m in sl["notes"]:
                    q = f0[int((a + .25 * (b - a)) * sing.SR / sing.HOP):int((a + .75 * (b - a)) * sing.SR / sing.HOP)]
                    if len(q):
                        err.append(abs(12 * np.log2(np.median(q) / 440) + 69 - m) * 100)
            ad = f"{s['ad']}_{k}"
            pcm = (y / pk * .9 * 32767).astype("<i2").tobytes()
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(sing.SR), "-ac", "1", "-i", "-",
                            str(OUT / f"{ad}.flac")], input=pcm, check=True)
            rep.append(dict(ad=ad, bpm=s["bpm"], ses=spk, sure=len(y) / sing.SR, tepe=pk, perde_sapma_cent=float(np.median(err)),
                            heceler=[[round(x["t0"], 3), round(x["t1"], 3), " ".join(x["on"] + [x["v"]] + x["co"])] for x in slots]))
            print(ad, spk, round(len(y) / sing.SR, 1), "sn, perde sapmasi", round(float(np.median(err))), "cent", flush=True)
    (OUT / f"olcum_{sys.argv[1]}.json").write_text(json.dumps(rep), encoding="utf-8")


main()