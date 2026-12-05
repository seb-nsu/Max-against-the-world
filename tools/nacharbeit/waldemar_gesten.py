"""Waldemar singt sein Musical und setzt sich ins Fußbad mit mehr Bildern (AP-07, Rang 10 und 16, 4. Dezember 2026).

Bisher: musical drei Bilder (Stand, Mund auf, Arm hoch), fussbad zwei Bilder ohne Hinsetzen. Neue Posen aus zwei
Gemini-Bögen (Vorlage: Stand und alte Posen aus dem Spielblatt; Freigabe Sebastian 4.12. „Gemini-API bis 1 $“ für
AP-07-Zwischenbilder), umgerechnet mit tools/grafik_w4/bew_w4.py --probe:

- quellen/waldemar_musical_neu.png (--posen 4 --ref-pose 3): R, Arm halb, Arm hoch und zurückgelehnt, Hand auf der
  Brust, Schritt nach vorn (der letzte bleibt draußen: Buch und Füße passen nicht)
- quellen/waldemar_fussbad_neu.png (--posen 4 --ref-pose 1): R, Stand am Zuber (bleibt draußen, er stünde neben dem
  Zuber), Fuß über dem Zuber, Planschen mit Spritzern, Zehen wackeln

Das Musical wird an R ausgerichtet, das Fußbad am Zuber der alten Bilder (der Zuber bleibt stehen); das Fußbad
beginnt mit einem Bild Stand, damit der Einbau es wie bisher an den Stand legt. Das Fußbad wird mit
3,2 s gehalten (gesten_welt_1.gd): Die Folge ist genau so lang, das Hinsetzen läuft deshalb nur einmal.

Aufruf: python3 tools/nacharbeit/waldemar_gesten.py
"""
import json, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = R / "tools/nacharbeit/quellen"
ALT = Q / "waldemar_alt"
d = json.loads((R / "game/daten/figuren/waldemar.json").read_text(encoding="utf-8"))
W, H = d["bild"]
ALT.mkdir(exist_ok=True)
im = Image.open(R / "game/grafik/figuren/waldemar.png").convert("RGBA")
sp = im.width // W
for g in ("musical", "fussbad"):
    if not (ALT / f"{g}.png").exists():
        A = d["animationen"][g]
        q = Image.new("RGBA", (W * A["bilder"], H))
        for k in range(A["bilder"]):
            i = A["von"] + k
            q.paste(im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H)), (k * W, 0))
        q.save(ALT / f"{g}.png")
        (ALT / f"{g}.json").write_text(json.dumps({k: A[k] for k in ("bilder", "ms", "schleife", "folge") if k in A}),
                                      encoding="utf-8")
stand = np.asarray(im.crop((0, 0, W, H)))


def zellen(png, w):
    a = np.asarray(Image.open(png).convert("RGBA"))
    return [a[:, k * w:(k + 1) * w] for k in range(a.shape[1] // w)]


def streifen_aus(name):
    w = json.loads((Q / f"{name}.json").read_text(encoding="utf-8"))["bild"][0]
    return zellen(Q / f"{name}.png", w)


P, T = 80, 40   # Rand links, rechts und oben: ausgestreckte und erhobene Arme ragen über die alte Zelle hinaus


def breit(b):
    return np.pad(b, ((T, 0), (P, P), (0, 0)))


def einsetzen(t, dx, dy):
    f = np.zeros((H + T, W + 2 * P, 4), np.uint8)
    ys, xs = np.nonzero(t[..., 3] > 0)
    f[ys + dy + T, xs + dx + P] = t[ys, xs]
    return f


def links_unten(b):
    ys, xs = np.nonzero(b[..., 3] > 0)
    return xs.min(), ys.max()


def zuber(b):
    """Mitte und Unterkante des Holzzubers: nicht grüne Pixel in den unteren 25 Zeilen."""
    ys, xs = np.nonzero(b[..., 3] > 0)
    unten = ys.max()
    c = b[..., :3].astype(int)
    m = (b[..., 3] > 0) & ~((c[..., 1] > c[..., 0]) & (c[..., 1] > c[..., 2]))
    m[:unten - 24] = False
    yy, xx = np.nonzero(m)
    return int(round((xx.min() + xx.max()) / 2)), unten


neue, tmp = [], Path(tempfile.mkdtemp())


def schreiben(name, bilder, folge, ms, schleife):
    png = tmp / f"{name}.png"
    B = W + 2 * P
    s = Image.new("RGBA", (B * len(folge), H + T))
    for k, i in enumerate(folge):
        s.paste(Image.fromarray(bilder[i]), (k * B, 0))
    s.save(png)
    png.with_suffix(".json").write_text(json.dumps({"bilder": len(folge), "ms": ms, "schleife": schleife,
                                                    "bild": [B, H + T]}), encoding="utf-8")
    neue.append((name, png.with_suffix(".json")))


# Musical: alte Bilder 0 (Stand), 1 (Mund auf), 2 (Arm hoch); neu 3 Arm halb, 4 Arm hoch zurückgelehnt, 5 Hand auf Brust
alt = zellen(ALT / "musical.png", W)
z = streifen_aus("waldemar_musical_neu")
rx, ry = links_unten(z[0]); sx, sy = links_unten(stand)
bilder = [breit(b) for b in alt] + [einsetzen(z[i], sx - rx, sy - ry) for i in (1, 2, 3)]
folge = [0, 0, 1, 1, 3, 3, 2, 2, 2, 2, 4, 4, 4, 4, 2, 2, 3, 3, 1, 1, 5, 5, 5, 5, 1, 1]
schreiben("musical", bilder, folge, 130, True)

# Fußbad: alte Bilder 0, 1 (sitzt im Zuber); neu 2 Fuß über dem Zuber, 3 Planschen, 4 Zehen wackeln
alt = zellen(ALT / "fussbad.png", W)
z = streifen_aus("waldemar_fussbad_neu")
zx, zy = zuber(alt[0])
bilder = [breit(b) for b in alt]
for i in (2, 3, 4):
    px, py = zuber(z[i])
    bilder.append(einsetzen(z[i], zx - px, zy - py))
bilder.append(breit(stand))   # 5: Stand als erstes Bild, legt die Folge beim Einbau an den Stand
folge = [5, 2, 2, 0, 3, 3, 0, 1, 1, 0, 4, 4, 4, 0, 3, 3, 0, 1, 1, 0]   # 20 × 160 ms = 3,2 s
schreiben("fussbad", bilder, folge, 160, True)

bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("waldemar")
fe.zusammensetzen("waldemar", Wb, Hb, anims, neue, bericht)
print("\n".join(bericht))
