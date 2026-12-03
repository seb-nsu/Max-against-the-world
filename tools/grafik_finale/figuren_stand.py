"""Finale-Figuren: Stand-Sprites aus den Gemini-Figurenblättern (PF-F06 Oma, PF-F07 Mutter, 03.12.).

Wie tools/grafik_w4/figuren_stand.py: Magenta freistellen (streng, ohne Entfärben, wegen Omas lila Strickjacke),
dann tools/figur.py sprite --palette keine --kontur 262b44 auf die Größe aus game/daten/raeume/finale.json.
Danach baut tools/grafik_w4/reden_ruhe.py Ruhe und Reden (Einträge oma und mutter dort).

Aufruf: python3 tools/grafik_finale/figuren_stand.py <ordner mit PF-F06_oma.png …> <arbeitsordner>
Ausgabe: <arbeit>/stand/<id>.png (auch als Quelle für reden_ruhe.py und das Lauf-Rig)
"""
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WURZEL / "tools" / "grafik_w4"))
import figuren_stand as fs  # noqa: E402

BLAETTER = {"oma": ("PF-F06_oma_v2.png", 189), "mutter": ("PF-F07_mutter_v2.png", 196)}   # v2: Beine und Schuhe getrennt (Sebastian, 03.12.)


# figur.py zieht das Weiß der Turnschuhe auf Hautfarbe (sah wie Sandalen aus): ab dieser Zeile Hauttöne
# zurück auf Weiß und Hellgrau
SCHUHE_WEISS = {"mutter": 182}
# Omas Halbschuhe sind in der Vorlage braun; figur.py legt sie mit der Strickjacke auf Lila (Sebastian 03.12.:
# „die Schuhe passen bei Oma noch nicht“). Ab dieser Zeile die Lilatöne auf Braun.
SCHUHE_BRAUN = {"oma": 172}
BRAUN = {(83, 45, 79): (96, 60, 50), (108, 63, 99): (128, 86, 66), (46, 5, 34): (58, 32, 28)}
# Der Mund geht beim Verkleinern verloren (Sebastian 03.12.: „Oma fehlt auch der Mund“): von Hand gesetzt,
# Linie bis zum Profil mit Mundwinkel. Pixel (x, y, Farbe); reden_ruhe.py legt den offenen Mund an dieselbe Stelle.
MUND = {"oma": [(x, 40, (16, 6, 13)) for x in range(47, 52)] + [(51, 39, (181, 132, 126))]}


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


def mund_setzen(png, pixel):
    from PIL import Image
    im = Image.open(png).convert("RGBA")
    for x, y, f in pixel:
        im.putpixel((x, y), (*f, 255))
    im.save(png)


def main():
    quelle, arbeit = Path(sys.argv[1]), Path(sys.argv[2])
    for fid, (datei, hoehe) in BLAETTER.items():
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
        if fid in MUND:
            mund_setzen(ziel, MUND[fid])
        print(fid, ziel)


if __name__ == "__main__":
    main()
