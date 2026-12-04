"""Käsemann (Welt 4, nach R10 im Comic-Kanal): Max' ganzes Spielblatt mit gelber Käsemaske und weißem Umhang.

Statt eines eigenen Blatts (das Konzeptblatt F30 zeigt Max von vorn, dafür gibt es keinen Gang) bekommt jedes Bild
von game/grafik/figuren/max.png eine Auflage. So hat der Käsemann alle Bewegungen von Max (Gang, Reden, Gesten):
- Maske: Augenmaske nur über dem Gesicht mit Kontur und Käseloch, ein dünnes Band nach hinten zum Knoten am
  Hinterkopf; Augenweiß und Pupille bleiben frei (Augenlöcher). Einzelheiten in maske().
- Umhang: hinter dem Rücken vom Nacken bis kurz über die Knie, nach unten breiter, nur auf leeren Pixeln (hinter
  der Figur), mit Kontur. Die Figuren schauen im Blatt nach rechts, der Rücken ist links.
Schreibt game/grafik/figuren/max_kaesemann.png und game/daten/figuren/max_kaesemann.json (Animationen wie max).

Aufruf: python3 tools/grafik_w4/kaesemann.py [vorschau.png]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
FIG = WURZEL / "game" / "grafik" / "figuren"
DATEN = WURZEL / "game" / "daten" / "figuren"
GELB, GELB_D, GELB_K = (0xf6, 0xdc, 0x6a), (0xe2, 0xb8, 0x3a), (0xb8, 0x86, 0x2a)
WEISS, WEISS_S, KONTUR = (0xf4, 0xf4, 0xf8), (0xc6, 0xd6, 0xe7), (0x26, 0x2b, 0x44)
HAUT, HAAR = (0xe8, 0xb7, 0x96), (0x73, 0x3e, 0x39)


def farbe(b, c):
    return (b[..., :3] == c).all(-1) & (b[..., 3] > 0)


def maske(b, auge_alt):
    """Käsemaske über den Augen (Überarbeitung 4.12. abends, Sebastian: der durchgehende gelbe Balken gefiel nicht).

    Seitenansicht (ein Auge, Blick nach rechts): eine Augenmaske nur über dem Gesicht, von der Braue bis zum Wangenknochen und
    vom Auge acht Pixel nach hinten bis zur Gesichtskante, an den Enden abgerundet, mit dunkler Kontur oben, unten und hinten, Schatten
    unten und einem Käseloch; das Auge bleibt als Loch frei. Nach hinten läuft nur ein schmales Band (zwei Zeilen)
    durchs Haar bis zum Knoten am Hinterkopf.
    Vorderansicht (zwei Augen): die Maske über beiden Augen mit Kontur, Löcher an den Augen.
    Augenhöhe aus dem Augenweiß (ffffff) im Kopfbereich, sonst wie im letzten Bild derselben Bewegung.
    """
    m = b[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    if len(ys) == 0:
        return auge_alt
    oben, hoehe = ys.min(), ys.max() - ys.min() + 1
    kopf = slice(oben, oben + max(8, int(hoehe * 0.3)))
    weiss = farbe(b, (255, 255, 255))
    weiss[:kopf.start] = False
    weiss[kopf.stop:] = False
    haut = farbe(b, HAUT)
    haut[:kopf.start] = False
    haut[kopf.stop:] = False
    frontal = False
    if weiss.any():
        wy, wx = np.nonzero(weiss)
        auge = (int(np.median(wy)), int(wx.max()), int(wx.min()))
        frontal = wx.max() - wx.min() > 6
    elif auge_alt is not None:
        # ohne Augenweiß (gebückt, Augen zu): gleiche Lage zum Scheitel und zur Gesichtskante wie zuletzt
        dy_o, dx_v, br = auge_alt
        y = oben + dy_o
        zeile = np.nonzero(m[min(max(y, 0), b.shape[0] - 1)])[0]
        if len(zeile) == 0:
            return auge_alt
        auge = (y, int(zeile.max()) - dx_v, int(zeile.max()) - dx_v - br)
    elif haut.any():
        hy, hx = np.nonzero(haut)
        auge = (int(hy.min()) + 4, int(hx.max()) - 3, int(hx.max()) - 3)
    else:
        return auge_alt
    ay, ax, ax_l = auge
    zeile_auge = np.nonzero(m[ay])[0]
    relativ = (ay - oben, (int(zeile_auge.max()) - ax) if len(zeile_auge) else 3, ax - ax_l)
    loch = np.zeros(m.shape, bool)
    feld = np.zeros(m.shape, bool)

    def ist_auge(y, x):
        px = tuple(b[y, x, :3])
        return px == (255, 255, 255) or (px == (0x18, 0x14, 0x25) and (ax_l - 1 <= x <= ax + 1) and abs(y - ay) <= 1)

    if frontal:
        reihen = {-2: (ax_l - 2, ax + 2), -1: (ax_l - 3, ax + 3), 0: (ax_l - 3, ax + 3), 1: (ax_l - 3, ax + 3),
                  2: (ax_l - 2, ax + 2)}
    else:
        # abgerundet: oben und unten kürzer, vorn bis an die Gesichtskante
        reihen = {-3: (ax - 4, None), -2: (ax - 7, None), -1: (ax - 8, None), 0: (ax - 8, None), 1: (ax - 8, None),
                  2: (ax - 7, None), 3: (ax - 5, None)}
    for dy, (x0, x1) in reihen.items():
        y = ay + dy
        if not 0 <= y < b.shape[0]:
            continue
        zeile = np.nonzero(m[y])[0]
        if len(zeile) == 0:
            continue
        x1 = zeile.max() if x1 is None else min(x1, zeile.max())
        for x in range(max(x0, zeile.min()), x1 + 1 if frontal else x1):   # Seitenansicht: Gesichtskontur bleibt
            if not m[y, x]:
                continue
            if ist_auge(y, x):
                loch[y, x] = True
            else:
                feld[y, x] = True
    if not feld.any():
        return relativ
    # Füllung, Schatten in der unteren Reihe, Kontur am Rand (oben, unten, hinten) und um die Augenlöcher
    fy, fx = np.nonzero(feld)
    for y, x in zip(fy, fx):
        b[y, x, :3] = GELB_D if y >= ay + 1 else GELB
    fp = np.pad(feld | loch, 1)
    rand = feld & ~(fp[:-2, 1:-1] & fp[2:, 1:-1] & fp[1:-1, :-2])
    if frontal:
        rand = feld & ~(fp[:-2, 1:-1] & fp[2:, 1:-1] & fp[1:-1, :-2] & fp[1:-1, 2:])
    lp = np.pad(loch, 1)
    um_loch = feld & (lp[:-2, 1:-1] | lp[2:, 1:-1] | lp[1:-1, :-2] | lp[1:-1, 2:])
    b[rand | um_loch, :3] = GELB_K
    # ein Käseloch hinter dem Auge (Seitenansicht)
    if not frontal:
        for y, x in ((ay - 1, ax - 4), (ay, ax - 5)):
            if 0 <= y < b.shape[0] and 0 <= x < b.shape[1] and feld[y, x] and not (rand | um_loch)[y, x]:
                b[y, x, :3] = GELB_D
                break
        # dünnes Band durchs Haar nach hinten, Knoten am Hinterkopf
        zeile = np.nonzero(m[ay])[0]
        if len(zeile):
            hx = zeile.min()
            for x in range(hx + 1, ax - 8):
                for y, c in ((ay - 1, GELB), (ay, GELB_K)):
                    if m[y, x]:
                        b[y, x, :3] = c
            for dy, dx, c in ((0, 0, GELB_D), (-1, 0, GELB_K), (1, 0, GELB_K), (0, -1, GELB), (1, -1, GELB_D),
                              (1, -2, GELB_K), (-1, -1, GELB_K)):
                y, x = ay + dy, hx + dx
                if 0 <= y < b.shape[0] and 0 <= x < b.shape[1]:
                    b[y, x] = (*c, 255)
    return relativ


def umhang(b, welle):
    m = b[..., 3] > 0
    ys = np.nonzero(m.any(1))[0]
    if len(ys) == 0:
        return
    oben, unten = ys.min(), ys.max()
    hoehe = unten - oben + 1
    y0, y1 = oben + int(hoehe * 0.23), oben + int(hoehe * 0.74)
    neu = np.zeros(m.shape, bool)
    # Außenkante als gerade Linie vom Nacken schräg nach hinten unten (fällt glatt, folgt nicht dem Rücken)
    z0 = np.nonzero(m[y0])[0]
    if len(z0) == 0:
        return
    xn = z0.min()
    for y in range(y0, y1 + 1):
        zeile = np.nonzero(m[y])[0]
        if len(zeile) == 0:
            continue
        t = (y - y0) / max(1, y1 - y0)
        linie = int(round(xn - 2 - (12 + welle) * t))
        rueck = zeile.min()
        for x in range(max(0, min(linie, rueck - 2)), rueck + 8):
            if not m[y, x]:
                neu[y, x] = True
    if not neu.any():
        return
    b[neu] = (*WEISS, 255)
    # Schatten innen (nah am Körper), Kontur außen und unten
    nm = np.pad(neu, 1)
    rand = neu & ~(nm[:-2, 1:-1] & nm[2:, 1:-1] & nm[1:-1, :-2] & nm[1:-1, 2:])
    ny, nx = np.nonzero(neu)
    for y, x in zip(ny, nx):
        if x + 1 < m.shape[1] and m[y, x + 1] and not neu[y, x + 1] and y > y0 + 2:
            b[y, x, :3] = WEISS_S
    # zwei Falten: schräge Schattenlinien von halber Höhe nach unten
    for f in (4, 9):
        for y in range(y0 + (y1 - y0) // 3, y1):
            t = (y - y0) / max(1, y1 - y0)
            x = int(round(xn - 2 - (12 + welle) * t * (f / 14.0))) - 1
            if 0 <= x < m.shape[1] and neu[y, x]:
                b[y, x, :3] = WEISS_S
    b[rand, :3] = KONTUR


def main():
    d = json.loads((DATEN / "max.json").read_text(encoding="utf-8"))
    w, h = d["bild"]
    spalten = int(d.get("spalten", 0)) or 10 ** 6
    sp = np.asarray(Image.open(FIG / "max.png").convert("RGBA")).copy()
    gesamt = max(int(a["von"]) + int(a["bilder"]) for a in d["animationen"].values())
    nach_bild = {}
    for name, a in d["animationen"].items():
        for i in range(int(a["bilder"])):
            nach_bild[int(a["von"]) + i] = (name, i)
    auge = {}
    for n in range(gesamt):
        r, c = divmod(n, spalten)
        b = sp[r * h:(r + 1) * h, c * w:(c + 1) * w]
        name, i = nach_bild.get(n, ("", 0))
        welle = 2 if name.startswith("walk") and i % 2 else 0
        umhang(b, welle)
        auge[name] = maske(b, auge.get(name))
    Image.fromarray(sp).save(FIG / "max_kaesemann.png")
    d["quelle"] = "tools/grafik_w4/kaesemann.py (Max' Blatt mit Käsemaske und Umhang)"
    (DATEN / "max_kaesemann.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if len(sys.argv) > 1:
        bilder = [0, 8, 10, 12, 14]
        o = Image.new("RGBA", (w * len(bilder), h), (120, 90, 60, 255))
        for k, n in enumerate(bilder):
            r, c = divmod(n, spalten)
            o.alpha_composite(Image.fromarray(sp[r * h:(r + 1) * h, c * w:(c + 1) * w]), (k * w, 0))
        o.resize((o.width * 2, o.height * 2), Image.NEAREST).save(sys.argv[1])
    print("max_kaesemann", gesamt, "Bilder")


if __name__ == "__main__":
    main()
