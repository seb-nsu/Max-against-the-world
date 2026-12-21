"""GIF-Paket 4 (Liste Nr. 34–44, gif-vorlagen-2026-12-20/liste.md): Sebastians Gemini-Chat-GIFs vom 20.12.2026
(Projektordner gifs-einbauen-4-2026-12-20/gifs/) auf die Zellgröße der Figur bringen.

Wie gif3_quellen.py aus Paket 3: Maßstab und Lage aus dem GIF-Bild, das dem Stand gleicht (alle Bilder gleich), Maske
vor dem Verkleinern um eine Lage geschält (kein Magenta in der Kontur), Farben in der Palette des ganzen Bogens (kein
Umfärben auf den Stand), Boden: tiefster Punkt über alle Bilder auf dem tiefsten Punkt des Stands. Dazu je GIF:
- spiegeln: Dr. Werbepause schaut im Spiel nach links, im GIF nach rechts.
- tisch: Der Beamte stempelt im GIF auf einen Tisch; der Tisch (in Bild 0 alles außer der Figur) wird in allen Bildern
  zu Hintergrund, soweit er wie in Bild 0 aussieht (der Stempel darauf bleibt), im Raum steht er schon.
- Innenlinien und Falten des GIFs werden nach dem Verkleinern in der Konturfarbe des Stands nachgezogen (Sebastian
  20.12.: sonst werden Stoffe zur Einheitsfläche).
- schein: Lichtschein (Handy) und Pustewolke (Stempel) sind halb durchsichtig über Magenta, also Rosa-Lila mit wenig
  Grün; sie werden Hintergrund.

    python3 tools/nacharbeit/gif4_quellen.py [<gif-ordner> [<name> ...]]

Ergebnis: tools/nacharbeit/quellen/stufe_c/g4_<name>.png (alle GIF-Bilder als Streifen).
"""
import io
import json
import subprocess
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

# name: (GIF-Datei, Figur, Bezugszelle, GIF-Bild wie der Bezug, Vorbehandlungen)
AUFTRAEGE = {
    "archimedes_zirkel": ("34_archimedes_zirkel", "archimedes", ("idle", 0), 0, ()),
    "beamter_stempeln": ("35_beamter_2_stempeln", "beamter_2", ("idle", 0), 0, ("tisch", "schein")),
    "deckert_seitschritt": ("36_deckert_seitschritt", "deckert", ("idle", 0), 0, ()),
    "werbepause_handy": ("37_dr_werbepause_handy_nehmen", "dr_werbepause", ("idle", 0), 0, ("spiegeln", "schein")),
    "werbepause_gestank": ("38_dr_werbepause_gestank_flucht", "dr_werbepause", ("idle", 0), 0, ("spiegeln",)),
    "erzaehler_drehbuch": ("39_erzaehler_drehbuch_zurueck", "erzaehler", ("idle", 0), 0, ()),
    "faehrmann_staken": ("40_faehrmann_staken", "faehrmann", ("idle", 0), 0, ()),
    "geist_fliehen": ("41_geist_fliehen", "geist", ("idle", 0), 0, ()),
    "gerd_rad": ("42_gerd_glueck_rad_drehen", "gerd_glueck", ("idle", 0), 0, ()),
    "gerd_praesentieren": ("43_gerd_glueck_praesentieren", "gerd_glueck", ("idle", 0), 0, ()),
}

# Die Zelle wird vor dem Einpassen oben und an beiden Seiten erweitert, damit nichts abgeschnitten wird (Zirkel,
# Stake, fliegender Geist, Gerds Ausfallschritt ragen über die alte Zelle). stufe_c_gifs4.py schneidet auf die
# nötige Größe zurück und erweitert den Bogen entsprechend.
OBEN, SEITE = 50, 80

_maske_alt = gif._maske


def _maske_geschaelt(rgb, bg):
    return ndimage.binary_erosion(_maske_alt(rgb, bg), iterations=1)


def _tisch(roh):
    """Maske des Tischs aus Bild 0: alles Vordergründige außer der größten Fläche (der Figur), 3 px aufgeweitet."""
    f0 = roh[0]
    bg = np.median(np.concatenate([f0[:5].reshape(-1, 3), f0[-5:].reshape(-1, 3)]), 0)
    m = np.abs(f0.astype(int) - bg).sum(-1) > 90
    lab, n = ndimage.label(ndimage.binary_dilation(m, iterations=2))
    g = ndimage.sum(m, lab, range(1, n + 1))
    figur = lab == 1 + int(np.argmax(g))
    return ndimage.binary_dilation(m & ~figur, iterations=3)


BASIS = "f5429588"   # main vor diesem Paket: Bezugszelle nie aus dem schon umgebauten Spielbogen lesen


def _maske_mit_teilen(rgb, bg, mindest=200):
    """Wie die geschälte Maske, aber auch abgelöste größere Teile behalten (der Stempelkopf auf dem Blatt hängt im GIF
    nicht sichtbar am Griff); Funken und Krümel sind kleiner."""
    m = np.abs(rgb.astype(int) - bg).sum(-1) > 90
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(m)
    if n:
        g = ndimage.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.nonzero(g >= mindest)[0])
    return ndimage.binary_erosion(m, iterations=1)


MASKE = {"beamter_stempeln": _maske_mit_teilen}

# Ohne nachgezogene Innenlinien: Werbepauses Punkte-Anzug (dunkle Zwischenräume würden zu Sprenkeln) und Archimedes
# (Sebastian 21.12.: Konturen wurden schwärzer als im Stand).
OHNE_LINIEN = {"werbepause_handy", "werbepause_gestank", "archimedes_zirkel"}

# Gemini zoomt im Archimedes-GIF langsam heran (Figurfläche bis +12 %, Sebastian 21.12.: „wird größer“). Jedes Bild
# wird um den Kehrwert der Zunahme (Wurzel aus dem Flächenverhältnis zu Bild 0, über 5 Bilder geglättet) um den
# Fußpunkt verkleinert.
ZOOM_AUSGLEICH = {"archimedes_zirkel"}


def _zoom_ausgleichen(roh, bg):
    flaeche = np.array([_maske_geschaelt(f, bg).sum() for f in roh], float)
    z = np.sqrt(flaeche / flaeche[0])
    z = np.convolve(np.pad(z, 2, mode="edge"), np.ones(5) / 5, mode="valid")
    aus = []
    for f, k in zip(roh, z):
        m = _maske_geschaelt(f, bg)
        ys, xs = np.nonzero(m)
        fy, fx = int(ys.max()), int(xs.mean())
        h, w = f.shape[:2]
        klein = np.asarray(Image.fromarray(f).resize((round(w / k), round(h / k)), Image.LANCZOS))
        n = np.empty_like(f)
        n[:] = bg.astype(np.uint8)
        oy, ox = fy - round(fy / k), fx - round(fx / k)
        y0, x0 = max(0, oy), max(0, ox)
        y1, x1 = min(h, oy + klein.shape[0]), min(w, ox + klein.shape[1])
        n[y0:y1, x0:x1] = klein[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
        aus.append(n)
    return aus

# Maßstab nur aus der Höhe (Bezugszelle zu GIF-Bild), ohne IoU-Suche: Bei Dr. Werbepause gleicht das erste GIF-Bild dem
# Stand zu wenig (Schild höher, Nase zuhalten), die Suche nahm die Figur 8 % zu klein.
NUR_HOEHE = {"werbepause_handy", "werbepause_gestank"}

# Beine strecken: Im Gestank-GIF knickt Dr. Werbepause schon in Bild 0 ein (13 px unter dem Stand) und duckt sich am
# Ende in den Lauf (bis 31 px), Sebastian 21.12.: „sinkt in den Boden“. Je Bild wird der Unterschied zum Stand-Scheitel
# zu 60 % (höchstens 12 px) ausgeglichen, indem nur die Beine (unterhalb der Hüfte, 55 % der Höhe) gestreckt werden.
BEINE_STRECKEN = {"werbepause_gestank": (0.6, 12)}


def _beine_strecken(z, scheitel, anteil, hoechstens):
    aus = []
    for c in z:
        ys = np.nonzero((c[..., 3] > 0).any(1))[0]
        oben, unten = int(ys.min()), int(ys.max())
        hub = min(hoechstens, round(anteil * max(0, oben - scheitel)))
        if hub == 0:
            aus.append(c)
            continue
        huefte = oben + round(0.55 * (unten - oben))
        n = np.zeros_like(c)
        n[:huefte - hub] = c[hub:huefte]
        alt, neu = unten + 1 - huefte, unten + 1 - (huefte - hub)
        quelle = huefte + (np.arange(neu) * alt // neu)
        n[huefte - hub:unten + 1] = c[quelle]
        aus.append(n)
    return np.stack(aus)



def zelle_basis(fid, an, i):
    d = json.loads(subprocess.run(["git", "-C", str(ge.R), "show", f"{BASIS}:game/daten/figuren/{fid}.json"],
                                  capture_output=True, check=True).stdout)
    im = np.asarray(Image.open(io.BytesIO(subprocess.run(
        ["git", "-C", str(ge.R), "show", f"{BASIS}:game/grafik/figuren/{fid}.png"], capture_output=True,
        check=True).stdout)).convert("RGBA"))
    w, h = d["bild"]
    sp = d.get("spalten", im.shape[1] // w)
    k = d["animationen"][an]["von"] + i
    return im[(k // sp) * h:(k // sp + 1) * h, (k % sp) * w:(k % sp + 1) * w].copy()


def palette_basis(fid):
    im = np.asarray(Image.open(io.BytesIO(subprocess.run(
        ["git", "-C", str(ge.R), "show", f"{BASIS}:game/grafik/figuren/{fid}.png"], capture_output=True,
        check=True).stdout)).convert("RGBA"))
    farben, n = np.unique(im[im[..., 3] > 0][:, :3], axis=0, return_counts=True)
    return farben[n >= 12]


def _wie_bild0(f, f0, r=3):
    a, b0 = f.astype(int), f0.astype(int)
    best = np.full(f.shape[:2], 10 ** 6)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            best = np.minimum(best, np.abs(a - np.roll(b0, (dy, dx), (0, 1))).sum(-1))
    return best < 45


def _schein(f):
    """Halbdurchsichtiger Schein über Magenta: Rot und Blau deutlich über Grün, Grün nicht ganz dunkel."""
    a = f.astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (r - g > 30) & (b - g > 30) & (g > 50)


def main():
    ordner = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/mnt/project-files/gifs-einbauen-4-2026-12-20/gifs")
    nur = sys.argv[2:] or list(AUFTRAEGE)
    gif._maske = _maske_geschaelt
    for name in nur:
        datei, fid, bezug, bb, vor = AUFTRAEGE[name]
        gif._maske = MASKE.get(name, _maske_geschaelt)
        roh = [np.array(f) for f in gif.bilder(ordner / f"{datei}.gif")]
        if "spiegeln" in vor:
            roh = [f[:, ::-1].copy() for f in roh]
        bg = np.median(np.concatenate([roh[0][:5].reshape(-1, 3), roh[0][-5:].reshape(-1, 3)]), 0).astype(np.uint8)
        if "tisch" in vor:
            t, f0 = _tisch(roh), roh[0].copy()
            for f in roh:   # nur, was wie in Bild 0 aussieht (±3 px, das GIF wackelt): der Stempel darauf bleibt
                f[t & _wie_bild0(f, f0)] = bg
        if "schein" in vor:
            for f in roh:
                f[_schein(f)] = bg
        if name in ZOOM_AUSGLEICH:
            roh = _zoom_ausgleichen(roh, bg)
        ref = erweitert(zelle_basis(fid, *bezug), OBEN, SEITE)
        print(name, end=": ")
        z = np.stack(gif.umrechnen(roh, ref, palette_basis(fid), bb, suche=name not in NUR_HOEHE,
                                   linien=None if name in OHNE_LINIEN else gif.randfarbe(ref)))
        # Boden: tiefster Punkt über alle Bilder auf den tiefsten Punkt des Stands (Deckert steht 8 px über der
        # Zellunterkante; auf die Kante gesetzt sank er beim Seitschritt ein)
        unten = int(np.nonzero((z[..., 3] > 0).any((0, 2)))[0].max())
        dy = int(np.nonzero((ref[..., 3] > 0).any(1))[0].max()) - unten
        if dy > 0:
            z = np.concatenate([np.zeros_like(z[:, :dy]), z[:, :-dy]], 1)
        elif dy < 0:
            z = np.concatenate([z[:, -dy:], np.zeros_like(z[:, :-dy])], 1)
        if name in BEINE_STRECKEN:
            z = _beine_strecken(z, int(np.nonzero((ref[..., 3] > 0).any(1))[0].min()), *BEINE_STRECKEN[name])
        Image.fromarray(np.concatenate(list(z), 1)).save(ge.ZIEL / f"g4_{name}.png")
    gif._maske = _maske_alt


if __name__ == "__main__":
    main()
