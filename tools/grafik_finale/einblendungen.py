"""Bildschirm-Einblendungen (grafik/02-prolog-und-finale.md) aus den Gemini-Bildern ins Spiel bringen.

Je Bild bzw. Bildpaar (Schleife) eine gemeinsame Palette mit 32 Farben, dann tools/pixelieren.py auf 160×120.
Ziel: game/grafik/einblendungen/<name>.png; die Endung _v2 (Nachbesserung im selben Chat) fällt weg.

Aufruf: python3 tools/grafik_finale/einblendungen.py QUELLORDNER
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

W = Path(__file__).resolve().parents[2]
ZIEL = W / "game/grafik/einblendungen"
PIX = W / "tools/pixelieren.py"


def main():
    quelle = Path(sys.argv[1])
    ZIEL.mkdir(parents=True, exist_ok=True)
    namen = {}
    for f in sorted(quelle.glob("*.png")):
        name = re.sub(r"_v2$", "", f.stem)
        if name not in namen or f.stem.endswith("_v2"):
            namen[name] = f
    gruppen = {}
    for name, f in namen.items():
        gruppen.setdefault(re.sub(r"_\d$", "", name), []).append((name, f))
    with tempfile.TemporaryDirectory() as tmp:
        for g, teile in gruppen.items():
            hexd = Path(tmp) / f"{g}.hex"
            subprocess.run([sys.executable, str(PIX), "--palette-bestimmen", str(hexd), "--farben", "32",
                            *[str(f) for _, f in teile]], check=True, capture_output=True)
            for name, f in teile:
                subprocess.run([sys.executable, str(PIX), str(f), str(ZIEL / f"{name}.png"), "160", "120",
                                "--palette", str(hexd)], check=True, capture_output=True)
                print(name, "<-", f.name)


if __name__ == "__main__":
    main()
