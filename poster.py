"""
Kucuk resim afisleri v3: cikartma (sticker) tarzi (kullanici secimi 11-27; docs/arastirma-afis.md).

v2'den kalan olcumler (K-26): yuzler kadrajin %60-80'i ve kenardan tasar; gozler/agiz acik; doygun renk; sol altta
sabit kanal logosu; Noel disi yazisiz, Noel'de 1-2 kelime sarki adi; mevsim aksesuari (Noel sapkasi).
v3: sahne yok -> doygun tek renk zemin + karakterler kalin beyaz kesim kenarli. Yaniltici olmayan: yalnizca
bolumdeki karakter, sorun (stuck/scared/sad) ve obje.

Uc konsept: A sorun ani (sari; yuklenen), B nese (mavi), C ikinci hikayenin sorun ani (pembe).
"""
import math
import random

import skia
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

import critters as cr
import render2 as r

rgb, paint, inked, oval_path, INK = r.rgb, r.paint, r.inked, r.oval_path, r.INK
W, H = r.W, r.H
XMAS_PROPS = {"christmas_tree", "snowman", "gift", "bell", "candy", "cookie", "cocoa", "sled", "scarf", "gloves"}
SONG_WORD = {"jingle": "Jingle Bells!"}            # yalnizca Noel'de yazi (arastirma: 14/24)


def _story_xmas(S):
    return S.melody == "jingle" or bool(XMAS_PROPS & set(S.all_props))


def is_xmas(stories):
    """Bolumun en az yarisi Noel/kis temali ise (tek bir karli hikaye tum bolumu Noel yapmaz)."""
    return sum(map(_story_xmas, stories)) * 2 >= len(stories)


def _flakes(c, n=46, seed=9):
    rnd = random.Random(seed)
    for _ in range(n):
        rr = rnd.uniform(7, 20)
        c.drawCircle(rnd.uniform(0, W), rnd.uniform(0, H), rr, paint(rgb(255, 255, 255, 230), blur=rr * 0.25))


# ---------------- ogeler ----------------
santa_hat = r.santa_hat                                   # videoda da ayni sapka (render2'ye tasindi)


def logo(c, x=40, y=H - 40):
    """Kanal logosu (sol alt): yesil daire icinde Dino + 'Thumpy Meadow'."""
    R = 92
    cx, cy = x + R, y - R
    circ = oval_path(cx, cy, R, R)
    inked(c, [circ], paint(rgb(120, 214, 120)), w=14)
    c.save()
    c.clipPath(circ, skia.ClipOp.kIntersect, True)
    r.dino(c, cx, cy + 70, s=0.62, expr="happy", mouth=0.6)
    c.restore()
    c.drawPath(circ, paint(rgb(255, 255, 255), stroke=10))
    f = r.font(76)
    for k, word in enumerate(("Thumpy", "Meadow")):
        tx, ty = cx + R + 22, cy - 8 + k * 74
        c.drawString(word, tx, ty, f, paint(INK, stroke=22))
        c.drawString(word, tx, ty, f, paint((rgb(255, 214, 40), rgb(120, 214, 120))[k]))


def _word(c, word):
    import thumbs
    big = len(word) > 8
    thumbs._text(c, word, 1460 if big else 1500, 175 if big else 150, 900 if big else 760,
                 size=170 if big else 190, rot=-5, fill=rgb(255, 214, 40))


def _finish(surf, path, night, vignette=True):
    im = Image.frombytes("RGBA", (W, H), r.frame_bytes(surf)).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.12)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    if vignette:
        vig = Image.new("L", (W, H), 0)
        ImageDraw.Draw(vig).ellipse((-W * 0.15, -H * 0.2, W * 1.15, H * 1.2), fill=255)
        vig = vig.filter(ImageFilter.GaussianBlur(160))
        edge = (10, 15, 50) if night else (20, 60, 90)
        im = Image.composite(im, Image.new("RGB", (W, H), edge), vig.point(lambda v: 150 + v * 105 // 255))
    im = im.resize((1280, 720), Image.LANCZOS)
    im.save(path, "JPEG", quality=93)
    return im


# ---------------- cikartma (sticker) tarzi: v3 (kullanici secimi 11-27, docs/arastirma-afis.md) ----------------
# Sahne yok: doygun tek renk zemin + yarim ton noktalar; karakterler + dev obje kalin beyaz kesim kenari ve
# golgeyle "kagittan kesilmis cikartma". Afis = video kurali (A12): yalnizca bolumdeki karakter, sorun ve obje.
BG = {"yellow": [rgb(255, 232, 80), rgb(255, 170, 40)], "blue": [rgb(120, 210, 255), rgb(40, 110, 230)],
      "pink": [rgb(255, 170, 205), rgb(240, 80, 140)], "green": [rgb(170, 240, 120), rgb(40, 170, 80)],
      "purple": [rgb(205, 170, 255), rgb(120, 70, 220)], "orange": [rgb(255, 200, 120), rgb(245, 110, 40)],
      "teal": [rgb(130, 240, 225), rgb(20, 160, 160)], "red": [rgb(255, 150, 140), rgb(220, 50, 60)]}
# Afis tekilligi (12-22, kullanici: "her videoda farkli thumbnail"): sabit sari/mavi/pembe + ayni yerlesim iki
# bolumde piksel ayni afis uretti (V0-xnR346pU = 6ynazdArqok). Zemin rengi ve yon bolume ozgu secilir.
PALETTE = ("yellow", "blue", "pink", "green", "purple", "orange", "teal", "red")


def _layer(fn):
    s = skia.Surface(W, H)
    k = s.getCanvas()
    k.clear(skia.ColorTRANSPARENT)
    fn(k)
    return s.makeImageSnapshot()


def _draw_img(c, img, flt=None):
    p = skia.Paint(AntiAlias=True)
    if flt is not None:
        p.setImageFilter(flt)
    c.drawImage(img, 0, 0, skia.SamplingOptions(), p)


def sticker_bg(c, cols):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(shader=r.radial((W * 0.5, H * 0.45), 1300, cols)))
    for yy in range(0, H + 46, 46):
        for xx in range(0, W + 46, 46):
            c.drawCircle(xx + (23 if (yy // 46) % 2 else 0), yy, 7, paint(rgb(255, 255, 255, 38)))


def stickerize(c, img, edge=22):
    """Katmani golge + beyaz kesim kenari + kendisi olarak bas."""
    grow = skia.ImageFilters.Dilate(edge, edge)
    _draw_img(c, img, skia.ImageFilters.DropShadowOnly(18, 26, 14, 14, rgb(40, 20, 60, 150), grow))
    _draw_img(c, img, skia.ImageFilters.ColorFilter(skia.ColorFilters.Blend(rgb(255, 255, 255), skia.BlendMode.kSrcIn),
                                                    skia.ImageFilters.Dilate(edge, edge)))
    _draw_img(c, img)


def _trouble(S):
    tr = getattr(S, "trouble", None)
    return (tr[0], tr[1]) if tr else (_hero(S), "scared")


def hero_in_trouble(k, S, who, look, x, ground, s, hat):
    """Sorundaki hayvan: stuck = kar/camur yigininda gomulu (yigin da cikartmanin parcasi), scared, sad."""
    if look == "stuck":
        import story
        h = cr.height(who, s)
        k.save()
        k.clipRect(skia.Rect.MakeLTRB(-5000, -5000, 5000, ground))
        cr.draw(k, who, x, ground + story.SINK * h, s=s, t=0.0, expr="scared", talk=0.9, blink=0.0, look=-0.8,
                arms=(165, 165), tilt=8, hat=hat)
        k.restore()
        snowy = S.place == "snow" or S.weather == "snow"
        cols = [rgb(255, 255, 255), rgb(214, 228, 248)] if snowy else [rgb(160, 110, 70), rgb(115, 75, 45)]
        p = oval_path(x, ground, 0.62 * h, 0.12 * h)
        for ox, rr in ((-0.55, 0.5), (0.55, 0.48)):
            p = skia.Op(p, oval_path(x + ox * 0.62 * h, ground + 0.04 * h, rr * 0.62 * h, 0.1 * h),
                        skia.PathOp.kUnion_PathOp)
        inked(k, [p], paint(shader=r.linear((0, ground - 0.12 * h), (0, ground + 0.12 * h), cols)), w=12)
        return
    cr.draw(k, who, x, ground, s=s, t=0.0, expr="sad" if look == "sad" else "scared", talk=0.9, blink=0.0,
            look=-0.8, arms=(165, 165) if look != "sad" else (-5, -5), tilt=8 if look != "sad" else -9, hat=hat)


# ---------------- konseptler ----------------
def _hero(S):
    for b in S.hook:
        if b.get("who") in cr.SPEC:
            return b["who"]
    others = [n for n in S.cast if n in cr.SPEC]
    return others[0] if others else "lamb"


def _prop(S, xmas):
    """Afisteki dev obje: hikayenin kendi objesi (props, yoksa kitalarda gosterilen). Hikayede obje yoksa None:
    uydurma yedek yok (eskiden 'star'/'umbrella' -> hikayede olmayan obje, A12 ihlali)."""
    big = {"christmas_tree", "pine", "house", "snowman"}
    shown = [x[1] for x in getattr(S, "shows", [])]
    names = [p for p in list(S.all_props) + shown if p not in big]
    if "bell" in S.all_props or (xmas and S.melody == "jingle"):
        return "bell"
    return names[0] if names else None


def problem(S, path, spr, xmas, word=None, bg="yellow", mirror=False):
    """Sorun ani (cikartma): sasirmis Dino + sorundaki hayvan + dev obje; Noel'de sarki adi (obje yerine).
    mirror: figurler aynalanir (Dino sagda, hayvan solda); yazi ve logo yerinde kalir (yazi varken aynalanmaz)."""
    surf = r.new_surface()
    c = surf.getCanvas()
    sticker_bg(c, BG[bg])
    who, look = _trouble(S)
    snowy = S.place == "snow" or S.weather == "snow"
    prop = "snowflake" if look == "stuck" and snowy else _prop(S, xmas)

    def fig(k):
        if mirror and not word:
            k.translate(W, 0)
            k.scale(-1, 1)
        if prop and not word:                           # dev obje sag ustte, kahramanin arkasinda kalmaz
            spr.draw(k, prop, 1720, 250, 420, rot=14)
        r.dino(k, 680, 600, s=2.6, expr="surprised", mouth=1.0, arms=(140, 150), look=1.0, hat=xmas)
        if word:                                        # yazi sag ustte: kahraman biraz kucuk ve asagida
            hero_in_trouble(k, S, who, look, 1320, 1060, 2.25, xmas)
        else:
            hero_in_trouble(k, S, who, look, 1290, 1010, 2.5, xmas)
    stickerize(c, _layer(fig))
    if word:
        _word(c, word)
    logo(c)
    return _finish(surf, path, False, vignette=False)


def trio(S, path, spr, xmas, bg="blue"):
    """Nese (cikartma): Dino ortada sevincle, iki arkadas yanlarda, arkada dev obje (Noel'de agac)."""
    surf = r.new_surface()
    c = surf.getCanvas()
    sticker_bg(c, BG[bg])
    pals = [n for n in S.cast if n in cr.SPEC][:2]
    while len(pals) < 2:
        pals.append(["lamb", "puppy"][len(pals)])
    big = "christmas_tree" if xmas else _prop(S, xmas)

    def fig(k):
        if big:
            spr.draw(k, big, 1640, 330, 560, rot=8)        # sag ustte: Dino'nun arkasinda kaybolmaz
        for name, x, arms in ((pals[0], 360, (150, 90)), (pals[1], 1580, (90, 150))):
            cr.draw(k, name, x, 1110, s=2.0, t=0.0, expr="happy", talk=0.95, blink=0.0, arms=arms, hat=xmas)
        r.dino(k, 960, 680, s=2.4, mouth=1.0, excited=True, arms=(150, 150), hat=xmas)
    stickerize(c, _layer(fig))
    logo(c)
    return _finish(surf, path, False, vignette=False)


# ---------------- sahne afisi (12-23, kullanici secimi: "bolumun kendi sahnesi") ----------------
# Cikartma kalibi (duz zemin + sasirmis Dino + hayvan + obje) renk/yon degisse de her bolumde ayni gorundu
# (kullanici 12-23: "3 bolumdur aynisini dondurup duruyosun"). Simdi afis = bolumun kendi sahnesinden sorun ani:
# mekan, hava, obje ve karakterler bolumden gelir -> her bolumde dogal olarak farkli. Yazi yok, logo var.
BIG_FIT = {"bathtub", "train", "tractor", "bicycle", "boat", "sled", "snowman", "christmas_tree", "bed"}


def _scene_time(P, S):
    """Sorun ani: sorun penceresindeki bir sarki kitasi; kitada gosterilen obje varsa obje ekrandayken."""
    songs = [s for s in P.segs if s["kind"] == "song" and s.get("story") == S.k]
    tr = S.trouble
    ok = (lambda s: True) if not tr else (lambda s: tr[2] <= s["start"] and s["end"] <= tr[3])
    cand = [s for s in songs if ok(s)] or songs
    for t0, _name, _who in S.shows:
        if any(s["start"] <= t0 < s["end"] for s in cand):
            return t0 + 1.2, _who
    s = cand[0]
    return s["start"] + min(2.0, s["dur"] * 0.25), None


def _boxes(S, t):
    """Sahnedeki her ogenin yatay araligi: {ad: (sol, sag)} (karakter, kenar objesi, gosterilen obje)."""
    import story
    b = {}
    for name in S.cast:
        x = S.xs[name]
        hw = 200 if name == "dino" else 0.45 * story.cr.height(name, story.CRIT_S)
        b[name] = (x - hw, x + hw)
    for j, name in enumerate(S.props):
        x, hw = (1790, 120)[j], story.BIG_PROPS.get(name, 190) / 2
        b["prop:" + name] = (x - hw, x + hw)
    for t0, name, who in S.shows:
        if t >= t0 and who in S.xs:
            x = S.xs[who] + (150 if S.xs[who] < 1500 else -150)
            b["show:" + name] = (x - 110, x + 110)
    return b


def scene(P, S, path, spr, places):
    """Bolumun kendi sahnesi: Dino + sorundaki hayvan (+ gosterilen obje) siki kadraj, yazisiz.
    Kadrajin kenarinda yarim kalan oge olursa o oge de tamamen kadraja alinir (12-23, E29)."""
    import story
    t, shower = _scene_time(P, S)
    hero = S.trouble[0] if S.trouble else next((n for n in S.cast if n != "dino"), "dino")
    box = _boxes(S, t)
    keep = {"dino", hero} & set(box)
    keep |= {k for k in box if k.startswith("show:")}
    hx = S.xs.get(hero, 960)
    keep |= {k for k in box if k.startswith("prop:") and k[5:] in BIG_FIT and abs(sum(box[k]) / 2 - hx) < 700}
    for _ in range(6):
        a = min(box[k][0] for k in keep) - 50
        b = max(box[k][1] for k in keep) + 50
        cx, _cy, z = story._cam(("fit", a, b), S)
        L, R = cx - r.W / 2 / z, cx + r.W / 2 / z
        cut = {k for k, (ea, eb) in box.items() if k not in keep and ea < R - 2 and eb > L + 2 and (ea < L or eb > R)}
        if not cut:
            break
        keep |= cut
    print(f"afis {path}: kadraj {sorted(keep)} zum {z:.2f}")
    surf = r.new_surface()
    c = surf.getCanvas()
    story.draw(c, t, P, places, spr, int(t * story.FPS), hud=False, shot=("fit", a, b))
    logo(c)
    return _finish(surf, path, S.place == "night", vignette=True)

def make_three(P, out_prefix):
    """Sahne afisleri: A = 1. hikaye, B = 2. hikaye, C = 3. hikaye (her biri kendi sorun ani).
    Donus: ([yol x3], telefon_onizleme_yolu)."""
    import story
    spr = r.Sprites(outline=14)
    places = story.show.Places()
    st = P.stories
    paths = [f"{out_prefix}_{k}.jpg" for k in "ABC"]
    ims = [scene(P, st[i % len(st)], p, spr, places) for i, p in enumerate(paths)]
    prev = Image.new("RGB", (3 * 220, 128), "white")
    for k, im in enumerate(ims):
        prev.paste(im.resize((210, 118), Image.LANCZOS), (5 + k * 220, 5))
    pp = f"{out_prefix}_onizleme.png"
    prev.save(pp)
    return paths, pp
