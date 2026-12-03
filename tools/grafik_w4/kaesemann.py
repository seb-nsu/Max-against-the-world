"""Käsemann (Welt 4, nach R10 im Comic-Kanal): Max' ganzes Spielblatt mit gelber Käsemaske und weißem Umhang.

Statt eines eigenen Blatts (das Konzeptblatt F30 zeigt Max von vorn, dafür gibt es keinen Gang) bekommt jedes Bild
von game/grafik/figuren/max.png eine Auflage. So hat der Käsemann alle Bewegungen von Max (Gang, Reden, Gesten):
- Maske: drei Zeilen Käsegelb über die Augenhöhe, vom Hinterkopf bis zur Gesichtskante, mit dunklerem Rand unten
  und einem Knoten am Hinterkopf; Augenweiß und Pupille bleiben frei (Augenlöcher). Augenhöhe aus dem Augenweiß
  (ffffff) im Kopfbereich, sonst wie im letzten Bild derselben Bewegung.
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
    if weiss.any():
        wy, wx = np.nonzero(weiss)
        auge = (int(np.median(wy)), int(wx.max()))
    elif auge_alt is not None:
        auge = auge_alt
    elif haut.any():
        hy, hx = np.nonzero(haut)
        auge = (int(hy.min()) + 4, int(hx.max()) - 3)
    else:
        return auge_alt
    ay, ax = auge
    for dy, c in ((-2, GELB_K), (-1, GELB), (0, GELB), (1, GELB_D), (2, GELB_K)):
        y = ay + dy
        if not 0 <= y < b.shape[0]:
            continue
        zeile = np.nonzero(m[y])[0]
        if len(zeile) == 0:
            continue
        vorn = zeile.max()
        # vom Hinterkopf (erstes Haar- oder Hautpixel links der Augen, höchstens 22 px) bis zur Gesichtskante
        x0 = max(zeile.min(), ax - 22)
        for x in range(x0, vorn):
            if not m[y, x]:
                continue
            px = tuple(b[y, x, :3])
            if px == (255, 255, 255) or (px == (0x18, 0x14, 0x25) and abs(x - ax) <= 2 and dy in (0, 1)):
                continue   # Augenloch
            b[y, x, :3] = c
    # Knoten am Hinterkopf
    zeile = np.nonzero(m[ay])[0]
    if len(zeile):
        hx = max(zeile.min(), ax - 22)
        for dy, dx in ((0, -1), (0, -2), (1, -2), (1, -3), (-1, -2), (2, -3)):
            y, x = ay + dy, hx + dx
            if 0 <= y < b.shape[0] and 0 <= x < b.shape[1]:
                b[y, x] = (*(GELB if dy < 1 else GELB_D), 255)
    return auge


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
