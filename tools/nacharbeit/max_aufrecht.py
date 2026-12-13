"""Max aufrecht (Prüffunde 371/374): im Finale steht Max vor dem Supermarkt gerade, die Hände aus den Taschen.

Quelle: tools/nacharbeit/quellen/max_aufrecht/stand.png (Gemini aus dem Stand, auf die Palette des Bogens
gerundet). Der Kopf kommt aus den gemalten Bildern: für stand_aufrecht der Kopf aus idle 0, für talk_aufrecht je
Bild der Kopf aus talk 0 bis 5 (Mundformen), jeweils oberhalb der Kapuze und an der Nase ausgerichtet. Die Füße
stehen wie im Stand (unterste Zeile, Schuhspitze). Die beiden Bewegungen hängen am Ende des Bogens; das Skript
ersetzt sie bei jedem Lauf.
Danach: python3 tools/grafik_w4/kaesemann.py (Käsemann-Bogen aus max.png) und python3 tools/schritt.py.
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
KAPUZE = (58, 68, 102)
HAUT = (232, 183, 150)


def kapuze_oben(c):
    for y in range(c.shape[0]):
        if np.all(c[y, :, :3] == KAPUZE, -1).sum() > 15:
            return y
    raise ValueError("keine Kapuze")


def nase(c, y0, y1):
    m = np.all(c[y0:y1, :, :3] == HAUT, -1) & (c[y0:y1, :, 3] > 0)
    return int(np.nonzero(m.any(0))[0].max())


def main():
    pj, pp = R / "game/daten/figuren/max.json", R / "game/grafik/figuren/max.png"
    d = json.loads(pj.read_text(encoding="utf-8"))
    im = np.asarray(Image.open(pp).convert("RGBA")).copy()
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    A = d["animationen"]
    for an in ("stand_aufrecht", "talk_aufrecht"):
        A.pop(an, None)

    def zelle(k):
        return (k // sp) * h, (k % sp) * w

    def bild(an, i):
        y, x = zelle(A[an]["von"] + i)
        return im[y:y + h, x:x + w].copy()

    idle = bild("idle", 0)
    q = np.asarray(Image.open(R / "tools/nacharbeit/quellen/max_aufrecht/stand.png").convert("RGBA"))
    koerper = np.zeros_like(idle)
    # Füße: unterste Zeile wie im Stand, Schuhspitze (rechtester Pixel der untersten 6 Zeilen) wie im Stand
    u_idle = int(np.nonzero((idle[..., 3] > 0).any(1))[0].max())
    sp_idle = int(np.nonzero((idle[u_idle - 5:u_idle + 1, :, 3] > 0).any(0))[0].max())
    sp_q = int(np.nonzero((q[-6:, :, 3] > 0).any(0))[0].max())
    y0, x0 = u_idle + 1 - q.shape[0], sp_idle - sp_q
    koerper[y0:y0 + q.shape[0], x0:x0 + q.shape[1]] = q
    licht = (idle[..., 1] > 180) & (idle[..., 2] > 180) & (idle[..., 0] < 120) & (idle[..., 3] > 0)
    koerper[licht & (koerper[..., 3] > 0)] = idle[licht & (koerper[..., 3] > 0)]   # Leuchtstreifen an der Brust
    kn = kapuze_oben(koerper)
    nase_k = nase(koerper, kn - 30, kn - 5)

    def mit_kopf(quelle):
        ka = kapuze_oben(quelle)
        dy = kn - ka
        dx = nase_k - nase(quelle, ka - 30, ka - 5)
        n = koerper.copy()
        n[:kn - 1] = 0                                   # Kopf der Vorlage weg (bis über die Kapuze)
        for y in range(0, ka - 1):
            ty = y + dy
            if 0 <= ty < kn - 1 + 2:
                zeile = quelle[y]
                for x in np.nonzero(zeile[:, 3] > 0)[0]:
                    tx = x + dx
                    if 0 <= tx < w:
                        n[ty, tx] = zeile[x]
        return n

    zellen = [mit_kopf(idle)] + [mit_kopf(bild("talk", i)) for i in range(A["talk"]["bilder"])]
    frei = max(v["von"] + v["bilder"] for v in A.values())
    if frei + len(zellen) > sp * (im.shape[0] // h):
        raise SystemExit("kein Platz am Bogenende")
    for i, c in enumerate(zellen):
        y, x = zelle(frei + i)
        im[y:y + h, x:x + w] = c
    A["stand_aufrecht"] = {"von": frei, "bilder": 1, "ms": 400, "schleife": True}
    A["talk_aufrecht"] = {"von": frei + 1, "bilder": 6, "ms": 110, "schleife": True,
                          "folge": list(A["talk"].get("folge", range(6)))}
    Image.fromarray(im).save(pp, optimize=True)
    pj.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("stand_aufrecht", frei, "talk_aufrecht", frei + 1)


if __name__ == "__main__":
    main()
