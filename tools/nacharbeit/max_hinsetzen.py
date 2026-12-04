"""Max setzt sich ohne Kiste (AP-07, R5-AN-04, 4. Dezember 2026).

In der alten Folge tauchte ab dem zweiten Bild eine braune Kiste unter Max auf. Gespielt wird die Geste nur in der
Trainingsszene in der Werkstatt (W2_TRAI_MAX_0040/0130), wo Max sich auf den Wurfhebel setzt; der Hebel steht dort als
Requisit im Raum. Das Werkzeug nimmt die Kiste aus allen neun Bildern: größte zusammenhängende braune Fläche unterhalb
der Hüfte, alles im Kistenrechteck unterhalb der Sitzkante, danach wird der Umriss um Max' Beine im Rechteck neu
gezogen. Die Folge (Wiederholungen) bleibt.

Außerdem rutschten ab dem zweiten Bild die Füße um gut 30 px nach rechts (das Auge sah einen Sprung, zusammen mit
dem Wechsel in die Dreiviertel-Ansicht). Jedes Bild wird jetzt so verschoben, dass die Schuhe dort bleiben, wo sie im
Stand stehen; einzelne Streupixel (unter 10 px, nicht mit Max verbunden) fallen weg. Weil der Sitz dadurch weiter
links liegt, steht Max in welt_2.gd (HEBEL_SITZ) entsprechend weiter rechts. Die Katapult-Geste startet aus diesem
Sitz: ihre drei Sitzbilder werden um dieselbe Strecke verschoben, der Absprung um die Hälfte, Flug und Landung
nicht, damit die Landung dort bleibt, wo sie vorher war (Quelle
quellen/max_katapult.png, die unveränderten alten Bilder).

Aufruf: python3 tools/nacharbeit/max_hinsetzen.py (liest tools/nacharbeit/quellen/max_hinsetzen.png; beim ersten
Lauf wird diese Quelle, die alten Bilder mit Kiste, aus dem Spielblatt angelegt)
"""
import json, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

QUELLE = R / "tools/nacharbeit/quellen/max_hinsetzen.png"
BRAUN = np.array([115, 62, 57])
UMRISS = np.array([38, 43, 68])
d = json.loads((R / "game/daten/figuren/max.json").read_text(encoding="utf-8"))
W, H = d["bild"]
A = d["animationen"]["hinsetzen"]
N = A["bilder"]
KAT = d["animationen"]["katapult"]
QUELLE_KAT = R / "tools/nacharbeit/quellen/max_katapult.png"
for ziel, anim in ((QUELLE, A), (QUELLE_KAT, KAT)):
    if not ziel.exists():
        im = Image.open(R / "game/grafik/figuren/max.png").convert("RGBA")
        sp = im.width // W
        q = Image.new("RGBA", (W * anim["bilder"], H))
        for k in range(anim["bilder"]):
            i = anim["von"] + k
            q.paste(im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H)), (k * W, 0))
        q.save(ziel)


def ohne_kiste(a):
    rgb = a[..., :3].astype(int)
    op = a[..., 3] > 0
    braun = op & (np.abs(rgb - BRAUN).sum(-1) < 6)
    braun[:125] = False                      # oberhalb der Hüfte ist Braun Kleidung
    if not braun.any():
        return a
    lab, _ = ndimage.label(ndimage.binary_dilation(braun, iterations=2))
    braun &= lab == np.argmax(np.bincount(lab[braun]))   # nur die Kiste, nicht die Schuhe
    ys, xs = np.nonzero(braun)
    rect = np.zeros_like(op)
    rect[ys.min() - 2:ys.max() + 3, xs.min() - 2:xs.max() + 3] = True
    umr = op & (np.abs(rgb - UMRISS).sum(-1) < 6)
    weg = rect & (braun | umr)
    unter = rect.copy()
    unter[:ys.min() + 2] = False
    weg |= unter & op
    b = a.copy()
    b[weg] = 0
    voll = b[..., 3] > 0
    nb = np.zeros_like(voll)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nb |= np.roll(np.roll(voll, dy, 0), dx, 1)
    neu = rect & ~voll & nb
    b[neu, :3] = UMRISS
    b[neu, 3] = 255
    return b


def schuhe_x(a):
    r = (a[..., 0] > 170) & (a[..., 1] < 100) & (a[..., 3] > 0)
    r[:170] = False
    return float(np.nonzero(r)[1].mean())


def ohne_streupixel(a):
    lab, n = ndimage.label(a[..., 3] > 0, structure=np.ones((3, 3)))
    groesse = np.bincount(lab.ravel())
    b = a.copy()
    b[(lab > 0) & (groesse[lab] < 10)] = 0
    return b


def verschieben(a, dx):
    b = np.zeros_like(a)
    if dx < 0:
        b[:, :dx] = a[:, -dx:]
    elif dx > 0:
        b[:, dx:] = a[:, :-dx]
    else:
        b = a.copy()
    return b


quelle = np.asarray(Image.open(QUELLE).convert("RGBA"))
folge = A.get("folge") or list(range(N))
bilder = [ohne_streupixel(ohne_kiste(quelle[:, k * W:(k + 1) * W].copy())) for k in range(N)]
STAND_X = schuhe_x(bilder[0])
versatz = [round(STAND_X - schuhe_x(b)) for b in bilder]
bilder = [verschieben(b, dx) for b, dx in zip(bilder, versatz)]
tmp = Path(tempfile.mkdtemp()); png = tmp / "max_hinsetzen.png"
streifen = Image.new("RGBA", (W * len(folge), H))
for k, i in enumerate(folge):
    streifen.paste(Image.fromarray(bilder[i]), (k * W, 0))
streifen.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": A["ms"], "schleife": False, "bild": [W, H]}),
                                    encoding="utf-8")
kat = np.asarray(Image.open(QUELLE_KAT).convert("RGBA"))
kfolge = KAT.get("folge") or list(range(KAT["bilder"]))
kpng = tmp / "max_katapult.png"
kstreifen = Image.new("RGBA", (W * len(kfolge), H))
for k, i in enumerate(kfolge):
    # Sitzbilder (0 bis 2) ganz mit dem Sitz, Absprung (3) halb, Flug und Landung bleiben, wo sie waren
    dx = {0: versatz[-1], 1: versatz[-1], 2: versatz[-1], 3: versatz[-1] // 2}.get(i, 0)
    kstreifen.paste(Image.fromarray(verschieben(kat[:, i * W:(i + 1) * W].copy(), dx)), (k * W, 0))
kstreifen.save(kpng)
kpng.with_suffix(".json").write_text(json.dumps({"bilder": len(kfolge), "ms": KAT["ms"], "schleife": KAT["schleife"],
                                                 "bild": [W, H]}), encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("max")
fe.zusammensetzen("max", Wb, Hb, anims, [("hinsetzen", png.with_suffix(".json")),
                                         ("katapult", kpng.with_suffix(".json"))], bericht,
                 fest={"katapult"})
print("\n".join(bericht))
