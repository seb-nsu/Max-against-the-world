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
KALLE_OBEN = 12          # Kalle springt im GIF 4 px über die alte Zelle: Zelle oben um 12 Zeilen erweitert
AUFTRAEGE = {
    "max_sofa": (13, "max", ("idle", 0), 29, 0, 0),
    "max_vorn": (14, "max", ("gehen_vorn", 0), 0, 0, 0),
    "max_hinten": (15, "max", ("gehen_hinten", 0), 0, 0, 0),
    "max_licht": (17, "max", ("lichtroehre_schwingen", 4), 0, 40, 0),
    "max_gezogen": (18, "max", ("idle", 0), 8, 0, 150),
    "kalle": (12, "kalle", ("entsetzt", 2), 29, KALLE_OBEN, 40),
    "max_aufrappeln": (19, "max", ("aufrappeln", 2), 29, 0, 0),
    "modell_walk": (20, "modell_0815", ("walk", 0), 0, 0, 40),
    "modell_wischen": (21, "modell_0815", ("idle", 0), 0, 0, 40),
    "morphaeus": (22, "morphaeus", ("kater_halten", 0), 0, 0, 60),
}


# Bezugszelle und Palette aus main vor diesem Paket: die Spielbögen enthalten nach dem ersten Lauf schon die
# GIF-Bilder (gehen_vorn 0, lichtroehre_schwingen 4 …), ein zweiter Lauf hätte sonst Maßstab und Lage verschoben
BEZUG = "f5429588"


def _git_bogen(fid):
    import json
    import subprocess
    from io import BytesIO
    lies = lambda pfad: subprocess.run(["git", "-C", str(ge.R), "show", f"{BEZUG}:{pfad}"], capture_output=True,  # noqa: E731
                                       check=True).stdout
    d = json.loads(lies(f"game/daten/figuren/{fid}.json"))
    im = np.asarray(Image.open(BytesIO(lies(f"game/grafik/figuren/{fid}.png"))).convert("RGBA"))
    return d, im


def bezug_zelle(fid, an, i):
    d, im = _git_bogen(fid)
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    k = d["animationen"][an]["von"] + i
    return im[(k // sp) * h:(k // sp + 1) * h, (k % sp) * w:(k % sp + 1) * w].copy()


def bezug_palette(fid):
    _, im = _git_bogen(fid)
    farben, n = np.unique(im[im[..., 3] > 0][:, :3], axis=0, return_counts=True)
    return farben[n >= 12]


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


# Max: Gemini zeichnet Pulli, Jeans und Schuhe mit schwarzen Linien, Falten und eigenen Tönen. Beim Verkleinern
# (Maßstab 0,55–0,9) gewinnen die Flächen jeden Block, Linien und Falten verschwinden, und die Bogen-Palette legt
# Jeans und Pulli auf dieselben Marinetöne (Sebastian 20.12.: „Pulli, Hose und Schuhe fehlen an Farbe/Kontrast und
# Konturen“). Deshalb in voller GIF-Größe: Stoffe nach Art (Pulli, Jeans, Schuh rot/weiß) auf die Stand-Stufen
# nach Helligkeit, Linien gesondert verkleinert, sodass jeder Block mit genug Linienanteil Umriss wird.
MAX_UMRISS = (24, 20, 37)
MAX_PULLI = [(38, 43, 68), (58, 68, 102), (90, 105, 136)]
MAX_JEANS = [(13, 58, 106), (18, 78, 137), (46, 104, 160)]
MAX_SCHUH = [(136, 35, 40), (164, 42, 48), (228, 59, 68)]
MAX_WEISS = [(218, 228, 234), (255, 255, 255)]
LINIE_HELL = 34          # GIF-Linien liegen bei Helligkeit 15–30, dunkle Pulli-Falten ab 38
LINIE_ANTEIL = 0.3
LINIE_TAL = 60           # Black-Top-Hat (7×7) ab dem eine dunkle Linie Kontur wird
FALTE_TAL = 14           # im Stoff: ab hier Falte (Pulli: Umriss-Ton wie im Stand, Jeans: dunkles Jeansblau)
SCHATTEN_ANTEIL = 18     # Prozent des Stoffs im Schattenton (Stand: rund 20 % Schatten, 20 % Linien)
LICHT_ANTEIL = 4
JEANS_BLAU = {"max_gezogen": 0}   # GIF 19: Jeans im selben Marine wie der Pulli, Farbe trennt nicht
MIT_LINIEN = {"kalle"}
KALLE_HOCKE = (10, 17)
KALLE_HOCKE_FAKTOR = 0.9     # Hocke im GIF nur 6 % niedriger als das Stehen (Weste gleich groß), wirkt zu groß
MASSTAB_JE_BILD = {"kalle": lambda nr: _kalle_masstab(nr)}       # Anteil Linienpixel, ab dem ein Zielpixel Umriss wird


def linien(f, mk):
    """Dünne dunkle GIF-Linien (2–3 px) in voller Größe; breitere dunkle Flächen (Haar, Koffer) gehören nicht dazu.
    Gibt (Linienmaske, Flächenmaske) zurück."""
    fr = f.astype(np.int32)
    hell = (3 * fr[..., 0] + 6 * fr[..., 1] + fr[..., 2]) / 10
    linie = mk & (hell < LINIE_HELL) & (np.abs(fr[..., 0] - fr[..., 2]) < 60)
    flaeche = ndimage.binary_opening(linie, structure=np.ones((5, 5)))
    # farbige Konturen (Gesicht, Katze, Hände): deutlich dunkler als die Umgebung (Black-Top-Hat), auch wenn sie
    # heller als LINIE_HELL sind
    tal = ndimage.grey_closing(np.where(mk, hell, 255), size=(7, 7)) - hell
    linie |= mk & (tal > LINIE_TAL) & (hell < 110) & ~flaeche
    return linie & ~flaeche, flaeche


def nur_linien(f, mk):
    """Andere Figuren: Farben wie im GIF (Bogen-Palette), nur die Linien bleiben beim Verkleinern erhalten."""
    return f, linien(f, mk)[0]


def max_klassen(f, mk, jeans_blau=45, kopf_frei=False):
    """f: GIF-Bild RGB (volle Größe). Gibt (Bild mit Stand-Tönen für die Stoffe, Linienmaske) zurück.
    kopf_frei: alles über dem Haaransatz bleibt wie im GIF (Pixel sitzt auf dem Kopf, ihr Grau ist kein Pulli)."""
    g = np.stack([ndimage.median_filter(f[..., i], size=3) for i in range(3)], -1).astype(np.int32)
    r, gr, b = g[..., 0], g[..., 1], g[..., 2]
    hell = (3 * r + 6 * gr + b) / 10
    aus = f.copy()
    # Linien aus dem ungeglätteten Bild (der Median zöge die Außenlinie ins Magenta); breitere dunkle Flächen
    # (Schatten zwischen Beinen und Bauch) sind Stoff im tiefsten Pulli-Ton, sonst entstehen schwarze Klumpen
    linie, flaeche = linien(f, mk)
    if kopf_frei:
        haar = mk & (r - gr > 25) & (r - b > 25) & (r < 200) & (hell < 120)
        zeilen = np.nonzero(ndimage.binary_opening(haar, iterations=2).any(1))[0]
        if len(zeilen):
            mk = mk.copy()
            mk[:zeilen.min()] = False
            flaeche &= mk
    aus[flaeche] = MAX_PULLI[0]
    marine = mk & ~linie & ~flaeche & (b >= r) & (b < 170) & (b - r < 80) & ~((gr > 170) & (b > 200))
    # Jeans: Grün über Rot und deutlich blauer als der Pulli (dessen Lichter haben auch Grün über Rot; im GIF 18 ist der
    # Pulli grauer und die Jeans nur wenig blauer, dort reicht Grün über Rot: JEANS_BLAU); im 5×5-Mittel
    # entschieden, damit keine Jeans-Sprenkel im Pulli stehen
    jr = (gr - r >= 12) & (b - r >= jeans_blau)
    jeans = marine & (ndimage.median_filter(jr.astype(np.uint8), size=5) > 0)
    pulli = marine & ~jeans
    # Wie im Stand: Grundton, ein klarer Schattenton (dunkelstes Viertel des Stoffs in diesem Bild), wenige Lichter
    # und Falten als Linien. Feste Schwellen gaben bei weich schattierten GIFs nur den Grundton („Einheitsbrei“,
    # Sebastian 20.12. 19:23). Entschieden im 5×5-Mittel (kein Sprenkel), Falten über Black-Top-Hat.
    ruhig = ndimage.median_filter(hell, size=5)
    tal = ndimage.grey_closing(np.where(mk, hell, 255), size=(7, 7)) - hell
    # Schatten als zusammenhängende Flächen: Helligkeit weich (Gauß 4 px in GIF-Größe), Inseln unter 60 px weg
    weich = ndimage.gaussian_filter(np.where(mk, hell, np.median(hell[mk]) if mk.any() else 0), 4)
    for teil, toene in ((pulli, MAX_PULLI), (jeans, MAX_JEANS)):
        if teil.sum() < 50:
            continue
        w = weich[teil]
        dunkel = teil & (weich < np.percentile(w, SCHATTEN_ANTEIL))
        licht = teil & (ruhig > np.percentile(ruhig[teil], 100 - LICHT_ANTEIL))
        for maske in (dunkel, licht):
            lab, n = ndimage.label(maske)
            if n:
                groesse = ndimage.sum(maske, lab, range(1, n + 1))
                maske &= np.isin(lab, 1 + np.nonzero(groesse >= 60)[0])
        aus[teil] = toene[1]
        aus[dunkel] = toene[0]
        aus[licht & ~dunkel] = toene[2]
    falte_p = pulli & (tal > FALTE_TAL)
    falte_j = jeans & (tal > FALTE_TAL)
    # Schuhrot hat Blau etwa wie Grün; Hautränder mit Magenta-Anteil (Blau deutlich über Grün) bleiben draußen
    # Haarlichter (168, 69, 75) sind weniger satt als jedes Schuhrot (Rot − Grün > 100)
    rot = mk & ~linie & (r > 130) & (r - gr > 105) & (r - b > 25) & (b - gr < 30) & (hell < 140)
    aus[rot] = np.array(MAX_SCHUH)[np.digitize(r[rot], (140, 185))]
    weiss = mk & (np.minimum(np.minimum(r, gr), b) > 175) & (np.max(g, -1) - np.min(g, -1) < 45)
    aus[weiss] = np.array(MAX_WEISS)[(hell[weiss] > 238).astype(int)]
    aus[linie] = MAX_UMRISS
    return aus.astype(np.uint8), [(linie | falte_p, MAX_UMRISS), (falte_j, MAX_JEANS[0])]


def einpassen(roh, ref, pal, bb, klassen=None, loecher=True, umriss=MAX_UMRISS, masstab=None):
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
    # Fußpunkt (GIF-Koordinaten) und sein Ziel in der Zelle: bei Maßstab je Bild bleibt er fest
    fx, fy = (gx.min() + gx.max()) / 2, gy.max()
    tx, ty = dx + (fx - rahmen[0]) * s, dy + (fy - rahmen[1]) * s
    h, w = ref.shape[:2]
    aus = []
    s0 = s
    for nr, (f, m) in enumerate(zip(roh, ms)):
        if masstab is not None:
            s = s0 * masstab(nr)
            dx = int(round(tx - (fx - rahmen[0]) * s))
            dy = int(round(ty - (fy - rahmen[1]) * s))
        linie = None
        if klassen:
            # Lücken in der Figur (zwischen Arm und Bauch, zwischen den Beinen) zeigen im GIF das Magenta; die Maske
            # füllt sie, die Saumreinigung machte daraus schwarze Flecken → durchsichtig lassen
            fi = f.astype(np.int32)
            if loecher:    # nicht bei der Lichtröhre: ihr Schweif liegt halbdurchsichtig auf Magenta
                m = m & ~((fi[..., 0] > 180) & (fi[..., 2] > 120) & (fi[..., 1] < 150) & (fi[..., 0] - fi[..., 1] > 80))
            f, linie = klassen(f, m)
        farben, mk = ge.verkleinern(f, m, rahmen, s)
        farben, mk = magenta_weg(farben, mk)
        k = np.zeros((*mk.shape, 4), np.uint8)
        k[..., :3] = figur.auf_palette(farben, pal)
        k[..., 3] = mk * 255
        k = figur.glaetten(k)
        if linie is not None:
            for lm, farbe in (linie if isinstance(linie, list) else [(linie, umriss)]):
                anteil = _anteil(lm, rahmen, s)
                k[(anteil >= LINIE_ANTEIL) & mk, :3] = farbe
        z = np.zeros_like(ref)
        y0, x0 = max(0, dy), max(0, dx)
        y1, x1 = min(h, dy + k.shape[0]), min(w, dx + k.shape[1])
        z[y0:y1, x0:x1] = k[y0 - dy:y1 - dy, x0 - dx:x1 - dx]
        aus.append(z)
    print(f"Maßstab {s0:.4f}, Lage {dy},{dx}")
    return aus


def _anteil(linie, rahmen, s):
    """Linienanteil je Zielpixel (dieselbe Rasterung wie ge.verkleinern)."""
    x0, y0, x1, y1 = rahmen
    H = max(1, round((y1 - y0) * s))
    W = max(1, round((x1 - x0) * s))
    m = linie[y0:y1, x0:x1].astype(np.uint8) * 255
    a = np.asarray(Image.fromarray(m).resize((W * figur.F, H * figur.F), Image.BOX)) / 255.0
    return a.reshape(H, figur.F, W, figur.F).mean((1, 3))


def _kalle_masstab(nr):
    """Kalle wirkt im GIF in der Hocke größer als im Stehen (Sebastian 20.12.): die Hocke (GIF 0–10) wird um
    KALLE_HOCKE_FAKTOR kleiner, im Sprung (11–17) gleitend zum Stehmaßstab; der Fußpunkt bleibt fest."""
    a, b = KALLE_HOCKE
    t = min(1.0, max(0.0, (nr - a) / (b - a)))
    return KALLE_HOCKE_FAKTOR * (1 - t) + t


def main():
    ordner = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/mnt/project-files/gif-einbau-2-2026-12-20/gifs")
    nur = sys.argv[2:] or list(AUFTRAEGE)
    for name in nur:
        nr, fid, bezug, bb, oben, seite = AUFTRAEGE[name]
        roh = [np.array(f) for f in gif.bilder(ordner / f"{nr}.gif")]
        ref = erweitert(bezug_zelle(fid, *bezug), oben, seite)
        print(name, end=": ")
        pal = bezug_palette(fid)
        if fid == "max":
            klassen = lambda f, m: max_klassen(f, m, JEANS_BLAU.get(name, 45), name == "max_aufrappeln")  # noqa: E731
            umriss = MAX_UMRISS
        else:
            # neu ab Nr. 12 Kalle: Linien erhalten (Sebastian 20.12. zu Paket 1: Struktur geht verloren); die älteren
            # Aufträge 20–22 bleiben, wie sie abgenommen werden
            klassen = nur_linien if name in MIT_LINIEN else None
            umriss = tuple(int(v) for v in pal[np.argmin(pal.astype(int) @ (3, 6, 1))])
        z = einpassen(roh, ref, pal, bb, klassen, loecher=name != "max_licht", umriss=umriss,
                      masstab=MASSTAB_JE_BILD.get(name))
        Image.fromarray(np.concatenate(z, 1)).save(ge.ZIEL / f"g2_{name}.png")


if __name__ == "__main__":
    main()
