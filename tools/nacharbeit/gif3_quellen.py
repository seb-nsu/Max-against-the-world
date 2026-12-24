"""GIF-Paket 3 (Liste Nr. 23–33 und 109, gif-vorlagen-2026-12-20/liste.md): Sebastians Gemini-Chat-GIFs vom
20.12.2026 (Projektordner gifs-einbauen-3-2026-12-20/gifs/) auf die Zellgröße der Figur bringen.

Wie r4_quellen.py (Maßstab und Lage aus einem GIF-Bild, das dem Bezugsbild gleicht; alle Bilder gleich), dazu:
- Die Maske des GIFs wird vor dem Verkleinern um eine Lage geschält, damit der mit Magenta gemischte Kantenpixel
  nicht als Rot oder Lila in die Kontur rutscht (die Kontur zeichnet stufe_c_gifs3.py danach in der Randfarbe).
- Boden: Alle Bilder werden gemeinsam so verschoben, dass der tiefste Punkt über alle Bilder auf der Zellunterkante
  steht (die IoU-Lage ließ einige Figuren ein paar Pixel schweben).
Farben: Palette des ganzen Figurenbogens (wie Schmidts Gang, nr_91121), kein Umrechnen auf den Stand.

    python3 tools/nacharbeit/gif3_quellen.py [<gif-ordner> [<name> ...]]

Ergebnis: tools/nacharbeit/quellen/stufe_c/g3_<name>.png (alle GIF-Bilder als Streifen).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gif_einpassen as gif  # noqa: E402
import gemini_einpassen as ge  # noqa: E402
from r4_quellen import erweitert  # noqa: E402

# name: (GIF-Datei, Figur, Bezugszelle, GIF-Bild wie der Bezug, Zelle oben, Zelle seitlich je Seite)
AUFTRAEGE = {
    "oma_walk": ("23_oma_walk", "oma", ("idle", 0), 0, 0, 0),
    "opa_suchen": ("24_opa_suchen", "opa", ("idle", 0), 0, 0, 0),
    "pixel_ohrfeige": ("25_pixel_ohrfeige", "pixel", ("idle", 0), 0, 0, 0),
    "pixel_hebel": ("26_pixel_hebel", "pixel", ("idle", 0), 0, 0, 0),
    "pixel_kriechen": ("27_pixel_kriechen", "pixel", ("kriechen", 0), 0, 0, 0),
    "pixel_stibitzen": ("28_pixel_drehbuch_stibitzen", "pixel", ("idle", 0), 0, 0, 0),
    "pixel_hoodie": ("29_pixel_hoodie_ziehen", "pixel", ("idle", 0), 0, 0, 0),
    "wilma_joggen": ("30_wonder_wilma_joggen", "wonder_wilma", ("idle", 0), 0, 0, 0),
    "ziege_gehen": ("31_xxl_ziege_gehen", "xxl_ziege", ("idle", 0), 0, 0, 0),
    "zappmann_hinsetzen": ("32_zappmann_hinsetzen", "zappmann", ("idle", 0), 0, 0, 0),
    "aegypter_zucken": ("33_aegypter_schulterzucken", "aegypter", ("idle", 0), 0, 0, 0),
    "opa_walk": ("109_opa_walk", "opa", ("idle", 0), 0, 0, 0),
}
# Zellbreite, auf die stufe_c_gifs3.py den Bogen verbreitert (sonst die alte Breite)
BREITE = {"opa_suchen": 184 + 2 * 22, "ziege_gehen": 346 + 2 * 6, "aegypter_zucken": 98 + 2 * 16}

_maske_alt = gif._maske


def _maske_geschaelt(rgb, bg):
    return ndimage.binary_erosion(_maske_alt(rgb, bg), iterations=1)


def _maske_pink(rgb, bg):
    """Wonder Wilmas Body ist fast so pink wie der GIF-Hintergrund (224,30,161 gegen 240,25,202): Body-Pink hat
    deutlich weniger Blau als Rot (b < 0,8 r - 3), der Hintergrund liegt darüber."""
    f = rgb.astype(int)
    pink = (f[..., 2] < 0.8 * f[..., 0] - 3) & (f[..., 1] < 120)
    m = _maske_alt(rgb, bg) | ndimage.binary_opening(pink, iterations=1)
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=2))
    lab, n = ndimage.label(m)
    if n > 1:
        m = lab == 1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1))))
    return ndimage.binary_erosion(m, iterations=1)


def _maske_gruen(rgb, bg):
    """Zweites Wilma-GIF vor Grün (#00FF00), damit das pinke Trikot bleibt (Sebastian 20.12. 18:02). Hintergrund:
    Grün deutlich über Rot und Blau. Keine Löcher füllen: im aufgerollten Lasso ist Hintergrund."""
    f = rgb.astype(int)
    gruen = (f[..., 1] > f[..., 0] + 40) & (f[..., 1] > f[..., 2] + 40)
    m = ndimage.binary_opening(~gruen, iterations=1)
    lab, n = ndimage.label(m)
    if n > 1:
        m = lab == 1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1))))
    return ndimage.binary_erosion(m, iterations=1)


MASKE = {"wilma_joggen": _maske_gruen}

# Figur im GIF kleiner einpassen (Faktor auf die Höhe des Stands): Opa hat im GIF einen kleinen Kopf; stufe_c_gifs3.py
# setzt den großen gezeichneten Kopf des Stands auf den Hals, damit ist die Figur wieder so hoch wie der Stand.
FAKTOR = {}


def _kleiner(ref, f):
    h, w = ref.shape[:2]
    k = np.asarray(Image.fromarray(ref).resize((round(w * f), round(h * f)), Image.NEAREST))
    r = np.zeros_like(ref)
    x = (w - k.shape[1]) // 2
    r[h - k.shape[0]:, x:x + k.shape[1]] = k
    return r


# Unten Platz lassen: Zappmanns vorderer Schuh rutscht beim Hinsetzen im GIF bis 9 px unter die Standlinie und wurde
# an der Zellkante abgeschnitten (Sebastian 20.12. 17:54). Die Bilder werden dann so weit angehoben, dass der Schuh
# auf der Standlinie bleibt (Füße bleiben am Boden, nie zurück nach unten).
UNTEN = {"zappmann_hinsetzen": 40}
# Unten Platz, dann alle Bilder gemeinsam auf die Zellunterkante (größer eingepasster Schleichgang)
UNTEN_GLEICH = {"pixel_kriechen": 40}


# Maßstab nur aus der Höhe (wie die Bezugszelle), ohne IoU-Suche: Beim Ägypter wählte die Suche 5 % kleiner, weil
# er im GIF mit vorgestelltem Bein steht; im Spiel schrumpfte er beim Start (Sebastian 21.12.).
NUR_HOEHE = {"aegypter_zucken"}
# Fester Maßstab: Pixel war beim Schleichen kleiner als im Stand (Kopf 34 statt 47 px breit, Sebastian 21.12.); die
# IoU-Suche richtete sich nach dem alten, zu kleinen Schleichbild. 0,1924 × 1,38.
SKALA = {"pixel_kriechen": 0.265}


def _umrechnen_hoehe(roh, ref, pal, bezug_bild=0, s_fest=None):
    """Wie gif_einpassen.umrechnen, aber Maßstab = Höhe der Bezugszelle / Höhe des Bezugsbilds (oder s_fest)."""
    bg = np.median(np.concatenate([roh[0][:5].reshape(-1, 3), roh[0][-5:].reshape(-1, 3)]), 0)
    ms = [gif._maske(f, bg) for f in roh]
    ys, xs = np.nonzero(np.any(ms, 0))
    rahmen = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    ref_a = ref[..., 3] > 0
    y0 = np.nonzero(ms[bezug_bild].any(1))[0]
    ry = np.nonzero(ref_a.any(1))[0]
    s = s_fest or (ry.max() - ry.min() + 1) / (y0.max() - y0.min() + 1)
    _, m = ge.verkleinern(roh[bezug_bild], ms[bezug_bild], rahmen, s)
    iou, dy, dx = ge._iou_lage(m, ref_a)
    h, w = ref.shape[:2]
    aus = []
    for f, m0 in zip(roh, ms):
        farben, m = ge.verkleinern(f, m0, rahmen, s)
        k = np.zeros((*m.shape, 4), np.uint8)
        k[..., :3] = gif.figur.auf_palette(farben, pal)
        k[..., 3] = m * 255
        k = gif.figur.glaetten(k)
        z = np.zeros_like(ref)
        for yy in range(k.shape[0]):
            y = yy + dy
            x0, x1 = max(0, dx), min(w, dx + k.shape[1])
            if 0 <= y < h and x0 < x1:
                z[y, x0:x1] = k[yy, x0 - dx:x1 - dx]
        aus.append(z)
    print(f"Maßstab {s:.4f} (nur Höhe), IoU {iou:.3f}, Lage {dy},{dx}")
    return aus


def main():
    ordner = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/mnt/project-files/gifs-einbauen-3-2026-12-20/gifs")
    nur = sys.argv[2:] or list(AUFTRAEGE)
    for name in nur:
        datei, fid, bezug, bb, oben, seite = AUFTRAEGE[name]
        gif._maske = MASKE.get(name, _maske_geschaelt)
        roh = [np.array(f) for f in gif.bilder(ordner / f"{datei}.gif")]
        ref = ge.zelle(fid, *bezug)
        if name in BREITE:
            seite = (BREITE[name] - ref.shape[1]) // 2
        ref = erweitert(ref, oben, seite)
        if name in FAKTOR:
            ref = _kleiner(ref, FAKTOR[name])
        print(name, end=": ")
        hoehe = ref.shape[0]
        if name in UNTEN:
            ref = np.concatenate([ref, np.zeros((UNTEN[name],) + ref.shape[1:], ref.dtype)], 0)
        if name in UNTEN_GLEICH:
            ref = np.concatenate([ref, np.zeros((UNTEN_GLEICH[name],) + ref.shape[1:], ref.dtype)], 0)
        if name in SKALA:
            z = np.stack(_umrechnen_hoehe(roh, ref, ge.figur_palette(fid), bb, SKALA[name]))
        else:
            umr = _umrechnen_hoehe if name in NUR_HOEHE else gif.umrechnen
            z = np.stack(umr(roh, ref, ge.figur_palette(fid), bb))
        if name in UNTEN:
            heben = 0
            for i in range(len(z)):
                tief = int(np.nonzero(z[i, ..., 3].any(1))[0].max())
                heben = max(heben, tief - (hoehe - 1))
                if heben:
                    z[i] = np.concatenate([z[i, heben:], np.zeros_like(z[i, :heben])], 0)
            z = z[:, :hoehe]
            ref = ref[:hoehe]
        if name in UNTEN_GLEICH:
            tief = int(np.nonzero((z[..., 3] > 0).any((0, 2)))[0].max())
            heben = max(0, tief - (hoehe - 1))
            z = np.concatenate([z[:, heben:], np.zeros_like(z[:, :heben])], 1)[:, :hoehe]
            ref = ref[:hoehe]
        unten = int(np.nonzero((z[..., 3] > 0).any((0, 2)))[0].max())
        dy = ref.shape[0] - 1 - unten
        if dy > 0:
            z = np.concatenate([np.zeros_like(z[:, :dy]), z[:, :-dy]], 1)
        Image.fromarray(np.concatenate(list(z), 1)).save(ge.ZIEL / f"g3_{name}.png")
    gif._maske = _maske_alt


if __name__ == "__main__":
    main()
