"""
Baslik secimi (7e E2): basa konacak arama ifadesi OLCUMLE secilir.
1) Kesif: bolumun hayvanlari/konusundan tohum ifadeler -> YouTube arama otomatik tamamlamasi (resmi olmayan,
   herkese acik uc nokta) GERCEK aranan sorgulari verir. (Claude'un uydurdugu uzun ifadeleri kimse aramiyordu:
   test run 42226025840, 7/7 ifade oneri 0.)
2) Claude bu gercek sorgulardan bolumu DURUSTCE anlatan en fazla 5 tanesini secer (marka/kanal/uygulama yok).
3) Rekabet: YouTube Data API search.list (ABD, Ingilizce) ilk 10 video -> medyan izlenme ve medyan abone.
   Arama basina 100 kota birimi (5 aday = gunluk kotanin ~%5'i). Yalnizca okuma.
4) Rekabeti en dusuk olan basa yazilir.
5) Tekrar engeli (H16, 11-27 bulgusu: "Winter Song for Kids" iki kez): kanalin son RECENT_N videosunun basligi
   (herkese acik RSS; Telegram, test ciktisi ya da elle yukleme fark etmez) bu ifadeyle basliyorsa aday elenir.
- Kanal dogrulamasi yapilmadan token kullanilmaz (CLAUDE.md).
- Herhangi bir hata bolumu durdurmaz: Claude'un kendi basligi kalir, rapor nedenini yazar.
"""
import json
import re
import statistics
import urllib.parse
import urllib.request

import generate_episode as gen
import upload_youtube as yt

SUGGEST_URL = "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&gl=US&q="
SMALL = {"a", "an", "and", "for", "in", "of", "on", "the", "to", "with"}
BASE_SEEDS = ["animal sounds for", "peekaboo animal", "hide and seek animal", "guess the animal",
              "farm animal sounds", "learn animals for", "dinosaur for kids", "animal songs for"]

PICK_PROMPT = """Asagida YouTube'da GERCEKTEN aranan sorgular var (otomatik tamamlamadan). Bir cocuk bolumunun
basligina konacak arama ifadesini secmemiz gerekiyor.

BOLUM: {about}

SORGULAR:
{queries}

Kurallar:
- Yalnizca bu listeden, harfi harfine ayni yazimla sec.
- Bolumun icerigini DURUSTCE anlatmali (YouTube cocuk iceriginde yaniltici metaveriyi cezalandirir).
- Marka, baska kanal, karakter, uygulama, oyun platformu, kitap, oyuncak ya da baska urun iceren sorgu YOK.
- 3 kelime ve uzeri; ozgul olanlari genel olanlara tercih et.
- En fazla 5 sorgu; uygun sorgu yoksa bos liste.

SADECE gecerli JSON dondur: {{"phrases": ["...", "..."]}}"""


def suggestions(q: str) -> list[str]:
    req = urllib.request.Request(SUGGEST_URL + urllib.parse.quote(q), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read().decode("utf-8", errors="replace"))
    return [str(s).lower().strip() for s in data[1]] if len(data) > 1 else []


STORY_SEEDS = ["farm animals song", "kids song", "nursery rhymes song", "sharing song for", "rain song for",
               "dinosaur song for", "christmas song for", "winter song for", "old macdonald", "jingle bells"]
# H16 (traktor + ses tahmini): 11-30 otomatik tamamlama olcumu -> "guess the animal sounds for kids", "farm animal
# sounds guessing game", "tractor animal sounds", "tractor song for kids", "christmas animal sounds song" gercek aranan.
TRIP_SEEDS = ["guess the animal sound", "guess the animal sounds for", "farm animal sounds", "animal sounds for",
              "tractor song for", "tractor animal", "christmas tractor", "christmas animal sounds", "red tractor"]
FEED_URL = "https://www.youtube.com/feeds/videos.xml?channel_id=" + yt.CHANNEL_ID
RECENT_N = 6


def recent_titles(n: int = RECENT_N) -> list[str]:
    """Kanalin en yeni n videosunun basligi (herkese acik RSS, kimlik yok, kota yok)."""
    import xml.etree.ElementTree as ET
    req = urllib.request.Request(FEED_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        root = ET.fromstring(r.read())
    ns = {"a": "http://www.w3.org/2005/Atom"}
    return [e.findtext("a:title", "", ns) for e in root.findall("a:entry", ns)][:n]


def discover(ep: dict) -> list[str]:
    """Tohumlardan gercek aranan sorgular (tekilsiz, ASCII, 3-8 kelime)."""
    if ep.get("stories"):                              # H7: hikaye-sarki bolumu (H16: yolculukta ayri tohumlar)
        seeds = TRIP_SEEDS if ep.get("format") == "trip" else STORY_SEEDS
        seeds = seeds + [" ".join(s["song_title"].lower().split()[:3]) for s in ep["stories"]]
        seeds += [" ".join(p.split()[:3]) for p in ep.get("title_phrases", [])]
        out = []
        for s in dict.fromkeys(seeds):
            try:
                for q in suggestions(s):
                    if re.fullmatch(r"[a-z0-9' ]+", q) and 3 <= len(q.split()) <= 8 and q not in out \
                            and not re.search(r"\b(story|bedtime|moral)\b", q):
                        out.append(q)
            except Exception as exc:
                print(f"oneri alinamadi ({s}): {exc}", flush=True)
        return out[:120]
    animals = [f["animal"] for f in ep["finds"]]
    seeds = BASE_SEEDS + [f"{a} sound" for a in animals] + [f"{ep['frame']} animals"]
    seeds += [" ".join(p.split()[:3]) for p in ep.get("title_phrases", [])]
    out = []
    for s in dict.fromkeys(seeds):
        try:
            for q in suggestions(s):
                if re.fullmatch(r"[a-z0-9' ]+", q) and 3 <= len(q.split()) <= 8 and q not in out:
                    out.append(q)
        except Exception as exc:
            print(f"oneri alinamadi ({s}): {exc}", flush=True)
    return out[:120]


def pick(ep: dict, queries: list[str]) -> list[str]:
    if ep.get("format") == "trip":
        about = ("Dino (sevimli dinozor) kirmizi traktoruyle duraktan duraga gider; her durakta saklanan, basi dertte "
                 "bir ciftlik hayvanini GERCEK SESINDEN tahmin ederiz ('Who says moo?'), traktor onu kurtarir, hayvan "
                 "romorka biner, sayariz; arada sarkilar: "
                 + "; ".join(f"{s['trouble']['who']} ({s['song_title']}, {s['place']})" for s in ep["stories"])
                 + ". 2-6 yas, Ingilizce. Tercihen hayvan sesi tahmini ya da traktor iceren sorgular sec.")
    elif ep.get("stories"):
        about = ("Dino (sevimli dinozor) ve hayvan arkadaslariyla arka arkaya sarkili cizgi film hikayeleri: "
                 + "; ".join(f"{s['name']} ({s['song_title']}, {s['place']})" for s in ep["stories"])
                 + ". 2-6 yas, Ingilizce, sarkilar kamu mali melodilerle ozgun soz. "
                 + "Tercihen 'song' iceren sorgular sec.")
    else:
        animals = ", ".join(f["animal"] for f in ep["finds"])
        about = (f"Dino (sevimli dinozor) ile saklambac/peekaboo; {ep['frame']} temasi; saklanan hayvanlari "
                 f"gercek seslerinden tahmin etme ({animals}); hareket sarkilari (dans, ziplama); 2-6 yas, Ingilizce. "
                 f"Bolum adi: {ep.get('title_rest', '')}")
    try:
        got = gen._ask(PICK_PROMPT.format(about=about, queries="\n".join(queries)), max_tokens=800).get("phrases", [])
    except Exception as exc:                           # API yok/kredi bitti: senaryodaki adaylar + anahtar kelime
        print(f"Sorgu secimi Claude'suz yapiliyor: {str(exc)[:120]}", flush=True)
        # 12-07: anahtar kelimeyle eslesme alakasiz sorgu secti ("farm animals song meme", rutin bolumu) ->
        # yalniz senaryonun kendi ifadeleri ya da onlari iceren uzantilar; uygunsuz eki olanlar atilir
        phr = ep.get("title_phrases", [])
        bad = ("meme", "remix", "prank", "scary", "horror", "lyrics", "slowed", "sped up", "tiktok")
        got = [q for q in [p for p in phr if p in queries] + [q for q in queries if any(p in q for p in phr)]
               if not any(b in q for b in bad)]
    return [p for p in dict.fromkeys(str(x).lower().strip() for x in got) if p in queries][:5]


def competition(api, q: str) -> dict:
    ids = [it["id"]["videoId"] for it in api.search().list(
        part="id", q=q, type="video", maxResults=10, regionCode="US", relevanceLanguage="en",
        safeSearch="strict").execute().get("items", [])]
    if not ids:
        return {"views": 0, "subs": 0, "n": 0}
    vids = api.videos().list(part="statistics,snippet", id=",".join(ids)).execute().get("items", [])
    views = [int(v["statistics"].get("viewCount", 0)) for v in vids]
    chans = list({v["snippet"]["channelId"] for v in vids})
    subs = [int(c["statistics"].get("subscriberCount", 0)) for c in api.channels().list(
        part="statistics", id=",".join(chans)).execute().get("items", [])]
    return {"views": int(statistics.median(views)) if views else 0,
            "subs": int(statistics.median(subs)) if subs else 0, "n": len(ids)}


def title_case(q: str) -> str:
    return " ".join(w if (k and w in SMALL) else w[:1].upper() + w[1:] for k, w in enumerate(q.split()))


def build_title(phrase: str, rest: str) -> str:
    t = f"{title_case(phrase)} | {rest} | Thumpy Meadow" if rest else f"{title_case(phrase)} | Thumpy Meadow"
    return t if len(t) <= 90 else f"{title_case(phrase)} | Thumpy Meadow"


def _num(n: int) -> str:
    return f"{n / 1e6:.1f}M" if n >= 1e6 else f"{n / 1e3:.0f}K" if n >= 1e3 else str(n)


def apply_title(ep: dict) -> dict:
    """ep['title'] ve ep['title_report'] gunceller. Hata olursa baslik degismez."""
    report = []
    try:
        queries = discover(ep)
        report.append(f"Gercek aranan sorgu: {len(queries)} adet bulundu")
        phrases = pick(ep, queries) if queries else []
        if not phrases:
            raise ValueError("bolume uyan gercek sorgu secilemedi")
        try:
            recent = [t.lower() for t in recent_titles()]
            dup = [p for p in phrases if any(t.startswith(p) for t in recent)]
            if dup:
                report.append(f"Tekrar engeli (son {RECENT_N} video bununla basliyor): " + ", ".join(dup))
            phrases = [p for p in phrases if p not in dup]
        except Exception as exc:                       # RSS okunamazsa engel atlanir, olcum surer
            report.append(f"Tekrar engeli atlandi (RSS okunamadi: {str(exc)[:80]})")
        if not phrases:
            raise ValueError("tum adaylar son videolarin basinda kullanilmis")
        yt.verify_channel()
        api = yt._youtube()
        rows = []
        for p in phrases:
            c = competition(api, p)
            rows.append((p, c))
            report.append(f"- \"{p}\": ilk 10 medyan izlenme {_num(c['views'])}, medyan abone {_num(c['subs'])}")
        ok = [r for r in rows if r[1]["n"]]
        if not ok:
            raise ValueError("arama sonucu bos")
        best = min(ok, key=lambda r: (r[1]["views"], r[1]["subs"]))
        ep["title"] = build_title(best[0], ep.get("title_rest", ""))[:100]
        report.append(f"SECILEN: \"{best[0]}\" (gercek aranan, rekabet en dusuk)")
    except Exception as exc:
        report.append(f"Olcum yapilamadi ({str(exc)[:150]}); Claude'un basligi kaldi.")
    ep["title_report"] = report
    return ep
