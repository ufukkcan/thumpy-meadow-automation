"""Onayli bolumu YouTube'a gizli + zamanlanmis yukler (kullanici onayi 2026-12-30). main kodunu kullanir: python yayinla.py VIDEO"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
import publish_artifact as P
import scheduler
import telegram_bot as tg
import upload_youtube as yt

HERE = Path(__file__).parent
ID, AT = "2026-12-30-rain-rain", "2026-12-30T20:30:00Z"


def main():
    done = json.loads(P.DONE.read_text(encoding="utf-8")) if P.DONE.exists() else {}
    if ID in done:
        print("Zaten yuklendi:", done[ID]); return
    m = re.match(r"BASLIK: (.+?)\n\n(.+?)\n\nETIKETLER: (.+?)\s*$", (HERE / "baslik_aciklama.txt").read_text(encoding="utf-8-sig").replace("\r\n", "\n"), re.S)
    title, desc, tags = m.group(1), m.group(2), [x.strip() for x in m.group(3).split(",")]
    assert "Lotte V" in desc and len(title) <= 100 and sum(map(len, tags)) + 2 * len(tags) < 480
    h, same = P.thumb_conflicts(HERE / "afis.jpg", done)
    if same:
        raise RuntimeError(f"afis cok benzer: {same}")
    at, slot, human = scheduler.fixed_publish_time(AT)
    yt.verify_channel()
    vid = yt.upload(sys.argv[1], title, desc, tags, at)
    done[ID] = {"video_id": vid, "publish_at": at, "title": title, "run_id": 0, "thumbnail": "rain_film/afis.jpg", "thumb_dhash": f"{h:016x}"}
    P.DONE.write_text(json.dumps(done, ensure_ascii=False, indent=2), encoding="utf-8")
    scheduler.record_upload(vid, at, slot)
    ok, msg = yt.set_thumbnail(vid, str(HERE / "afis.jpg"))
    st = yt._youtube().videos().list(part="status", id=vid).execute()["items"][0]["status"]
    out = (f"Yuklendi (gizli, zamanlanmis): https://youtu.be/{vid}\nBaslik: {title}\nYayin: {human}\n{msg}\n"
           f"Durum: {st.get('privacyStatus')} | publishAt {st.get('publishAt')} | cocuklara ozel {st.get('madeForKids')}")
    print(out)
    try:
        tg.send_photo(str(HERE / "afis.jpg"), caption="Kucuk resim"); tg.send_message(out)
    except Exception as e:
        print("Telegram bildirimi gonderilemedi:", type(e).__name__)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        try:
            tg.send_message(f"Rain, Rain, Go Away YUKLENMEDI: {type(e).__name__}: {str(e)[:300]}")
        except Exception:
            pass
        raise
