"""Halbposen für Max-Gesten, die vom Stand direkt in die Zielpose sprangen (AP-07, R5-AN-06 und Rang 15, 4.12.2026).

Gemini-Bögen (Vorlage: Stand und Zielposen aus dem Spielblatt, je zwei Gesten in einem Bogen; Freigabe Sebastian
4.12. „Gemini-API bis 1 $“), umgerechnet mit tools/grafik_w4/bew_w4.py --probe --hoehe 185:

- quellen/max_zw_bohne_koch.png: R, Halbpose bohne, Halbpose kochloeffel (--zusatzfarben b86f50,c28569,e4a672
  --zusatz-min 0 --saett 1.0, sonst wird die Haut rot; die Schuhe färbt dieses Werkzeug wieder rot)
- quellen/max_zw_pastille.png: R, Halbpose pastille (Bogen mit drei Figuren, --nehmen 2)
- quellen/max_zw_kopf_haende.png: R, Halbpose kopf_schuetteln, Halbpose haende_ansehen
- quellen/max_zw_nudeln.png: R, Halbpose nudeln (--nehmen 2)

bohne und kochloeffel begannen mit einer eigenen Zeichnung: Sie beginnen jetzt im Stand, dann Halbpose, dann die alte
Folge (bei bohne steht der Eimer schon im Stand und in der Halbpose da). Bei den übrigen kommt die Halbpose zwischen Stand und Zielpose und auf dem Rückweg. Die alten Folgen liegen in
quellen/max_halbposen_alt/ (beim ersten Lauf aus dem Spielblatt angelegt).

Aufruf: python3 tools/nacharbeit/max_halbposen.py
"""
import colorsys, json, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = R / "tools/nacharbeit/quellen"
ALT = Q / "max_halbposen_alt"
d = json.loads((R / "game/daten/figuren/max.json").read_text(encoding="utf-8"))
W, H = d["bild"]
# Geste: (Streifen, Nummer der Halbpose im Streifen, Art)
GESTEN = {
    "bohne": ("max_zw_bohne_koch", 1, "vorn"),
    "kochloeffel": ("max_zw_bohne_koch", 2, "vorn"),
    "pastille": ("max_zw_pastille", 1, "hin_zurueck"),
    "kopf_schuetteln": ("max_zw_kopf_haende", 1, "hin_zurueck"),
    "haende_ansehen": ("max_zw_kopf_haende", 2, "hin_zurueck"),
    "nudeln": ("max_zw_nudeln", 1, "hin_zurueck"),
}
SCHUH_ROT = [(228, 59, 68), (162, 38, 51)]

ALT.mkdir(exist_ok=True)
im = None
for g in GESTEN:
    if not (ALT / f"{g}.png").exists():
        im = im or Image.open(R / "game/grafik/figuren/max.png").convert("RGBA")
        sp = im.width // W
        A = d["animationen"][g]
        q = Image.new("RGBA", (W * A["bilder"], H))
        for k in range(A["bilder"]):
            i = A["von"] + k
            q.paste(im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H)), (k * W, 0))
        q.save(ALT / f"{g}.png")
        (ALT / f"{g}.json").write_text(json.dumps({k: A[k] for k in ("bilder", "ms", "schleife", "folge") if k in A}),
                                      encoding="utf-8")
stand = None
if im is None:
    im = Image.open(R / "game/grafik/figuren/max.png").convert("RGBA")
stand = np.asarray(im.crop((0, 0, W, H)))   # erstes Idle-Bild


def bbox(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return xs.min(), ys.max()


def schuhe_rot(b):
    """Im Fußbereich orange-braune Töne (Folge des Farbangleichs) zurück auf das Schuhrot."""
    b = b.copy()
    ys, _ = np.nonzero(b[..., 3] > 0)
    for y in range(ys.max() - 13, ys.max() + 1):
        for x in np.nonzero(b[y, :, 3] > 0)[0]:
            r, g, bl = (int(v) for v in b[y, x, :3])
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, bl / 255)
            if (h < 0.1 or h > 0.95) and s > 0.3 and v > 0.4:
                b[y, x, :3] = SCHUH_ROT[0] if v > 0.6 else SCHUH_ROT[1]
    return b


def halbpose(streifen, nr):
    z = np.asarray(Image.open(Q / f"{streifen}.png").convert("RGBA"))
    zb = json.loads((Q / f"{streifen}.json").read_text(encoding="utf-8"))["bild"][0]
    teile = [z[:, k * zb:(k + 1) * zb] for k in range(z.shape[1] // zb)]
    rx, ry = bbox(teile[0])
    sx, sy = bbox(stand)
    dx, dy = sx - rx, sy - ry
    t = teile[nr]
    if streifen == "max_zw_bohne_koch":
        t = schuhe_rot(t)
    f = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(t[..., 3] > 0)
    f[ys + dy, xs + dx] = t[ys, xs]
    return f


neue = []
tmp = Path(tempfile.mkdtemp())
for g, (streifen, nr, art) in GESTEN.items():
    info = json.loads((ALT / f"{g}.json").read_text(encoding="utf-8"))
    alt = np.asarray(Image.open(ALT / f"{g}.png").convert("RGBA"))
    bilder = [alt[:, k * W:(k + 1) * W] for k in range(info["bilder"])]
    folge_alt = info.get("folge") or list(range(info["bilder"]))
    h = len(bilder)
    bilder.append(halbpose(streifen, nr))
    if art == "vorn":
        bilder.append(stand.copy())
        if g == "bohne":   # der Eimer steht schon vorher da (eigene Fläche im ersten alten Bild)
            from scipy import ndimage
            lab, n = ndimage.label(bilder[0][..., 3] > 0, structure=np.ones((3, 3)))
            groesse = np.bincount(lab.ravel())[1:]
            eimer = lab == (int(np.argsort(groesse)[-2]) + 1)
            for b in bilder[h:]:
                frei = eimer & (b[..., 3] == 0)
                b[frei] = bilder[0][frei]
            # Das Abzeichen auf der Brust geriet beim Farbangleich hautfarben: kleine hautfarbene Fläche mitten im
            # Pullover wieder cyan (hell 2ce8f5, sonst 0099db)
            b = bilder[h]
            c = b[..., :3].astype(int)
            haut = (b[..., 3] > 0) & (c[..., 0] > 150) & (c[..., 0] - c[..., 2] > 40)
            lab, n = ndimage.label(haut)
            for i in range(1, n + 1):
                ys, xs = np.nonzero(lab == i)
                if 6 <= len(ys) <= 80 and 70 <= ys.mean() <= 110:
                    umgebung = b[max(0, ys.min() - 3):ys.max() + 4, max(0, xs.min() - 3):xs.max() + 4]
                    if np.mean(umgebung[..., 2].astype(int) > umgebung[..., 0].astype(int)) > 0.4:   # im blauen Pullover
                        hell = c[ys, xs].sum(-1) > np.median(c[ys, xs].sum(-1))
                        b[ys[hell], xs[hell], :3] = (44, 232, 245)
                        b[ys[~hell], xs[~hell], :3] = (0, 153, 219)
        folge = [h + 1, h + 1, h, h] + folge_alt
    else:   # Halbpose zwischen Stand (0) und dem nächsten Bild, hin und zurück
        folge = []
        for k, i in enumerate(folge_alt):
            if k and folge_alt[k - 1] == 0 and i != 0:
                folge += [h, h]
            if k and folge_alt[k - 1] != 0 and i == 0:
                folge += [h, h]
            folge.append(i)
    png = tmp / f"{g}.png"
    s = Image.new("RGBA", (W * len(folge), H))
    for k, i in enumerate(folge):
        s.paste(Image.fromarray(bilder[i]), (k * W, 0))
    s.save(png)
    png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": info["ms"],
                                                    "schleife": info.get("schleife", False), "bild": [W, H]}),
                                        encoding="utf-8")
    neue.append((g, png.with_suffix(".json")))
    print(g, "Folge", folge)
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("max")
fe.zusammensetzen("max", Wb, Hb, anims, neue, bericht)
print("\n".join(bericht))
