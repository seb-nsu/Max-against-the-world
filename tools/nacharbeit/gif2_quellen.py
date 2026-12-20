"""GIF-Liste Nr. 12–22 (Thread „GIFs einbauen 2“, 20.12.2026): Sebastians Gemini-Chat-GIFs auf die Zellgröße
bringen, wie r4_quellen.py. Maßstab und Lage kommen aus einem GIF-Bild, das der Bezugszelle gleicht; alle Bilder
bekommen denselben Maßstab, damit die Bewegung des GIFs erhalten bleibt. Die Farben werden nur auf die Palette des
ganzen Figurenbogens gerundet (nicht auf den Stand, Schmidt-Lehre 20.12.), stufe_c_gifs2.py schält danach nur den
Magenta-Saum und Fremdpixel ab.

    python3 tools/nacharbeit/gif2_quellen.py [<gif-ordner> [<name> ...]]

Ergebnis: tools/nacharbeit/quellen/stufe_c/g2_<name>.png (alle GIF-Bilder als Streifen, Zellbreite inkl.
Erweiterung).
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
import figur  # noqa: E402

# name: (Listennummer = GIF-Datei, figur, Bezugszelle, GIF-Bild wie der Bezug, oben, seitlich je Seite)
# Maßstab: Das GIF-Bild „wie der Bezug“ bekommt die Höhe der Bezugszelle (Max: Stand 185 px), sein unterster Pixel
# steht auf der Fußlinie des Bezugs und seine Mitte auf dessen Mitte. Ein IoU-Abgleich (gif.umrechnen) wählte bei
# Max je GIF einen anderen Maßstab (0,69–0,74) und hob die Füße bis 10 px über die Fußlinie.
AUFTRAEGE = {
    "max_sofa": (13, "max", ("idle", 0), 29, 0, 0),
    "max_vorn": (14, "max", ("gehen_vorn", 0), 0, 0, 0),
    "max_hinten": (15, "max", ("gehen_hinten", 0), 0, 0, 0),
    "max_licht": (17, "max", ("lichtroehre_schwingen", 4), 0, 40, 0),
    "max_gezogen": (18, "max", ("idle", 0), 8, 0, 150),
    "modell_walk": (20, "modell_0815", ("walk", 0), 0, 0, 40),
    "modell_wischen": (21, "modell_0815", ("idle", 0), 0, 0, 40),
    "morphaeus": (22, "morphaeus", ("kater_halten", 0), 0, 0, 60),
}


def erweitert(ref, oben, seite):
    h, w = ref.shape[:2]
    r = np.zeros((h + oben, w + 2 * seite, 4), np.uint8)
    r[oben:, seite:seite + w] = ref
    return r


def magenta_weg(farben, mk):
    """Magenta-Saum aus dem GIF-Hintergrund: Mischpixel (Rot und Blau deutlich über Grün) am Rand fallen weg, im
    Inneren bekommen sie die Farbe des nächsten sauberen Figurpixels (sonst rundet die Palette sie auf Haut-Rosa
    oder Schuh-Rot)."""
    f = farben.astype(np.int32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    mag = mk & (np.minimum(r, b) - g > 35) & (np.abs(r - b) < 90)
    for _ in range(2):
        rand = mag & ndimage.binary_dilation(~mk)
        mk = mk & ~rand
        mag &= ~rand
    sauber = mk & ~mag
    if mag.any() and sauber.any():
        _, (iy, ix) = ndimage.distance_transform_edt(~sauber, return_indices=True)
        farben = farben.copy()
        farben[mag] = farben[iy[mag], ix[mag]]
    return farben, mk


def einpassen(roh, ref, pal, bb):
    """Alle GIF-Bilder mit demselben Maßstab und derselben Lage; Maßstab und Lage aus Bild bb (siehe oben)."""
    bg = np.median(np.concatenate([roh[0][:5].reshape(-1, 3), roh[0][-5:].reshape(-1, 3)]), 0)
    ms = [gif._maske(f, bg) for f in roh]
    ys, xs = np.nonzero(np.any(ms, 0))
    rahmen = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    ry, rx = np.nonzero(ref[..., 3] > 0)
    gy, gx = np.nonzero(ms[bb])
    s = (ry.max() - ry.min() + 1) / (gy.max() - gy.min() + 1)
    _, m0 = ge.verkleinern(roh[bb], ms[bb], rahmen, s)
    my, mx = np.nonzero(m0)
    dy = int(ry.max() - my.max())
    dx = int(round((rx.min() + rx.max()) / 2 - (mx.min() + mx.max()) / 2))
    h, w = ref.shape[:2]
    aus = []
    for f, m in zip(roh, ms):
        farben, mk = ge.verkleinern(f, m, rahmen, s)
        farben, mk = magenta_weg(farben, mk)
        k = np.zeros((*mk.shape, 4), np.uint8)
        k[..., :3] = figur.auf_palette(farben, pal)
        k[..., 3] = mk * 255
        k = figur.glaetten(k)
        z = np.zeros_like(ref)
        y0, x0 = max(0, dy), max(0, dx)
        y1, x1 = min(h, dy + k.shape[0]), min(w, dx + k.shape[1])
        z[y0:y1, x0:x1] = k[y0 - dy:y1 - dy, x0 - dx:x1 - dx]
        aus.append(z)
    print(f"Maßstab {s:.4f}, Lage {dy},{dx}")
    return aus


def main():
    ordner = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/mnt/project-files/gif-einbau-2-2026-12-20/gifs")
    nur = sys.argv[2:] or list(AUFTRAEGE)
    for name in nur:
        nr, fid, bezug, bb, oben, seite = AUFTRAEGE[name]
        roh = [np.array(f) for f in gif.bilder(ordner / f"{nr}.gif")]
        ref = erweitert(ge.zelle(fid, *bezug), oben, seite)
        print(name, end=": ")
        z = einpassen(roh, ref, ge.figur_palette(fid), bb)
        Image.fromarray(np.concatenate(z, 1)).save(ge.ZIEL / f"g2_{name}.png")


if __name__ == "__main__":
    main()
