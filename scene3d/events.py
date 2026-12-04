"""Carpisma anlari (Blender'siz; yerelde test edilir).
Blender kati cisim temaslarini Python'a vermez; her nesnenin kare kare konumundan hiz degisimi bulunur.
Serbest duste hiz kare basina g/fps (~0,3 m/sn) degisir; temasta birkac m/sn -> esik bunu ayirir."""
import math


def impacts(tracks, fps, thresh=2.2, debounce=4, min_drop=0.5):
    """tracks: {ad: [(x, y, z), ...]} (kare 1'den itibaren). Donus: [{"t", "frame", "obj", "strength"}] zamana gore.
    Temas = hiz vektoru bir karede thresh (m/sn) uzeri degisir VE nesne once asagi gidiyordu (vz < -min_drop).
    Ayni nesnenin ardisik temaslari arasinda en az debounce kare."""
    out = []
    for name, pts in tracks.items():
        vel = [None]
        for i in range(1, len(pts)):
            a, b = pts[i - 1], pts[i]
            vel.append(tuple((b[k] - a[k]) * fps for k in range(3)))
        last = -10 ** 9
        for i in range(2, len(pts)):
            v0, v1 = vel[i - 1], vel[i]
            dv = math.sqrt(sum((v1[k] - v0[k]) ** 2 for k in range(3)))
            if max(abs(c) for c in v0 + v1) > 40:     # fiziksel olmayan hiz (isinlanma vb.) -> carpisma degil
                continue
            if dv > thresh and v0[2] < -min_drop and i - last >= debounce:
                # donus noktasi pts[i-1] = kare i (kare 1 -> t=0)
                out.append({"t": round((i - 1) / fps, 3), "frame": i, "obj": name, "strength": round(dv, 2)})
                last = i
    out.sort(key=lambda e: (e["t"], e["obj"]))
    return out
