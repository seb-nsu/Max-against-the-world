"""Finale-Figuren: Stand-Sprites aus den Gemini-Figurenblättern (PF-F06 Oma, PF-F07 Mutter, 03.12.).

Wie tools/grafik_w4/figuren_stand.py: Magenta freistellen (streng, ohne Entfärben, wegen Omas lila Strickjacke),
dann tools/figur.py sprite --palette keine --kontur 262b44 auf die Größe aus game/daten/raeume/finale.json.
Danach baut tools/grafik_w4/reden_ruhe.py Ruhe und Reden (Einträge oma und mutter dort).

Aufruf: python3 tools/grafik_finale/figuren_stand.py <ordner mit PF-F06_oma.png …> <arbeitsordner> [figur …]
Ausgabe: <arbeit>/stand/<id>.png (auch als Quelle für reden_ruhe.py und das Lauf-Rig)
"""
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WURZEL / "tools" / "grafik_w4"))
import figuren_stand as fs  # noqa: E402

BLAETTER = {"oma": ("PF-F06_oma_v2.png", 189), "mutter": ("PF-F07_mutter_v2.png", 196),
            "zeldina_finale": ("PF-F14_zeldina_finale.png", 196)}   # Kleid ohne Umzugskarton (03.12.)   # v2: Beine und Schuhe getrennt (Sebastian, 03.12.)


# figur.py zieht das Weiß der Turnschuhe auf Hautfarbe (sah wie Sandalen aus): ab dieser Zeile Hauttöne
# zurück auf Weiß und Hellgrau
SCHUHE_WEISS = {"mutter": 182}
# Omas Halbschuhe sind in der Vorlage braun; figur.py legt sie mit der Strickjacke auf Lila (Sebastian 03.12.:
# „die Schuhe passen bei Oma noch nicht“). Ab dieser Zeile die Lilatöne auf Braun.
SCHUHE_BRAUN = {"oma": 172}
BRAUN = {(83, 45, 79): (96, 60, 50), (108, 63, 99): (128, 86, 66), (46, 5, 34): (58, 32, 28)}
# Der Mund geht beim Verkleinern verloren (Sebastian 03.12.: „Oma fehlt auch der Mund“): von Hand gesetzt,
# Linie bis zum Profil mit Mundwinkel. Pixel (x, y, Farbe); reden_ruhe.py legt den offenen Mund an dieselbe Stelle.
MUND = {"oma": [(x, 40, (16, 6, 13)) for x in range(47, 52)] + [(51, 39, (181, 132, 126))],
        # Mutter (Sebastian 03.12.): der Mund war nur ein brauner Strich; jetzt ein dunkles Lächeln mit Winkel
        "mutter": [(x, 30, (20, 6, 6)) for x in range(43, 48)] + [(42, 29, (20, 6, 6)), (48, 30, (204, 148, 135))],
        # Zeldina (Finale): entschlossenes Grinsen, Winkel hinten leicht hoch
        "zeldina_finale": [(x, 35, (40, 16, 20)) for x in range(61, 65)] + [(60, 34, (40, 16, 20))]}

# Mutters Turnschuhe kommen aus figur.py zerfasert (dunkle Schnürsenkel-Streifen, grüne Pixel in der Sohle).
# Sie werden im Stand neu gezeichnet, aus demselben Muster wie im Lauf-Rig (tools/lauf_rig/figuren/mutter/konfig.json,
# "schuh_muster"): ferner Schuh etwas höher und dunkler, naher Schuh davor. ab: ab dieser Zeile alles weg,
# rechts_ab: darüber bis zu dieser Zeile nur rechts der Hose.
SCHUH_STAND = {"mutter": dict(ab=187, rechts_ab=(181, 35), fern=(27, 183), nah=(20, 186), umriss=(38, 43, 68))}


def magenta_weg(png):
    """Einzelne Magenta-Reste am Rand (JPEG-Vorlage) entfernen."""
    import numpy as np
    from PIL import Image
    a = np.array(Image.open(png).convert("RGBA"))
    m = (a[..., 0] > 150) & (a[..., 1] < 110) & (a[..., 2] > 150) & (a[..., 3] > 0)
    a[m] = 0
    Image.fromarray(a).save(png)


def schuhe_weiss(png, ab):
    import numpy as np
    from PIL import Image
    a = np.array(Image.open(png).convert("RGBA"))
    unten = a[ab:]
    r, g, b = (unten[..., i].astype(int) for i in range(3))
    hell = (unten[..., 3] > 0) & (r > 200) & (g > 170) & (r - b > 40)
    mittel = (unten[..., 3] > 0) & (r > 150) & (r < 200) & (r - b > 25) & ~hell
    unten[hell, :3] = (236, 236, 240)
    unten[mittel, :3] = (178, 178, 190)
    Image.fromarray(a).save(png)


def schuhe_braun(png, ab):
    import numpy as np
    from PIL import Image
    a = np.array(Image.open(png).convert("RGBA"))
    unten = a[ab:]
    for alt, neu in BRAUN.items():
        m = (unten[..., 3] > 0) & (np.abs(unten[..., :3].astype(int) - alt).sum(-1) <= 6)
        unten[m, :3] = neu
    Image.fromarray(a).save(png)


def schuhe_zeichnen(png, fid, d):
    import json
    import numpy as np
    from PIL import Image
    from scipy import ndimage
    k = json.loads((WURZEL / "tools" / "lauf_rig" / "figuren" / fid / "konfig.json").read_text(encoding="utf-8"))
    mu = k["schuh_muster"]
    a = np.array(Image.open(png).convert("RGBA"))
    a[d["ab"]:] = 0
    y0, x0 = d["rechts_ab"]
    a[y0:d["ab"], x0:] = 0
    vorher = a[..., 3] > 0
    for (sx, sy), hell in ((d["fern"], 0.82), (d["nah"], 1.0)):
        neu = np.zeros_like(a)
        for y, z in enumerate(mu["zeilen"]):
            for x, c in enumerate(z):
                if c in mu["farben"] and 0 <= sy + y < a.shape[0] and 0 <= sx + x < a.shape[1]:
                    neu[sy + y, sx + x] = (*[int(v * hell) for v in mu["farben"][c]], 255)
        m = neu[..., 3] > 0
        ring = ndimage.binary_dilation(m) & ~m & ~vorher      # Kontur gegen Luft und gegen den fernen Schuh
        a[m] = neu[m]
        a[ring] = (*d["umriss"], 255)
    # offene Kante der Hose über den Schuhen schließen
    for y in range(y0, d["ab"]):
        xs = np.nonzero(a[y, :, 3])[0]
        hose = [x for x in xs if vorher[y, x]]
        if hose and not (a[y, max(hose) + 1:, 3] > 0).any():
            a[y, max(hose)] = (*d["umriss"], 255)
    Image.fromarray(a).save(png)


def mund_setzen(png, pixel):
    from PIL import Image
    im = Image.open(png).convert("RGBA")
    for x, y, f in pixel:
        im.putpixel((x, y), (*f, 255))
    im.save(png)


def main():
    quelle, arbeit = Path(sys.argv[1]), Path(sys.argv[2])
    nur = set(sys.argv[3:])
    for fid, (datei, hoehe) in BLAETTER.items():
        if nur and fid not in nur:
            continue
        frei = arbeit / "frei" / f"{fid}.png"
        ziel = arbeit / "stand" / f"{fid}.png"
        frei.parent.mkdir(parents=True, exist_ok=True)
        ziel.parent.mkdir(parents=True, exist_ok=True)
        fs.frei_streng(quelle / datei, frei)
        subprocess.run([sys.executable, str(fs.FIGUR), "sprite", str(frei), str(ziel), "--hoehe", str(hoehe),
                        "--palette", "keine", "--kontur", "262b44"], check=True, capture_output=True)
        magenta_weg(ziel)
        if fid in SCHUHE_WEISS:
            schuhe_weiss(ziel, SCHUHE_WEISS[fid])
        if fid in SCHUHE_BRAUN:
            schuhe_braun(ziel, SCHUHE_BRAUN[fid])
        if fid in SCHUH_STAND:
            schuhe_zeichnen(ziel, fid, SCHUH_STAND[fid])
        if fid in MUND:
            mund_setzen(ziel, MUND[fid])
        print(fid, ziel)


if __name__ == "__main__":
    main()
