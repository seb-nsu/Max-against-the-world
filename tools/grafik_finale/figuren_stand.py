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

BLAETTER = {"oma": ("PF-F06_oma.png", 189), "mutter": ("PF-F07_mutter.png", 196)}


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
        print(fid, ziel)


if __name__ == "__main__":
    main()
