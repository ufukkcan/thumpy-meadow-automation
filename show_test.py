"""
Yeni format uctan uca test (7d, D7): Telegram'a ve YouTube'a HICBIR SEY gondermez.
1) Claude: 3 fikir -> ilk fikir -> tam senaryo (gercek API) ; ya da SHOW_JSON verilirse o senaryo
2) Tahmini sure (Telegram onay mesajindaki) vs gercek sure
3) Tam render + kontrol kareleri + 3 kucuk resim + telefon onizlemesi
4) Aciklama, yerellestirmeler, senaryo metni dosyaya
Cikti: out/ (episode.mp4, kare_*.png, thumb_*.jpg, thumb_onizleme.png, senaryo.txt, aciklama.txt, rapor.txt)
"""
import json
import os
import time
from pathlib import Path

import animal_sounds
import generate_episode as gen
from produce import estimate_minutes, produce

OUT = Path("out")


def shorts_only(ep):
    """Hizli mod (SHORTS_ONLY=1): tam bolum render edilmeden yalnizca 2 Short (ses yine tam uretilir)."""
    import show
    t0 = time.time()
    P = show.build(ep, OUT / "work")
    shorts = show.render_shorts(P, OUT / "work", n=2, frames_dir=str(OUT))
    rep = [f"Shorts modu: {(time.time() - t0) / 60:.1f} dk"]
    for sh in shorts:
        Path(sh["path"]).replace(OUT / Path(sh["path"]).name)
        meta = gen.short_meta(ep, sh["find"], os.environ.get("FULL_VIDEO_ID"))
        rep += [f"- {Path(sh['path']).name}: {sh['dur']:.1f} sn", f"  {meta['title']}", f"  {meta['description']}"]
    (OUT / "rapor.txt").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep))


def title_only():
    """Hizli mod (TITLE_ONLY=1, E2): gercek Claude fikir + senaryo, sonra baslik olcumu. Render yok."""
    import seo
    ideas = gen.generate_ideas()
    rep = []
    for idea in ideas[:2]:                      # iki farkli bolumde dene: kural tek ornege bagli kalmasin
        ep = gen.generate_script(idea)
        old = ep["title"]
        seo.apply_title(ep)
        rep += [f"FIKIR: {idea.get('working_title')}", f"Claude basligi: {old}", f"Yeni baslik: {ep['title']}",
                f"title_rest: {ep.get('title_rest')}"] + ep["title_report"]
        rep += [f"SARKI {k + 1}: " + " / ".join(br["lines"]) for k, br in enumerate(ep["breaks"])]
        rep += [f"  uyari: {x}" for x in ep["song_issues"]] + [""]
    (OUT / "rapor.txt").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep))


def thumbs_only(files):
    """Hizli mod (THUMBS_ONLY=1, 12-23): ses/render yok; sessiz zaman cizelgesi (estimate) + sahne afisleri.
    THUMB_SET: virgulle senaryo dosyalari. Cikti: thumb_<bolum>_A/B/C.jpg + hepsi yan yana thumb_grid.jpg."""
    import poster
    import story
    from PIL import Image
    rows, rep = [], []
    for f in files:
        raw = json.loads(Path(f).read_text(encoding="utf-8"))
        ep = gen.generate_story_script({"working_title": raw.get("title_rest", "")}, raw=raw)
        P = story.build(ep, OUT / "work", estimate=True)
        paths, _ = poster.make_three(P, str(OUT / f"thumb_{Path(f).stem}"))
        rows.append(paths)
        rep.append(f"{Path(f).stem}: " + ", ".join(Path(p).name for p in paths))
    grid = Image.new("RGB", (3 * 430 + 10, len(rows) * 245 + 10), "white")
    for i, paths in enumerate(rows):
        for j, p in enumerate(paths):
            grid.paste(Image.open(p).resize((420, 236), Image.LANCZOS), (10 + j * 430, 10 + i * 245))
    grid.save(OUT / "thumb_grid.jpg", quality=90)
    (OUT / "rapor.txt").write_text("Afis modu\n" + "\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep))


def main():
    OUT.mkdir(exist_ok=True)
    if os.environ.get("THUMBS_ONLY") == "1":
        return thumbs_only([x.strip() for x in os.environ.get("THUMB_SET", "").split(",") if x.strip()])
    if os.environ.get("TITLE_ONLY") == "1":
        return title_only()
    if os.environ.get("SHORTS_ONLY") == "1":
        return shorts_only(json.loads(Path(os.environ["SHOW_JSON"]).read_text(encoding="utf-8")))
    rep = []
    if os.environ.get("SHOW_JSON") and Path(os.environ["SHOW_JSON"]).exists():
        ep = json.loads(Path(os.environ["SHOW_JSON"]).read_text(encoding="utf-8"))
        rep.append(f"Senaryo dosyadan: {os.environ['SHOW_JSON']}")
    elif os.environ.get("EPISODE_TEST_FORMAT") == "trip":   # H14: traktor yolculugu, sabit fikir
        t0 = time.time()
        raw_path = os.environ.get("TRIP_RAW_JSON", "")    # 12-07: sohbette yazilip onaylanan ham senaryo
        raw = json.loads(Path(raw_path).read_text(encoding="utf-8")) if raw_path and Path(raw_path).exists() else None
        if raw is not None:
            rep.append(f"Ham senaryo dosyadan (API'siz): {raw_path}")
        ep = gen.generate_trip_script(gen.TRIP_TEST_IDEA, raw=raw)
        rep.append(f"Yolculuk senaryosu ({time.time() - t0:.0f} sn); sarki sorunlari: {ep.get('song_issues')}")
        try:
            import seo
            seo.apply_title(ep)
            rep += [f"Baslik: {ep['title']}"] + ep.get("title_report", [])
        except Exception as exc:
            rep.append(f"Baslik olcumu hatasi: {exc}")
    elif os.environ.get("STORY_RAW_JSON") and Path(os.environ["STORY_RAW_JSON"]).exists():
        raw_path = os.environ["STORY_RAW_JSON"]           # 12-07: onayli ham hikaye-sarki senaryosu (API'siz)
        raw = json.loads(Path(raw_path).read_text(encoding="utf-8"))
        rep.append(f"Ham hikaye senaryosu dosyadan (API'siz): {raw_path}")
        ep = gen.generate_story_script({"working_title": raw.get("title_rest", "")}, raw=raw)
        rep.append(f"Sarki sorunlari: {ep.get('song_issues')}")
        try:
            import seo
            seo.apply_title(ep)
            rep += [f"Baslik: {ep['title']}"] + ep.get("title_report", [])
        except Exception as exc:
            rep.append(f"Baslik olcumu hatasi: {exc}")
    else:
        t0 = time.time()
        ideas = gen.generate_ideas()
        rep.append(f"Fikirler ({time.time() - t0:.0f} sn):")
        rep += [f"  - {i.get('working_title')} [{i.get('frame')}] {i.get('animals')}" for i in ideas]
        rep += [f"    {s}" for i in ideas for s in i.get("stories", [])]
        t0 = time.time()
        ep = gen.generate_script(ideas[0])
        rep.append(f"Senaryo ({time.time() - t0:.0f} sn); sarki sorunlari: {ep.get('song_issues')}")
        try:                                           # uretimdeki gibi baslik olcumu (yalnizca okuma)
            import seo
            seo.apply_title(ep)
            rep += [f"Baslik: {ep['title']}"] + ep.get("title_report", [])
        except Exception as exc:
            rep.append(f"Baslik olcumu hatasi: {exc}")
    (OUT / "senaryo.json").write_text(json.dumps(ep, ensure_ascii=False, indent=2), encoding="utf-8")
    est = estimate_minutes(ep)
    (OUT / "senaryo.txt").write_text(gen.script_as_text(ep, est), encoding="utf-8")
    rep.append(f"Tahmini sure: {est:.2f} dk")
    rep += animal_sounds.report()                   # 11 hayvanin hepsi: bir kayit bozuksa render'dan once ciksin
    print("\n".join(rep), flush=True)

    t0 = time.time()
    res = produce(ep, OUT / "work", frames_dir=str(OUT))
    rep.append(f"Uretim: {(time.time() - t0) / 60:.1f} dk; gercek sure {res['total'] / 60:.2f} dk "
               f"(tahmin {est:.2f})")
    for p in res["thumbnails"] + [res["thumb_preview"]] + [sh["path"] for sh in res.get("shorts", [])]:
        Path(p).replace(OUT / Path(p).name)
    Path(res["video"]).replace(OUT / "episode.mp4")
    desc = gen.build_description(ep, res["chapters"])
    locs = gen.build_localizations(ep, res["chapters"])
    (OUT / "aciklama.txt").write_text(
        f"BASLIK: {ep['title']}\n\n{desc}\n\nETIKETLER: {', '.join(ep['tags'])}\n\n"
        + "\n\n".join(f"[{k}] {v['title']}\n{v['description']}" for k, v in locs.items()), encoding="utf-8")
    rep.append("Bolumler: " + " | ".join(f"{int(t // 60)}:{int(t % 60):02d} {n}" for t, n in res["chapters"]))
    (OUT / "rapor.txt").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep[-2:]))


if __name__ == "__main__":
    main()
